# ATF22V10C direct drive into the TP0606 + BS170 stage

One period at steady state (40 us run), both phases, full load per phase, RD 100, 10 nF + 1N4148 + 100k.

| Can | Corner | Result | Fall phi1 / phi2 | Rise phi1 / phi2 | Width at 90 % phi1 / phi2 | Gap phi1 to phi2 | Gap phi2 to phi1 | Period | High / low | +5 V avg | +5 V during phi1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 24.545 MHz | typ | PASS | 26.9 / 26.9 ns | 19.8 / 19.8 ns | 412.5 / 412.5 ns | 437.1 ns | 192.6 ns | 1548.2 ns | +5.00 / -10.00 V | 5.04 mA | 0.00 mA |
| 24.545 MHz | worst | PASS | 33.0 / 33.0 ns | 18.8 / 18.8 ns | 400.6 / 400.6 ns | 444.0 ns | 199.5 ns | 1548.2 ns | +5.00 / -9.90 V | 14.35 mA | 14.11 mA |
| 20 MHz | typ | PASS | 26.9 / 26.9 ns | 19.8 / 19.8 ns | 414.4 / 414.4 ns | 438.9 ns | 188.9 ns | 1550.0 ns | +5.00 / -10.00 V | 5.03 mA | 0.00 mA |
| 20 MHz | worst | PASS | 33.0 / 33.0 ns | 18.8 / 18.8 ns | 402.4 / 402.4 ns | 445.8 ns | 195.8 ns | 1550.0 ns | +5.00 / -9.90 V | 14.36 mA | 14.11 mA |

Limits: edges <= 50 ns (10-90 %), width 380-480 ns at the 90 % level (-8.5 V), gap phi1 to phi2 400-550 ns and
phi2 to phi1 >= 150 ns at the 10 % level (+3.5 V), high >= VSS - 1.5 V, low <= VSS - 13.4 V.
