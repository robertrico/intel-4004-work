"""ATF22V10C + TP0606/BS170 clock stage into the full calculator clock load.

Each phase drives the clock pins of every MCS-4/40 chip in the calculator:
4004, 4289 and two 4002s. Clock input capacitance per pin, from the
1977 Intel Component Data Catalog (bitsavers, _dataBooks/1977_Intel_Data_Catalog_1977.pdf;
the pages are saved as datasheets/intel-<chip>-1977-catalog.pdf):

    chip   typ    max    page
    4004   14 pF  20 pF  8-21  (same in datasheets/MCS-40_Users_Manual_Nov74.pdf, PDF p. 104)
    4289   14 pF  20 pF  8-81
    4002    8 pF  15 pF  8-87  (x2)
    total  44 pF  70 pF

All at VIN = VSS, the clock's resting level. The chips are lumped on one
node behind RD (100 ohm), with no trace inductance: wiring is not in any
datasheet and the layout does not exist yet. Instead of guessing the wiring,
a sweep adds stray capacitance to ground on top of the 70 pF chip maximum
and reports how much the stage tolerates before any 4004 clock spec fails.

    python3 calc_load.py   (needs numpy, matplotlib and ngspice on PATH)
        -> out/calc_*.png, out/calc_results.md
"""
import importlib.util
import os
import subprocess

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pldrun", os.path.join(HERE, "run.py"))
pld = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pld)

BUILD, OUT = pld.BUILD, pld.OUT
CHIPS = {  # name: (typ pF, max pF, count)
    "4004": (14, 20, 1),
    "4289": (14, 20, 1),
    "4002": (8, 15, 2),
}
LOAD = {k: sum(c[i] * c[2] for c in CHIPS.values()) for i, k in ((0, "typ"), (1, "max"))}
STRAY = [0, 25, 50, 100, 150, 200, 300, 400, 600]

plt.rcParams.update({"font.size": 13})


def netlist(can, corner, cchips, cstray, csv):
    tc, n1, g1, n2, g2 = pld.CANS[can]
    voh, vto = pld.CORNERS[corner]
    per = tc * (n1 + g1 + n2 + g2)
    t1 = 100e-9
    t2 = t1 + (n1 + g1) * tc
    E = pld.TEDGE

    def stage(k, tstart, n):
        w = n * tc - E
        s = [f"VP{k} src{k} 0 PULSE(0 {voh} {tstart} {E} {E} {w} {per})",
             f"RO{k} src{k} pld{k} {pld.ROUT}",
             f"MP{k} out{k} pld{k} sp sp TP0606",
             f"CG{k} pld{k} gn{k} 10n", f"RG{k} gn{k} vdd 100k", f"DC{k} vdd gn{k} D1N4148",
             f"MN{k} out{k} gn{k} vdd vdd BS170",
             f"RD{k} out{k} phi{k} 100",
             f"CCHIP{k} phi{k} vss {cchips}p"]
        if cstray:
            s.append(f"CSTRAY{k} phi{k} 0 {cstray}p")
        return s

    s = [f"* calculator clock load, {can}, {corner}, chips {cchips} pF, stray {cstray} pF",
         f".include {pld.DISC}/models/discrete.lib", f".include {pld.tp0606_lib(vto)}", pld.D1N4148,
         f"V1 vss 0 DC {pld.VSS}", f"V2 vdd 0 DC {pld.VDD}", "VI vss sp 0"]
    s += stage(1, t1, n1) + stage(2, t2, n2)
    t0 = pld.STOP - 3 * per
    s += [".control", "set wr_singlescale", "set wr_vecnames", "option numdgt=7",
          f"tran 0.2n {pld.STOP} {t0}", "linearize",
          f"wrdata {csv} v(phi1) v(phi2) v(gn1) v(pld1) i(VI)", "quit", ".endc", ".end", ""]
    return "\n".join(s), per, t1


def run(can, corner, cchips, cstray):
    tag = f"calc_{can.split()[0].replace('.', '')}_{corner}_c{cchips}_s{cstray}"
    csv, cir = os.path.join(BUILD, f"{tag}.csv"), os.path.join(BUILD, f"{tag}.cir")
    text, per, t1 = netlist(can, corner, cchips, cstray, csv)
    open(cir, "w").write(text)
    subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=900)
    d = np.loadtxt(csv, skiprows=1)
    t, p1, p2, i5 = d[:, 0], d[:, 1], d[:, 2], d[:, 5]
    m = pld.measure(t, p1, p2, per, t1, t[0] + 0.2 * per)
    w = (t >= m["f1h"]) & (t < m["f1h"] + m["per"])
    m["i_avg"] = i5[w].mean()
    m["fails"] = pld.verdict(m)
    return m, t, p1, p2


def row(m):
    return (f"{max(m['fall1'], m['fall2'])*1e9:.1f} | {max(m['rise1'], m['rise2'])*1e9:.1f} "
            f"| {m['w1']*1e9:.1f} / {m['w2']*1e9:.1f} | {m['g1']*1e9:.1f} | {m['g2']*1e9:.1f} | {m['per']*1e9:.1f} "
            f"| {m['hi1']:+.2f} / {m['lo1']:+.2f} | {m['i_avg']*1e3:.2f} | "
            + ("PASS" if not m["fails"] else "FAIL: " + "; ".join(m["fails"])))


def main():
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    hdr = ("| Can | Corner | Chips | Stray | Fall max | Rise max | Width at 90 % phi1 / phi2 | Gap phi1 to phi2 "
           "| Gap phi2 to phi1 | Period | High / low | +5 V avg mA | Result |")
    sep = "|" + "---|" * 13
    md = ["# TP0606 + BS170 stage into the full calculator clock load", "",
          f"Chips per phase: 4004 + 4289 + 2 x 4002 = {LOAD['typ']} pF typ, {LOAD['max']} pF max "
          "(1977 Intel Data Catalog pp. 8-21, 8-81, 8-87). RD 100 ohm, 10 nF + 1N4148 + 100k gate drive.",
          "Times in ns, measured at the chip node, one steady-state period after 40 us.", "",
          "## Datasheet load, no wiring", "", hdr, sep]
    base = {}
    for can in pld.CANS:
        for corner in pld.CORNERS:
            for lk in ("typ", "max"):
                m, t, p1, p2 = run(can, corner, LOAD[lk], 0)
                base[(can, corner, lk)] = (m, t, p1, p2)
                md.append(f"| {can} | {corner} | {LOAD[lk]} pF ({lk}) | 0 | {row(m)} |")
                print(can, corner, lk, row(m))

    md += ["", f"## Margin: stray capacitance added to ground on top of the {LOAD['max']} pF chip maximum, worst corner", "",
           hdr, sep]
    sweep = {}
    for can in pld.CANS:
        for cs in STRAY:
            m, *_ = run(can, "worst", LOAD["max"], cs)
            sweep[(can, cs)] = m
            md.append(f"| {can} | worst | {LOAD['max']} pF | {cs} pF | {row(m)} |")
            print(can, "worst sweep", cs, row(m))
    for can in pld.CANS:
        ok = [cs for cs in STRAY if not sweep[(can, cs)]["fails"]]
        bad = [cs for cs in STRAY if sweep[(can, cs)]["fails"]]
        md.append("")
        md.append(f"{can}: passes up to {max(ok) if ok else 'none'} pF added"
                  + (f"; first failure at {min(bad)} pF ({'; '.join(sweep[(can, min(bad))]['fails'])})." if bad else
                     f"; no failure up to {max(STRAY)} pF."))
    md += ["", "Limits: edges <= 50 ns (10-90 %), width 380-480 ns at the 90 % level (-8.5 V), gap phi1 to phi2",
           "400-550 ns and phi2 to phi1 >= 150 ns at the 10 % level (+3.5 V), high >= VSS - 1.5 V, low <= VSS - 13.4 V.", ""]
    open(os.path.join(OUT, "calc_results.md"), "w").write("\n".join(md))

    # one graph per image: edge time vs added stray, worst corner
    for edge, keys in (("fall", ("fall1", "fall2")), ("rise", ("rise1", "rise2"))):
        fig, ax = plt.subplots(figsize=(10, 5.5))
        for can in pld.CANS:
            ys = [max(sweep[(can, cs)][k] for k in keys) * 1e9 for cs in STRAY]
            ax.plot(STRAY, ys, "o-", label=f"{can} can, worst corner")
        ax.axhline(50, color="red", ls="--", lw=0.8, label="4004 limit 50 ns")
        ax.set_title(f"Clock {edge} time (10-90 %) vs wiring capacitance, on top of {LOAD['max']} pF of chips")
        ax.set_xlabel("added stray capacitance per phase (pF)")
        ax.set_ylabel("ns")
        ax.grid(alpha=0.3)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, fontsize=11, frameon=False)
        fig.savefig(os.path.join(OUT, f"calc_{edge}_vs_stray.png"), dpi=200, bbox_inches="tight")
        plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5.5))
    for can in pld.CANS:
        ax.plot(STRAY, [sweep[(can, cs)]["w1"] * 1e9 for cs in STRAY], "o-", label=f"{can} phi1")
        ax.plot(STRAY, [sweep[(can, cs)]["g2"] * 1e9 for cs in STRAY], "s--", label=f"{can} gap phi2 to phi1")
    for y, lab in ((380, "width min 380"), (480, "width max 480"), (150, "gap min 150")):
        ax.axhline(y, color="red", ls=":", lw=0.8)
        ax.text(STRAY[-1], y + 5, lab, ha="right", fontsize=10, color="red")
    ax.set_title(f"Width and phi2-to-phi1 gap vs wiring capacitance, worst corner, {LOAD['max']} pF of chips")
    ax.set_xlabel("added stray capacitance per phase (pF)")
    ax.set_ylabel("ns")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=11, frameon=False)
    fig.savefig(os.path.join(OUT, "calc_width_vs_stray.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)

    # one period at max datasheet load, typ corner, per can
    for can in pld.CANS:
        m, t, p1, p2 = base[(can, "typ", "max")]
        fig, ax = plt.subplots(figsize=(10, 5.5))
        w = (t >= m["f1h"] - 100e-9) & (t < m["f1h"] + m["per"])
        ax.plot((t[w] - m["f1h"]) * 1e9, p1[w], lw=1.2, label="phi1")
        ax.plot((t[w] - m["f1h"]) * 1e9, p2[w], lw=1.2, label="phi2")
        pld.limits(ax)
        ax.set_title(f"{can} can, {LOAD['max']} pF per phase (4004 + 4289 + 2 x 4002 max), typ corner")
        ax.set_xlabel("ns from phi1 falling edge")
        ax.set_ylabel("V")
        ax.grid(alpha=0.3)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=11, frameon=False)
        fig.savefig(os.path.join(OUT, f"calc_period_{can.split()[0].replace('.', '')}.png"), dpi=200, bbox_inches="tight")
        plt.close(fig)


if __name__ == "__main__":
    main()
