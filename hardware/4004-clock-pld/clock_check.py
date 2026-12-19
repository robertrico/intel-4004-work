#!/usr/bin/env python3
"""Check clock.pld and clock_pal.jed.

1. Simulates the equations in clock.pld for S=0 (24.545 MHz) and S=1 (20 MHz):
   period, PH1/PH2 widths, both gaps, and recovery from every start state.
2. Decodes the AND array of clock_pal.jed back to sum-of-products with the
   ATF22V10C fuse layout, checks every used macrocell is registered, Q0-Q5
   active-high and PH1/PH2 active-low, and checks the decode gives the same truth table as clock.pld.

Run: python3 clock_check.py   (exit 0 = pass)
"""
import re, sys, itertools
from pathlib import Path

HERE = Path(__file__).parent
SPEC = {0: dict(N=38, W=11, G=11, ns=1e3 / 24.545), 1: dict(N=31, W=9, G=9, ns=50.0)}
OUTS = ["Q0", "Q1", "Q2", "Q3", "Q4", "Q5", "PH1", "PH2"]
ACTIVE_LOW = {"PH1", "PH2"}  # pins 23/22 inverted: a 74HC14 follows each one


def parse_pld(path):
    eqs = {}
    for line in path.read_text().splitlines():
        m = re.match(r"\s*/?(\w+)\.R\s*=\s*(.+)", line)
        if m:
            eqs[m.group(1)] = [[l.strip() for l in t.split("*")] for t in m.group(2).split("+")]
    return eqs


def eval_sop(terms, sig):
    return int(any(all((not sig[l[1:]]) if l.startswith("/") else sig[l] for l in t) for t in terms))


def step(eqs, sig):
    return {o: eval_sop(eqs[o], sig) for o in OUTS}


def count(sig):
    return sum(sig[f"Q{i}"] << i for i in range(6))


def check_timing(eqs):
    ok = True
    for s, m in SPEC.items():
        N, W, G, ns = m["N"], m["W"], m["G"], m["ns"]
        # recovery: every start state reaches the loop within 2 clocks
        for c0 in range(64):
            sig = {f"Q{i}": (c0 >> i) & 1 for i in range(6)} | {"S": s, "PH1": 0, "PH2": 0}
            for _ in range(2):
                sig = step(eqs, sig) | {"S": s}
            if count(sig) >= N:
                print(f"FAIL S={s}: start {c0} not in loop after 2 clocks"); ok = False
        # steady state from 0
        sig = {f"Q{i}": 0 for i in range(6)} | {"S": s, "PH1": 0, "PH2": 0}
        trace = []
        for _ in range(4 * N):
            sig = step(eqs, sig) | {"S": s}
            trace.append((count(sig), sig["PH1"], sig["PH2"]))
        tail = trace[2 * N:3 * N]
        start = next(i for i in range(N) if tail[i][1] and not tail[i - 1][1])
        tail = tail[start:] + tail[:start]
        ph1 = [a for _, a, _ in tail]; ph2 = [b for _, _, b in tail]
        w1 = sum(ph1); w2 = sum(ph2)
        g12 = ph2.index(1) - w1
        g21 = N - ph2.index(1) - w2
        period = [c for c, _, _ in trace[2 * N:]]
        per = period[1:].index(period[0]) + 1
        both = any(a and b for _, a, b in trace)
        got = (per, w1, g12, w2, g21)
        want = (N, W, G, W, N - 2 * W - G)
        status = "ok" if got == want and not both else "FAIL"
        if status == "FAIL": ok = False
        print(f"S={s}: period {per} counts = {per*ns:.0f} ns, PH1 {w1} ({w1*ns:.0f} ns), "
              f"gap {g12} ({g12*ns:.0f} ns), PH2 {w2} ({w2*ns:.0f} ns), gap {g21} ({g21*ns:.0f} ns), "
              f"overlap {'YES' if both else 'none'}  [{status}]")
    return ok


# ATF22V10C array: 44 columns, input order pin 1, fb 23, pin 2, fb 22, ... pin 11, fb 14, pin 13
COLS = [1, 23, 2, 22, 3, 21, 4, 20, 5, 19, 6, 18, 7, 17, 8, 16, 9, 15, 10, 14, 11, 13]
TERMS = {23: 8, 22: 10, 21: 12, 20: 14, 19: 16, 18: 16, 17: 14, 16: 12, 15: 10, 14: 8}


def read_jed(path):
    txt = path.read_text()
    n = int(re.search(r"\*QF(\d+)", txt).group(1))
    dflt = int(re.search(r"\*F([01])", txt).group(1))
    f = [dflt] * n
    for m in re.finditer(r"\*L(\d+)\s+([01\s]+)", txt):
        bits = re.sub(r"\s", "", m.group(2))
        a = int(m.group(1))
        f[a:a + len(bits)] = map(int, bits)
    return f


def decode_jed(path, pinname):
    f = read_jed(path)
    rows = [f[i * 44:(i + 1) * 44] for i in range(132)]
    # S0/S1 pairs from fuse 5808, pin 23 first. S1 = 0 is registered; a
    # registered macrocell feeds back /Q, so its true and complement columns
    # carry the opposite literal (galette swaps them to compensate).
    mode = {pin: (f[5808 + 2 * k], f[5809 + 2 * k]) for k, pin in enumerate(range(23, 13, -1))}
    for pin in range(23, 13, -1):
        want = (0, 0) if pinname.get(pin) in ACTIVE_LOW else (1, 0)
        if pinname.get(pin) in OUTS and mode[pin] != want:
            raise SystemExit(f"pin {pin}: S0/S1 = {mode[pin]}, want {want} registered "
                             f"{'active-low' if want[0] == 0 else 'active-high'}")
    reg = {p for p, (_, s1) in mode.items() if s1 == 0}
    r = 1
    eqs = {}
    for pin in range(23, 13, -1):
        r += 1  # output-enable row
        terms = []
        for row in rows[r:r + TERMS[pin]]:
            if all(b == 1 for b in row):
                terms.append([])  # all fuses blown: term always true
                continue
            if all(b == 0 for b in row):
                continue  # all intact: term always false
            lits = []
            for k, p in enumerate(COLS):
                t, c = pinname[p], "/" + pinname[p]
                if p in reg:
                    t, c = c, t
                if row[2 * k] == 0: lits.append(t)
                if row[2 * k + 1] == 0: lits.append(c)
            terms.append(lits)
        r += TERMS[pin]
        if pinname.get(pin) in OUTS:
            eqs[pinname[pin]] = terms
    return eqs


def main():
    eqs = parse_pld(HERE / "clock.pld")
    ok = check_timing(eqs)
    pinname = {1: "CLK", 2: "S", 14: "Q0", 15: "Q1", 16: "Q2", 17: "Q3", 18: "Q4", 19: "Q5", 22: "PH2", 23: "PH1"}
    for p in list(range(3, 12)) + [13, 20, 21]:
        pinname[p] = f"NC{p}"
    jeqs = decode_jed(HERE / "clock_pal.jed", pinname)
    names = ["Q0", "Q1", "Q2", "Q3", "Q4", "Q5", "S"]
    bad = 0
    for o in OUTS:
        for v in itertools.product([0, 1], repeat=7):
            sig = dict(zip(names, v)) | {"PH1": 0, "PH2": 0, "CLK": 0}
            sig |= {f"NC{p}": 0 for p in list(range(3, 12)) + [13, 20, 21]}
            if eval_sop(eqs[o], sig) != eval_sop(jeqs[o], sig):
                bad += 1
    print(f"JED decode vs clock.pld: {'match' if not bad else f'{bad} mismatches'} "
          f"({sum(len(t) for t in jeqs.values())} terms)")
    ok &= bad == 0
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
