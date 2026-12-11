# 4004 clock driver simulation

Simulated netlist: KiCad's SPICE export of `clock-driver.kicad_sch` (`build/kicad.cir`), sheet values `VSS=5 VDD=-10 RD=47 LTR=50n CTR=5p C4004=20p CRAM=45p CPLD=1n RBIAS=100k`, overridden per corner.

Limits (MCS-40 User's Manual, Nov 1974, p. 6-1 / scan p. 104, and the 4004 input levels): edges <= 50 ns, width 380-480 ns, phi1->phi2 400-550 ns, phi2->phi1 >= 150 ns, clock low <= VSS-13.4 V, clock high >= VSS-1.5 V. TC4426 input must stay within GND-5 V .. VDD+0.3 V of its own pins.

| corner | result | phi1 fall / rise at 4004 | width | phi1->phi2 | phi2->phi1 | peak above VSS | dip below VDD | failures |
|---|---|---|---|---|---|---|---|---|
| typ_RD10 | FAIL | 4.8 / 5.3 ns | 430 ns | 470 ns | 220 ns | +4.97 V | +5.62 V | ram phi1 low ring max -8.16 V; ram phi1 high ring min +3.36 V; ram phi2 low ring max -8.16 V; ram phi2 high ring min +3.36 V |
| max_RD10 | PASS | 6.2 / 6.3 ns | 430 ns | 470 ns | 220 ns | +5.03 V | +5.38 V | - |
| max_RD1 | FAIL | 5.1 / 5.6 ns | 430 ns | 470 ns | 220 ns | +7.67 V | +8.31 V | 4004 phi1 low ring max -7.48 V; 4004 phi1 high ring min +2.75 V; 4004 phi2 low ring max -7.48 V; 4004 phi2 high ring min +2.75 V; ram phi1 low ring max -6.30 V; ram phi1 high ring min +1.61 V; ram phi2 low ring max -6.30 V; ram phi2 high ring min +1.61 V |
| max_RD22 | PASS | 7.3 / 7.6 ns | 430 ns | 470 ns | 220 ns | +2.57 V | +2.75 V | - |
| max_RD33 | PASS | 7.8 / 8.2 ns | 430 ns | 470 ns | 220 ns | +1.25 V | +1.35 V | - |
| max_RD47 | PASS | 8.6 / 9.0 ns | 430 ns | 470 ns | 220 ns | +0.35 V | +0.39 V | - |
| max_long_RD47 | PASS | 10.1 / 10.5 ns | 430 ns | 470 ns | 220 ns | +1.35 V | +1.44 V | - |
| typ_short_RD47 | PASS | 6.2 / 6.7 ns | 430 ns | 470 ns | 220 ns | +0.27 V | +0.29 V | - |
| rails_low_RD47 | PASS | 8.7 / 9.2 ns | 430 ns | 470 ns | 220 ns | +0.32 V | +0.36 V | - |
| rails_high_RD47 | PASS | 8.4 / 8.8 ns | 431 ns | 469 ns | 219 ns | +0.39 V | +0.43 V | - |

Corner descriptions:

- `typ_RD10`: typical load (4004 14 pF, RAM side 24 pF), RD 10 ohm
- `max_RD10`: max load, RD 10 ohm
- `max_RD1`: max load, no damping resistor (1 ohm: trace and pad resistance)
- `max_RD22`: max load, RD 22 ohm
- `max_RD33`: max load, RD 33 ohm
- `max_RD47`: max load, RD 47 ohm
- `max_long_RD47`: max load, 10 cm traces (100 nH, 10 pF per segment), RD 47 ohm
- `typ_short_RD47`: typical load, 2.5 cm traces (25 nH, 2.5 pF per segment), RD 47 ohm
- `rails_low_RD47`: max load, RD 47 ohm, rails +4.75 / -9.5 V (spec corner)
- `rails_high_RD47`: max load, RD 47 ohm, rails +5.25 / -10.5 V (spec corner)

Plots: `out/<corner>.png` (full period plus edge zooms), `out/corners_edges.png` (phi1 edges, all corners).

Peak above VSS / dip below VDD are reported, not pass/fail: the 4004 sheet gives clock VIL min = VDD and input high max VSS+0.3 V as operating levels; the absolute-maximum figure still needs checking against the 4004 datasheet.

Model notes: Microchip TC4426 SPICE model (2024), re-referenced to its V- pin (`models/TC4426_VNEG.lib`, checked identical to the original). The model idles 0.18 V beyond each rail at DC (datasheet: within 0.025 V), so peaks read about 0.18 V high. Rails are ideal sources: the model will not start with series R or L in its supply, so rail bounce is not simulated. Trace inductance is an estimate (about 10 nH/cm on a 2-layer board without a plane); recheck after layout.
