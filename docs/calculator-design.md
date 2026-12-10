# 4004 calculator: design state and handoff

Status as of 2026-12-09. This is the single entry point for the calculator work: what is decided, where every file lives, what is guessed, and what comes next. Nothing here has been built or bench-tested yet. The power BOM, the power schematic, the enclosure model and two KiCad board outlines exist; the logic schematic does not. **No order has been placed** (see Ordering rules).

Test rig: the HP board, running its own 4004 from a bench supply at +5 / −10 V (rails measured 4.99 V at pin 5 and −10.01 V at pin 12, SYNC 91.42 kHz with only the 4004 fitted, 2026-12-08). Next on it: the 4001, then a logic analyzer on D0–D3. State and plan in `hp-board-reverse-engineering.md`.

## Goal and agreement

Two identical calculators from one design, built from the chips Perry loaned (Pro-Log board and HP board). If both 4004s work, Perry gets one and Rico gets one. Rico asked Perry what he wants back after the boards are harvested (the HP board repaired but without its chips, plus his calculator, or only the calculator); no answer recorded yet. The Pro-Log board is a parts donor. The HP board is repairable and is now the 4004 test rig; the 3.3 V FPGA harness (`hardware/host-interface`) is abandoned.

Design targets: through-hole, 2-layer boards, cost kept down, a period-correct look, 3D-printed case.

## Architecture

| Block | Choice | Notes |
|---|---|---|
| CPU | Intel 4004 | Rails VSS = +5 V, VDD = −10 V (Intel's), not the 0 / 15 V bench scheme |
| Program memory | Intel 4289 + modern parallel EPROM/EEPROM (28C256 or SST39SF010) | 4008/4009 dropped: the 4009 is nearly unobtainable. 4289 address A0–A7 + C0–C3 (12 bits, 4 KB) to EPROM A0–A11; EPROM upper address lines to GND |
| RAM | 2 × 4002 per calculator | 8 registers × 16 digits + status nibbles. Rico has 6 (2026-12-09): 4 for the two calculators, 2 spare |
| Clock | 20 MHz can (ECS-2100AX-200) → 33 Ω → ATF22V10 → 2 × TP0606 + 680 Ω to −10 V | 22V10 counts mod-31 at 50 ns steps: φ1 9, gap 9, φ2 9, gap 4 counts = 1550 ns ≈ 645 kHz. TP0606 source on +5 V, drain to the clock pin, gate from the PLD (inverting stage, fix polarity in the PLD). Fallback: copy the HP board's push-pull stage. Needs a PLD programmer (TL866II+ / T48) |
| I/O decode | Same 22V10, spare macrocells | ROW_CLK = OUT ∧ port 0; COL_OE_n = ¬(IN ∧ port 1); port number from 4289 C0–C3. Combinational, independent of the clock counter. Rico's 74LS138s are not used (LS input current is beyond what the 4289 is rated to sink) |
| Keypad scan | 74HCT175 latches rows from 4289 I/O1–4 on ROW_CLK; column buffer onto I/O1–4 on COL_OE_n | Column buffer: a 74AHCT541 from the freed harness parts (or 74HCT244). 1N4148 per row against ghosting-shorts, 10 k column pull-ups |
| Display | HD44780 16×2 LCD, 4-bit mode, R/W tied low (6 lines) | Driven from the two 4002 output ports through a CD4049UBE (inverting; invert in firmware) to a 1×16 header, ribbon cable to the LCD. Contrast trimmer 10–20 k. Backlight resistor: consider dimming to ~100 mA to cut heat |
| Reset | Power-on RC → 74HCT04 → 1N5819 Schottky + 10 k to −10 V → RESET | Baker's circuit |
| Firmware | Period-correct basic calculator | Keys as printed on the 18R: STO RCL % = / 7 8 9 ÷ / 4 5 6 × / 1 2 3 − / CE/C 0 . +. Floating decimal point, no EXP/√/±, keypad scanned in firmware. Firmware is the easy part for Rico; do not flag it as a risk |

### Prior art: what wires directly (from Baker's SBC)

Read from `schematic-normal-v0.23.pdf` in the local clone of github.com/sbelectronics/4004 (see `docs/baker-4004-sbc.md`). On +5 / −10 V with **4289 VDD1 (pin 35) tied to GND**, Baker wires these directly, no resistors or diodes:

- EPROM D0–D7 → 4289 OPR0–3 / OPA0–3
- 4289 A0–A7, C0–C3 → EPROM address
- 4289 I/O0–3 → 74HCT670 inputs; 4289 OUT → bus PLD
- 4002 output ports → CD4049 inputs

He crosses levels only where TTL drives a MOS control input: RESET (74HCT04 → 1N5819 + 10 k to −10 V) and TEST (2N3906 + 5.1 k to −10 V). Everything the 4289 drives is HCT/AHCT/ATF22V10C (CMOS inputs, TTL thresholds). An earlier plan for Schottky + 10 k crossing networks on OPR/OPA was wrong and is dropped.

4289 pinout (MCS-40 Advance Specs Sep74, `datasheets/MCS-40_Advance_Specifications_Sep74.pdf`): D0–D3 1–4, OPR0–3 5–8, OPA0–3 9–12, φ1 13, φ2 14, SYNC 15, CM 16, RESET 17, IN 18, OUT 19, VSS 20, PM 21, F/L 22, A0–A7 23–30, C0–C3 31–34, VDD1 35, I/O4–I/O1 36–39, VDD 40.

### Level crossings, the whole list

The MCS-40 parts are the level shifters. Nothing shifts the 4004 bus.

| Path | Crossing | Parts | Status |
|---|---|---|---|
| D0–D3, SYNC, CM-ROM, CM-RAM | None. Only 4004, 4289, 4002 on them, all on +5 / −10 | none | by design |
| 4289 ↔ EPROM, 4289 I/O1–4 ↔ keypad chips, 4289 IN/OUT → 22V10 | Direct; 4289 pin 35 (VDD1) at GND makes that side 0 / +5 | none | Baker's wiring |
| 4002 output ports → LCD | Direct into a CD4049UBE; its input diode to GND clamps the negative low | CD4049UBE ×1 per calc | Baker's wiring (sheet 4, no resistor; checked 2026-12-09) |
| RESET ← power-on RC | 74HCT04 → 1N5819 → RESET, 10 k from RESET to −10 V | 74HCT04, 1N5819, 10 k | Baker's circuit |
| φ1, φ2 ← 22V10 | TP0606, source on +5 V, drain to the clock pin, 680 Ω to −10 V | 2 × TP0606, 2 × 680 Ω 1/2 W | **not built, no prior art; the riskiest crossing.** Fallback: the HP board's push-pull stage |
| TEST | Calculator firmware does not use it | none | **open: proposed tie to VSS (+5 V) so the input is defined; firmware never tests it** |

### 22V10 budget

Pin 1 = 20 MHz clock. 5 registered macrocells for the mod-31 counter, 2 registered for φ1/φ2, 1 combinational ROW_CLK, 1 combinational COL_OE_n, 1 spare. Inputs used: OUT, IN, C0–C3.

## Power

12 V wall adapter (Mean Well GST25U12-P1J, 5.5 × 2.1 mm, center positive) → PJ-102AH jack → RXEF185 PTC → 1N5822 reverse-polarity Schottky → 470 µF.

- +5 V: TRACO TSR 2-2450N, 100 µF out, 5.6 V 1N4734A clamp.
- −10 V: Mean Well NSD15-12D15 −15 V output → LM337 (120 Ω ADJ–OUT, 845 Ω ADJ–GND → −10.05 V) → 10 µF caps (+ lead to GND), 11 V 1N4741A clamp.
- NSD15 datasheet requires 0.02–0.5 A load per output: the unused +15 V gets a 680 Ω 1/2 W resistor (R6). Short-circuit rating 60 s.
- NSD15 pins: 1 +VIN, 2 −VIN, 4 CONTROL (open = on), 5 +VOUT, 6 COM, 7 −VOUT, 8 TRIM. 50.8 × 38.1 × 9.82 mm.
- Expected −10 V load ≈ 140–190 mA (4004, 4289, 2 × 4002, clock pull-downs). Measured on the HP board with 4004 + 4001 + 2 × 4002 and its own clock stages: −10 V 0.16 A (2026-12-09), inside the estimate.
- Polyfuse lesson: the old MF-R025 on the 4004 power board dropped volts (1–3 Ω); MF-R110 (0.10–0.27 Ω) replaces it.

Schematic: `hardware/calculator/power.kicad_sch` (sheet of `4004-calculator.kicad_sch`). ERC clean when drawn. Refs J1 J2 F1 D1 D2 D4 C1 C2 C3 C5–C10 U1 U2 PS1 R1 R2 R6, MPNs in properties. LM337 pins 1 ADJ / 2 IN / 3 OUT. J2 is a bench 12 V header.

## Ordering rules

- **Nothing is ordered until the KiCad layout is done** (Rico, 2026-12-09). Parts on hand cover prototyping. The DigiKey cart is a tracking file until then.
- **The NSD15-12D15 is non-cancellable, non-returnable (NCNR) at DigiKey,** and DigiKey had only 10 in stock on 2026-12-09. The cart has 2, one per calculator, **no spare** (Rico decided 2026-12-09 not to buy a third). Before ordering, re-check stock (`dkp part NSD15-12D15`); before ordering boards, set the arrived module on a 1:1 paper print of the footprint (the datasheet drawing is a bottom view: the hand-drawn footprint came out mirrored and was replaced by the SamacSys vendor footprint).
- **The NSD15 needs 20 mA minimum on each output.** The unused +15 V carries R6, 680 Ω 1/2 W (22 mA, 0.33 W, runs warm). Its short-circuit rating is 60 s, not indefinite.
- **4289:** Rico sources it himself, about $50 each, not on this order.
- **4002:** 6 on hand (4 for the two calculators, 2 spare), including the eBay pair.
- **ATF22V10:** Rico has ordered these himself. Still needed: a programmer (TL866II+ / T48).
- **Bought elsewhere later:** nF ceramics (Jameco), Surplus Sales keypad and LCD ($12 shipping, held), EPROM, sockets.

## BOM and order (not placed)

- `bom/power-rails-bom.csv`: power parts for two calculators plus spares, plus the clock parts (Y1 oscillators, R4 680 Ω 1/2 W, R5 33 Ω), the one GST25U12 adapter for Perry's calculator, CD74HCT175E and SN74HCT04N.
- `bom/power-rails-order-digikey.csv`: DigiKey cart upload. Last priced total **$121.55** (2026-12-09, all lines in stock; NSD15 is NCNR).
- Cut from the order on purpose: 8008 power parts (later order: +2 NSD15, 750 Ω, 1N4740A), the nF ceramic assortment (Jameco later), the TP0606s and the 74HCT244 (harness parts cover them).
- Freed harness parts available: 74AHCT541 ×2, TP0606 ×6, BS170 ×10, CD4504BE ×2, LM2901N ×3, LM319N.
- Still to add once the logic schematic exists: EPROM, 1N4148s, 10 k resistors, IC sockets, contrast trimmer, headers and ribbon cable. (74HCT175, 74HCT04, CD4049UBE ×3 and 1N5819 ×10 are in; the 1N5819 is 10 because the qty-10 break makes 10 cost $1.70 against $1.40 for 5.)
- 4289: Rico is sourcing it himself (planned, not on this order).
- Surplus Sales (not ordered, $12 shipping): 18R keypad $1, Palm MC1602J-SYL LCD $12. Also seen there: P3205 $7, 1702A $8, CD4049UBE $0.38. Fallback LCD: Newhaven NHD-0216K1Z (DigiKey).

## Bought-in modules (dimensions)

**LCD, Palm MC1602J-SYL** (datasheet `~/Downloads/lmp-mc1602j-syl.pdf`, outline page 7): PCB 122 × 44 × 1.6 mm, 15.0 mm max total, bezel top 9.0 mm above PCB top, 4.4 mm below. Holes Ø3.5 on 115 × 37 (3.5 mm from left and top edges). Bezel 106.2 × 35.6 at x 4.4 / y 1.3 from top. Viewing area 99 × 24 at x 8.0 / y 4.6. Header along the bottom edge, pins in physical order 14…1, 16, 15, first pin 7.5 mm from the left edge, 2.54 mm from the bottom. Pinout 1 VSS 2 VDD 3 VO 4 RS 5 R/W 6 E 7–14 DB0–7 15 A 16 K. Backlight 230–360 mA at 5 V; logic 1–2 mA; TTL inputs (VIH 2.0 V). The back-left hole sits 0.9 mm from the bezel, so the standoff there is notched.

**Keypad, Surplus Sales 18R**: 2-3/4" × 3-3/4" (69.85 × 95.25 mm), cream faceplate, 20 orange keys. The listing says only "4 x 5 matrix on back". **Unknown:** depth, how it mounts (the photo hints at tabs on one edge), whether the back is a wired switch board, bare contact pads, or nothing (contacts on our board). The 9-pin header is an assumption (4 + 5 lines), not a fact. If the contacts are ours, a third PCB (~70 × 95 mm) is needed. Settle by asking Surplus Sales for a photo of the back or by buying one.

**Barrel jack, Same Sky PJ-102AH** (`~/Downloads/pj-102ah.pdf`): body 9.0 W × 11.0 H × 14.4 L, plug axis 6.50 mm above the PCB, mating plug insertion depth 9.5 mm, pins 3.0 and 10.7 mm behind the face.

## Enclosure (FreeCAD, parametric)

Folder: `hardware/calculator/enclosure/`. Concept from Rico's sketch of 2026-12-09: label top left, clear window over the 4004 on the left, keypad on the right, LCD in a raised hood "like an older calc".

Overall: **135.8 × 167.7 mm footprint, deck 27.6 mm high, hood rising to 35.6 mm at the front and 47.5 mm at the back.** Axes: x right, y away from the user, z up, front edge at y = 0.

Printed parts (STEP and STL each, plus `*_print.stl` already oriented and sitting on the bed):

| Part | Print orientation | Size on bed | PLA |
|---|---|---|---|
| shell (deck + walls) | deck face-down | 136 × 168 × 26 | 63 g |
| tray (bottom plate) | flat | 136 × 168 × 7 | 43 g |
| hood (LCD housing, 12° tilt) | display face-down | 136 × 59 × 20 | 25 g |
| window | flat | 44 × 74 × 1.5 | 6 g (cut 1.5 mm acrylic instead; printed PETG is cloudy) |
| label | flat | 42 × 14 × 0.6 | <1 g |

About 140 g per calculator. Printer: Prusa Core One (250 × 220 bed). Plate 1: shell + hood side by side; plate 2: tray + label. Supports: none. PrusaSlicer warned "floating bridge anchors / long bridging" on an early shell; the floating anchors were the back corner posts (cut short by the hood opening) and are fixed. Remaining overhangs are normal: label recess 14 mm bridge, window ledge 2 mm, keypad lip 2 mm, jack hole arch, slot ends 2.4 mm.

Features:

- Keypad drops into a deck pocket (module + 0.3 mm per side), faceplate flush with the deck, resting on a 2 mm lip at the bottom of a wall hanging from the deck. Glue to the lip.
- Window: 40 × 70 opening with a 2 mm ledge recess for a flush 1.5 mm insert. Under it the 4004 flanked by the two 4002s.
- Label recess 42 × 14 × 0.6 above the window.
- Hood: LCD viewing opening with an outward bevel; square rib grooves (1.2 mm grooves alternating with 1.2 mm ribs, 1.0 mm deep) across the full width of the display face below the screen; 4 LCD standoffs hanging from the plate (back-left one notched around the bezel); 2 screw posts on the inside of its front wall.
- Fasteners, all M3, self-tapping into 2.5 mm pilots: tray → shell 4 × M3×10 flat head (countersunk); shell tabs → hood posts 2 × M3×8 pan head from inside the shell (fit the hood before the boards); LCD → hood 4 × M3×6; boards → tray 8 × M3×6. Glue for window, label, keypad, hood edges.
- Barrel jack: Ø9 hole in the back wall, 22 mm in from the right side, center 15.1 mm up (PCB top 8.6 + 6.5), Ø12 × 1.2 mm outside counterbore. With the jack face against the inner wall the plug barrel must be ≥ 10.7 mm long (9.5 insertion + 1.2 wall). Check the Mean Well P1J plug's barrel length; 11 mm barrels clear by 0.3 mm.
- Feet: 4 recesses Ø8.5 × 1 for stick-on bumpers.
- Cooling, estimated not measured: ~5–6.5 W inside (chips 2.1–2.9 W across the 15 V span, backlight 1.2–1.8 W, LM337 ~1 W, NSD15 ~0.7 W). Flow is in low at the front, out high at the back: side intakes beside the chips (9.5–17 mm above the table, 15 slots per side), side slots beside the power board (6–21 mm, 9 per side), full-width exhaust slots in the hood back wall, and bottom-plate slots under the window chips, keypad and power board. Bottom slots only work with the case on feet and with the 3 mm board-edge gap. Verify with a thermocouple on the 4004 lid after an hour closed: under ~55 °C is comfortable.

### Running it

```
cd hardware/calculator/enclosure
/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd -c "exec(open('calc_enclosure.py').read())"
/Applications/FreeCAD.app/Contents/MacOS/FreeCAD render_gui.py
```

`calc_enclosure.py` builds every part, the ghost parts (LCD, keypad, PCBs, tallest components, screw heads), runs a **fit check** (pairwise solid intersection of printed parts vs ghosts and ghosts vs ghosts) and writes `out/report.txt`, `out/pcb_mounting.csv`, STEP/STL, `*_print.stl` and `calc_enclosure.FCStd`. All dimensions are named constants at the top; guesses are marked `MEASURE`. `render_gui.py` opens FreeCAD's GUI briefly and writes `out/iso|top|side|xray|inside|bottom|back|left|hood_inside.png`, with the nav cube hidden and the user's preference restored.

Gotchas: if a render doesn't update, a FreeCAD GUI instance is still running and swallowed the launch (`pkill -f "FreeCAD.app/Contents/Resources/bin/freecad$"`). FreeCAD's quick `BoundBox` is loose around fillets; use `optimalBoundingBox()` when placing parts on the bed. Delete `out/*.FCBak` after saves. The script must end with `main()`.

### Height budget (above the board's top surface)

| Area | Room | Tallest part there |
|---|---|---|
| Logic board under the keypad | **8.5 mm** (keypad underside minus its pins) | socketed DIPs ≈ 8.5 mm |
| Logic board under the window | ≈ 17 mm | socketed 4004 / 4002 |
| Power board under the hood | **≈ 12.8 mm** at the front, more toward the back (LCD tilts up) | barrel jack 11.0, 470 µF cap **lying flat** 10.0, NSD15 9.8 |

The 470 µF (EEU-FR1E471, 10 mm dia) must lie on its side; standing it hits the LCD. Deck height is driven by the keypad stack: floor 2 + standoff 5 + PCB 1.6 + under-keypad 8.5 + keypad pins 2.5 + keypad module 8 (guess) = 27.6 mm.

## PCBs (KiCad)

Two boards. The keypad and LCD are bought modules (but see the keypad unknowns above).

| Board | KiCad project | Outline | M3 holes (3.2 mm NPTH) |
|---|---|---|---|
| Power | `hardware/calculator/4004-calculator.kicad_pro` (holds the power schematic) | 125.0 × 52.5 mm, R14 corners | (114, 146.5) (211, 146.5) (114, 106) (193, 106) |
| Logic | `hardware/calculator/calc-logic.kicad_pro` (new, empty schematic) | 125.0 × 105.75 mm, R10 corners | (106, 189.75) (219, 189.75) (116, 106) (209, 106) |

KiCad coordinates: origin (100, 100), the top edge (y = 100) is the back of the case. Hole centers are 6 mm from the nearest edge (also on the curved R14 corners). The rounded corners clear the case corner screw posts, so no notches are needed. The board edges sit 3 mm in from the inner walls (sides and front) for airflow; the power board's back edge sits 0.6 mm from the wall because the jack's front pins are 3 mm behind its face. The logic board runs under the keypad and window; the power board sits under the hood with the jack at the back right (jack center 108.4 mm from the power board's left edge). Both boards share `calculator.pretty` (NSD15 footprint from the vendor zip, upgraded; hand-drawn RXEF185) and the `NSD15` symbol library via the project-local lib tables.

`out/pcb_mounting.csv` lists the same holes relative to each board's back-left corner (y down) with board size and corner radius. Keep FreeCAD and KiCad in step: change `PCB_HOLE_EDGE`, `LOGIC_CORNER_R`, `POWER_CORNER_R`, `PCB_EDGE_GAP` in the script, rebuild, then move the KiCad holes to the new CSV values.

DRC: 0 errors on both. Expected warnings: holes not in the schematics ("extra footprint"; add MountingHole symbols), power parts not yet placed ("missing footprint").

Both boards are 125 mm wide, over the 100 × 100 price break at PCBWay/JLC. Undecided: accept it, narrow the boards, or split the logic board.

Konnect note: Konnect refuses to edit board files while KiCad is running (it answers IPC but the board isn't open in pcbnew). Quit KiCad fully (check `pgrep -fl kicad`; it froze once and had to be killed) before file-path edits, or open the board in the PCB editor for live edits.

## Open items, in rough order

0. Decide TEST: proposed tie to VSS (+5 V).
1. Draw the logic schematic in `calc-logic.kicad_sch`: 4004, 4289, EPROM, 2 × 4002, reset, 22V10 clock + decode, TP0606 drivers, 74HCT175 + 74AHCT541 keypad, CD4049 + 1×16 LCD header, keypad header, board-to-board power header (+5, −10, GND). Add MountingHole symbols to both schematics.
2. Write the 22V10 equations (clock counter + I/O decode) and choose the PLD programmer.
3. Settle the keypad: photo of the back or buy one; then fix `KP_BODY_H`, `KP_UNDER`, mounting and whether a keypad PCB exists.
4. Decide on board size vs the 100 × 100 price break; quote with `pcbway` once outlines are final.
5. Lay out both boards inside the height budget; 3 mm edge gap stays clear; 470 µF lies flat.
6. Order, after layout: DigiKey cart (NSD15 is NCNR; re-check stock), Surplus Sales keypad + LCD, EPROM, sockets, remaining passives, PLD programmer.
7. Print test pieces (keypad pocket, one LCD standoff) before the full shell.
8. Bench: thermocouple on the 4004 lid with the case closed.
9. Optional: rename the power project from `4004-calculator` to `calc-power`.

## Not committed

As of this writing: `hardware/calculator/` (both KiCad projects, libraries, enclosure), `bom/power-rails-bom.csv`, `bom/power-rails-order-digikey.csv`, this file. `hardware/host-interface/4004-host-interface.kicad_pro` shows an unrelated modification. Generated outputs in `enclosure/out/` can be regenerated; decide whether to commit them (the STLs are handy for printing).
