"""BS170 gate coupling at steady state.

The gate network (C from the HC14 output, 100k to -10 V) has a 100 us time
constant with 1 nF (10 ms with 100 nF), so the 4.2 us run in exerciser.py never settled. Here each
case runs 600 us and measures the last period; unclamped cases start at the\ncalculated steady-state gate level.

Cases: coupling cap value, with and without a clamp diode (anode -10 V,
cathode gate) that pins the gate's low level at -10 V.

    ../.venv/bin/python coupling.py   -> out/coupling_gate.png, out/coupling_phi.png, printed table
"""
import os
import subprocess

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import run

HERE = run.HERE
T = 489e-9
PER = 4 * T
VOH, TE = 4.9, 8e-9
SVS, SVD = run.VSS, run.VDD
STOP = 600e-6
D1N4148 = ".model D1N4148 D(IS=2.52n RS=0.568 N=1.752 CJO=4p M=0.4 TT=20n BV=100)"

CASES = [  # label, coupling cap, clamp diode model or None, R5
    ("1nF, no clamp", "1n", None, "100k"),
    ("1nF + 1N4148 clamp", "1n", "D1N4148", "100k"),
    ("100nF, no clamp", "100n", None, "100k"),
    ("100nF + 1N4148 clamp", "100n", "D1N4148", "100k"),
    ("100nF + 1N5819 clamp", "100n", "1N5819", "100k"),
    ("10nF + 1N4148 clamp (as built)", "10n", "D1N4148", "100k"),
    ("100nF + 1N4148 clamp, R5 10k", "100n", "D1N4148", "10k"),
]


def netlist(cap, diode, csv, rg="100k"):
    tw = T - TE
    s = ["* BS170 gate coupling, steady state",
         f".include {HERE}/models/discrete.lib", f".include {HERE}/models/TP0606.lib", D1N4148,
         f"V1 vss 0 DC {SVS}", f"V2 vdd 0 DC {SVD}",
         f"VP src 0 PULSE(0 {VOH} 100n {TE} {TE} {tw} {PER})", "RS src pld 50",
         f"CG pld gn {cap}", f"RG gn vdd {rg}",
         "MP out pld vss vss TP0606", "MN out gn vdd BS170",
         "RD out clk 100", "LA clk phi 50n", "C4004 phi vss 20p", "CTA phi 0 5p",
         "LB phi ram 50n", "CRAM ram vss 45p", "CTB ram 0 5p"]
    if diode:
        s.append(f"DC vdd gn {diode}")
    else:
        # no clamp: the 100k carries zero average current, so the gate averages
        # -10 V and its low level sits at -10 - VOH * duty. Start there so a
        # 10 ms time constant does not need 50 ms of simulation.
        s.append(f".ic v(gn)={SVD - VOH * T / PER:.3f}")
    t0 = STOP - 2 * PER
    s += [".control", "set wr_singlescale", "set wr_vecnames", "option numdgt=7",
          f"tran 0.5n {STOP} {t0}", "linearize", f"wrdata {csv} v(gn) v(phi) v(pld)", "quit", ".endc", ".end", ""]
    return "\n".join(s)


def main():
    span = SVS - SVD
    hi, lo = SVS - 0.1 * span, SVD + 0.1 * span
    # one standalone full-width figure per graph: they go into a blog column
    figs = {k: plt.subplots(figsize=(10, 5.5)) for k in ("gate", "phi")}
    ax = [figs["gate"][1], figs["phi"][1]]
    print(f"{'case':>22} {'gate lo':>8} {'gate hi':>8} {'VGS on':>7} {'phi low':>8} {'fall':>6} {'width@90%':>10}  verdict")
    for label, cap, diode, rg in CASES:
        tag = label.replace(" ", "_").replace(",", "").replace("+", "").replace("(", "").replace(")", "")
        csv = os.path.join(run.BUILD, f"coup_{tag}.csv")
        cir = os.path.join(run.BUILD, f"coup_{tag}.cir")
        open(cir, "w").write(netlist(cap, diode, csv, rg))
        subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=900)
        d = np.loadtxt(csv, skiprows=1)
        t, gn, phi = d[:, 0], d[:, 1], d[:, 2]
        t0 = t[0] + 0.5 * PER
        w = (t > t0) & (t < t0 + PER)
        glo, ghi = gn[w].min(), gn[w].max()
        f_h = run.first_after(run.cross(t, phi, hi, False), t0)
        f_l = run.first_after(run.cross(t, phi, lo, False), t0)
        r_l = run.first_after(run.cross(t, phi, lo, True), f_l) if f_l is not None else None
        fall = (f_l - f_h) if (f_h is not None and f_l is not None) else float("nan")
        width = (r_l - f_l) if (r_l is not None and f_l is not None) else float("nan")
        plo = phi[w].min()
        ok = fall <= 50e-9 and 380e-9 <= width <= 480e-9 and plo <= run.LIM["lo"]
        print(f"{label:>22} {glo:7.2f}V {ghi:7.2f}V {ghi - SVD:6.2f}V {plo:7.2f}V {fall*1e9:5.1f}n {width*1e9:8.1f}n  {'PASS' if ok else 'FAIL'}")
        ax[0].plot((t[w] - t0) * 1e9, gn[w], lw=1, label=label)
        ax[1].plot((t[w] - t0) * 1e9, phi[w], lw=1, label=label)
    for a in ax:
        a.axhline(SVD, color="purple", ls="--", lw=0.7)
        a.grid(alpha=0.3)
        a.set_xlabel("ns into the last period (after 600 us)")
        a.legend(fontsize=10, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
        a.set_ylabel("V")
    ax[0].axhline(SVD + 3.0, color="red", ls=":", lw=0.7)
    ax[0].set_title("BS170 gate (purple = -10 V source;\nred = VGS 3 V, top of BS170 threshold range)")
    for y, c in ((SVS, "purple"), (hi, "green"), (lo, "red")):
        ax[1].axhline(y, color=c, ls="--", lw=0.7)
    ax[1].set_title("phi at the 4004, RD 100")
    figs["gate"][0].suptitle("BS170 gate coupling at steady state: cap value and clamp diode")
    figs["phi"][0].suptitle("Clock at the 4004 at steady state: cap value and clamp diode")
    for k, (fig, _) in figs.items():
        fig.tight_layout()
        fig.savefig(os.path.join(run.OUT, f"coupling_{k}.png"), dpi=200, bbox_inches="tight")
        fig.savefig(os.path.join(run.OUT, f"coupling_{k}.svg"), bbox_inches="tight")

if __name__ == "__main__":
    main()
