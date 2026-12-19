"""Fit the ATF22V10C output to the bench, then test fixes for the slow fall.

Bench, 2026-12-18 (scope-captures/2026-12-18_4004-clock_*): with the stage on
the PLD pins, PLD PH1 sags to about 3.2 V for ~140 ns after it rises (it
settles at ~3.75 V), the BS170 gate sits on a plateau ~3.0 V above its source,
and PH1_CLK falls in 80 ns, 126 ns from the PLD edge to -8.5 V, low width at
-8.5 V 321-327 ns. Load on PH1_CLK was the scope probe only.

The earlier runs drove the stage from a stiff 45 ohm source, which hid this.
Here the PLD pin is a switched pull-up (VOH through RUP) and pull-down (RDN):
  RUP, BS170 VTO fitted to the bench with a 15 pF probe load;
  RDN = 30 ohm (VOL 0.5 V at 16 mA, datasheet p. 4); COUT 6 pF on the pin (p. 5).
Then, into the 70 pF calculator load:
  - a pull-up resistor from each PLD output to +5 V (pin 24 sits beside 22/23)
  - a 74AC04 per phase (5 V, ~15 ohm, 2 ns edges)

    python3 drive_fix.py  -> out/drive_fix_results.md
"""
import importlib.util
import os
import re
import subprocess

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ab", os.path.join(HERE, "asbuilt.py"))
ab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ab)
pld, calc = ab.pld, ab.calc
BS170 = [l for l in open(os.path.join(pld.DISC, "models", "discrete.lib")).read().splitlines()
         if l.startswith(".model BS170")][0]


def run(tag, voh=3.8, rup=300, rdn=30, tedge=2e-9, bs_vto=1.824, cload=15, rpu=None, stiff=None):
    csv = os.path.join(calc.BUILD, f"drive_{tag}.csv")
    text, per, t1 = ab.netlist("24.545 MHz", "typ", 0, csv)
    for k in (1, 2):
        if stiff:  # buffer: (VOH, R) pulse source, the PLD no longer drives the stage
            text = re.sub(rf"^VP{k} src{k} 0 PULSE\(0 \S+", f"VP{k} src{k} 0 PULSE(0 {stiff[0]}", text, flags=re.M)
            text = re.sub(rf"^RO{k} src{k} die{k} \S+$", f"RO{k} src{k} die{k} {stiff[1]}", text, flags=re.M)
            text = re.sub(rf"^CCHIP{k} (\S+) (\S+) \S+", rf"CCHIP{k} \1 \2 {cload}p", text, flags=re.M)
            continue
        # PLD pin: control pulse src{k} (0..VOH nominal) blends a pull-up (VOH through RUP)
        # with a pull-down (0 V through RDN), smoothly over the 2 ns control edge
        vn = pld.CORNERS["typ"][0]
        text = re.sub(rf"^RO{k} src{k} die{k} \S+$",
                      f"BP{k} 0 die{k} I=(V(src{k})/{vn})*({voh}-V(die{k}))/{rup} - (1-V(src{k})/{vn})*V(die{k})/{rdn}\n"
                      f"CPIN{k} die{k} 0 6p",
                      text, flags=re.M)
        text = re.sub(rf"^VP{k} src{k} 0 PULSE\(0 \S+ (\S+) \S+ \S+",
                      lambda m: f"VP{k} src{k} 0 PULSE(0 {vn} {m.group(1)} {tedge} {tedge}",
                      text, flags=re.M)
        if rpu:
            text = text.replace(f"LS{k} die{k}", f"RPU{k} die{k} vss {rpu}\nLS{k} die{k}", 1)
        text = re.sub(rf"^CCHIP{k} (\S+) (\S+) \S+", rf"CCHIP{k} \1 \2 {cload}p", text, flags=re.M)
    text = text.replace(".control", ""
                        + BS170.replace("BS170 VDMOS", "BS170F VDMOS").replace("VTO=1.824", f"VTO={bs_vto}")
                        + "\n.control", 1)
    text = re.sub(r"(MN\d \S+ \S+ \S+ \S+) BS170$", r"\1 BS170F", text, flags=re.M)
    cir = csv[:-4] + ".cir"
    open(cir, "w").write(text)
    subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=900)
    d = np.loadtxt(csv, skiprows=1)
    t, p1, p2, gate, pin = d[:, 0], d[:, 1], d[:, 2], d[:, 4], d[:, 5]
    m = pld.measure(t, p1, p2, per, t1, t[0] + 0.2 * per)
    m["fails"] = pld.verdict(m)
    # PLD pin plateau: lowest pin voltage 30-120 ns after it rises through 1.5 V
    up = np.where((pin[:-1] < 1.5) & (pin[1:] >= 1.5))[0]
    i0 = up[1]
    w = (t > t[i0] + 30e-9) & (t < t[i0] + 120e-9)
    m["plateau"] = pin[w].min()
    m["pin_hi"] = pin[(t > t[i0] + 300e-9) & (t < t[i0] + 400e-9)].mean()
    # delay PLD 1.5 V -> phi1 through -8.5 V
    dn = np.where((t > t[i0]) & (p1 < -8.5))[0]
    m["delay"] = t[dn[0]] - t[i0]
    m["gate_plateau"] = gate[w].min() + 10
    m["pin_min"] = pin.min()
    return m


def row(name, m):
    return (f"| {name} | {m['plateau']:.2f} / {m['pin_hi']:.2f} V | {m['gate_plateau']:.2f} V "
            f"| {m['fall1']*1e9:.1f} | {m['rise1']*1e9:.1f} | {m['delay']*1e9:.0f} | {m['w1']*1e9:.0f} "
            f"| {m['g1']*1e9:.0f} / {m['g2']*1e9:.0f} | {m['pin_min']:+.2f} "
            f"| {'PASS' if not m['fails'] else 'FAIL: ' + '; '.join(m['fails'])} |")


HDR = ["| Case | PLD pin plateau / settled | BS170 Vgs on plateau | Fall ns | Rise ns | PLD -> -8.5 V ns "
       "| Width at -8.5 V ns | Gaps ns | PLD pin min V | Result |", "|" + "---|" * 10]


def main():
    md = ["# Drive fix: PLD pin fitted to the bench, then pull-ups and a 74AC04", "",
          "Bench target (probe load): PLD plateau ~3.2 V / settled ~3.75 V, BS170 gate plateau ~3.0 V over source, "
          "fall 80 ns, PLD -> -8.5 V 126 ns, width at -8.5 V 321-327 ns.", "", "## Fit, 15 pF probe load", ""] + HDR
    best = None
    for vto in (2.5, 2.6, 2.7, 2.8, 2.9):
        for rup in (250, 300, 350, 400, 450):
            m = run(f"fit_v{vto}_r{rup}", rup=rup, bs_vto=vto)
            err = (abs(m["fall1"] * 1e9 - 80) / 80 + abs(m["plateau"] - 3.2) / 3.2 + abs(m["delay"] * 1e9 - 126) / 126
                   + abs(m["w1"] * 1e9 - 324) / 324)
            md.append(row(f"RUP {rup}, BS170 VTO {vto}", m))
            print(md[-1], flush=True)
            if best is None or err < best[0]:
                best = (err, rup, vto)
    _, rup, vto = best
    md += ["", f"Best fit: RUP {rup} ohm, BS170 VTO {vto} V.", "", "## Fixes with the fitted PLD, 70 pF per phase", ""] + HDR
    cases = [("As built (fitted)", dict()),
             ("Pull-up 1k to +5 V", dict(rpu=1000)),
             ("Pull-up 680 to +5 V", dict(rpu=680)),
             ("Pull-up 470 to +5 V", dict(rpu=470)),
             ("Pull-up 330 to +5 V", dict(rpu=330)),
             ("74AC04 (5 V, 15 ohm)", dict(stiff=(4.95, 15))),
             ("Logic-level FET for the BS170 (VTO 1.0), PLD drive as built", dict(bs_vto=1.0)),
             ("74AC04 and logic-level FET", dict(stiff=(4.95, 15), bs_vto=1.0)),
             ]
    for name, kw in cases:
        args = dict(rup=rup, bs_vto=vto, cload=70)
        args.update(kw)
        m = run("fix_" + re.sub(r"\W+", "_", name), **args)
        md.append(row(name, m))
        print(md[-1], flush=True)
    md += ["", "Pull-up current when the PLD output is low: 5 V / R (1k 5 mA, 680 7.4 mA, 470 10.6 mA, 330 15 mA); "
           "the ATF22V10C is rated 16 mA at VOL 0.5 V."]
    open(os.path.join(calc.OUT, "drive_fix_results.md"), "w").write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
