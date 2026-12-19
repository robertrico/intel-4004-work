# Drive fix: PLD pin fitted to the bench, then pull-ups and a 74AC04

Bench target (probe load): PLD plateau ~3.2 V / settled ~3.75 V, BS170 gate plateau ~3.0 V over source, fall 80 ns, PLD -> -8.5 V 126 ns, width at -8.5 V 321-327 ns.

## Fit, 15 pF probe load

| Case | PLD pin plateau / settled | BS170 Vgs on plateau | Fall ns | Rise ns | PLD -> -8.5 V ns | Width at -8.5 V ns | Gaps ns | PLD pin min V | Result |
|---|---|---|---|---|---|---|---|---|---|
| RUP 250, BS170 VTO 2.5 | 3.31 / 3.79 V | 3.27 V | 48.6 | 7.5 | 81 | 364 | 476 / 232 | -0.24 | FAIL: w1 364 ns; w2 363 ns |
| RUP 300, BS170 VTO 2.5 | 3.21 / 3.79 V | 3.16 V | 52.6 | 7.5 | 89 | 356 | 480 / 236 | -0.24 | FAIL: fall1 52.6 ns; fall2 53.9 ns; w1 356 ns; w2 355 ns |
| RUP 350, BS170 VTO 2.5 | 3.12 / 3.78 V | 3.08 V | 56.7 | 7.5 | 95 | 348 | 484 / 241 | -0.24 | FAIL: fall1 56.7 ns; fall2 58.0 ns; w1 348 ns; w2 346 ns |
| RUP 400, BS170 VTO 2.5 | 2.99 / 3.78 V | 2.95 V | 60.7 | 7.5 | 103 | 339 | 489 / 245 | -0.24 | FAIL: fall1 60.7 ns; fall2 62.2 ns; w1 339 ns; w2 338 ns |
| RUP 450, BS170 VTO 2.5 | 2.94 / 3.78 V | 2.90 V | 65.0 | 7.5 | 108 | 331 | 493 / 249 | -0.24 | FAIL: fall1 65.0 ns; fall2 66.3 ns; w1 331 ns; w2 329 ns |
| RUP 250, BS170 VTO 2.6 | 3.33 / 3.79 V | 3.29 V | 54.2 | 7.3 | 89 | 357 | 478 / 235 | -0.25 | FAIL: fall1 54.2 ns; fall2 55.5 ns; w1 357 ns; w2 355 ns |
| RUP 300, BS170 VTO 2.6 | 3.22 / 3.79 V | 3.18 V | 58.6 | 7.3 | 98 | 348 | 483 / 239 | -0.25 | FAIL: fall1 58.6 ns; fall2 60.1 ns; w1 348 ns; w2 346 ns |
| RUP 350, BS170 VTO 2.6 | 3.13 / 3.78 V | 3.09 V | 62.9 | 7.3 | 104 | 339 | 488 / 244 | -0.25 | FAIL: fall1 62.9 ns; fall2 64.7 ns; w1 339 ns; w2 336 ns |
| RUP 400, BS170 VTO 2.6 | 3.00 / 3.78 V | 2.96 V | 67.3 | 7.3 | 113 | 330 | 492 / 248 | -0.25 | FAIL: fall1 67.3 ns; fall2 69.3 ns; w1 330 ns; w2 327 ns |
| RUP 450, BS170 VTO 2.6 | 2.94 / 3.78 V | 2.91 V | 71.8 | 7.3 | 118 | 321 | 497 / 253 | -0.25 | FAIL: fall1 71.8 ns; fall2 73.8 ns; w1 321 ns; w2 318 ns |
| RUP 250, BS170 VTO 2.7 | 3.35 / 3.79 V | 3.31 V | 61.0 | 7.1 | 99 | 347 | 481 / 237 | -0.26 | FAIL: fall1 61.0 ns; fall2 62.7 ns; w1 347 ns; w2 345 ns |
| RUP 300, BS170 VTO 2.7 | 3.23 / 3.79 V | 3.19 V | 65.8 | 7.1 | 108 | 337 | 486 / 242 | -0.26 | FAIL: fall1 65.8 ns; fall2 67.8 ns; w1 337 ns; w2 335 ns |
| RUP 350, BS170 VTO 2.7 | 3.14 / 3.78 V | 3.11 V | 70.7 | 7.1 | 115 | 328 | 491 / 247 | -0.26 | FAIL: fall1 70.7 ns; fall2 72.9 ns; w1 328 ns; w2 325 ns |
| RUP 400, BS170 VTO 2.7 | 3.00 / 3.78 V | 2.97 V | 75.5 | 7.1 | 124 | 318 | 496 / 252 | -0.26 | FAIL: fall1 75.5 ns; fall2 77.9 ns; w1 318 ns; w2 315 ns |
| RUP 450, BS170 VTO 2.7 | 2.95 / 3.78 V | 2.91 V | 80.3 | 7.1 | 131 | 308 | 501 / 257 | -0.26 | FAIL: fall1 80.3 ns; fall2 82.9 ns; w1 308 ns; w2 305 ns |
| RUP 250, BS170 VTO 2.8 | 3.36 / 3.79 V | 3.32 V | 69.3 | 6.9 | 110 | 336 | 484 / 241 | -0.26 | FAIL: fall1 69.3 ns; fall2 71.5 ns; w1 336 ns; w2 333 ns |
| RUP 300, BS170 VTO 2.8 | 3.24 / 3.79 V | 3.20 V | 74.8 | 6.9 | 120 | 325 | 490 / 246 | -0.26 | FAIL: fall1 74.8 ns; fall2 77.3 ns; w1 325 ns; w2 322 ns |
| RUP 350, BS170 VTO 2.8 | 3.15 / 3.78 V | 3.11 V | 80.2 | 6.9 | 128 | 315 | 495 / 251 | -0.26 | FAIL: fall1 80.2 ns; fall2 83.1 ns; w1 315 ns; w2 311 ns |
| RUP 400, BS170 VTO 2.8 | 3.00 / 3.78 V | 2.97 V | 85.6 | 6.9 | 138 | 304 | 500 / 256 | -0.26 | FAIL: fall1 85.6 ns; fall2 88.7 ns; w1 304 ns; w2 300 ns |
| RUP 450, BS170 VTO 2.8 | 2.95 / 3.77 V | 2.91 V | 91.0 | 6.9 | 145 | 294 | 505 / 261 | -0.26 | FAIL: fall1 91.0 ns; fall2 94.3 ns; w1 294 ns; w2 290 ns |
| RUP 250, BS170 VTO 2.9 | 3.37 / 3.79 V | 3.33 V | 79.9 | 6.7 | 124 | 322 | 488 / 244 | -0.27 | FAIL: fall1 79.9 ns; fall2 82.8 ns; w1 322 ns; w2 318 ns |
| RUP 300, BS170 VTO 2.9 | 3.24 / 3.79 V | 3.20 V | 86.2 | 6.7 | 135 | 310 | 494 / 250 | -0.27 | FAIL: fall1 86.2 ns; fall2 89.4 ns; w1 310 ns; w2 306 ns |
| RUP 350, BS170 VTO 2.9 | 3.15 / 3.78 V | 3.11 V | 92.3 | 6.7 | 145 | 298 | 499 / 255 | -0.27 | FAIL: fall1 92.3 ns; fall2 95.9 ns; w1 298 ns; w2 294 ns |
| RUP 400, BS170 VTO 2.9 | 3.00 / 3.78 V | 2.97 V | 98.4 | 6.7 | 156 | 287 | 505 / 261 | -0.27 | FAIL: fall1 98.4 ns; fall2 102.3 ns; w1 287 ns; w2 282 ns |
| RUP 450, BS170 VTO 2.9 | 2.95 / 3.77 V | 2.91 V | 104.5 | 6.7 | 163 | 275 | 510 / 266 | -0.27 | FAIL: fall1 104.5 ns; fall2 108.6 ns; w1 275 ns; w2 270 ns |

Best fit: RUP 350 ohm, BS170 VTO 2.8 V.

## Fixes with the fitted PLD, 70 pF per phase

| Case | PLD pin plateau / settled | BS170 Vgs on plateau | Fall ns | Rise ns | PLD -> -8.5 V ns | Width at -8.5 V ns | Gaps ns | PLD pin min V | Result |
|---|---|---|---|---|---|---|---|---|---|
| As built (fitted) | 3.14 / 3.78 V | 3.10 V | 104.3 | 16.7 | 162 | 284 | 492 / 248 | -0.16 | FAIL: fall1 104.3 ns; fall2 108.8 ns; w1 284 ns; w2 278 ns |
| Pull-up 1k to +5 V | 3.60 / 4.10 V | 3.41 V | 77.9 | 17.0 | 124 | 326 | 476 / 232 | -0.01 | FAIL: fall1 77.9 ns; fall2 80.3 ns; w1 326 ns; w2 322 ns |
| Pull-up 680 to +5 V | 3.76 / 4.20 V | 3.50 V | 72.8 | 17.1 | 116 | 334 | 472 / 228 | +0.06 | FAIL: fall1 72.8 ns; fall2 74.7 ns; w1 334 ns; w2 331 ns |
| Pull-up 470 to +5 V | 3.93 / 4.30 V | 3.59 V | 68.7 | 17.3 | 108 | 342 | 468 / 225 | +0.16 | FAIL: fall1 68.7 ns; fall2 70.1 ns; w1 342 ns; w2 340 ns |
| Pull-up 330 to +5 V | 4.10 / 4.41 V | 3.64 V | 66.4 | 17.4 | 104 | 347 | 465 / 222 | +0.28 | FAIL: fall1 66.4 ns; fall2 67.5 ns; w1 347 ns; w2 345 ns |
| 74AC04 (5 V, 15 ohm) | 4.86 / 4.95 V | 4.74 V | 27.6 | 17.1 | 45 | 409 | 442 / 198 | -0.13 | PASS |
| Logic-level FET for the BS170 (VTO 1.0), PLD drive as built | 2.69 / 3.78 V | 2.64 V | 31.7 | 18.5 | 50 | 397 | 449 / 205 | -0.17 | PASS |
| 74AC04 and logic-level FET | 4.87 / 4.95 V | 4.77 V | 18.6 | 19.9 | 27 | 428 | 429 / 185 | -0.12 | PASS |

Pull-up current when the PLD output is low: 5 V / R (1k 5 mA, 680 7.4 mA, 470 10.6 mA, 330 15 mA); the ATF22V10C is rated 16 mA at VOL 0.5 V.
