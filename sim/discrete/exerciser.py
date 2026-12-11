"""Breadboard exerciser clock: Rico's TTL board (489 ns Johnson states) ->
74HC14 (VCC 5 V, LS00 outputs pulled up to 5 V) -> TP0606 + BS170 stage -> RD 47 -> max load.

Both phases. Timing measured where the 4004 datasheet measures (Fig. 2, p. 8-23,
see docs/clock-generator.md): edges 10-90 %, width at the 90 % level (fully low
to fully low), gaps at the 10 % level (top of one edge to the top of the next).

    ../.venv/bin/python exerciser.py   -> out/exerciser.png, printed table
"""
import os
import subprocess

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import run

HERE = run.HERE
T = 489e-9                      # one Johnson state: 24.545 MHz / 12
PER = 4 * T
VOH = 4.9                       # HC14 output high at VCC 5 V, gate load only
TE = 8e-9                       # HC14 output edge (datasheet tt about 7-8 ns into 50 pF at 4.5 V)
SVS, SVD = run.VSS, run.VDD
STAGE = """CG{k} pld{k} gn{k} 1n
RG{k} gn{k} vdd 100k
MP{k} out{k} pld{k} vss vss TP0606
MN{k} out{k} gn{k} vdd BS170
RD{k} out{k} clk{k} 47
LA{k} clk{k} phi{k} 50n
C4004_{k} phi{k} vss 20p
CTA{k} phi{k} 0 5p
LB{k} phi{k} ram{k} 50n
CRAM{k} ram{k} vss 45p
CTB{k} ram{k} 0 5p"""


def netlist(rsrc, csv):
    tw = T - TE                  # PULSE tw excludes the edges: 50 % to 50 % = T
    s = [f"* exerciser clock, HC14 source {rsrc} ohm",
         f".include {HERE}/models/discrete.lib", f".include {HERE}/models/TP0606.lib",
         f"V1 vss 0 DC {SVS}", f"V2 vdd 0 DC {SVD}"]
    for k, td in ((1, 100e-9), (2, 100e-9 + 2 * T)):
        s += [f"VP{k} src{k} 0 PULSE(0 {VOH} {td} {TE} {TE} {tw} {PER})", f"RS{k} src{k} pld{k} {rsrc}",
              STAGE.format(k=k)]
    s += [".control", "set wr_singlescale", "set wr_vecnames", "option numdgt=7", "tran 0.1n 4.2u", "linearize",
          f"wrdata {csv} v(phi1) v(phi2) v(ram1) v(ram2) i(V1) i(V2)", "quit", ".endc", ".end", ""]
    return "\n".join(s)


def xs(t, v, lvl, rising, t0):
    return run.first_after(run.cross(t, v, lvl, rising), t0)


def main():
    span = SVS - SVD
    hi, lo = SVS - 0.1 * span, SVD + 0.1 * span      # 10 % level (top), 90 % level (bottom)
    t0 = 100e-9 + PER - 30e-9                         # second period
    fig, ax = plt.subplots(1, 2, figsize=(15, 5))
    print(f"{'source':>8} {'node':>5} {'fall':>6} {'rise':>6} {'width@90%':>10} {'D1 phi1->phi2':>14} {'D2 phi2->phi1':>14} {'peak':>6} {'dip':>6}  verdict")
    for rsrc in (50, 130):
        csv = os.path.join(run.BUILD, f"exer_{rsrc}.csv")
        cir = os.path.join(run.BUILD, f"exer_{rsrc}.cir")
        open(cir, "w").write(netlist(rsrc, csv))
        subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=300)
        d = np.loadtxt(csv, skiprows=1)
        t = d[:, 0]
        for node, c1, c2 in (("4004", 1, 2), ("ram", 3, 4)):
            p1, p2 = d[:, c1], d[:, c2]
            f1h, f1l = xs(t, p1, hi, False, t0), xs(t, p1, lo, False, t0)
            r1l = xs(t, p1, lo, True, f1l)
            r1h = xs(t, p1, hi, True, r1l)
            f2h = xs(t, p2, hi, False, r1h)
            f2l = xs(t, p2, lo, False, f2h)
            r2l = xs(t, p2, lo, True, f2l)
            r2h = xs(t, p2, hi, True, r2l)
            nf1h = xs(t, p1, hi, False, r2h)
            fall, rise, width = f1l - f1h, r1h - r1l, r1l - f1l
            d1, d2 = f2h - r1h, nf1h - r2h
            win = (t > t0) & (t < t0 + PER)
            peak = max(p1[win].max(), p2[win].max()) - SVS
            dip = SVD - min(p1[win].min(), p2[win].min())
            m = run.measure(t, p1, t0)
            ok = (fall <= 50e-9 and rise <= 50e-9 and 380e-9 <= width <= 480e-9 and 400e-9 <= d1 <= 550e-9
                  and d2 >= 150e-9 and m["act_max"] <= run.LIM["lo"] and m["idle_min"] >= run.LIM["hi"] and peak < 1.0)
            print(f"{rsrc:>6} R {node:>5} {fall*1e9:5.1f}n {rise*1e9:5.1f}n {width*1e9:8.1f}n {d1*1e9:12.1f}n {d2*1e9:12.1f}n "
                  f"{peak:+5.2f} {dip:+5.2f}  {'PASS' if ok else 'FAIL'}")
            if node == "4004":
                w = (t > t0) & (t < t0 + PER)
                ax[0].plot((t[w] - t0) * 1e9, p1[w], lw=1, label=f"phi1, {rsrc} ohm source")
                ax[0].plot((t[w] - t0) * 1e9, p2[w], lw=1, ls="--", label=f"phi2, {rsrc} ohm source")
                w = (t > r1l - 30e-9) & (t < r1l + 40e-9)
                ax[1].plot((t[w] - r1l) * 1e9, p1[w], lw=1, label=f"phi1 rise, {rsrc} ohm")
                w = (t > f1h - 30e-9) & (t < f1h + 40e-9)
                ax[1].plot((t[w] - f1h) * 1e9, p1[w], lw=1, ls=":", label=f"phi1 fall, {rsrc} ohm")
    for a in ax:
        for y, c in ((SVS, "purple"), (SVD, "purple"), (hi, "green"), (lo, "red")):
            a.axhline(y, color=c, ls="--", lw=0.7)
        a.grid(alpha=0.3)
        a.set_xlabel("ns")
        a.legend(fontsize=7)
    ax[0].set_ylabel("V")
    ax[0].set_title("one period at the 4004 (489 ns states, 1956 ns period)", fontsize=9)
    ax[1].set_title("edges at the 4004; green = 10 % level (gaps), red = 90 % level (width)", fontsize=9)
    fig.suptitle("Exerciser clock: TTL board -> 74HC14 -> TP0606 + BS170 -> 47 ohm, +5 / -10 V, max load", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(run.OUT, "exerciser.png"), dpi=200)
    fig.savefig(os.path.join(run.OUT, "exerciser.svg"))


if __name__ == "__main__":
    main()
