# Power board redesign: jellybean +5 V / −10 V from 12 V

Date: 2026-12-10. Status: approved 2026-12-10, being built. Replaces the power section of `docs/calculator-design.md` (NSD15-12D15 + TSR 2-2450N) once approved.

## Intent

The current power design makes −10 V from a Mean Well NSD15-12D15. That module is non-cancellable, non-returnable (NCNR) at DigiKey, with 10 in stock there and 2 at Mouser. A part that can't be bought kills the project, so Rico's rule is now: **design with jellybean, multi-source parts that are good enough and safe, even if it takes a couple more parts.**

The power board is a separate PCB from the logic board. It should become a generic MCS-4 power board (+5 V, −10 V, GND) that can feed:

1. The 4004 calculator. This is the end goal: a demo of the 4004 with STO and RCL. Perry gets one and Rico gets one.
2. Whatever Rico's own 4004 machine turns into. It's undecided, but calculator-like, and not a serial SBC.
3. Possibly the HP MCS-4 Exerciser board as a standalone unit for Perry. That's undecided and waiting on Perry, so the board shouldn't rule it out.

## Decisions (Rico, 2026-12-10)

- **Input: 12 V DC from a barrel adapter, always stepping down.** No USB and no boost from 5 V.
- **One input supply makes both rails.** Deriving −10 V from the single 12 V input with an inverting switcher is the accepted method.
- **Approach 1 (below):** an LM2596-ADJ as a buck for +5 V, and a second LM2596-ADJ in the inverting (positive-to-negative buck-boost) arrangement for about −12.5 V, then an LM337 down to −10.0 V.
- No large currents. The machine stays calculator-sized.
- **Standalone KiCad project** (Rico, 2026-12-10): `hardware/mcs-power/`, separate from the calculator project. The calculator uses this board; the old power sheet in `hardware/calculator/` is superseded.
- **−9 / −10 V selector** (Rico, 2026-12-10) so the same board powers his 8008 (+5 V / −9 V) as well as MCS-4 (+5 V / −10 V). See the LM337 section.
- **One power board design, used two ways:** inside the calculator, and on its own as a carry-around external supply (for the HP board or Rico's machine). Parts stand up at their normal height: TO-220s upright, ordinary through-hole inductors. **The calculator enclosure gets taller to fit the board, not the other way round.** That drops the old 12.8 mm under-hood clearance limit from `calculator-design.md`.

## Approaches considered

| | Approach | Outcome |
|---|---|---|
| 1 | LM2596 buck (+5 V) and LM2596 inverting (−12.5 V) → LM337 (−10 V) | **Chosen.** LM2596 is TI, onsemi and second sources. Built-in current limit, thermal shutdown and compensation. One IC family for both rails. Removes the NSD15, the TSR 2 and the NSD15's 20 mA dummy load (R6). |
| 2 | MC34063 inverting → LM337, TSR 2 for +5 V | Not chosen. The most jellybean option and within rating, but its internal Darlington switch runs warmer and it needs more tuning (timing cap, current-sense resistor). |
| 3 | Isolated 15 V module (TMR 3-1213 / RS3-1213 family) → LM337 | Not chosen. Fewest parts, but only two makers, about $21 each, and about 80 % of rating on this load. Kept as the fallback if the inverting switcher misbehaves. |
| — | Charge pump (ICL7660 family) | Ruled out: tens of mA, not 200 mA. |
| — | 7805 linear from 12 V for +5 V | Ruled out: about 4 W of heat with the LCD backlight. |
| — | Two stacked 5 V-to-5 V modules + zener (Baker's SBC) | Ruled out: 5 V input and an unregulated rail. |

## Requirements

### Loads (design targets)

| Rail | Calculator | HP board (measured 2026-12-09) | Design target |
|---|---|---|---|
| +5 V (VSS) | logic + LCD backlight 230–360 mA, about 0.6 A | 0.28 A | **1.0 A** |
| −10 V (VDD) | 140–190 mA estimated (4004, 4289, 2 × 4002, clock pull-downs) | 0.16 A | **300 mA** |

### Accuracy

MCS-4 parts want VSS − VDD = 15 V ± 5 % (14.25–15.75 V). The TTL side of the 4289 wants +5 V ± 5 %.

- +5 V: LM2596 Vref 1.23 V nominal (about 1.193–1.267 V over temperature), R1 = 1.00 k, R2 = 3.09 k (1 %) gives 5.03 V nominal, about ±4 % worst case.
- −10 V: existing LM337 divider, 120 Ω ADJ–OUT and 845 Ω ADJ–GND, gives −10.05 V nominal, about ±4 % worst case (reference tolerance), plus about +0.5 % from the ADJ pin current (about 65 µA through 845 Ω).
- Worst-case span: about ±4.3 %, inside ±5 % but not by much. Measure both rails on every built board.

### Input

12 V desktop brick, 5.5 × 2.1 mm, center positive: Mean Well GST40A12-P1J, 3.34 A, in the power BOM as AD1 (Rico, 2026-12-10: the GST25U12 wall plug has a 1.0 m cable and poor reviews; the brick adds an AC cord for reach and more headroom for the inverting stage's startup surge). Worst-case input at the design target: buck about 0.5 A + inverting about 0.4 A, so about 0.9 A at 80–85 % efficiency, inside 2 A. Keep the existing front end:

PJ-102AH jack → RXEF185 PTC (1.85 A hold) → 1N5822 reverse-polarity Schottky → 470 µF bulk.

## Circuit

### +5 V buck (U2, LM2596-ADJ)

Standard datasheet buck, fixed 150 kHz.

- Catch diode: 1N5822 (3 A, 40 V). The same part is already the reverse-polarity diode.
- Inductor: through-hole, value from the LM2596 datasheet's inductor selection chart for 12 V in / 5 V / 1 A (expected 33–47 µH), saturation ≥ 1.5 A.
- Output cap: low-ESR electrolytic per the datasheet (220–680 µF, ≥ 10 V).
- Feedback: R1 = 1.00 k (FB–GND), R2 = 3.09 k (OUT–FB), 1 %. Datasheet feed-forward cap across R2 if it calls for one at this output voltage.
- ON/OFF tied to GND (always on).
- Keep the 1N4734A 5.6 V 1 W clamp on the output.
- **The zeners are transient clamps, not crowbars.** If a regulator fails short, the source (about 3 A from an LM2596, or up to the PTC trip) burns a 1 W zener open. No crowbar is planned (call by Claude after review, matches the old design); the PTC and the zener cover transients and miswiring only.

### −12.5 V inverting (U3, LM2596-ADJ)

The LM2596 datasheet's inverting regulator arrangement: the IC's GND pin goes to the negative output, and the circuit's ground acts as the IC's "output".

- |Vout| = 1.23 × (1 + R2/R1). R1 = 1.00 k, R2 = 9.53 k gives about −12.95 V nominal, about −12.4 V at the low end of the reference tolerance. That keeps the LM337 at least about 2.3 V of headroom at 300 mA, including ripple (call by Claude after review: −12.4 V nominal left only about 2 V worst case). Check headroom during validation.
- Limit: VIN + |VOUT| ≤ 40 V. Here it's about 25 V.
- Duty about 0.52. Average inductor current about Iout × (Vin + |Vout|) / Vin, which is about 0.62 A at 300 mA. Inductor through-hole, sat ≥ 1.5 A, value per the datasheet's inverting section (expected 68–100 µH).
- **Startup:** the datasheet warns that the inverting arrangement draws a large input current at startup, and recommends its delayed-startup / undervoltage-lockout circuit on ON/OFF. Use that circuit.
- **The TO-220 tab is the IC GND pin, which sits at about −13 V.** Its copper pour is a −13 V net, not ground. A heatsink on it must not touch ground or the other tab. Dissipation at this load is small, so plan for no heatsink, and confirm by measurement.
- Catch diode 1N5822. Input and output caps per the datasheet's inverting section. **The inverting stage's input cap sits between +12 V and the −13 V node, so it sees about 25 V: rate it ≥ 35 V.** Don't share the 25 V EEU-FR1E471 bulk cap's role with it. The output cap is rated ≥ 25 V.

### Values from the LM2596 datasheet (TI SNVS124G, read 2026-12-10)

Buck (U2, Figure 9-8 nomograph): E·T ≈ (12 − 5 − 1.16) × (5 + 0.5) / (12 − 1.16 + 0.5) × 1000/150 ≈ 19 V·µs at 1 A, which is in the 68 µH region (L30, 1.78 A). **L1 = 68 µH, ≥ 2 A.** Cout per Table 9-6 for 5–6 V: **470 µF 25 V low-ESR**. Cin: the 470 µF input bulk cap, placed at U2. CFF: none needed below 10 V; leave a footprint, unfitted. Catch diode 1N5822.

Inverting (U3, Figure 8-5 and section 8.3.3):
- **L2 = 33 µH, ≥ 3.5 A** ("in the majority of designs, a 33 µH, 3.5 A inductor is the best choice").
- **D_iso: 1N5822 in series with U3's input** (Figure 8-5 D1). Isolates input ripple at light load and makes the loop behave like a buck. U3 gets its own feed after this diode.
- **Cin = 470 µF 50 V**, from U3 VIN (after D_iso) to U3 GND (the negative node).
- **Catch diode 1N5822** from OUT (cathode) to U3 GND (anode).
- **Cout = 330 µF 35 V low-ESR** across the output (Table 9-6, 12–15 V rows).
- **D_clamp: 1N5400** across the output, cathode to GND. It stops the output going positive while Cin charges at power-up (Figure 8-5 D3).
- **Delayed start:** 0.1 µF from VIN to a 47 k into ON/OFF, 47 k from ON/OFF to U3 GND (Figure 8-5).
- **CFF = 1 nF** (C0G or film) across the FB resistor that runs to system ground (Table 9-6, 12 V row).
- Capability: Figure 8-6 shows about 1.2 A at 12 V in for a −12 V output. 300 mA has plenty of margin.
- **Startup current:** the datasheet warns the inverting stage pulls up to the LM2596 current limit (about 4.5 A) for 2 ms or more at startup, even at light load. The delayed start lets Cin charge first and carry part of that. The 3.34 A brick and the 1.85 A PTC must ride through it. The PTC won't trip in milliseconds, but an adapter may fold back. Validation step 2 checks this with a no-load and a full-load start.

### −10 V / −9 V linear (U1, LM337)

|Vout| = 1.25 × (1 + R_ADJ-GND / R_ADJ-OUT). Selector, 2026-12-10:

- R_ADJ-OUT = 120 Ω, R_ADJ-GND = 750 Ω (1 %). **Selector open: −9.06 V (8008).**
- **Selector closed** puts 953 Ω (1 %) across the 120 Ω: 106.6 Ω, giving **−10.05 V (4004)**.
- The selector fails safe: a lost contact or missing jumper gives the lower voltage. −9 V on a 4004 is out of spec (span 14 V, −6.7 %) but harmless; −10 V on an 8008 is 11 % high but far from its −20 V absolute maximum.
- SW1 is a 1-position SPST DIP switch with a flat actuator (Aratas/Omron A6T-1101, 3.6 mm tall): it takes a pen tip to move, so it cannot be bumped. A mini toggle was dropped as too tall and too easy to flip. JP1, a 2-pin header in parallel, was removed 2026-12-10: SW1 cannot be bumped, and a stray shunt would override a −9 V setting on an 8008. A contact that opens (worn switch) drops the rail to −9.06 V: out of spec for a 4004 (−6 %), but the safe direction. Silkscreen: "-10V" at the end SW1's ON edge faces, "-9V" at the other. Change it with power off.
- Minimum LM337 load is met by the divider itself (10.4–11.7 mA).

Other LM337 parts unchanged: 10 µF in, out and ADJ bypass. **The clamp changes from 1N4741A (11 V) to 1N4742A (12 V, 1 W)**: an 11 V ±5 % zener can start conducting at 10.45 V, inside the rail's own tolerance. 12 V ±5 % stays clear, and its 12.6 V maximum keeps the span under 18 V. LM337 pinout 1 ADJ / 2 IN / 3 OUT. Dissipation is about 2.9 V × 0.19 A = 0.55 W typical and 0.9 W at 300 mA. No heatsink (dropped 2026-12-10: the Boyd 577202 would not fit between the old J4 header, D5 and the board edge). With θJA 65 °C/W (onsemi LM337 datasheet) that is +36 °C typical and +59 °C at 300 mA, so a 99 °C junction worst case inside a 40 °C case, under the 125 °C limit; the LM337 also has thermal shutdown. Measure the tab on the first board under load. The tab is at −V: nothing may touch it.

Specify the LM337 generically, with these sources: onsemi LM337BTG (DigiKey 1,282, Mouser 4,302 on 2026-12-10) and ST LM337SP (DigiKey 2,514). The TI LM337T/NOPB had 0 at DigiKey. Confirm the pinout of whichever is chosen. The current DigiKey cart has **no LM337 line at all**, so add one.

### Outputs

One output only (Rico, 2026-12-10: feeding several loads is not the power board's job). J3 is a 3-pin JST VH header (3.96 mm, keyed, friction lock; B3P-VH, mating VHR-3N + BVH-21T-P1.1 crimps), pin 1 +5 V, 2 GND, 3 −V, so the cable cannot go on reversed or shifted. Three Keystone 5010-series test loops (red +5V, black GND, white −V) take clip leads and scope probes. Bench 12 V comes in on J2, a 5.08 mm screw terminal (Phoenix 1715721) at the board edge, beside the barrel jack. Pins are labeled on the silkscreen.

## Parts and sourcing rules

- **Jellybean rule (Rico, 2026-12-10): build from standard, single-function parts in common packages, not all-in-one modules.** If the design gets rebuilt in a few years, a discontinued part gets swapped for its successor or another maker's equivalent in the same footprint, and the rest of the board stays. A module that goes away takes the whole design with it. NCNR, single-source or one-of-a-kind parts get flagged before they go in. Big stock counts don't matter: a few boards' worth is enough.
- LM2596-ADJ: **onsemi LM2596TVADJG chosen** (DigiKey 475, $3.15 on 2026-12-10). Others: TI LM2596T-ADJ/NOPB (2,134, $5.67) and Taejin LM2596T-ADJ (83,543, $1.07). The footprint `mcs-power:TO-220-5_P3.4x4.2mm_StaggerOdd_Vertical_onsemi_314B` follows onsemi Case 314B (4.2 mm row offset); TI's 3.7 mm offset fits with the leads splayed 0.5 mm. Buy from an authorized distributor, not marketplace modules (LM2596 clones are common).
- Through-hole only, to match the 2-layer through-hole boards.
- Removed: PS1 NSD15-12D15, U2 TSR 2-2450N, R6 680 Ω dummy load.

## Validation (before the layout is final)

1. Prototype both switchers from datasheet values on perfboard or a breadboard-friendly carrier: switchers need short loops, so not a plain breadboard.
2. Dummy loads: two 10 Ω 5 W in parallel on +5 V (1 A, 2.5 W each), 33 Ω 5 W on −10 V (300 mA, 3 W). Measure rail voltages, ripple on the scope, and the startup current from the 12 V adapter, with no-load and full-load starts.
3. Touch-test or thermocouple the LM2596s and the LM337 after 30 minutes at full load.
4. Scope both rails at power-up. U3's delayed start brings +5 V up before −10 V; the old modules rose together. Keep the delay as short as the datasheet circuit allows, and record the gap (call by Claude after review: no MCS-4 sequencing requirement is documented in our notes, so measure it rather than design for it).
5. Then run the HP board from it, power-cycle it a few times, and repeat the DSLogic capture. It should start every time and decode cleanly, as it does on the bench supply.

## Goals, non-goals, anti-goals

- **Goals:** every part buyable from more than one source. One 12 V adapter. Rails in spec for MCS-4. Enough margin for the calculator, Rico's future machine and the HP board.
- **Non-goals:** high current, battery or USB power, maximum efficiency, power-sequencing ICs. The 4004 reset during power-up stays the logic board's job.
- **Anti-goals:** any NCNR, single-source or near-zero-stock part; SMD-only parts; a rail that drifts out of 15 V ± 5 % at light load.

## Docs and files touched when built

- New KiCad project `hardware/mcs-power/mcs-power.kicad_pro`: schematic and PCB. Start from the 125 × 52.5 mm outline and M3 holes 6 mm from the edges of the old calculator power board; grow it if the parts don't fit (builder's call), the enclosure follows the board.
- `hardware/calculator/power.kicad_sch` and its PCB: left as they are, marked superseded in `calculator-design.md`.
- `hardware/calculator/enclosure/` (FreeCAD): raise the hood over the power board to clear the tallest part (C4, 470 µF 50 V, 22 mm; then L1/L2 at 18 mm and the TO-220s) plus airflow margin. This follows the board layout and is done after it.
- `bom/power-rails-bom.csv` and `bom/power-rails-order-digikey.csv`: remove NSD15, TSR 2 and R6; add 2 × LM2596, 2 × inductor, LM337, output caps and feedback resistors; 1N4741A becomes 1N4742A. Quantities: one design, built for 2 calculators plus Rico's machine; the HP output header is a footprint, fitted only if Perry wants it (call by Claude after review).
- `docs/calculator-design.md`: the Power, Ordering rules and BOM sections.

## Left to the builder

- Exact inductor and capacitor part numbers, chosen from the datasheet tables and checked with `dkp` / `mouser` for stock and second sources.
- The delayed-startup component values for U3, from the datasheet.
- Layout: tight switching loops, catch diode next to the IC, and a separate return for the inverting stage's input and output currents to the ground plane.
