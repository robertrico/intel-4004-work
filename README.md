# intel-4004-work

Work toward running a real Intel 4004 safely, and eventually building a standalone 4004 calculator with no FPGA in it.

The chips are on loan: two 1970s boards, an HP MCS-4 Exerciser (COS-2) and a Pro-Log PWM 100674XA, each carrying a white ceramic C4004 with its 4001/4002/4008/4009/1702A companions. They are scarce and effectively irreplaceable, so chip safety outranks convenience everywhere in this repo. Nothing with a chip in it gets power until the empty-socket bench plan passes.

## Plan

As of 2026-12-09:

1. **HP board as the test rig.** The original plan was the harness (item 3). Testing the power rails and seeing the HP board come to life on its own +5 / −10 V rails turned it into the rig instead: with only the 4004 fitted, clock and SYNC are alive. Its job now is testing how to shift the 4004's data outputs into a 5 V IC (not picked) for a clean TTL read to analyze. Next: the 4001, then that receiver on D0–D3, and a readout of the 4001's ROM. Status in `docs/hp-board-reverse-engineering.md`.
2. **Standalone calculator, two of them.** Intel's +5 / −10 V rails, 4004 + 4289 + modern EPROM + 2 × 4002, a 22V10 clock, keypad and HD44780 LCD, through-hole PCBs in a 3D-printed case. No level shifting on the bus: the 4289 and 4002 do it by design. Single entry point: `docs/calculator-design.md`. Nothing ordered until the KiCad layout is done; the NSD15 power module is non-cancellable.
3. **Bench harness: abandoned 2026-12-09.** The 3.3 V FPGA rig (VSS +15 V, VDD ground, CD4504B, TP0606/BS170 drivers, LM2901 receivers) is not being finished. Its docs and KiCad project stay as reference; its parts go to the calculator. The perfboard TTL clock module from it is built and measured.

## Layout

| Path | What |
|---|---|
| `docs/calculator-design.md` | **Start here.** The calculator: decisions, level crossings, power, ordering rules, BOM, enclosure, PCB outlines, open items. |
| `docs/hp-board-reverse-engineering.md` | The HP board: static plan (done), bring-up status, how to watch its bus. |
| `docs/log-notes.md` | Raw dated notes for the build log. |
| `docs/tutorial.md` | Walkthrough for the abandoned 3.3 V harness. Superseded; kept for the safety method. |
| `docs/stage0-bench-plan.md` | Empty-socket test plan with pass criteria: rails, level shifters, signal-generator learning sequence. |
| `docs/bench-measurements.md` | Running list of things the simulation or the design review said to measure on the bench, with results as they come in. |
| `docs/clock-generator.md` | Two-phase 4004 clock in TTL from shelf parts: 24.545 MHz can, 74S163, 74LS163A, 74LS74, 74LS00, CD4504B. Pin tables and scope checklist. |
| `docs/pattern-generator-555-cd4029.md` | NE555 + CD4029B at 15 V, a four-line 0 / 15 V counting pattern that stands in for the 4004 on the bench. |
| `docs/pmos-level-shifting-notes.md` | The analysis: 4004 datasheet limits, the owner's circuit checked against them, every part's datasheet numbers. Section 1 is earlier 8008 reasoning that led here. |
| `docs/spice-lessons.md` | Learning the KiCad simulator (ngspice) lesson by lesson, with the power sheet simulated and the clamp-zener tolerance experiment. |
| `docs/baker-4004-sbc.md` | Scott Baker's 4004/4040 SBC read as prior art for the calculator: Intel rails, 4201 clock, 4289 and 4265 as the level shifters. |
| `docs/reviews/` | Design review rounds of the host interface schematic. |
| `hardware/calculator/` | Calculator: power board project (`4004-calculator.kicad_pro`, power schematic drawn), logic board project (`calc-logic.kicad_pro`, outline only), `calculator.pretty` (NSD15 vendor footprint, RXEF185), FreeCAD enclosure in `enclosure/`. |
| `hardware/host-interface/` | KiCad 10 project of the abandoned bench harness: power, clock, host buffers, line drivers, receivers, 4004 socket. `4004-host-interface.pdf` is the export. ERC clean. |
| `hardware/spice-tests/` | KiCad scratch project for the simulator lessons; sub-sheet `power` is the simulated power sheet. |
| `bom/` | `power-rails-bom.csv` + `power-rails-order-digikey.csv`: the calculator's DigiKey cart (power, clock, crossing parts; not placed). `pmos-4004-bom.csv` + Mouser cart: the harness parts, bought 2026-11-16. `drawer-pull.csv`: passives pull list. |
| `datasheets/` | BS170, LM2901, TP0606, LM319, Traco TMR 1, CD4029B, and from [bitsavers](http://www.bitsavers.org/components/intel/MCS4/) the MCS-40 User's Manual (Nov 1974) and Advance Specifications (Sep 1974). |
| `reference/` | The [RetroShield k4004s](https://github.com/8bitforce/retroshield-hw) PCB imported from gEDA. Prior art only, not this design. |

## Conventions

- Intel datasheets and measurement are the authority. Prior-art boards and the owner's circuit are evidence.
- Guaranteed margins over typical values.
- KiCad files are edited in KiCad or through tooling that preserves them, never by hand.
- Through-hole only.

## Prior art

Studied, not copied:

- 8bitforce RetroShield: [hardware](https://github.com/8bitforce/retroshield-hw), [Teensy firmware](https://github.com/8bitforce/retroshield-teensy), [8bitforce.com](https://8bitforce.com)
- Scott Baker's 4004/4040 single board computer: [repository](https://github.com/sbelectronics/4004), [write-up](https://www.smbaker.com/?p=3953)
- Intel MCS-4 and MCS-40 documentation on [bitsavers](http://www.bitsavers.org/components/intel/MCS4/), including the 4004 datasheet, the MCS-4 User's Manual (1973), the MCS-40 User's Manual (1974) and the MCS-40 Advance Specifications (1974)
- Traco [TMR 1 series](https://www.tracopower.com/tmr1-datasheet) DC/DC converter datasheet
