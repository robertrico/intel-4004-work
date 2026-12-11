"""Simulate the 4004 clock driver at several corners and check it against the
MCS-40 clock spec. Writes out/results.md and out/*.png.

    ../.venv/bin/python run.py

Source of truth is clock-driver.kicad_sch, edited by hand in KiCad. This script
exports KiCad's own SPICE netlist of it (kicad-cli, same netlister as
Inspect > Simulator), takes the .param line on the sheet as the base values,
overrides them per corner, runs its own .tran in ngspice, and checks the
waveforms. The analysis set in KiCad's Simulator settings is not used here.
Nets PLD1_S/PLD2_S (PULSE sources), DIN1/2, PHI1/2_4004 and PHI1/2_RAM must exist.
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
sys.path.insert(0, HERE)
PROJECT = "clock-driver"

KCLI = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
BUILD = os.path.join(HERE, "build")
OUT = os.path.join(HERE, "out")
PERIOD = 1550e-9

# MCS-40 User's Manual Nov 1974, p.6-1 / p.104 (all MCS-40 parts):
LIM = {
    "edge_max": 50e-9,          # clock rise and fall times
    "width": (380e-9, 480e-9),  # clock width
    "d12": (400e-9, 550e-9),    # phi1 -> phi2 delay
    "d21_min": 150e-9,          # phi2 -> phi1 delay
}

CORNERS = {
    # name: (description, param overrides). Base = max load (4004 20 pF, RAM side 45 pF), 5 cm traces.
    "typ_RD10": ("typical load (4004 14 pF, RAM side 24 pF), RD 10 ohm", {"RD": "10", "C4004": "14p", "CRAM": "24p"}),
    "max_RD10": ("max load, RD 10 ohm", {"RD": "10"}),
    "max_RD1": ("max load, no damping resistor (1 ohm: trace and pad resistance)", {"RD": "1"}),

    "max_RD22": ("max load, RD 22 ohm", {"RD": "22"}),
    "max_RD33": ("max load, RD 33 ohm", {"RD": "33"}),
    "max_RD47": ("max load, RD 47 ohm", {"RD": "47"}),
    "max_long_RD47": ("max load, 10 cm traces (100 nH, 10 pF per segment), RD 47 ohm", {"RD": "47", "LTR": "100n", "CTR": "10p"}),
    "typ_short_RD47": ("typical load, 2.5 cm traces (25 nH, 2.5 pF per segment), RD 47 ohm", {"RD": "47", "LTR": "25n", "CTR": "2.5p", "C4004": "14p", "CRAM": "24p"}),
    "rails_low_RD47": ("max load, RD 47 ohm, rails +4.75 / -9.5 V (spec corner)", {"RD": "47", "VSS": "4.75", "VDD": "-9.5"}),
    "rails_high_RD47": ("max load, RD 47 ohm, rails +5.25 / -10.5 V (spec corner)", {"RD": "47", "VSS": "5.25", "VDD": "-10.5"}),
}


SI = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6}


def si(x):
    m = re.fullmatch(r"([-+0-9.eE]+)(meg|[fpnumk])?", x.strip(), re.I)
    return float(m.group(1)) * SI.get((m.group(2) or "").lower(), 1)


def sheet_params(base):
    """The .param line drawn on the sheet: the base values every corner starts from."""
    m = re.search(r"^\.param (.*)$", base, re.M | re.I)
    if not m:
        raise SystemExit("no .param text on the sheet")
    return dict(kv.split("=", 1) for kv in m.group(1).split())


def pulse_delay(base, net):
    """td of the PULSE source driving net (e.g. /PLD1_S)."""
    m = re.search(rf"^V\S+ {re.escape(net)} \S+ PULSE\(\s*\S+ \S+ (\S+)", base, re.M | re.I)
    if not m:
        raise SystemExit(f"no PULSE source on {net}")
    return si(m.group(1))


def crossings(t, v, level, rising):
    s = v - level
    idx = np.where((s[:-1] < 0) & (s[1:] >= 0))[0] if rising else np.where((s[:-1] > 0) & (s[1:] <= 0))[0]
    return t[idx] + (t[idx + 1] - t[idx]) * (0 - s[idx]) / (s[idx + 1] - s[idx])


def first_after(arr, t0):
    a = arr[arr > t0]
    return a[0] if len(a) else np.nan


def last_before(arr, t0):
    a = arr[arr < t0]
    return a[-1] if len(a) else np.nan


def analyse(t, v, vss, vdd, t_start):
    """Measure the pulse that starts after t_start (second period, settled).
    Edges: 10-90 % of the VSS..VDD span, from the last crossing before the 50 % point
    to the first crossing after it. Plateaus: from the end of one edge to the start
    of the next; any ringing back across the 10 % / 90 % level shows up there."""
    span = vss - vdd
    hi90, lo10, mid = vss - 0.1 * span, vdd + 0.1 * span, (vss + vdd) / 2
    fmid = first_after(crossings(t, v, mid, False), t_start)
    rmid = first_after(crossings(t, v, mid, True), fmid)
    nmid = first_after(crossings(t, v, mid, False), rmid)
    f90 = last_before(crossings(t, v, hi90, False), fmid)
    f10 = first_after(crossings(t, v, lo10, False), fmid)
    r10 = last_before(crossings(t, v, lo10, True), rmid)
    r90 = first_after(crossings(t, v, hi90, True), rmid)
    n90 = last_before(crossings(t, v, hi90, False), nmid) if np.isfinite(nmid) else t[-1]
    # plateaus bounded by the spec levels themselves (VSS-13.4 low, VSS-1.5 high)
    vil, vih = vss - 13.4, vss - 1.5
    a0 = first_after(crossings(t, v, vil, False), fmid)
    a1 = last_before(crossings(t, v, vil, True), rmid)
    i0 = first_after(crossings(t, v, vih, True), rmid)
    i1 = last_before(crossings(t, v, vih, False), nmid) if np.isfinite(nmid) else t[-1]
    act = (t >= a0) & (t <= a1)
    idle = (t >= i0) & (t <= i1)
    win = (t > t_start - 50e-9) & (t < t_start + PERIOD)
    return {"fall": f10 - f90, "rise": r90 - r10, "fmid": fmid, "rmid": rmid, "width": rmid - fmid,
            "act_max": v[act].max() if act.any() else np.inf,     # never reached the low level: fail
            "idle_min": v[idle].min() if idle.any() else -np.inf,
            "vmax": v[win].max(), "vmin": v[win].min()}


def kicad_netlist():
    """KiCad's own SPICE export of the schematic (models, sources and .param included)."""
    cir = os.path.join(BUILD, "kicad.cir")
    sch = os.environ.get("SCH_OUT", os.path.join(HERE, PROJECT + ".kicad_sch"))
    subprocess.run([KCLI, "sch", "export", "netlist", "--format", "spice", "-o", cir, sch],
                   check=True, capture_output=True)
    t = open(cir).read()
    assert "__U" not in t, "KiCad exported a part without its SPICE model"
    return t


def run_corner(name, overrides, base):
    params = dict(sheet_params(base), **overrides)
    csv = os.path.join(BUILD, f"{name}.csv")
    cir = os.path.join(BUILD, f"{name}.cir")
    body = re.sub(r"^\.param .*$", ".param " + " ".join(f"{k}={v}" for k, v in params.items()), base, flags=re.M)
    body = re.sub(r"^\.(tran|end)\b.*$", "", body, flags=re.M)
    probes = " ".join(f"v(/{n})" for n in ("phi1_4004", "phi2_4004", "phi1_ram", "phi2_ram", "din1", "din2", "pld1")) + " v(+5V) v(-10V)"
    body += "\n".join([".control", "set wr_singlescale", "set wr_vecnames", "option numdgt=7",
                       "tran 0.1n 3.3u", "linearize", f"wrdata {csv} {probes}", "quit", ".endc", ".end", ""])
    open(cir, "w").write(body)
    if os.path.exists(csv):
        os.remove(csv)
    r = subprocess.run(["ngspice", "-b", cir], capture_output=True, text=True, cwd=HERE)
    if not os.path.exists(csv):
        raise SystemExit(f"{name}: ngspice failed\n{r.stdout[-1500:]}{r.stderr[-1500:]}")
    d = np.loadtxt(csv, skiprows=1)
    cols = ["t", "phi1_4004", "phi2_4004", "phi1_ram", "phi2_ram", "din1", "din2", "pld1", "vss", "vdd"]
    w = {c: d[:, i] for i, c in enumerate(cols)}
    vss, vdd = float(params["VSS"]), float(params["VDD"])
    t1 = pulse_delay(base, "/PLD1_S") + PERIOD - 20e-9          # second phi1 pulse
    t2 = pulse_delay(base, "/PLD2_S") + PERIOD - 20e-9
    res = {}
    for pin in ("4004", "ram"):
        a1 = analyse(w["t"], w[f"phi1_{pin}"], vss, vdd, t1)
        a2 = analyse(w["t"], w[f"phi2_{pin}"], vss, vdd, t2)
        res[pin] = {"phi1": a1, "phi2": a2,
                    "d12": a2["fmid"] - a1["rmid"],
                    "d21": (a1["fmid"] + PERIOD) - a2["rmid"]}
    res["din_min"] = min(w["din1"].min(), w["din2"].min())
    res["din_max"] = max(w["din1"].max(), w["din2"].max())
    return params, w, res


def verdicts(params, res):
    vss, vdd = float(params["VSS"]), float(params["VDD"])
    rows, ok = [], True
    for pin in ("4004", "ram"):
        r = res[pin]
        for ph in ("phi1", "phi2"):
            a = r[ph]
            checks = [
                ("fall 10-90%", a["fall"], a["fall"] <= LIM["edge_max"], "ns"),
                ("rise 10-90%", a["rise"], a["rise"] <= LIM["edge_max"], "ns"),
                ("width @50%", a["width"], LIM["width"][0] <= a["width"] <= LIM["width"][1], "ns"),
                ("low ring max", a["act_max"], a["act_max"] <= vss - 13.4, "V"),
                ("high ring min", a["idle_min"], a["idle_min"] >= vss - 1.5, "V"),
                ("peak above VSS", a["vmax"] - vss, None, "V"),
                ("dip below VDD", vdd - a["vmin"], None, "V"),
            ]
            for lbl, val, good, unit in checks:
                if good is not None:
                    ok &= bool(good)
                rows.append((pin, ph, lbl, val, good, unit))
        rows.append((pin, "-", "phi1->phi2 delay", r["d12"], LIM["d12"][0] <= r["d12"] <= LIM["d12"][1], "ns"))
        rows.append((pin, "-", "phi2->phi1 delay", r["d21"], r["d21"] >= LIM["d21_min"], "ns"))
        ok &= LIM["d12"][0] <= r["d12"] <= LIM["d12"][1] and r["d21"] >= LIM["d21_min"]
    din_ok = res["din_min"] >= vdd - 5 and res["din_max"] <= vss + 0.3
    rows.append(("drv", "-", "TC4426 input range", (res["din_min"], res["din_max"]), din_ok, "V"))
    ok &= din_ok
    return ok, rows


def fmt(val, unit):
    if isinstance(val, tuple):
        return f"{val[0]:+.2f} .. {val[1]:+.2f} V"
    return f"{val * 1e9:.1f} ns" if unit == "ns" else f"{val:+.2f} V"


def plot_corner(name, desc, params, w, res, ok):
    vss, vdd = float(params["VSS"]), float(params["VDD"])
    t = w["t"] * 1e9
    fig = plt.figure(figsize=(14, 9))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.1, 1])
    ax = fig.add_subplot(gs[0, :])
    ax.plot(t, w["phi1_4004"], label="phi1 at 4004", color="tab:blue")
    ax.plot(t, w["phi2_4004"], label="phi2 at 4004", color="tab:orange")
    ax.plot(t, w["phi1_ram"], label="phi1 at 4002/4289", color="tab:blue", ls=":", lw=1)
    ax.plot(t, w["phi2_ram"], label="phi2 at 4002/4289", color="tab:orange", ls=":", lw=1)
    ax.plot(t, w["pld1"] - 15, label="PLD phi1 out (shifted -15 V)", color="gray", lw=0.8)
    for y, c, lbl in ((vss - 1.5, "green", "clock high min (VSS-1.5)"), (vss - 13.4, "red", "clock low max (VSS-13.4)"),
                      (vss + 0.3, "purple", "VSS+0.3"), (vdd, "purple", "VDD")):
        ax.axhline(y, color=c, ls="--", lw=0.8)
        ax.text(t[-1], y, " " + lbl, va="center", fontsize=7, color=c)
    a1, a2 = res["4004"]["phi1"], res["4004"]["phi2"]
    ax.axvspan(a1["rmid"] * 1e9, a2["fmid"] * 1e9, color="green", alpha=0.06)
    ax.text((a1["rmid"] + a2["fmid"]) / 2e9 * 1e9, vss + 1.2, f"phi1->phi2 {res['4004']['d12'] * 1e9:.0f} ns", ha="center", fontsize=8)
    ax.text(a1["fmid"] * 1e9 + 5, vdd - 1.0, f"width {a1['width'] * 1e9:.0f} ns", fontsize=8)
    ax.set_xlim(t[0], t[-1]); ax.set_ylim(vdd - 3, vss + 2.5)
    ax.set_xlabel("ns"); ax.set_ylabel("V"); ax.grid(alpha=0.3); ax.legend(loc="lower left", fontsize=7, ncol=3)
    ax.set_title(f"{name}: {desc}   [{'PASS' if ok else 'FAIL'}]   RD={params['RD']} LTR={params['LTR']} "
                 f"C4004={params['C4004']} CRAM={params['CRAM']}", fontsize=10)
    zooms = [("phi1 falling edge", a1["fmid"]), ("phi1 rising edge", a1["rmid"]), ("phi2 falling edge", a2["fmid"])]
    for i, (lbl, tc) in enumerate(zooms):
        z = fig.add_subplot(gs[1, i])
        m = (w["t"] > tc - 40e-9) & (w["t"] < tc + 80e-9)
        sig = "phi1" if "phi1" in lbl else "phi2"
        z.plot(t[m], w[f"{sig}_4004"][m], label="at 4004")
        z.plot(t[m], w[f"{sig}_ram"][m], ls=":", label="at 4002/4289")
        for y, c in ((vss - 1.5, "green"), (vss - 13.4, "red"), (vss + 0.3, "purple"), (vdd, "purple")):
            z.axhline(y, color=c, ls="--", lw=0.8)
        z.axvspan(tc * 1e9 - 25, tc * 1e9 + 25, color="orange", alpha=0.08)
        z.set_title(f"{lbl} (shaded = 50 ns)", fontsize=9); z.grid(alpha=0.3); z.set_xlabel("ns")
        z.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, f"{name}.png"), dpi=200)
    fig.savefig(os.path.join(OUT, f"{name}.svg"))
    plt.close(fig)


def plot_overlay(all_w):
    fig, axs = plt.subplots(1, 2, figsize=(14, 5))
    for name, (params, w, res) in all_w.items():
        t = w["t"] * 1e9
        for ax, key in zip(axs, ("fmid", "rmid")):
            tc = res["4004"]["phi1"][key]
            m = (w["t"] > tc - 30e-9) & (w["t"] < tc + 70e-9)
            ax.plot(t[m] - tc * 1e9, w["phi1_4004"][m], label=name, lw=1)
    for ax, lbl in zip(axs, ("phi1 falling edge at 4004, all corners", "phi1 rising edge at 4004, all corners")):
        for y, c in ((3.5, "green"), (-8.4, "red"), (5.3, "purple"), (-10, "purple")):
            ax.axhline(y, color=c, ls="--", lw=0.8)
        ax.axvspan(-25, 25, color="orange", alpha=0.08)
        ax.set_title(lbl, fontsize=10); ax.set_xlabel("ns from 50% crossing"); ax.grid(alpha=0.3)
    axs[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "corners_edges.png"), dpi=200)
    fig.savefig(os.path.join(OUT, "corners_edges.svg"))
    plt.close(fig)


def main():
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    base = kicad_netlist()
    md = ["# 4004 clock driver simulation", "",
          "Simulated netlist: KiCad's SPICE export of `clock-driver.kicad_sch` (`build/kicad.cir`), "
          f"sheet values `{' '.join(f'{k}={v}' for k, v in sheet_params(base).items())}`, overridden per corner.", "",
          "Limits (MCS-40 User's Manual, Nov 1974, p. 6-1 / scan p. 104, and the 4004 input levels): "
          "edges <= 50 ns, width 380-480 ns, phi1->phi2 400-550 ns, phi2->phi1 >= 150 ns, "
          "clock low <= VSS-13.4 V, clock high >= VSS-1.5 V. TC4426 input must stay within GND-5 V .. VDD+0.3 V of its own pins.",
          "", "| corner | result | phi1 fall / rise at 4004 | width | phi1->phi2 | phi2->phi1 | peak above VSS | dip below VDD | failures |",
          "|---|---|---|---|---|---|---|---|---|"]
    all_w = {}
    for name, (desc, ov) in CORNERS.items():
        params, w, res = run_corner(name, ov, base)
        ok, rows = verdicts(params, res)
        all_w[name] = (params, w, res)
        plot_corner(name, desc, params, w, res, ok)
        a = res["4004"]["phi1"]
        peak = max(res[p][ph]["vmax"] for p in ("4004", "ram") for ph in ("phi1", "phi2")) - float(params["VSS"])
        dip = float(params["VDD"]) - min(res[p][ph]["vmin"] for p in ("4004", "ram") for ph in ("phi1", "phi2"))
        fails = "; ".join(f"{p} {ph} {lbl} {fmt(v, u)}" for p, ph, lbl, v, g, u in rows if g is not None and not g)
        md.append(f"| {name} | {'PASS' if ok else 'FAIL'} | {a['fall'] * 1e9:.1f} / {a['rise'] * 1e9:.1f} ns | "
                  f"{a['width'] * 1e9:.0f} ns | {res['4004']['d12'] * 1e9:.0f} ns | {res['4004']['d21'] * 1e9:.0f} ns | "
                  f"{peak:+.2f} V | {dip:+.2f} V | {fails or '-'} |")
        print(f"{name:11s} {'PASS' if ok else 'FAIL'}  {fails}")
    plot_overlay(all_w)
    md += ["", "Corner descriptions:", ""] + [f"- `{n}`: {d}" for n, (d, _) in CORNERS.items()]
    md += ["", "Plots: `out/<corner>.png` (full period plus edge zooms), `out/corners_edges.png` (phi1 edges, all corners).",
           "", "Peak above VSS / dip below VDD are reported, not pass/fail: the 4004 sheet gives clock VIL min = VDD and "
           "input high max VSS+0.3 V as operating levels; the absolute-maximum figure still needs checking against the 4004 datasheet.",
           "", "Model notes: Microchip TC4426 SPICE model (2024), re-referenced to its V- pin (`models/TC4426_VNEG.lib`, checked identical to the original). "
           "The model idles 0.18 V beyond each rail at DC (datasheet: within 0.025 V), so peaks read about 0.18 V high. "
           "Rails are ideal sources: the model will not start with series R or L in its supply, so rail bounce is not simulated. "
           "Trace inductance is an estimate (about 10 nH/cm on a 2-layer board without a plane); recheck after layout."]
    open(os.path.join(OUT, "results.md"), "w").write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
