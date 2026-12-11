"""Clock driver shoot-out at +5 / -10 V: TC4426 vs drawer parts.

One phase, max load (4004 20 pF, 4002 x2 + 4289 45 pF, 50 nH / 5 pF per trace
segment), PLD output 0/5 V through 25 ohm, 3 ns edges, 9-count (447 ns) pulse,
1550 ns period. PLD high = phase active (clock low) for every driver.

    ../.venv/bin/python run.py   -> out/compare_{period,fall,rise}.png, out/results.md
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
VSS, VDD, PERIOD, TD = 5.0, -10.0, 1550e-9, 100e-9

LOAD = """RD out clk {rd}
LT1 clk phi 50n
C4004 phi vss 20p
CT1 phi 0 5p
LT2 phi ram 50n
CRAM ram vss 45p
CT2 ram 0 5p"""

DRIVERS = {
    # TC4426: AC-coupled input, inverting (reference)
    "tc4426": ("models/TC4426_VNEG.lib", """CIN pld din 1n
RBIAS din vdd 100k
XU din out vss vdd TC4426_VNEG"""),
    # TP0606 high side gate straight from the PLD; BS170 low side gate AC-coupled to -10 V
    "fet": ("models/TP0606.lib", """MP out pld vss vss TP0606
CG pld gn 1n
RG gn vdd 100k
MN out gn vdd BS170"""),
    # PNP level shifter (emitter on +5, base from PLD through RB with speed-up cap CS) pulls node B up;
    # RL pulls it to -10;
    # complementary emitter followers buffer node B onto the clock line
    "bjt": (None, """RB pld bl {rb}
CS pld bl {cs}
QL b bl vss {pnp}
RL b vdd {rl}
QN vss b out {npn}
QP vdd b out {pnp}"""),
}

CASES = [  # name, driver, params, label
    ("tc4426_47", "tc4426", {"rd": 47}, "TC4426, RD 47 (reference, not on hand)"),
    ("fet_47", "fet", {"rd": 47}, "TP0606 + BS170, RD 47"),
    ("fet_22", "fet", {"rd": 22}, "TP0606 + BS170, RD 22"),
    ("bjt2222_sat", "bjt", {"rd": 22, "rl": "1k", "rb": "1k", "cs": "100p", "npn": "2N2222A", "pnp": "2N2907A"},
     "2N2222A/2907A, RB 1k CS 100p (level PNP stays saturated)"),
    ("bjt2222", "bjt", {"rd": 22, "rl": "1k", "rb": "4.7k", "cs": "220p", "npn": "2N2222A", "pnp": "2N2907A"},
     "2N2222A/2907A, RB 4.7k CS 220p RL 1k, RD 22"),
    ("bjt3904_22", "bjt", {"rd": 22, "rl": "1k", "rb": "4.7k", "cs": "220p", "npn": "2N3904", "pnp": "2N3906"},
     "2N3904/3906, RB 4.7k CS 220p RL 1k, RD 22"),
    ("bjt3904_47", "bjt", {"rd": 47, "rl": "1k", "rb": "4.7k", "cs": "220p", "npn": "2N3904", "pnp": "2N3906"},
     "2N3904/3906, RB 4.7k CS 220p RL 1k, RD 47"),
]

LIM = {"edge": 50e-9, "wmin": 380e-9, "wmax": 480e-9, "hi": VSS - 1.5, "lo": VSS - 13.4}


def netlist(drv, p, csv):
    inc, body = DRIVERS[drv]
    incs = "\n".join(f".include {HERE}/{f}" for f in ["models/discrete.lib"] + ([inc] if inc else []))
    return f"""* {drv} {p}
{incs}
V1 vss 0 DC {VSS}
V2 vdd 0 DC {VDD}
VP pld_s 0 PULSE(0 5 {TD} 3n 3n 447n {PERIOD})
RP pld_s pld 25
{body.format(**p)}
{LOAD.format(**p)}
.control
set wr_singlescale
set wr_vecnames
option numdgt=7
tran 0.1n 3.3u
linearize
wrdata {csv} v(phi) v(ram) i(V1) i(V2)
quit
.endc
.end
"""


def cross(t, v, lvl, rising):
    s = np.sign(v - lvl)
    i = np.where((s[:-1] < 0) & (s[1:] >= 0) if rising else (s[:-1] > 0) & (s[1:] <= 0))[0]
    return t[i] + (lvl - v[i]) * (t[i + 1] - t[i]) / (v[i + 1] - v[i])


def first_after(a, t0):
    a = a[a > t0]
    return a[0] if len(a) else np.nan


def last_before(a, t0):
    a = a[a < t0]
    return a[-1] if len(a) else np.nan


def measure(t, v, t0):
    span = VSS - VDD
    hi90, lo10, mid = VSS - 0.1 * span, VDD + 0.1 * span, (VSS + VDD) / 2
    fm = first_after(cross(t, v, mid, False), t0)
    rm = first_after(cross(t, v, mid, True), fm)
    nm = first_after(cross(t, v, mid, False), rm)
    f90, f10 = last_before(cross(t, v, hi90, False), fm), first_after(cross(t, v, lo10, False), fm)
    r10, r90 = last_before(cross(t, v, lo10, True), rm), first_after(cross(t, v, hi90, True), rm)
    a0, a1 = first_after(cross(t, v, LIM["lo"], False), fm), last_before(cross(t, v, LIM["lo"], True), rm)
    i0 = first_after(cross(t, v, LIM["hi"], True), rm)
    i1 = last_before(cross(t, v, LIM["hi"], False), nm) if np.isfinite(nm) else t[-1]
    act, idle = (t >= a0) & (t <= a1), (t >= i0) & (t <= i1)
    win = (t > t0 - 50e-9) & (t < t0 + PERIOD)
    return {"fall": f10 - f90, "rise": r90 - r10, "width": rm - fm, "fm": fm, "rm": rm,
            "act_max": v[act].max() if act.any() else np.inf,
            "idle_min": v[idle].min() if idle.any() else -np.inf,
            "vmax": v[win].max(), "vmin": v[win].min(),
            "low": np.median(v[act]) if act.any() else np.nan,
            "high": np.median(v[idle]) if idle.any() else np.nan}


def main():
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    t0 = TD + PERIOD - 20e-9
    rows, waves = [], {}
    for name, drv, p, label in CASES:
        csv, cir = os.path.join(BUILD, name + ".csv"), os.path.join(BUILD, name + ".cir")
        open(cir, "w").write(netlist(drv, p, csv))
        if os.path.exists(csv):
            os.remove(csv)
        r = subprocess.run(["ngspice", "-b", cir], capture_output=True, text=True, cwd=HERE, timeout=300)
        if not os.path.exists(csv):
            print(name, "ngspice failed:", (r.stdout + r.stderr)[-800:])
            continue
        d = np.loadtxt(csv, skiprows=1)
        t, vphi, vram, i1, i2 = d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4]
        per = (t >= t0) & (t < t0 + PERIOD)
        pwr = np.mean(-(VSS * i1[per] + VDD * i2[per]))
        ipk = np.max(-i1[per])
        m4, mr = measure(t, vphi, t0), measure(t, vram, t0)
        fails = []
        for tag, m in (("4004", m4), ("ram", mr)):
            if not m["fall"] <= LIM["edge"]: fails.append(f"{tag} fall {m['fall']*1e9:.0f} ns")
            if not m["rise"] <= LIM["edge"]: fails.append(f"{tag} rise {m['rise']*1e9:.0f} ns")
            if not LIM["wmin"] <= m["width"] <= LIM["wmax"]: fails.append(f"{tag} width {m['width']*1e9:.0f} ns")
            if not m["act_max"] <= LIM["lo"]: fails.append(f"{tag} low ring to {m['act_max']:+.1f} V")
            if not m["idle_min"] >= LIM["hi"]: fails.append(f"{tag} high ring to {m['idle_min']:+.1f} V")
        ok = not fails
        rows.append((name, label, ok, m4, mr, pwr, ipk, fails))
        waves[name] = (label, ok, t, vphi, m4)
        print(f"{name:16s} {'PASS' if ok else 'FAIL'} fall {m4['fall']*1e9:5.1f} rise {m4['rise']*1e9:5.1f} "
              f"w {m4['width']*1e9:4.0f} hi {m4['high']:+.2f} lo {m4['low']:+.2f} "
              f"pk {max(m4['vmax'], mr['vmax'])-VSS:+.2f}/{VDD-min(m4['vmin'], mr['vmin']):+.2f} P {pwr:.2f} W Ipk {ipk*1e3:.0f} mA  {'; '.join(fails)}")

    # one standalone full-width figure per graph: they go into a blog column
    keys = ("period", "fall", "rise")
    figs = {k: plt.subplots(figsize=(10, 5.5)) for k in keys}
    ax = [figs[k][1] for k in keys]
    for name, (label, ok, t, v, m) in waves.items():
        if name.startswith("tc4426"):
            continue  # reference only, in results.md
        lab = f"{label}: {'PASS' if ok else 'FAIL'}"
        w = (t > t0 - 100e-9) & (t < t0 + PERIOD)
        ax[0].plot((t[w] - t0) * 1e9, v[w], lw=1, label=lab)
        for k, c in ((1, m["fm"]), (2, m["rm"])):
            w = (t > c - 40e-9) & (t < c + 120e-9)
            ax[k].plot((t[w] - c) * 1e9, v[w], lw=1, label=lab)
    for k, title in enumerate(["one period at the 4004", "falling edge at the 4004 (phase goes active)", "rising edge at the 4004"]):
        for y, c in ((VSS, "purple"), (VDD, "purple"), (LIM["hi"], "green"), (LIM["lo"], "red")):
            ax[k].axhline(y, color=c, ls="--", lw=0.7)
        if k:
            ax[k].axvspan(-25, 25, color="orange", alpha=0.1)
        ax[k].set_title(title + ("" if not k else "  (shaded = 50 ns)"))
        ax[k].set_xlabel("ns" if not k else "ns from 50% crossing")
        ax[k].set_ylabel("V")
        ax[k].grid(alpha=0.3)
        ax[k].legend(fontsize=10, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
    for k, (fig, _) in figs.items():
        fig.suptitle("4004 clock driver stages from parts on hand, +5 / -10 V, max load")
        fig.tight_layout()
        fig.savefig(os.path.join(OUT, f"compare_{k}.png"), dpi=200, bbox_inches="tight")
        fig.savefig(os.path.join(OUT, f"compare_{k}.svg"), bbox_inches="tight")

    md = ["# Clock driver shoot-out, +5 / -10 V, max load", "",
          "| case | result | fall / rise at 4004 | width | high / low plateau | overshoot above VSS / below VDD | avg supply power | peak +5 V current | failures |",
          "|---|---|---|---|---|---|---|---|---|"]
    for name, label, ok, m4, mr, pwr, ipk, fails in rows:
        md.append(f"| {label} | {'PASS' if ok else 'FAIL'} | {m4['fall']*1e9:.1f} / {m4['rise']*1e9:.1f} ns | {m4['width']*1e9:.0f} ns | "
                  f"{m4['high']:+.2f} / {m4['low']:+.2f} V | {max(m4['vmax'], mr['vmax'])-VSS:+.2f} / {VDD-min(m4['vmin'], mr['vmin']):+.2f} V | "
                  f"{pwr:.2f} W | {ipk*1e3:.0f} mA | {'; '.join(fails) or '-'} |")
    md += ["", "One phase each. Limits as in sim/clock-driver: edges <= 50 ns, width 380-480 ns, low <= VSS-13.4 V, high >= VSS-1.5 V. "
           "Power is the average from both rails over one period, load included. Models: see models/discrete.lib headers."]
    open(os.path.join(OUT, "results.md"), "w").write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
