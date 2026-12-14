# FET sources on a wire, 24.545 MHz can, worst corner, 70 pF of chips per phase

| Wire on | Length | L (Grover, 26 AWG) | Fall ns | Rise ns | Width at 90 % ns | Gap phi2 to phi1 ns | Max V | Min V | Result |
|---|---|---|---|---|---|---|---|---|---|
| BS170 only | 0 mm | 0 nH | 32.4 | 18.3 | 401.3 | 199.9 | +5.02 | -9.90 | PASS |
| BS170 only | 10 mm | 8 nH | 32.4 | 18.5 | 400.6 | 200.3 | +5.02 | -9.90 | PASS |
| BS170 only | 20 mm | 18 nH | 32.5 | 18.6 | 399.8 | 201.0 | +5.02 | -9.90 | PASS |
| BS170 only | 35 mm | 36 nH | 32.6 | 18.6 | 398.8 | 201.8 | +5.02 | -9.90 | PASS |
| BS170 only | 42 mm | 44 nH | 32.6 | 18.6 | 398.5 | 202.2 | +5.02 | -9.90 | PASS |
| BS170 and TP0606 | 0 mm | 0 nH | 32.4 | 18.3 | 401.3 | 199.9 | +5.02 | -9.90 | PASS |
| BS170 and TP0606 | 10 mm | 8 nH | 32.4 | 17.6 | 401.7 | 200.1 | +5.04 | -9.90 | PASS |
| BS170 and TP0606 | 20 mm | 18 nH | 32.5 | 17.0 | 402.0 | 200.4 | +5.08 | -9.90 | PASS |
| BS170 and TP0606 | 35 mm | 36 nH | 32.6 | 16.1 | 402.1 | 201.0 | +5.12 | -9.90 | PASS |
| BS170 and TP0606 | 42 mm | 44 nH | 32.6 | 15.4 | 402.2 | 201.7 | +5.13 | -9.91 | PASS |

Max / min V: highest and lowest the clock node reaches over the period (overshoot above +5 V, below -10 V).
