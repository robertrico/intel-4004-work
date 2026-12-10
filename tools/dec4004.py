#!/usr/bin/env python3
"""Decode an Intel 4004 bus capture (DSView CSV export) into a trace.

Channels: D0..D3 and SYNC, captured behind a non-inverting 74AHCT541,
so a low on the analyzer is a 4004 logic 1.

Usage: python3 -I dec4004.py capture.csv [--cols D0,D1,D2,D3,SYNC] [--sample 0.84]

--cols names the CSV columns (header text) for D0 D1 D2 D3 SYNC, in that
order. Default: the first five columns after the time column.
--sample is where in each clock period to read the bus, as a fraction of
the period (0.84 = 1.15 us of a 1.37 us period, after the outputs settle).

Rows in the CSV may be every sample or only changes; either works, a
value holds until the next row.

Output: trace.txt (one line per cycle) next to the CSV, and a summary on
stdout: SYNC stats, ROM map with any conflicting reads, jumps, RAM and
I/O instructions with their X2/X3 nibbles.
"""
import bisect
import csv
import os
import sys
from collections import Counter, defaultdict

TWO_BYTE = {0x1, 0x4, 0x5, 0x7}  # JCN, JUN, JMS, ISZ; FIM handled below
E_OPS = ["WRM", "WMP", "WRR", "WPM", "WR0", "WR1", "WR2", "WR3",
         "SBM", "RDM", "RDR", "ADM", "RD0", "RD1", "RD2", "RD3"]
F_OPS = ["CLB", "CLC", "IAC", "CMC", "CMA", "RAL", "RAR", "TCC",
         "DAC", "TCS", "STC", "DAA", "KBP", "DCL", "F?E", "F?F"]
READS = {0xE8, 0xE9, 0xEA, 0xEB, 0xEC, 0xED, 0xEE, 0xEF}


def mnem(op, op2=None):
    hi, lo = op >> 4, op & 0xF
    a8 = "" if op2 is None else f"{op2:02X}"
    if hi == 0x0:
        return "NOP" if lo == 0 else f"?{op:02X}"
    if hi == 0x1:
        return f"JCN {lo:X},{a8}"
    if hi == 0x2:
        return f"FIM P{lo >> 1},{a8}" if lo % 2 == 0 else f"SRC P{lo >> 1}"
    if hi == 0x3:
        return f"FIN P{lo >> 1}" if lo % 2 == 0 else f"JIN P{lo >> 1}"
    if hi == 0x4:
        return f"JUN {lo:X}{a8}"
    if hi == 0x5:
        return f"JMS {lo:X}{a8}"
    names = {0x6: "INC", 0x8: "ADD", 0x9: "SUB", 0xA: "LD", 0xB: "XCH",
             0xC: "BBL", 0xD: "LDM"}
    if hi == 0x7:
        return f"ISZ R{lo},{a8}"
    if hi in names:
        reg = "" if hi in (0xC, 0xD) else "R"
        return f"{names[hi]} {reg}{lo}" if reg else f"{names[hi]} {lo}"
    if hi == 0xE:
        return E_OPS[lo]
    return F_OPS[lo]


def load(path, colnames):
    rows = []
    header = None
    with open(path, newline="") as f:
        for rec in csv.reader(f):
            if not rec or rec[0].lstrip().startswith(";"):
                continue
            try:
                t = float(rec[0])
            except ValueError:
                header = [c.strip() for c in rec]
                continue
            rows.append([t] + [int(float(x)) for x in rec[1:] if x.strip() != ""])
    if not rows:
        sys.exit("no data rows found")
    if colnames and header:
        idx = []
        for name in colnames:
            if name not in header:
                sys.exit(f"column {name!r} not in header {header}")
            idx.append(header.index(name))
    else:
        idx = [1, 2, 3, 4, 5]
    times = [r[0] for r in rows]
    chans = [[r[i] for r in rows] for i in idx]
    return header, times, chans


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    path = args[0]
    colnames, frac = None, 0.84
    if "--cols" in args:
        colnames = args[args.index("--cols") + 1].split(",")
    if "--sample" in args:
        frac = float(args[args.index("--sample") + 1])
    header, times, (d0, d1, d2, d3, sy) = load(path, colnames)

    def val(ch, t):
        i = bisect.bisect_right(times, t) - 1
        return ch[max(i, 0)]

    def nib(t):  # analyzer low = 4004 logic 1
        return sum((1 - val(c, t)) << b for b, c in enumerate((d0, d1, d2, d3)))

    falls = [times[i] for i in range(1, len(times)) if sy[i - 1] == 1 and sy[i] == 0]
    if len(falls) < 3:
        sys.exit(f"only {len(falls)} SYNC falls; check the SYNC column")
    per = [b - a for a, b in zip(falls, falls[1:])]
    mean = sum(per) / len(per)
    print(f"header: {header}")
    print(f"SYNC falls {len(falls)}, period min {min(per)*1e6:.3f} "
          f"mean {mean*1e6:.3f} max {max(per)*1e6:.3f} us")
    bad = [i for i, p in enumerate(per) if abs(p - mean) > 0.02 * mean]
    if bad:
        print(f"WARNING: {len(bad)} cycles off the mean period by >2 %, first at cycle {bad[0]+1}")

    cycles = []
    for n in range(len(falls) - 1):
        T = per[n] / 8
        s = [nib(falls[n] + k * T + frac * T) for k in range(1, 8)]
        x3 = nib(falls[n + 1] + frac * T)
        a1, a2, a3, m1, m2, x1, x2 = s
        cycles.append(dict(n=n + 1, t=falls[n], addr=(a3 << 8) | (a2 << 4) | a1,
                           byte=(m1 << 4) | m2, x1=x1, x2=x2, x3=x3))

    # Walk instructions: a two-byte op takes this cycle and the next.
    rom = defaultdict(Counter)
    trace, jumps, ramio = [], [], []
    i = 0
    while i < len(cycles):
        c = cycles[i]
        rom[c["addr"]][c["byte"]] += 1
        op = c["byte"]
        hi = op >> 4
        two = hi in TWO_BYTE or (hi == 0x2 and op % 2 == 0)
        fin = hi == 0x3 and op % 2 == 0
        if (two or fin) and i + 1 < len(cycles):
            c2 = cycles[i + 1]
            rom[c2["addr"]][c2["byte"]] += 1
            text = mnem(op, c2["byte"]) if two else f"FIN (fetched {c2['byte']:02X} from {c2['addr']:03X})"
            span = [c, c2]
            i += 2
        else:
            text = mnem(op)
            span = [c]
            i += 1
        last = span[-1]
        line = (f"{c['n']:6d} {c['t']*1e3:10.4f}ms {c['addr']:03X}  "
                + " ".join(f"{s['byte']:02X}" for s in span).ljust(6)
                + f" {text:<16} X1 {last['x1']:X} X2 {last['x2']:X} X3 {last['x3']:X}")
        trace.append(line)
        if hi == 0xE:
            ramio.append((c, op, text, last))
        nxt = cycles[i]["addr"] if i < len(cycles) else None
        if nxt is not None and nxt != (last["addr"] + 1) & 0xFFF:
            jumps.append((last["addr"], nxt, text, c["n"]))

    out = os.path.splitext(path)[0] + "_trace.txt"
    with open(out, "w") as f:
        f.write("\n".join(trace) + "\n")
    print(f"cycles decoded {len(cycles)}, instructions {len(trace)}, trace -> {out}")

    print("\nROM map (address: byte xcount; CONFLICT if one address read different bytes)")
    for a in sorted(rom):
        cnt = rom[a]
        flag = "  CONFLICT" if len(cnt) > 1 else ""
        print(f"  {a:03X}: " + ", ".join(f"{b:02X}x{k}" for b, k in cnt.most_common()) + flag)

    print("\nJumps (from -> to, instruction, first cycle), distinct:")
    seen = Counter((a, b, t) for a, b, t, _ in jumps)
    first = {}
    for a, b, t, n in jumps:
        first.setdefault((a, b, t), n)
    for k, v in seen.most_common():
        print(f"  {k[0]:03X} -> {k[1]:03X}  {k[2]:<16} x{v}  first cycle {first[k]}")

    print("\nRAM / I/O instructions (E0-EF): X2 X3 per occurrence, first 40 of each kind")
    by = defaultdict(list)
    for c, op, text, last in ramio:
        by[(c["addr"], text)].append(f"{last['x2']:X}{last['x3']:X}")
    for (a, t), vals in sorted(by.items()):
        tag = "  <-- READ" if any(t.startswith(r) for r in ("SBM", "RDM", "RDR", "ADM", "RD0", "RD1", "RD2", "RD3")) else ""
        print(f"  {a:03X} {t:<6} n={len(vals)}{tag}: {' '.join(vals[:40])}")


if __name__ == "__main__":
    main()
