"""Clock stage with every wire of the protosnap layout as an inductor.

Reads hardware/4004-clock-shifted/layout.json (wires, gauge, path points) and
layout.review.json (pin nets, protosnap's per-net wire totals). Each wire's
length is its path length scaled up by the protosnap total for its net over
the sum of the path lengths (lead bends, about 1.2 to 1.4 x). Inductance from
Grover's straight round wire, L = 2 l (ln(2 l / r) - 0.75) nH, l and r in cm;
mutual inductance ignored, which overstates loop inductance.

Topology per phase (as laid out):
  PLD pin --w34/w35-- C12.1/C13.1 --w33/w36-- TP0606 gate
  C12.2/C13.2 --w26/w30-- BS170 gate --w28/w31-- D1/R5, R6 (D2 via w32)
  TP0606 drain --w23/w24-- R7/R8 --w22/w25-- BS170 drain
  TP0606 sources: Q1 --w10-- Q3 --w43-- Y1.8 (+5 V, fed from J2/C15)
  BS170 sources:  Q2 --w8--  Q4 --w9--  J9 on the -10 V tape
  C14 0.1 uF local to the stage: Q3.1 --w44-- C14 --w45-- Q4.3
Y1.8 (+5 V, near J2 and C15) and the -10 V tape are taken as stiff rails.

Socket inductance is not in any datasheet I could find, so it is swept:
LSOCK in series with the PLD output pin and in series with the chip load.

    python3 asbuilt.py  -> out/asbuilt_results.md, out/asbuilt_period.png
"""
import importlib.util
import json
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

HW = os.path.join(HERE, "..", "..", "hardware", "4004-clock-shifted")
RADIUS = {26: 0.0202, 30: 0.0127}  # cm
SOCKETS = [0, 5, 10, 20]  # nH


def grover(mm, gauge):
    l = mm / 10
    return 2 * l * (math.log(2 * l / RADIUS[gauge]) - 0.75)


def wires():
    lay = json.load(open(os.path.join(HW, "layout.json")))
    rev = json.load(open(os.path.join(HW, "layout.review.json")))
    pins = {p["hole"]: p["net"] for p in rev["pins"]}
    holes = rev["holes"]
    total = {w["net"].lstrip("/"): w["mm"] for w in rev["wireLengths"]}
    out, bynet = {}, {}
    for w in lay["wires"]:
        pts = w["points"]
        path = sum(math.dist((a["x"], a["y"]), (b["x"], b["y"])) for a, b in zip(pts, pts[1:]))
        net = next(n for n in (pins.get(p["holeId"]) or holes.get(p["holeId"], {}).get("net")
                               for p in (pts[0], pts[-1])) if n).lstrip("/")
        out[w["id"]] = [path, w["gauge"], net]
        bynet[net] = bynet.get(net, 0) + path
    for v in out.values():
        v[0] *= total[v[2]] / bynet[v[2]]
        v.append(grover(v[0], v[1]))
    return out  # id -> [mm, gauge, net, nH]


W = wires()


def L(name, a, b, wid):
    return f"L{name} {a} {b} {W[wid][3]:.2f}n"


def netlist(can, corner, lsock, csv):
    tc, n1, g1, n2, g2 = pld.CANS[can]
    voh, vto = pld.CORNERS[corner]
    per = tc * (n1 + g1 + n2 + g2)
    t1 = 100e-9
    t2 = t1 + (n1 + g1) * tc
    E = pld.TEDGE
    ls = f"{lsock}n" if lsock else "1p"
    wid = {1: dict(pin="w34", pg="w33", ng="w26", dn="w28", rn="w29", dp="w23", dd="w22"),
           2: dict(pin="w35", pg="w36", ng="w30", dn="w32", rn="w31", dp="w24", dd="w25")}
    s = [f"* as-built wiring, {can}, {corner}, socket {lsock} nH",
         f".include {pld.DISC}/models/discrete.lib", f".include {pld.tp0606_lib(vto)}", pld.D1N4148,
         f"V1 vss 0 DC {pld.VSS}", f"V2 vdd 0 DC {pld.VDD}", "VI vss c14p 0",
         # shared source wires: Q1 -w10- Q3 -w11- C14 ; Q2 -w8- Q4 -w9- tape
         L("43", "c14p", "sp2", "w43"), L("10", "sp2", "sp1", "w10"),
         L("44", "sp2", "c14a", "w44"), "C14 c14a c14b 100n", L("45", "c14b", "sn2", "w45"),
         L("9", "vdd", "sn2", "w9"), L("8", "sn2", "sn1", "w8")]
    for k, ts, n in ((1, t1, n1), (2, t2, n2)):
        w = wid[k]
        s += [f"VP{k} src{k} 0 PULSE(0 {voh} {ts} {E} {E} {n * tc - E} {per})",
              f"RO{k} src{k} die{k} {pld.ROUT}",
              f"LS{k} die{k} pin{k} {ls}",
              L(f"PIN{k}", f"pin{k}", f"ca{k}", w["pin"]),
              f"CG{k} ca{k} cb{k} 10n",
              L(f"PG{k}", f"ca{k}", f"gp{k}", w["pg"]),
              f"MP{k} dp{k} gp{k} sp{k} sp{k} TP0606",
              L(f"NG{k}", f"cb{k}", f"gnq{k}", w["ng"]),
              f"MN{k} dn{k} gnq{k} sn{k} sn{k} BS170",
              L(f"DP{k}", f"dp{k}", f"out{k}", w["dp"]),
              L(f"DD{k}", f"out{k}", f"dn{k}", w["dd"])]
        if k == 1:  # Q2 gate -w28- D1.1 -w29- R5.1
            s += [L("DN1", "gnq1", "dk1", "w28"), "DC1 vdd dk1 D1N4148",
                  L("RN1", "dk1", "rk1", "w29"), "RG1 rk1 vdd 100k"]
        else:  # Q4 gate -w31- R6.1 ; D2.1 -w32- R6.1
            s += [L("RN2", "gnq2", "rk2", "w31"), "RG2 rk2 vdd 100k",
                  L("DN2", "rk2", "dk2", "w32"), "DC2 vdd dk2 D1N4148"]
        s += [f"RD{k} out{k} phi{k} 100", f"LC{k} phi{k} ch{k} {ls}",
              f"CCHIP{k} ch{k} vss {calc.LOAD['max']}p"]
    t0 = pld.STOP - 3 * per
    s += [".control", "set wr_singlescale", "set wr_vecnames", "option numdgt=7",
          f"tran 0.1n {pld.STOP} {t0}", "linearize",
          f"wrdata {csv} v(ch1) v(ch2) v(gp1) v(gnq1) v(pin1) i(VI)", "quit", ".endc", ".end", ""]
    return "\n".join(s), per, t1


def run(can, corner, lsock):
    tag = f"asbuilt_{can.split()[0].replace('.', '')}_{corner}_ls{lsock}"
    csv, cir = os.path.join(calc.BUILD, f"{tag}.csv"), os.path.join(calc.BUILD, f"{tag}.cir")
    text, per, t1 = netlist(can, corner, lsock, csv)
    open(cir, "w").write(text)
    subprocess.run(["ngspice", "-b", cir], capture_output=True, cwd=HERE, timeout=900)
    d = np.loadtxt(csv, skiprows=1)
    t = d[:, 0]
    m = pld.measure(t, d[:, 1], d[:, 2], per, t1, t[0] + 0.2 * per)
    m["fails"] = pld.verdict(m)
    w = (t >= m["f1h"]) & (t < m["f1h"] + m["per"])
    m["vmax_phi"], m["vmin_phi"] = d[w, 1].max(), d[w, 1].min()
    m["gp_max"], m["pin_max"], m["pin_min"] = d[w, 3].max(), d[w, 5].max(), d[w, 5].min()
    return m, t, d


def main():
    os.makedirs(calc.OUT, exist_ok=True)
    md = ["# As-built wiring (protosnap Layout 3), 70 pF of chips per phase", "",
          "| Wire | Net | Gauge | Length mm | L nH |", "|---|---|---|---|---|"]
    for k, (mm, g, net, nh) in sorted(W.items(), key=lambda kv: -kv[1][3]):
        md.append(f"| {k} | {net} | {g} AWG | {mm:.1f} | {nh:.1f} |")
    md += ["", "| Can | Corner | Socket L | Fall | Rise | Width 90 % phi1 / phi2 | Gap phi1-phi2 | Gap phi2-phi1 "
           "| phi1 max / min V | PLD pin max / min V | Result |", "|" + "---|" * 11]
    keep = {}
    for can in ("24.545 MHz", "20 MHz"):
        for corner in ("typ", "worst"):
            for ls in SOCKETS:
                m, t, d = run(can, corner, ls)
                r = (f"| {can} | {corner} | {ls} nH | {max(m['fall1'], m['fall2'])*1e9:.1f} "
                     f"| {max(m['rise1'], m['rise2'])*1e9:.1f} | {m['w1']*1e9:.1f} / {m['w2']*1e9:.1f} "
                     f"| {m['g1']*1e9:.1f} | {m['g2']*1e9:.1f} | {m['vmax_phi']:+.2f} / {m['vmin_phi']:+.2f} "
                     f"| {m['pin_max']:+.2f} / {m['pin_min']:+.2f} "
                     f"| {'PASS' if not m['fails'] else 'FAIL: ' + '; '.join(m['fails'])} |")
                md.append(r)
                print(r)
                if can == "24.545 MHz" and corner == "worst" and ls in (0, 20):
                    keep[ls] = (t, d, m)
    open(os.path.join(calc.OUT, "asbuilt_results.md"), "w").write("\n".join(md) + "\n")

    fig, ax = plt.subplots(figsize=(10, 5.5))
    for ls, (t, d, m) in keep.items():
        w = (t >= m["f1h"] - 100e-9) & (t < m["f1h"] + m["per"])
        ax.plot((t[w] - t[w][0]) * 1e9, d[w, 1], label=f"phi1 at the 4004, socket {ls} nH")
        ax.plot((t[w] - t[w][0]) * 1e9, d[w, 2], "--", label=f"phi2 at the 4004, socket {ls} nH")
    ax.set_title("As-built wiring, 24.545 MHz can, worst corner, 70 pF per phase")
    ax.set_xlabel("ns")
    ax.set_ylabel("V")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=11, frameon=False)
    fig.savefig(os.path.join(calc.OUT, "asbuilt_period.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
