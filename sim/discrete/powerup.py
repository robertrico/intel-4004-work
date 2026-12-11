"""Power-up of the TP0606 + BS170 clock stage with C12 starting empty.

coupling.py starts from a DC operating point (C12 already at 10 V), so it never
shows the first milliseconds. Here +5 V is up and C12 is uncharged when the
-10 V rail ramps in. Until R5 (100k) charges C12 (100 nF, tau 10 ms), GN1
follows PH1, the BS170 is on, and while PH1 is low the TP0606 is on too:
shoot-through from +5 to -10.

Cases sweep the -10 V ramp time, the -10 V supply current limit, and whether
the clock is running or parked low (HC14 output at 0 V, the worst case: Q1
on the whole time).

Ratings (datasheets/): BS170 (onsemi) ID 0.5 A DC, PD 350 mW at TA 25 C,
VGS +-20 V. TP0606 (Supertex) ID 320 mA DC, 3.5 A pulsed, 1 W at TC 25 C,
theta-ja 170 C/W.

    ../.venv/bin/python powerup.py         -> out/powerup_{current,power,vgs,rail}.png, printed table
    ../.venv/bin/python powerup.py --fix   -> out/powerup_fix_{current,power,vgs}.png (C12 / R5 candidates)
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
T0 = 0.5e-3          # -10 V ramp starts here; +5 V is already up
STOP = 40e-3
D1N4148 = ".model D1N4148 D(IS=2.52n RS=0.568 N=1.752 CJO=4p M=0.4 TT=20n BV=100)"
DLIM = ".model DLIM D(IS=1e-12 N=0.05)"

CASES = [  # label, -10 V ramp time, -10 V current limit (None = ideal), clock running
    ("ramp 0.1 ms, no limit, clock parked low", 0.1e-3, None, False),
    ("ramp 1 ms, no limit, clock parked low", 1e-3, None, False),
    ("ramp 10 ms, no limit, clock parked low", 10e-3, None, False),
    ("ramp 1 ms, 200 mA limit, clock parked low", 1e-3, 0.2, False),
    ("ramp 1 ms, no limit, clock running", 1e-3, None, True),
]

# fix candidates, same worst-case conditions: label, ramp, limit, clocked, C12, R5
FIX_CASES = [
    ("old: 0.1uF (104) + 100k, parked low", 1e-3, None, False, "100n", "100k"),
    ("as built: 0.01uF (103) + 100k, parked low", 1e-3, None, False, "10n", "100k"),
    ("0.1uF (104) + 10k, parked low", 1e-3, None, False, "100n", "10k"),
    ("old: 0.1uF (104) + 100k, clock running", 1e-3, None, True, "100n", "100k"),
    ("as built: 0.01uF (103) + 100k, clock running", 1e-3, None, True, "10n", "100k"),
    ("0.1uF (104) + 10k, clock running", 1e-3, None, True, "100n", "10k"),
]


def netlist(tr, ilim, clocked, csv, cg="100n", rg="100k"):
    pwl = f"PWL(0 0 {T0} 0 {T0 + tr} {SVD})"
    s = ["* clock stage power-up, C12 empty",
         f".include {HERE}/models/discrete.lib", f".include {HERE}/models/TP0606.lib", D1N4148, DLIM,
         f"V1 vss 0 DC {SVS}"]
    if ilim is None:
        s.append(f"V2 vdd 0 {pwl}")
    else:
        # current-limited negative supply: it can pull at most ilim out of the
        # rail; the near-ideal diode lets the reference hold the rail at the
        # set point while the load needs less than that
        s += [f"V2 vref 0 {pwl}", f"I2 vdd 0 DC {ilim}", "DL vref vdd DLIM", "CR vdd 0 100n"]
    if clocked:
        s.append(f"VP src 0 PULSE(0 {VOH} 100n {TE} {TE} {T - TE} {PER})")
    else:
        s.append("VP src 0 DC 0")
    s += ["RS src pld 50",
          f"CG pld gn {cg}", f"RG gn vdd {rg}", "DC vdd gn D1N4148",
          "VI1 vss sp 0", "MP out pld sp sp TP0606",
          "MN out gn sn sn BS170", "VI2 sn vdd 0",
          "RD out clk 100", "LA clk phi 50n", "C4004 phi vss 20p", "CTA phi 0 5p",
          "LB phi ram 50n", "CRAM ram vss 45p", "CTB ram 0 5p"]
    step = "20n" if clocked else "1u"
    s += [".control", "set wr_singlescale", "set wr_vecnames", "option numdgt=7",
          f"tran {step} {STOP} 0 {step}",
          f"wrdata {csv} v(vdd) v(gn) v(out) v(pld) i(VI1) i(VI2)",
          "quit", ".endc", ".end", ""]
    return "\n".join(s)


WIN = 20e-6  # averaging window, about 10 clock periods: what the die heats on


def winavg(t, y, grid):
    """Time-weighted mean of y over each window [grid[k], grid[k+1]) on a non-uniform t."""
    c = np.concatenate(([0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(t))))
    return np.diff(np.interp(grid, t, c)) / np.diff(grid)


def winmin(t, y, grid):
    k = np.searchsorted(t, grid)
    return np.array([y[a:b].min() if b > a else np.nan for a, b in zip(k[:-1], k[1:])])


def main(cases=None, name="powerup", title=None):
    cases = [c + ("100n", "100k") if len(c) == 4 else c for c in (cases or CASES)]
    # one standalone full-width figure per graph: they go into a blog column
    keys = ("current", "power", "vgs", "rail")
    figs = {k: plt.subplots(figsize=(10, 5.5)) for k in keys}
    ax = np.array([[figs["current"][1], figs["power"][1]], [figs["vgs"][1], figs["rail"][1]]])
    rows = []
    print(f"{'case':>44} {'Q1 Iavg pk':>10} {'Q2 Pavg pk':>10} {'Q2 E':>7} {'Q1 E':>7} {'Q2 Ppk':>7} {'over by':>8}")
    for label, tr, ilim, clocked, cg, rg in cases:
        tag = "pu_" + label.replace(" ", "_").replace(",", "").replace(".", "p")
        csv = os.path.join(run.BUILD, f"{tag}.csv")
        cir = os.path.join(run.BUILD, f"{tag}.cir")
        open(cir, "w").write(netlist(tr, ilim, clocked, csv, cg, rg))
        subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=3600)
        d = np.loadtxt(csv, skiprows=1)
        t, vdd, gn, out, pld, i1, i2 = (d[:, k] for k in range(7))
        p1 = (SVS - out) * i1
        p2 = (out - vdd) * i2
        grid = np.arange(t[0], t[-1], WIN)
        tm = 0.5 * (grid[1:] + grid[:-1])
        a1, ap2, ap1 = winavg(t, i1, grid), winavg(t, p2, grid), winavg(t, p1, grid)
        vgslo = winmin(t, gn - vdd, grid)
        # steady state = last 2 ms; excess energy = what the power-up adds on top
        ss = tm > tm[-1] - 2e-3
        e1 = np.sum((ap1 - ap1[ss].mean()).clip(0)) * WIN
        e2 = np.sum((ap2 - ap2[ss].mean()).clip(0)) * WIN
        hot = np.nonzero(a1 > a1[ss].mean() + 5e-3)[0]
        t_end = tm[hot[-1]] - T0 if len(hot) else 0.0
        print(f"{label:>44} {a1.max()*1e3:9.0f}m {ap2.max():9.2f}W {e2*1e3:5.1f}mJ {e1*1e3:5.1f}mJ {p2.max():6.2f}W {t_end*1e3:6.1f}ms")
        rows.append((label, a1.max(), ap2.max(), e2, e1, p2.max(), t_end))
        ms = (tm - T0) * 1e3
        ax[0, 0].plot(ms, a1 * 1e3, lw=1, label=label)
        ax[0, 1].plot(ms, ap2, lw=1, label=label)
        ax[1, 0].plot(ms, vgslo, lw=1, label=label)
        ax[1, 1].plot(ms, winavg(t, vdd, grid), lw=1, label=label)
    ax[0, 0].axhline(500, color="red", ls="--", lw=0.8)
    ax[0, 0].axhline(320, color="orange", ls="--", lw=0.8)
    ax[0, 0].set_title("Current +5 V -> Q1 -> Q2 -> -10 V, 20 us average\n"
                       "(red = BS170 0.5 A DC, orange = TP0606 320 mA DC)")
    ax[0, 0].set_ylabel("mA")
    ax[0, 1].axhline(0.35, color="red", ls="--", lw=0.8)
    ax[0, 1].set_title("BS170 dissipation, 20 us average\n(red = 350 mW continuous at TA 25 C)")
    ax[0, 1].set_ylabel("W")
    ax[1, 0].axhline(3.0, color="red", ls=":", lw=0.8)
    ax[1, 0].axhline(0.8, color="green", ls=":", lw=0.8)
    ax[1, 0].set_title("BS170 VGS, lowest in each 20 us (the PH1-low level)\n"
                       "(red 3 V / green 0.8 V = threshold range)")
    ax[1, 0].set_ylabel("V")
    ax[1, 1].set_title("-10 V rail at the board")
    ax[1, 1].set_ylabel("V")
    for a in ax.flat:
        a.grid(alpha=0.3)
        a.legend(fontsize=10, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
    for a in ax.flat:
        a.set_xlabel("ms after the -10 V rail starts to ramp (+5 V up, C12 empty)")
    for k, (fig, _) in figs.items():
        if k == "rail" and len({c[1] for c in cases}) == 1 and not any(c[2] for c in cases):
            plt.close(fig)  # same ideal ramp in every case: nothing to compare
            continue
        fig.suptitle(title or "Clock stage power-up: C12 100 nF starting at 0 V, R5 100k, D1 1N4148")
        fig.tight_layout()
        fig.savefig(os.path.join(run.OUT, f"{name}_{k}.png"), dpi=200, bbox_inches="tight")
        fig.savefig(os.path.join(run.OUT, f"{name}_{k}.svg"), bbox_inches="tight")
    return rows


if __name__ == "__main__":
    import sys
    if "--fix" in sys.argv:
        main(FIX_CASES, "powerup_fix", "Power-up, C12 / R5 candidates, -10 V ramp 1 ms, C12 empty")
    else:
        main()
