"""TP0606 + pull-down clock stage (the old calculator plan) vs the 50 ns spec.

One phase, same max load as the TC4426 sim (4004 20 pF, 4002 x2 + 4289 45 pF,
50 nH / 5 pF per trace segment). PLD gate drive 0/5 V, 25 ohm, 3 ns edges.
Gate high -> FET off -> RPD pulls the clock to -10 V (phase active).

    ../.venv/bin/python run.py      -> out/tp0606_{period,fall,rise}.png, printed table
"""
import os
import subprocess

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 13})

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD, OUT = os.path.join(HERE, "build"), os.path.join(HERE, "out")
VSS, VDD = 5.0, -10.0
CASES = [("680", "680 ohm (old plan)"), ("250", "250 ohm"), ("100", "100 ohm")]


def netlist(rpd, csv):
    return f"""* TP0606 clock stage, RPD={rpd}
.include {HERE}/models/TP0606.lib
V1 vss 0 DC {VSS}
V2 vdd 0 DC {VDD}
VG pld 0 PULSE(0 5 100n 3n 3n 447n 1550n)
RG pld gate 25
M1 clk gate vss vss TP0606
RPD clk vdd {rpd}
L1 clk phi_4004 50n
C1 phi_4004 vss 20p
C2 phi_4004 0 5p
L2 phi_4004 phi_ram 50n
C3 phi_ram vss 45p
C4 phi_ram 0 5p
.control
set wr_singlescale
set wr_vecnames
option numdgt=7
tran 0.1n 3.3u
linearize
wrdata {csv} v(phi_4004) v(phi_ram) v(gate) i(V1)
quit
.endc
.end
"""


def cross(t, v, lvl, rising):
    s = np.sign(v - lvl)
    idx = np.where((s[:-1] < 0) & (s[1:] >= 0) if rising else (s[:-1] > 0) & (s[1:] <= 0))[0]
    return t[idx] + (lvl - v[idx]) * (t[idx + 1] - t[idx]) / (v[idx + 1] - v[idx])


def after(a, t0):
    a = a[a > t0]
    return a[0] if len(a) else np.nan


def main():
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    span = VSS - VDD
    hi90, lo10 = VSS - 0.1 * span, VDD + 0.1 * span
    t0 = 100e-9 + 1550e-9 - 20e-9            # second pulse
    # one standalone full-width figure per graph: they go into a blog column
    keys = ("period", "fall", "rise")
    figs = {k: plt.subplots(figsize=(10, 5.5)) for k in keys}
    ax = [figs[k][1] for k in keys]
    print(f"{'RPD':>6} {'fall 10-90':>11} {'rise 10-90':>11} {'width@50%':>10} {'low level':>10} {'avg P(RPD)':>11}")
    for rpd, label in CASES:
        csv = os.path.join(BUILD, f"r{rpd}.csv")
        cir = os.path.join(BUILD, f"r{rpd}.cir")
        open(cir, "w").write(netlist(rpd, csv))
        subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE)
        d = np.loadtxt(csv, skiprows=1)
        t, v = d[:, 0], d[:, 1]
        f90 = after(cross(t, v, hi90, False), t0)
        f10 = after(cross(t, v, lo10, False), f90)
        fm = after(cross(t, v, (VSS + VDD) / 2, False), t0)
        r10 = after(cross(t, v, lo10, True), f10)
        r90 = after(cross(t, v, hi90, True), r10)
        rm = after(cross(t, v, (VSS + VDD) / 2, True), fm)
        per = (t >= t0) & (t < t0 + 1550e-9)
        low = v[(t > f10) & (t < r10)].mean() if np.isfinite(r10) else v[per].min()
        vr = v[per] - VDD
        p = np.mean(vr ** 2) / float(rpd)
        ok = "PASS" if (f10 - f90) <= 50e-9 and (r90 - r10) <= 50e-9 else "FAIL"
        print(f"{rpd:>6} {(f10 - f90) * 1e9:9.1f}ns {(r90 - r10) * 1e9:9.1f}ns {(rm - fm) * 1e9:8.0f}ns {low:9.2f}V {p:9.2f}W  {ok}")
        for k, (a, b) in enumerate([(t0 - 0.2e-6, t0 + 1.55e-6), (f90 - 30e-9, f90 + 250e-9), (r10 - 30e-9, r10 + 120e-9)]):
            m = (t >= a) & (t <= b)
            ax[k].plot((t[m] - (a if k else t0)) * 1e9, v[m], label=f"{label}: {ok}")
    titles = ["one period at the 4004", "falling edge (FET off, resistor pulls down)", "rising edge (FET on)"]
    for k in range(3):
        for y, c in ((VSS, "purple"), (VDD, "purple"), (VSS - 1.5, "green"), (VSS - 13.4, "red")):
            ax[k].axhline(y, color=c, ls="--", lw=0.7)
        if k:
            ax[k].axvspan(30, 80, color="orange", alpha=0.1)
        ax[k].set_title(titles[k] + ("" if not k else "  (shaded = 50 ns budget)"))
        ax[k].set_xlabel("ns")
        ax[k].set_ylabel("V")
        ax[k].grid(alpha=0.3)
        ax[k].legend(fontsize=10, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
    for k, (fig, _) in figs.items():
        fig.suptitle("TP0606 + pull-down to -10 V, max load (Supertex/Microchip TP0606 model)")
        fig.tight_layout()
        fig.savefig(os.path.join(OUT, f"tp0606_{k}.png"), dpi=200, bbox_inches="tight")
        fig.savefig(os.path.join(OUT, f"tp0606_{k}.svg"), bbox_inches="tight")


if __name__ == "__main__":
    main()
