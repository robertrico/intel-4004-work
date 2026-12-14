# TP0606 + BS170 stage into the full calculator clock load

Chips per phase: 4004 + 4289 + 2 x 4002 = 44 pF typ, 70 pF max (1977 Intel Data Catalog pp. 8-21, 8-81, 8-87). RD 100 ohm, 10 nF + 1N4148 + 100k gate drive.
Times in ns, measured at the chip node, one steady-state period after 40 us.

## Datasheet load, no wiring

| Can | Corner | Chips | Stray | Fall max | Rise max | Width at 90 % phi1 / phi2 | Gap phi1 to phi2 | Gap phi2 to phi1 | Period | High / low | +5 V avg mA | Result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24.545 MHz | typ | 44 pF (typ) | 0 | 21.1 | 14.8 | 418.2 / 418.2 | 442.3 | 197.9 | 1548.2 | +5.00 / -10.00 | 4.47 | PASS |
| 24.545 MHz | typ | 70 pF (max) | 0 | 26.3 | 19.5 | 413.0 / 413.0 | 437.5 | 193.1 | 1548.2 | +5.00 / -10.00 | 4.93 | PASS |
| 24.545 MHz | worst | 44 pF (typ) | 0 | 27.1 | 13.3 | 407.1 / 407.1 | 448.8 | 204.4 | 1548.2 | +5.00 / -9.90 | 13.80 | PASS |
| 24.545 MHz | worst | 70 pF (max) | 0 | 32.4 | 18.3 | 401.3 / 401.3 | 444.3 | 199.9 | 1548.2 | +5.00 / -9.90 | 14.24 | PASS |
| 20 MHz | typ | 44 pF (typ) | 0 | 21.1 | 14.8 | 420.0 / 420.0 | 444.2 | 194.2 | 1550.0 | +5.00 / -10.00 | 4.47 | PASS |
| 20 MHz | typ | 70 pF (max) | 0 | 26.3 | 19.5 | 414.8 / 414.8 | 439.4 | 189.4 | 1550.0 | +5.00 / -10.00 | 4.92 | PASS |
| 20 MHz | worst | 44 pF (typ) | 0 | 27.1 | 13.3 | 409.0 / 409.0 | 450.6 | 200.7 | 1550.0 | +5.00 / -9.90 | 13.82 | PASS |
| 20 MHz | worst | 70 pF (max) | 0 | 32.4 | 18.3 | 403.1 / 403.1 | 446.2 | 196.2 | 1550.0 | +5.00 / -9.90 | 14.26 | PASS |

## Margin: stray capacitance added to ground on top of the 70 pF chip maximum, worst corner

| Can | Corner | Chips | Stray | Fall max | Rise max | Width at 90 % phi1 / phi2 | Gap phi1 to phi2 | Gap phi2 to phi1 | Period | High / low | +5 V avg mA | Result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24.545 MHz | worst | 70 pF | 0 pF | 32.4 | 18.3 | 401.3 / 401.3 | 444.3 | 199.9 | 1548.2 | +5.00 / -9.90 | 14.24 | PASS |
| 24.545 MHz | worst | 70 pF | 25 pF | 37.8 | 23.4 | 395.5 / 395.5 | 439.6 | 195.2 | 1548.2 | +5.00 / -9.90 | 14.68 | PASS |
| 24.545 MHz | worst | 70 pF | 50 pF | 43.3 | 28.7 | 389.6 / 389.6 | 434.7 | 190.3 | 1548.2 | +5.00 / -9.90 | 15.14 | PASS |
| 24.545 MHz | worst | 70 pF | 100 pF | 54.6 | 39.5 | 377.5 / 377.5 | 424.7 | 180.2 | 1548.2 | +5.00 / -9.90 | 16.05 | FAIL: fall1 54.6 ns; fall2 54.6 ns; w1 378 ns; w2 378 ns |
| 24.545 MHz | worst | 70 pF | 150 pF | 66.1 | 50.6 | 365.3 / 365.3 | 414.3 | 169.9 | 1548.2 | +5.00 / -9.89 | 16.98 | FAIL: fall1 66.1 ns; rise1 50.6 ns; fall2 66.1 ns; rise2 50.6 ns; w1 365 ns; w2 365 ns |
| 24.545 MHz | worst | 70 pF | 200 pF | 77.7 | 61.8 | 353.0 / 353.0 | 403.9 | 159.4 | 1548.2 | +5.00 / -9.89 | 17.93 | FAIL: fall1 77.7 ns; rise1 61.8 ns; fall2 77.7 ns; rise2 61.8 ns; w1 353 ns; w2 353 ns |
| 24.545 MHz | worst | 70 pF | 300 pF | 101.1 | 84.4 | 328.2 / 328.2 | 382.6 | 138.2 | 1548.2 | +4.99 / -9.87 | 19.81 | FAIL: fall1 101.1 ns; rise1 84.4 ns; fall2 101.1 ns; rise2 84.4 ns; w1 328 ns; w2 328 ns; gap1 383 ns; gap2 138 ns |
| 24.545 MHz | worst | 70 pF | 400 pF | 124.7 | 107.1 | 303.5 / 303.5 | 361.1 | 116.7 | 1548.2 | +4.96 / -9.84 | 21.70 | FAIL: fall1 124.7 ns; rise1 107.1 ns; fall2 124.7 ns; rise2 107.1 ns; w1 303 ns; w2 303 ns; gap1 361 ns; gap2 117 ns |
| 24.545 MHz | worst | 70 pF | 600 pF | 172.3 | 152.5 | 253.7 / 253.7 | 317.8 | 73.3 | 1548.2 | +4.89 / -9.74 | 25.46 | FAIL: fall1 172.3 ns; rise1 152.5 ns; fall2 172.3 ns; rise2 152.5 ns; w1 254 ns; w2 254 ns; gap1 318 ns; gap2 73 ns |
| 20 MHz | worst | 70 pF | 0 pF | 32.4 | 18.3 | 403.1 / 403.1 | 446.2 | 196.2 | 1550.0 | +5.00 / -9.90 | 14.26 | PASS |
| 20 MHz | worst | 70 pF | 25 pF | 37.8 | 23.4 | 397.3 / 397.3 | 441.5 | 191.5 | 1550.0 | +5.00 / -9.90 | 14.70 | PASS |
| 20 MHz | worst | 70 pF | 50 pF | 43.3 | 28.7 | 391.4 / 391.4 | 436.6 | 186.6 | 1550.0 | +5.00 / -9.90 | 15.15 | PASS |
| 20 MHz | worst | 70 pF | 100 pF | 54.6 | 39.5 | 379.3 / 379.3 | 426.5 | 176.5 | 1550.0 | +5.00 / -9.90 | 16.07 | FAIL: fall1 54.6 ns; fall2 54.6 ns; w1 379 ns; w2 379 ns |
| 20 MHz | worst | 70 pF | 150 pF | 66.1 | 50.6 | 367.1 / 367.1 | 416.2 | 166.2 | 1550.0 | +5.00 / -9.89 | 17.00 | FAIL: fall1 66.1 ns; rise1 50.6 ns; fall2 66.1 ns; rise2 50.6 ns; w1 367 ns; w2 367 ns |
| 20 MHz | worst | 70 pF | 200 pF | 77.7 | 61.8 | 354.8 / 354.8 | 405.7 | 155.7 | 1550.0 | +5.00 / -9.89 | 17.94 | FAIL: fall1 77.7 ns; rise1 61.8 ns; fall2 77.7 ns; rise2 61.8 ns; w1 355 ns; w2 355 ns |
| 20 MHz | worst | 70 pF | 300 pF | 101.1 | 84.4 | 330.1 / 330.1 | 384.4 | 134.5 | 1550.0 | +4.99 / -9.87 | 19.82 | FAIL: fall1 101.1 ns; rise1 84.4 ns; fall2 101.1 ns; rise2 84.4 ns; w1 330 ns; w2 330 ns; gap1 384 ns; gap2 134 ns |
| 20 MHz | worst | 70 pF | 400 pF | 124.7 | 107.1 | 305.3 / 305.3 | 362.9 | 113.0 | 1550.0 | +4.96 / -9.84 | 21.71 | FAIL: fall1 124.7 ns; rise1 107.1 ns; fall2 124.7 ns; rise2 107.1 ns; w1 305 ns; w2 305 ns; gap1 363 ns; gap2 113 ns |
| 20 MHz | worst | 70 pF | 600 pF | 172.3 | 152.5 | 255.6 / 255.6 | 319.6 | 69.6 | 1550.0 | +4.89 / -9.74 | 25.46 | FAIL: fall1 172.3 ns; rise1 152.5 ns; fall2 172.3 ns; rise2 152.5 ns; w1 256 ns; w2 256 ns; gap1 320 ns; gap2 70 ns |

24.545 MHz: passes up to 50 pF added; first failure at 100 pF (fall1 54.6 ns; fall2 54.6 ns; w1 378 ns; w2 378 ns).

20 MHz: passes up to 50 pF added; first failure at 100 pF (fall1 54.6 ns; fall2 54.6 ns; w1 379 ns; w2 379 ns).

Limits: edges <= 50 ns (10-90 %), width 380-480 ns at the 90 % level (-8.5 V), gap phi1 to phi2
400-550 ns and phi2 to phi1 >= 150 ns at the 10 % level (+3.5 V), high >= VSS - 1.5 V, low <= VSS - 13.4 V.
