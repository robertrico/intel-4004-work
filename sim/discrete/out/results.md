# Clock driver shoot-out, +5 / -10 V, max load

| case | result | fall / rise at 4004 | width | high / low plateau | overshoot above VSS / below VDD | avg supply power | peak +5 V current | failures |
|---|---|---|---|---|---|---|---|---|
| TC4426, RD 47 (reference, not on hand) | PASS | 8.6 / 9.0 ns | 430 ns | +5.18 / -10.18 V | +0.35 / +0.39 V | 0.05 W | 511 mA | - |
| TP0606 + BS170, RD 47 | PASS | 15.7 / 11.6 ns | 445 ns | +5.00 / -10.00 V | +0.31 / +0.01 V | 0.04 W | 286 mA | - |
| TP0606 + BS170, RD 22 | PASS | 13.6 / 10.5 ns | 445 ns | +5.00 / -10.00 V | +1.84 / +0.18 V | 0.04 W | 280 mA | - |
| 2N2222A/2907A, RB 1k CS 100p (level PNP stays saturated) | FAIL | nan / nan ns | nan ns | +nan / +nan V | +0.53 / -14.82 V | 0.24 W | 124 mA | 4004 fall nan ns; 4004 rise nan ns; 4004 width nan ns; 4004 low ring to +inf V; 4004 high ring to -inf V; ram fall nan ns; ram rise nan ns; ram width nan ns; ram low ring to +inf V; ram high ring to -inf V |
| 2N2222A/2907A, RB 4.7k CS 220p RL 1k, RD 22 | PASS | 40.8 / 5.7 ns | 409 ns | +5.16 / -9.54 V | +3.93 / -0.39 V | 0.18 W | 164 mA | - |
| 2N3904/3906, RB 4.7k CS 220p RL 1k, RD 22 | PASS | 15.2 / 5.6 ns | 435 ns | +5.06 / -9.42 V | +4.00 / -0.50 V | 0.18 W | 99 mA | - |
| 2N3904/3906, RB 4.7k CS 220p RL 1k, RD 47 | FAIL | 20.3 / 6.5 ns | 437 ns | +4.67 / -9.42 V | +0.44 / -0.51 V | 0.18 W | 99 mA | 4004 high ring to +2.9 V |

One phase each. Limits as in sim/clock-driver: edges <= 50 ns, width 380-480 ns, low <= VSS-13.4 V, high >= VSS-1.5 V. Power is the average from both rails over one period, load included. Models: see models/discrete.lib headers.
