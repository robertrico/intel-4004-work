"""Generate exerciser-clock.kicad_sch: the breadboard exerciser's clock stage.

TTL clock board (/phi from the LS00, 4.7 k pull-ups) -> 74HC14 at 5 V ->
TP0606 + BS170 push-pull at +5 / -10 V -> 100 ohm -> 4004 and RAM clock pins.

Every part, value and SPICE model is placed; nets are joined by labels on the
pin ends (no wires). Rico draws the wiring. The HC14 output is modelled as a
PULSE source plus 50 ohm; the L and C parts after RD stand in for trace
inductance and chip clock capacitance and are not real parts.

    python3 make_schematic.py          # refuses to overwrite once KiCad has saved the file
    python3 make_schematic.py --force  # overwrite anyway
"""
import json
import os
import re
import sys
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = "exerciser-clock"
SYMS = "/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols/"
NS = uuid.UUID("6f1d5f3e-4c1b-4b47-9a62-1e0c0e0b7e11")
ROOT = str(uuid.uuid5(NS, PROJECT))

T = 489e-9            # one Johnson state on the TTL board (24.545 MHz / 12)
TE = 8e-9             # HC14 output edge
FET = {"Sim.Device": "SUBCKT", "Sim.Library": "models/fets.lib", "Sim.Pins": "D=D G=G S=S"}


def ns(x):
    return f"{round(x * 1e9)}n"


POWER = {"+5V", "-10V", "GND"}

# ref, lib_id, value, {pin: net}, extra fields, (x, y) in mm
CIRCUIT = [
    ("V1", "Simulation_SPICE:VDC", "5", {"1": "+5V", "2": "GND"}, {"Sim.Params": "dc=5"}, (40, 40)),
    ("V2", "Simulation_SPICE:VDC", "-10", {"1": "-10V", "2": "GND"}, {"Sim.Params": "dc=-10"}, (65, 40)),
    ("C1", "Device:C", "1u", {"1": "+5V", "2": "-10V"}, {}, (90, 40)),
]
for k, row in ((1, 100), (2, 175)):
    td = 100e-9 + (k - 1) * 2 * T
    x = lambda i: 30 + 28 * i
    CIRCUIT += [
        (f"V{2 + k}", "Simulation_SPICE:VPULSE", f"HC14 out {k}", {"1": f"HC{k}_S", "2": "GND"},
         {"Sim.Params": f"y1=0 y2=4.9 td={ns(td)} tr={ns(TE)} tf={ns(TE)} tw={ns(T - TE)} per={ns(4 * T)}"}, (x(0), row)),
        (f"R{k}1", "Device:R", "50", {"1": f"HC{k}_S", "2": f"HC{k}"}, {}, (x(1), row)),
        (f"C{k}1", "Device:C", "1n", {"1": f"HC{k}", "2": f"GN{k}"}, {}, (x(2), row + 20)),
        (f"R{k}2", "Device:R", "100k", {"1": f"GN{k}", "2": "-10V"}, {}, (x(3), row + 20)),
        (f"Q{k}1", "Device:Q_PMOS", "TP0606", {"D": f"DOUT{k}", "G": f"HC{k}", "S": "+5V"},
         dict(FET, **{"Sim.Name": "TP0606_X"}), (x(4), row - 10)),
        (f"Q{k}2", "Device:Q_NMOS", "BS170", {"D": f"DOUT{k}", "G": f"GN{k}", "S": "-10V"},
         dict(FET, **{"Sim.Name": "BS170_X"}), (x(4), row + 25)),
        (f"R{k}3", "Device:R", "100", {"1": f"DOUT{k}", "2": f"CLK{k}"}, {}, (x(5), row)),
        (f"L{k}1", "Device:L", "50n", {"1": f"CLK{k}", "2": f"PHI{k}_4004"}, {}, (x(6), row)),
        (f"C{k}2", "Device:C", "20p", {"1": f"PHI{k}_4004", "2": "+5V"}, {}, (x(7), row + 20)),
        (f"C{k}3", "Device:C", "5p", {"1": f"PHI{k}_4004", "2": "GND"}, {}, (x(8), row + 20)),
        (f"L{k}2", "Device:L", "50n", {"1": f"PHI{k}_4004", "2": f"PHI{k}_RAM"}, {}, (x(9), row)),
        (f"C{k}4", "Device:C", "45p", {"1": f"PHI{k}_RAM", "2": "+5V"}, {}, (x(10), row + 20)),
        (f"C{k}5", "Device:C", "5p", {"1": f"PHI{k}_RAM", "2": "GND"}, {}, (x(11), row + 20)),
    ]

NOTE = ("Breadboard exerciser clock, one stage per phase: TTL board /phi -> 4.7 k pull-up -> 74HC14 (VCC 5 V) -> TP0606 + BS170 -> 100 ohm -> 4004 / 4001 / 4002 clock pins.\\n"
        "V3/V4 + 50 ohm stand in for the HC14 outputs (active high, 489 ns pulse, 1956 ns period). L and C after the 100 ohm are trace and chip-capacitance stand-ins, not parts.\\n"
        "TP0606 gate straight from the HC14; BS170 gate AC-coupled through 1 nF with 100 k to -10 V (gate swings -10 to -5 V). Models: models/fets.lib.\\n"
        "Expected (sim/discrete/out/exerciser.png, RD 100): +5.00 / -10.00 V, edges about 20 ns, width about 463 ns at -8.5 V, gaps about 473 ns at +3.5 V.")


def u(s):
    return str(uuid.uuid5(NS, s))


def block(lib, name):
    t = open(SYMS + lib + ".kicad_sym").read()
    i = t.index(f'(symbol "{name}"')
    d = 0
    for j in range(i, len(t)):
        if t[j] == "(":
            d += 1
        elif t[j] == ")":
            d -= 1
            if d == 0:
                b = t[i:j + 1]
                assert "(extends" not in b, f"{lib}:{name} extends another symbol"
                return b.replace(f'(symbol "{name}"', f'(symbol "{lib}:{name}"', 1)


def pins_of(b):
    return {num: (float(x), float(y)) for x, y, num in
            re.findall(r'\(pin \w+ \w+\s*\(at ([-\d.]+) ([-\d.]+) [-\d.]+\).*?\(number "([^"]*)"', b, re.S)}


def prop(name, val, x, y, hide=False):
    h = " (hide yes)" if hide else ""
    return f'(property "{name}" "{val}" (at {x} {y} 0) (effects (font (size 1.27 1.27)){h}))'


def instance(ref, lib_id, value, x, y, fields, pins):
    props = [prop("Reference", ref, x + 3.5, y - 1.5), prop("Value", value, x + 3.5, y + 1.5),
             prop("Footprint", "", x, y, True), prop("Datasheet", "", x, y, True)]
    props += [prop(k, v, x, y, True) for k, v in fields.items()]
    pin_s = " ".join(f'(pin "{p}" (uuid "{u(ref + "pin" + p)}"))' for p in pins)
    return (f'(symbol (lib_id "{lib_id}") (at {x} {y} 0) (unit 1) (exclude_from_sim no) (in_bom yes) '
            f'(on_board yes) (dnp no) (uuid "{u(ref)}") {" ".join(props)} {pin_s} '
            f'(instances (project "{PROJECT}" (path "/{ROOT}" (reference "{ref}") (unit 1)))))')


def main():
    sch = os.path.join(HERE, PROJECT + ".kicad_sch")
    if os.path.exists(os.path.join(HERE, "~" + PROJECT + ".kicad_sch.lck")):
        raise SystemExit(f"{PROJECT}.kicad_sch is open in KiCad: close it first")
    if os.path.exists(sch) and "--force" not in sys.argv and '(generator "make_schematic.py")' not in open(sch).read():
        raise SystemExit(f"{PROJECT}.kicad_sch has been saved by KiCad (Rico's edits): not overwriting; use --force")
    blocks = {}
    for _, lib_id, *_ in CIRCUIT:
        if lib_id not in blocks:
            blocks[lib_id] = block(*lib_id.split(":"))
    for p in POWER:
        blocks["power:" + p] = block("power", p)
    items, npwr = [], 0
    for ref, lib_id, value, nets, fields, (x, y) in CIRCUIT:
        x, y = round(round(x / 2.54) * 2.54, 2), round(round(y / 2.54) * 2.54, 2)   # KiCad's 50 mil grid
        b = blocks[lib_id]
        pins = pins_of(b)
        simf = dict(re.findall(r'\(property "(Sim\.[^"]+)" "([^"]*)"', b))   # KiCad reads Sim.* from the placed symbol
        simf.update(fields)
        items.append(instance(ref, lib_id, value, x, y, simf, pins))
        for p, net in nets.items():
            px, py = pins[p]
            ax, ay = round(x + px, 2), round(y - py, 2)
            if net in POWER:
                npwr += 1
                sy = round(ay + 2.54 if py < 0 else ay - 2.54, 2)
                items.append(f'(wire (pts (xy {ax} {ay}) (xy {ax} {sy})) (stroke (width 0) (type default)) (uuid "{u(ref + p + "w")}"))')
                pb = blocks["power:" + net]
                items.append(instance(f"#PWR{npwr:03d}", "power:" + net, net, ax, sy, {}, pins_of(pb)))
            else:
                ang = 0 if px >= 0 else 180
                just = "left" if ang == 0 else "right"
                items.append(f'(label "{net}" (at {ax} {ay} {ang}) (effects (font (size 1.27 1.27)) (justify {just} bottom)) '
                             f'(uuid "{u(ref + p + net)}"))')
    items.append(f'(text "{NOTE}" (exclude_from_sim yes) (at 30 20 0) (effects (font (size 1.524 1.524)) (justify left bottom)) '
                 f'(uuid "{u("note")}"))')
    out = (f'(kicad_sch (version 20250610) (generator "make_schematic.py") (generator_version "10.0") (uuid "{ROOT}") '
           f'(paper "A3") (lib_symbols {" ".join(blocks.values())}) {" ".join(items)} '
           f'(sheet_instances (path "/" (page "1"))) (embedded_fonts no))\n')
    open(sch, "w").write(out)
    pro = os.path.join(HERE, PROJECT + ".kicad_pro")
    if not os.path.exists(pro):
        json.dump({"meta": {"filename": PROJECT + ".kicad_pro", "version": 1}}, open(pro, "w"))
    print(f"wrote {PROJECT}.kicad_sch, {len(CIRCUIT)} parts, {npwr} power symbols")


if __name__ == "__main__":
    main()
