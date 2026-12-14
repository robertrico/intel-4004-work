"""BS170 (and TP0606) source on a wire instead of on the copper-tape rail.

The perfboard layout reaches the -10 V tape from each BS170 source through a
wire. A straight round wire has L = 2 l (ln(2 l / r) - 0.75) nH, l and r in cm
(Grover's formula). 26 AWG, r = 0.0202 cm: 35 mm (the layout's source wire) -> 35.7 nH.
The gate network (100k, 1N4148) stays on the tape side, so the source bounce
shows up as lost gate drive. Same load and corners as calc_load.py:
70 pF of chips per phase, worst corner, no added stray.

    python3 src_wire.py   -> out/srcwire_fall.png, out/srcwire_results.md
"""
import importlib.util
import math
import os
import subprocess

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("calc", os.path.join(HERE, "calc_load.py"))
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)
pld = calc.pld

R_WIRE = 0.0202  # cm, 26 AWG (0.405 mm), the wire on the perfboard


def wire_nh(mm):
    l = mm / 10
    return 2 * l * (math.log(2 * l / R_WIRE) - 0.75)


LENGTHS = [0, 10, 20, 35, 42]  # mm; 35 mm is the as-laid-out source wire
CASES = ["bs170", "both"]  # wire on the BS170 source only, or on both FET sources


def run(can, corner, mm, case):
    lnh = wire_nh(mm) if mm else 0
    tag = f"srcwire_{can.split()[0].replace('.', '')}_{corner}_{case}_{mm}mm"
    csv, cir = os.path.join(calc.BUILD, f"{tag}.csv"), os.path.join(calc.BUILD, f"{tag}.cir")
    text, per, t1 = calc.netlist(can, corner, calc.LOAD["max"], 0, csv)
    if lnh:
        for k in (1, 2):
            text = text.replace(f"MN{k} out{k} gn{k} vdd vdd BS170",
                                f"MN{k} out{k} gn{k} sn{k} sn{k} BS170\nLSN{k} sn{k} vdd {lnh:.2f}n")
            if case == "both":
                text = text.replace(f"MP{k} out{k} pld{k} sp sp TP0606",
                                    f"MP{k} out{k} pld{k} spw{k} spw{k} TP0606\nLSP{k} sp spw{k} {lnh:.2f}n")
    open(cir, "w").write(text)
    subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=900)
    d = np.loadtxt(csv, skiprows=1)
    t, p1, p2 = d[:, 0], d[:, 1], d[:, 2]
    m = pld.measure(t, p1, p2, per, t1, t[0] + 0.2 * per)
    m["fails"] = pld.verdict(m)
    return m, lnh


def main():
    rows, res = [], {}
    for case in CASES:
        for mm in LENGTHS:
            m, lnh = run("24.545 MHz", "worst", mm, case)
            res[(case, mm)] = m
            r = (f"| {'BS170 only' if case == 'bs170' else 'BS170 and TP0606'} | {mm} mm | {lnh:.0f} nH "
                 f"| {max(m['fall1'], m['fall2'])*1e9:.1f} | {max(m['rise1'], m['rise2'])*1e9:.1f} "
                 f"| {m['w1']*1e9:.1f} | {m['g2']*1e9:.1f} | {m['vmax']:+.2f} | {m['vmin']:+.2f} "
                 f"| {'PASS' if not m['fails'] else 'FAIL: ' + '; '.join(m['fails'])} |")
            rows.append(r)
            print(r)
    md = ["# FET sources on a wire, 24.545 MHz can, worst corner, 70 pF of chips per phase", "",
          "| Wire on | Length | L (Grover, 26 AWG) | Fall ns | Rise ns | Width at 90 % ns | Gap phi2 to phi1 ns "
          "| Max V | Min V | Result |", "|" + "---|" * 10] + rows + [
          "", "Max / min V: highest and lowest the clock node reaches over the period (overshoot above +5 V, below -10 V).", ""]
    open(os.path.join(calc.OUT, "srcwire_results.md"), "w").write("\n".join(md))

    fig, ax = plt.subplots(figsize=(10, 5.5))
    for case, lab in (("bs170", "wire on BS170 source"), ("both", "wire on both FET sources")):
        ax.plot(LENGTHS, [max(res[(case, mm)]["fall1"], res[(case, mm)]["fall2"]) * 1e9 for mm in LENGTHS], "o-",
                label=f"fall, {lab}")
        ax.plot(LENGTHS, [max(res[(case, mm)]["rise1"], res[(case, mm)]["rise2"]) * 1e9 for mm in LENGTHS], "s--",
                label=f"rise, {lab}")
    ax.axhline(50, color="red", ls="--", lw=0.8, label="4004 limit 50 ns")
    ax.set_title("Clock edges vs source wire length, 26 AWG, worst corner, 70 pF per phase")
    ax.set_xlabel("source wire length (mm)")
    ax.set_ylabel("ns")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=11, frameon=False)
    fig.savefig(os.path.join(calc.OUT, "srcwire_edges.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
