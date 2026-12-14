"""ATF22V10C driving the TP0606 + BS170 clock stage directly, two clock cans.

The PLD replaces the TTL counter chain and the 74HC14. Each phase output goes
straight to the TP0606 gate and, through the 10 nF coupling cap, to the BS170
gate (100k to -10 V, 1N4148 clamp, as built on the clock-shifted board).
PLD output high = phase active = clock at -10 V.

Timing, counts of the can period:
    24.545 MHz (40.74 ns): phi1 11, gap 11, phi2 11, gap 5  -> 38 counts, 1548 ns
    20.000 MHz (50.00 ns): phi1  9, gap  9, phi2  9, gap 4  -> 31 counts, 1550 ns

PLD output model, from the ATF22V10C datasheet (Microchip doc0735, 0735U-PLD-7/10):
VOH is only guaranteed at 2.4 V min at IOH -4 mA (p. 4, DC characteristics).
The typical source-current curve (p. 11, VCC 5 V, 25 C) reaches 0 mA at about
4.0-4.1 V, so the high level into a gate (no DC load) is about 4.05 V, not 5 V:
the TP0606 is left with VGS about -0.95 V while it should be off.
Modeled as a 0/VOH step through 45 ohm (85 mA at 0 V on the same curve).

Corners:
    typ  : VOH 4.05 V, TP0606 VTO -2.1 V (the Supertex model as shipped)
    worst: VOH 3.80 V (VCC near 4.75 V), TP0606 VTO -1.0 V (datasheet VGS(th)
           min, -1.0 V at 1 mA), the corner where the high side never turns
           fully off during the active phase

    ../.venv/bin/python run.py   (from sim/discrete's venv)  -> out/*.png, out/results.md
"""
import os
import re
import subprocess
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DISC = os.path.join(HERE, "..", "discrete")
sys.path.insert(0, DISC)
import run as disc  # noqa: E402  (cross, first_after)

BUILD, OUT = os.path.join(HERE, "build"), os.path.join(HERE, "out")
VSS, VDD = 5.0, -10.0
SPAN = VSS - VDD
HI, LO = VSS - 0.1 * SPAN, VDD + 0.1 * SPAN      # 3.5 V and -8.5 V
LIM = {"edge": 50e-9, "wmin": 380e-9, "wmax": 480e-9, "g1min": 400e-9, "g1max": 550e-9,
       "g2min": 150e-9, "pmin": 1350e-9, "pmax": 2000e-9}
D1N4148 = ".model D1N4148 D(IS=2.52n RS=0.568 N=1.752 CJO=4p M=0.4 TT=20n BV=100)"
ROUT, TEDGE = 45, 2e-9
STOP = 40e-6

CANS = {  # name: (period, phi1, gap1, phi2, gap2)
    "24.545 MHz": (1 / 24.545e6, 11, 11, 11, 5),
    "20 MHz": (50e-9, 9, 9, 9, 4),
}
CORNERS = {  # name: (VOH, TP0606 VTO)
    "typ": (4.05, -2.1),
    "worst": (3.80, -1.0),
}

plt.rcParams.update({"font.size": 13})


def tp0606_lib(vto):
    src = open(os.path.join(DISC, "models", "TP0606.lib")).read()
    out = re.sub(r"VTO=-?[0-9.]+", f"VTO={vto}", src)
    path = os.path.join(BUILD, f"TP0606_vto{abs(vto):.1f}.lib")
    open(path, "w").write(out)
    return path


def netlist(can, corner, csv):
    tc, n1, g1, n2, g2 = CANS[can]
    voh, vto = CORNERS[corner]
    per = tc * (n1 + g1 + n2 + g2)
    t1 = 100e-9
    t2 = t1 + (n1 + g1) * tc

    def stage(k, tstart, n):
        w = n * tc - TEDGE
        return [f"VP{k} src{k} 0 PULSE(0 {voh} {tstart} {TEDGE} {TEDGE} {w} {per})",
                f"RO{k} src{k} pld{k} {ROUT}",
                f"MP{k} out{k} pld{k} sp sp TP0606",
                f"CG{k} pld{k} gn{k} 10n", f"RG{k} gn{k} vdd 100k", f"DC{k} vdd gn{k} D1N4148",
                f"MN{k} out{k} gn{k} vdd vdd BS170",
                f"RD{k} out{k} clk{k} 100", f"LA{k} clk{k} phi{k} 50n",
                f"C4004{k} phi{k} vss 20p", f"CTA{k} phi{k} 0 5p",
                f"LB{k} phi{k} ram{k} 50n", f"CRAM{k} ram{k} vss 45p", f"CTB{k} ram{k} 0 5p"]

    s = [f"* ATF22V10C direct drive, {can}, {corner}",
         f".include {DISC}/models/discrete.lib", f".include {tp0606_lib(vto)}", D1N4148,
         f"V1 vss 0 DC {VSS}", f"V2 vdd 0 DC {VDD}", "VI vss sp 0"]
    s += stage(1, t1, n1) + stage(2, t2, n2)
    t0 = STOP - 3 * per
    s += [".control", "set wr_singlescale", "set wr_vecnames", "option numdgt=7",
          f"tran 0.2n {STOP} {t0}", "linearize",
          f"wrdata {csv} v(phi1) v(phi2) v(gn1) v(pld1) i(VI)", "quit", ".endc", ".end", ""]
    return "\n".join(s), per, t1


def measure(t, p1, p2, per, t1, t0):
    """Measure the period that starts at the phi1 falling edge after t0."""
    fa = lambda a, x: disc.first_after(a, x)
    f1h = fa(disc.cross(t, p1, HI, False), t0)
    f1l = fa(disc.cross(t, p1, LO, False), f1h)
    r1l = fa(disc.cross(t, p1, LO, True), f1l)
    r1h = fa(disc.cross(t, p1, HI, True), r1l)
    f2h = fa(disc.cross(t, p2, HI, False), r1h)
    f2l = fa(disc.cross(t, p2, LO, False), f2h)
    r2l = fa(disc.cross(t, p2, LO, True), f2l)
    r2h = fa(disc.cross(t, p2, HI, True), r2l)
    f1h_next = fa(disc.cross(t, p1, HI, False), r2h)
    w = (t >= f1h) & (t < f1h + per)
    m = {"fall1": f1l - f1h, "rise1": r1h - r1l, "fall2": f2l - f2h, "rise2": r2h - r2l,
         "w1": r1l - f1l, "w2": r2l - f2l, "g1": f2h - r1h, "g2": f1h_next - r2h,
         "per": f1h_next - f1h, "f1h": f1h,
         "hi1": p1[(t > r1h + 100e-9) & (t < f2h)].mean(), "lo1": p1[(t > f1l + 100e-9) & (t < r1l - 20e-9)].mean(),
         "vmax": max(p1[w].max(), p2[w].max()), "vmin": min(p1[w].min(), p2[w].min())}
    return m


def verdict(m):
    fails = []
    for k in ("fall1", "rise1", "fall2", "rise2"):
        if not m[k] <= LIM["edge"]:
            fails.append(f"{k} {m[k]*1e9:.1f} ns")
    for k in ("w1", "w2"):
        if not LIM["wmin"] <= m[k] <= LIM["wmax"]:
            fails.append(f"{k} {m[k]*1e9:.0f} ns")
    if not LIM["g1min"] <= m["g1"] <= LIM["g1max"]:
        fails.append(f"gap1 {m['g1']*1e9:.0f} ns")
    if not m["g2"] >= LIM["g2min"]:
        fails.append(f"gap2 {m['g2']*1e9:.0f} ns")
    if not m["hi1"] >= VSS - 1.5:
        fails.append(f"high {m['hi1']:.2f} V")
    if not m["lo1"] <= VSS - 13.4:
        fails.append(f"low {m['lo1']:.2f} V")
    return fails


def figure(title, xlabel):
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("V")
    ax.grid(alpha=0.3)
    return fig, ax


def finish(fig, ax, name, ncol=2):
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=ncol, fontsize=11, frameon=False)
    fig.savefig(os.path.join(OUT, name), dpi=200, bbox_inches="tight")
    plt.close(fig)


def limits(ax, edges=False):
    for y, c in ((VSS, "purple"), (VDD, "purple"), (HI, "green"), (LO, "red")):
        ax.axhline(y, color=c, ls="--", lw=0.7)
    if edges:
        ax.axvspan(-25, 25, color="orange", alpha=0.1)


def main():
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    res = {}
    for can in CANS:
        for corner in CORNERS:
            tag = f"{can.split()[0].replace('.', '')}_{corner}"
            csv = os.path.join(BUILD, f"{tag}.csv")
            cir = os.path.join(BUILD, f"{tag}.cir")
            text, per, t1 = netlist(can, corner, csv)
            open(cir, "w").write(text)
            subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=900)
            d = np.loadtxt(csv, skiprows=1)
            t, p1, p2, gn1, pld1, i5 = d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4], d[:, 5]
            m = measure(t, p1, p2, per, t1, t[0] + 0.2 * per)
            w = (t >= m["f1h"]) & (t < m["f1h"] + m["per"])
            m["i_avg"] = i5[w].mean()
            act = (t > m["f1h"] + 100e-9) & (t < m["f1h"] + m["w1"] - 50e-9)
            m["i_act"] = i5[act].mean()
            m["fails"] = verdict(m)
            res[(can, corner)] = (m, t, p1, p2, gn1, i5)
            print(f"{can:>10} {corner:>5}  fall {m['fall1']*1e9:5.1f}/{m['fall2']*1e9:5.1f}  rise {m['rise1']*1e9:5.1f}/{m['rise2']*1e9:5.1f}"
                  f"  w {m['w1']*1e9:5.1f}/{m['w2']*1e9:5.1f}  g1 {m['g1']*1e9:5.1f}  g2 {m['g2']*1e9:5.1f}  per {m['per']*1e9:6.1f}"
                  f"  hi {m['hi1']:+.2f} lo {m['lo1']:+.2f}  +5V avg {m['i_avg']*1e3:5.2f} mA, during phi1 {m['i_act']*1e3:5.2f} mA"
                  f"  {'PASS' if not m['fails'] else 'FAIL: ' + '; '.join(m['fails'])}")

    # one period per can, both phases, typ corner
    for can in CANS:
        m, t, p1, p2, _, _ = res[(can, "typ")]
        fig, ax = figure(f"ATF22V10C direct drive, {can} can: one period at the 4004 (typ corner)", "ns from phi1 falling edge")
        w = (t >= m["f1h"] - 100e-9) & (t < m["f1h"] + m["per"])
        ax.plot((t[w] - m["f1h"]) * 1e9, p1[w], lw=1.2, label="phi1")
        ax.plot((t[w] - m["f1h"]) * 1e9, p2[w], lw=1.2, label="phi2")
        limits(ax)
        finish(fig, ax, f"period_{can.split()[0].replace('.', '')}.png")

    # edges, all four cases on one graph each
    for edge in ("fall", "rise"):
        fig, ax = figure(f"phi1 {'falling' if edge == 'fall' else 'rising'} edge at the 4004, all cases (shaded = 50 ns)",
                         "ns from the 50 % crossing")
        for (can, corner), (m, t, p1, _, _, _) in res.items():
            mid = (VSS + VDD) / 2
            c = disc.first_after(disc.cross(t, p1, mid, edge == "rise"), m["f1h"] - 20e-9)
            w = (t > c - 40e-9) & (t < c + 120e-9)
            ax.plot((t[w] - c) * 1e9, p1[w], lw=1.2, label=f"{can}, {corner}: {'PASS' if not m['fails'] else 'FAIL'}")
        limits(ax, edges=True)
        finish(fig, ax, f"edge_{edge}.png")

    # +5 V current through both TP0606s over one period
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for (can, corner), (m, t, _, _, _, i5) in res.items():
        w = (t >= m["f1h"]) & (t < m["f1h"] + m["per"])
        ax.plot((t[w] - m["f1h"]) * 1e9, i5[w] * 1e3, lw=1, label=f"{can}, {corner}")
    ax.set_title("Current from +5 V through both TP0606s, one period")
    ax.set_xlabel("ns from phi1 falling edge")
    ax.set_ylabel("mA")
    ax.grid(alpha=0.3)
    finish(fig, ax, "supply_current.png")

    md = ["# ATF22V10C direct drive into the TP0606 + BS170 stage", "",
          "One period at steady state (40 us run), both phases, full load per phase, RD 100, 10 nF + 1N4148 + 100k.", "",
          "| Can | Corner | Result | Fall phi1 / phi2 | Rise phi1 / phi2 | Width at 90 % phi1 / phi2 | Gap phi1 to phi2 | Gap phi2 to phi1 | Period | High / low | +5 V avg | +5 V during phi1 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for (can, corner), (m, *_) in res.items():
        md.append(f"| {can} | {corner} | {'PASS' if not m['fails'] else 'FAIL: ' + '; '.join(m['fails'])} "
                  f"| {m['fall1']*1e9:.1f} / {m['fall2']*1e9:.1f} ns | {m['rise1']*1e9:.1f} / {m['rise2']*1e9:.1f} ns "
                  f"| {m['w1']*1e9:.1f} / {m['w2']*1e9:.1f} ns | {m['g1']*1e9:.1f} ns | {m['g2']*1e9:.1f} ns | {m['per']*1e9:.1f} ns "
                  f"| {m['hi1']:+.2f} / {m['lo1']:+.2f} V | {m['i_avg']*1e3:.2f} mA | {m['i_act']*1e3:.2f} mA |")
    md += ["", "Limits: edges <= 50 ns (10-90 %), width 380-480 ns at the 90 % level (-8.5 V), gap phi1 to phi2 400-550 ns and",
           "phi2 to phi1 >= 150 ns at the 10 % level (+3.5 V), high >= VSS - 1.5 V, low <= VSS - 13.4 V.", ""]
    open(os.path.join(OUT, "results.md"), "w").write("\n".join(md))


if __name__ == "__main__":
    main()
