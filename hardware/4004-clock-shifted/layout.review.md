# Build verification: 4004-clock-shifted / as-built

**PASS** · fingerprint `57eeeb89-d3b8b534` · 2026-12-11 21:54 UTC

24 nets, 24 verified, 0 shorts, 0 open, 0 parts unplaced, 102 wires, 2 jumpers.

## Nets

| Net | Status | Pins |
|---|---|---|
| +5V | ok | C10.1, C11.1, C14.1, C15.1, C7.1, C8.1, C9.1, J2.1, Q1.1, Q3.1, R10.1, R2.1, R9.1, U2.16, U3.10, U3.16, U3.7, U3.9, U4.14, U5.1, U5.10, U5.13, U5.14, U5.4, U6.14, Y1.8 · solder points AB1, AB10, AB13, AB14, AB15, AB18, AB21, B1, B2, B3, B6, B11, B12, B16, B18, B29, T1, V10 |
| -10V | ok | C14.2, C15.2, D1.2, D2.2, J2.2, Q2.3, Q4.3, R5.2, R6.2 |
| DOUT1 | ok | Q1.3, Q2.1, R7.1 |
| DOUT2 | ok | Q3.3, Q4.1, R8.1 |
| GN1 | ok | C12.2, D1.1, Q2.2, R5.1 |
| GN2 | ok | C13.2, D2.1, Q4.2, R6.1 |
| GND | ok | C10.2, C11.2, C7.2, C8.2, C9.2, J2.3, U2.3, U2.4, U2.5, U2.6, U2.8, U3.3, U3.4, U3.5, U3.6, U3.8, U4.11, U4.13, U4.5, U4.7, U4.9, U5.7, U6.10, U6.7, U6.9, Y1.4 · solder points F4, F22, F23, F40, F42, I10, J17, J25, L2, L8, M2, M8, M33, M34, N2, N8, O2, O8, O34, P34, Q2, Q10, W17, Y24, Y42 |
| MOD3_CLR | ok | U3.1, U6.11 |
| Net-(R3-Pad2) | ok | R3.2, U4.1 |
| Net-(R4-Pad2) | ok | R4.2, U4.3 |
| OSC | ok | U2.2, Y1.5 |
| PH1 | ok | C12.1, Q1.2, U4.2 |
| PH2 | ok | C13.1, Q3.2, U4.4 |
| PHI1_CLK | ok | J1.1, R7.2 |
| PHI1_N | ok | R3.1, R9.2, U6.3 |
| PHI2_CLK | ok | J1.2, R8.2 |
| PHI2_N | ok | R10.2, R4.1, U6.6 |
| QA | ok | U5.12, U5.5, U6.4 |
| QA_N | ok | U5.6, U6.1 |
| QB | ok | U5.9, U6.5 |
| QB_N | ok | U5.2, U5.8, U6.2 |
| S163_HI | ok | R2.2, U2.1, U2.10, U2.7, U2.9 · solder point V2 |
| TICK | ok | U3.13, U5.11, U5.3, U6.12, U6.13 · solder point M13 |
| TICK6M | ok | U2.13, U3.2 |

## Beep list

Meter on continuity, power off. Each should beep:

- [ ] hole F42 to hole Y42  (wire w1, 26 AWG black)
- [ ] U4 pin 7 to hole P34  (wire w4, 26 AWG black)
- [ ] U4 pin 5 to hole O34  (wire w5, 26 AWG black)
- [ ] U4 pin 11 to hole M34  (wire w6, 26 AWG black)
- [ ] U4 pin 9 to hole F40  (wire w7, 26 AWG black)
- [ ] U4 pin 13 to hole M34  (wire w9, 26 AWG black)
- [ ] C10 pin 2 to hole M33  (wire w10, 26 AWG black)
- [ ] U6 pin 7 to hole J25  (wire w12, 26 AWG black)
- [ ] C7 pin 2 to hole J17  (wire w14, 26 AWG black)
- [ ] C9 pin 2 to hole W17  (wire w15, 26 AWG black)
- [ ] U5 pin 7 to hole Y24  (wire w17, 26 AWG black)
- [ ] U3 pin 8 to hole Q10  (wire w20, 26 AWG black)
- [ ] C8 pin 2 to hole F4  (wire w25, 26 AWG black)
- [ ] C11 pin 2 to hole I10  (wire w26, 26 AWG black)
- [ ] U3 pin 3 to hole L8  (wire w27, 26 AWG black)
- [ ] U3 pin 4 to hole M8  (wire w28, 26 AWG black)
- [ ] U3 pin 6 to hole O8  (wire w29, 26 AWG black)
- [ ] U3 pin 5 to hole N8  (wire w30, 26 AWG black)
- [ ] U2 pin 3 to hole L2  (wire w31, 26 AWG black)
- [ ] U2 pin 4 to hole M2  (wire w32, 26 AWG black)
- [ ] U2 pin 5 to hole N2  (wire w33, 26 AWG black)
- [ ] U2 pin 6 to hole O2  (wire w34, 26 AWG black)
- [ ] U2 pin 8 to hole Q2  (wire w35, 26 AWG black)
- [ ] U6 pin 14 to hole B18  (wire w38, 26 AWG red)
- [ ] C7 pin 1 to hole B16  (wire w41, 26 AWG red)
- [ ] U3 pin 16 to hole B12  (wire w42, 26 AWG red)
- [ ] C11 pin 1 to hole B11  (wire w43, 26 AWG red)
- [ ] U2 pin 16 to hole B6  (wire w44, 26 AWG red)
- [ ] C8 pin 1 to hole B3  (wire w45, 26 AWG red)
- [ ] hole B1 to hole T1  (wire w46, 26 AWG red)
- [ ] hole T1 to hole AB1  (wire w58, 26 AWG red)
- [ ] hole V10 to hole AB10  (wire w47, 26 AWG red)
- [ ] U5 pin 1 to hole AB18  (wire w48, 26 AWG red)
- [ ] U5 pin 4 to hole AB21  (wire w49, 26 AWG red)
- [ ] C9 pin 1 to hole AB15  (wire w50, 26 AWG red)
- [ ] U5 pin 13 to U5 pin 1  (wire w52, 26 AWG red)
- [ ] U5 pin 10 to U5 pin 4  (wire w53, 26 AWG red)
- [ ] U3 pin 7 to hole T1  (wire w57, 26 AWG red)
- [ ] U3 pin 9 to R2 pin 1  (wire w59, 26 AWG red)
- [ ] R2 pin 1 to hole V10  (wire w80, 26 AWG red)
- [ ] U3 pin 10 to hole AB13  (wire w60, 26 AWG red)
- [ ] U5 pin 14 to hole AB14  (wire w62, 26 AWG red)
- [ ] U4 pin 14 to C10 pin 1  (wire w66, 26 AWG red)
- [ ] hole V2 to R2 pin 2  (wire w76, 30 AWG white)
- [ ] C9 pin 1 to R2 pin 1  (wire w81, 30 AWG red)
- [ ] U5 pin 8 to U6 pin 2  (wire w93, 30 AWG white)
- [ ] U5 pin 2 to U5 pin 8  (wire w95, 30 AWG white)
- [ ] R3 pin 1 to U6 pin 3  (wire w96, 30 AWG white)
- [ ] U5 pin 5 to U5 pin 12  (wire w104, 30 AWG white)
- [ ] U5 pin 6 to U6 pin 1  (wire w105, 30 AWG white)
- [ ] Y1 pin 8 to hole B2  (wire w131, 26 AWG red)
- [ ] U2 pin 10 to R2 pin 2  (wire w133, 30 AWG white)
- [ ] C10 pin 1 to hole B29  (wire w135, 26 AWG red)
- [ ] J2 pin 1 to hole AB21  (wire w140, 26 AWG red)
- [ ] R9 pin 1 to hole B29  (wire w152, 26 AWG red)
- [ ] R10 pin 1 to hole B29  (wire w154, 26 AWG red)
- [ ] Q1 pin 1 to C14 pin 1  (wire w155, 26 AWG red)
- [ ] Q3 pin 1 to C14 pin 1  (wire w156, 26 AWG red)
- [ ] C15 pin 1 to J2 pin 1  (wire w158, 26 AWG red)
- [ ] D1 pin 2 to D2 pin 2  (wire w159, 26 AWG green)
- [ ] R6 pin 2 to C15 pin 2  (wire w160, 26 AWG green)
- [ ] J2 pin 2 to C15 pin 2  (wire w161, 26 AWG green)
- [ ] R6 pin 2 to D2 pin 2  (wire w162, 26 AWG green)
- [ ] R5 pin 2 to D1 pin 2  (wire w163, 26 AWG green)
- [ ] Q2 pin 3 to C14 pin 2  (wire w167, 26 AWG green)
- [ ] R6 pin 2 to Q4 pin 3  (wire w170, 26 AWG green)
- [ ] C14 pin 2 to Q4 pin 3  (wire w171, 26 AWG green)
- [ ] Q3 pin 1 to U5 pin 10  (wire w172, 26 AWG red)
- [ ] D2 pin 1 to R6 pin 1  (wire w173, 30 AWG yellow)
- [ ] D1 pin 1 to R5 pin 1  (wire w174, 30 AWG yellow)
- [ ] Q4 pin 2 to R6 pin 1  (wire w175, 30 AWG yellow)
- [ ] R5 pin 1 to Q2 pin 2  (wire w176, 30 AWG yellow)
- [ ] R8 pin 2 to J1 pin 2  (wire w177, 30 AWG white)
- [ ] J1 pin 1 to R7 pin 2  (wire w178, 30 AWG white)
- [ ] R7 pin 1 to Q2 pin 1  (wire w180, 30 AWG yellow)
- [ ] R8 pin 1 to Q4 pin 1  (wire w181, 30 AWG yellow)
- [ ] Q2 pin 1 to Q1 pin 3  (wire w182, 30 AWG yellow)
- [ ] Q4 pin 1 to Q3 pin 3  (wire w183, 30 AWG yellow)
- [ ] U4 pin 2 to C12 pin 1  (wire w185, 30 AWG yellow)
- [ ] C12 pin 1 to Q1 pin 2  (wire w186, 30 AWG yellow)
- [ ] C12 pin 2 to Q2 pin 2  (wire w187, 30 AWG yellow)
- [ ] U4 pin 4 to C13 pin 1  (wire w188, 30 AWG yellow)
- [ ] Q3 pin 2 to C13 pin 1  (wire w189, 30 AWG yellow)
- [ ] Q4 pin 2 to C13 pin 2  (wire w190, 30 AWG yellow)
- [ ] Y1 pin 5 to U2 pin 2  (wire w193, 30 AWG yellow)
- [ ] U2 pin 13 to U3 pin 2  (wire w194, 30 AWG yellow)
- [ ] U2 pin 9 to U2 pin 10  (wire w196, 30 AWG white)
- [ ] U6 pin 11 to U3 pin 1  (wire w197, 30 AWG white)
- [ ] U6 pin 13 to hole M13  (wire w198, 30 AWG yellow)
- [ ] U6 pin 12 to U6 pin 13  (wire w199, 30 AWG yellow)
- [ ] U2 pin 1 to hole V2  (wire w202, 30 AWG white)
- [ ] U2 pin 7 to hole V2  (wire w203, 30 AWG white)
- [ ] U5 pin 9 to U6 pin 5  (wire w204, 30 AWG white)
- [ ] U6 pin 4 to U5 pin 12  (wire w205, 30 AWG white)
- [ ] U3 pin 13 to hole M13  (wire w206, 30 AWG yellow)
- [ ] U5 pin 11 to U3 pin 13  (wire w207, 30 AWG yellow)
- [ ] U5 pin 3 to U5 pin 11  (wire w208, 30 AWG yellow)
- [ ] U6 pin 6 to R10 pin 2  (wire w210, 30 AWG white)
- [ ] U4 pin 3 to R4 pin 2  (wire w213, 30 AWG white)
- [ ] U4 pin 1 to R3 pin 2  (wire w214, 30 AWG white)
- [ ] U6 pin 9 to hole F23  (wire w215, 26 AWG black)
- [ ] U6 pin 10 to hole F22  (wire w216, 26 AWG black)
- [ ] R9 pin 2 to R3 pin 1  (jumper j2, bare jumper)
- [ ] R4 pin 1 to R10 pin 2  (jumper j3, bare jumper)

None of these should beep:

- [ ] +5V rail to GND rail
- [ ] C7 pin 1 to +5V rail
- [ ] C7 pin 1 to GND rail
- [ ] C14 pin 2 to +5V rail
- [ ] C14 pin 2 to GND rail
- [ ] Q1 pin 3 to +5V rail
- [ ] Q1 pin 3 to GND rail
- [ ] Q3 pin 3 to +5V rail
- [ ] Q3 pin 3 to GND rail
- [ ] C12 pin 2 to +5V rail
- [ ] C12 pin 2 to GND rail
- [ ] C13 pin 2 to +5V rail
- [ ] C13 pin 2 to GND rail
- [ ] C7 pin 2 to +5V rail
- [ ] C7 pin 2 to GND rail
- [ ] U3 pin 1 to +5V rail
- [ ] U3 pin 1 to GND rail
- [ ] R3 pin 2 to +5V rail
- [ ] R3 pin 2 to GND rail
- [ ] R4 pin 2 to +5V rail
- [ ] R4 pin 2 to GND rail
- [ ] U2 pin 2 to +5V rail
- [ ] U2 pin 2 to GND rail
- [ ] C12 pin 1 to +5V rail
- [ ] C12 pin 1 to GND rail
- [ ] C13 pin 1 to +5V rail
- [ ] C13 pin 1 to GND rail
- [ ] J1 pin 1 to +5V rail
- [ ] J1 pin 1 to GND rail
- [ ] R3 pin 1 to +5V rail
- [ ] R3 pin 1 to GND rail
- [ ] J1 pin 2 to +5V rail
- [ ] J1 pin 2 to GND rail
- [ ] R4 pin 1 to +5V rail
- [ ] R4 pin 1 to GND rail
- [ ] U5 pin 5 to +5V rail
- [ ] U5 pin 5 to GND rail
- [ ] U5 pin 6 to +5V rail
- [ ] U5 pin 6 to GND rail
- [ ] U5 pin 9 to +5V rail
- [ ] U5 pin 9 to GND rail
- [ ] U5 pin 2 to +5V rail
- [ ] U5 pin 2 to GND rail
- [ ] R2 pin 2 to +5V rail
- [ ] R2 pin 2 to GND rail
- [ ] U3 pin 13 to +5V rail
- [ ] U3 pin 13 to GND rail
- [ ] U2 pin 13 to +5V rail
- [ ] U2 pin 13 to GND rail

## Cut list

| Wire | Gauge | Colour | Length | From | To |
|---|---|---|---|---|---|
| w1 | 26 | black | 54.3 mm | hole F42 | hole Y42 |
| w4 | 26 | black | 28.9 mm | U4 pin 7 | hole P34 |
| w5 | 26 | black | 21.2 mm | U4 pin 5 | hole O34 |
| w6 | 26 | black | 21.2 mm | U4 pin 11 | hole M34 |
| w7 | 26 | black | 18.7 mm | U4 pin 9 | hole F40 |
| w9 | 26 | black | 16.2 mm | U4 pin 13 | hole M34 |
| w10 | 26 | black | 8.5 mm | C10 pin 2 | hole M33 |
| w12 | 26 | black | 11.1 mm | U6 pin 7 | hole J25 |
| w14 | 26 | black | 8.5 mm | C7 pin 2 | hole J17 |
| w15 | 26 | black | 8.5 mm | C9 pin 2 | hole W17 |
| w17 | 26 | black | 8.5 mm | U5 pin 7 | hole Y24 |
| w20 | 26 | black | 8.5 mm | U3 pin 8 | hole Q10 |
| w25 | 26 | black | 11.1 mm | C8 pin 2 | hole F4 |
| w26 | 26 | black | 8.5 mm | C11 pin 2 | hole I10 |
| w27 | 26 | black | 8.5 mm | U3 pin 3 | hole L8 |
| w28 | 26 | black | 8.5 mm | U3 pin 4 | hole M8 |
| w29 | 26 | black | 8.5 mm | U3 pin 6 | hole O8 |
| w30 | 26 | black | 8.5 mm | U3 pin 5 | hole N8 |
| w31 | 26 | black | 8.5 mm | U2 pin 3 | hole L2 |
| w32 | 26 | black | 8.5 mm | U2 pin 4 | hole M2 |
| w33 | 26 | black | 8.5 mm | U2 pin 5 | hole N2 |
| w34 | 26 | black | 8.5 mm | U2 pin 6 | hole O2 |
| w35 | 26 | black | 8.5 mm | U2 pin 8 | hole Q2 |
| w38 | 26 | red | 21.2 mm | U6 pin 14 | hole B18 |
| w41 | 26 | red | 23.8 mm | C7 pin 1 | hole B16 |
| w42 | 26 | red | 26.3 mm | U3 pin 16 | hole B12 |
| w43 | 26 | red | 21.2 mm | C11 pin 1 | hole B11 |
| w44 | 26 | red | 26.3 mm | U2 pin 16 | hole B6 |
| w45 | 26 | red | 26.3 mm | C8 pin 1 | hole B3 |
| w46 | 26 | red | 51.7 mm | hole B1 | hole T1 |
| w58 | 26 | red | 26.3 mm | hole T1 | hole AB1 |
| w47 | 26 | red | 21.2 mm | hole V10 | hole AB10 |
| w48 | 26 | red | 16.2 mm | U5 pin 1 | hole AB18 |
| w49 | 26 | red | 16.2 mm | U5 pin 4 | hole AB21 |
| w50 | 26 | red | 23.8 mm | C9 pin 1 | hole AB15 |
| w52 | 26 | red | 16.2 mm | U5 pin 13 | U5 pin 1 |
| w53 | 26 | red | 16.2 mm | U5 pin 10 | U5 pin 4 |
| w57 | 26 | red | 28.7 mm | U3 pin 7 | hole T1 |
| w59 | 26 | red | 21.2 mm | U3 pin 9 | R2 pin 1 |
| w80 | 26 | red | 8.5 mm | R2 pin 1 | hole V10 |
| w60 | 26 | red | 39 mm | U3 pin 10 | hole AB13 |
| w62 | 26 | red | 33.9 mm | U5 pin 14 | hole AB14 |
| w66 | 26 | red | 11.1 mm | U4 pin 14 | C10 pin 1 |
| w76 | 30 | white | 18.7 mm | hole V2 | R2 pin 2 |
| w81 | 30 | red | 18.7 mm | C9 pin 1 | R2 pin 1 |
| w93 | 30 | white | 34.4 mm | U5 pin 8 | U6 pin 2 |
| w95 | 30 | white | 20.8 mm | U5 pin 2 | U5 pin 8 |
| w96 | 30 | white | 31.9 mm | R3 pin 1 | U6 pin 3 |
| w104 | 30 | white | 15.2 mm | U5 pin 5 | U5 pin 12 |
| w105 | 30 | white | 41.4 mm | U5 pin 6 | U6 pin 1 |
| w131 | 26 | red | 8.5 mm | Y1 pin 8 | hole B2 |
| w133 | 30 | white | 28.9 mm | U2 pin 10 | R2 pin 2 |
| w135 | 26 | red | 39 mm | C10 pin 1 | hole B29 |
| w140 | 26 | red | 21.2 mm | J2 pin 1 | hole AB21 |
| w152 | 26 | red | 21.5 mm | R9 pin 1 | hole B29 |
| w154 | 26 | red | 22.1 mm | R10 pin 1 | hole B29 |
| w155 | 26 | red | 15.2 mm | Q1 pin 1 | C14 pin 1 |
| w156 | 26 | red | 11.7 mm | Q3 pin 1 | C14 pin 1 |
| w158 | 26 | red | 8.5 mm | C15 pin 1 | J2 pin 1 |
| w159 | 26 | green | 8.5 mm | D1 pin 2 | D2 pin 2 |
| w160 | 26 | green | 8.5 mm | R6 pin 2 | C15 pin 2 |
| w161 | 26 | green | 8.5 mm | J2 pin 2 | C15 pin 2 |
| w162 | 26 | green | 8.5 mm | R6 pin 2 | D2 pin 2 |
| w163 | 26 | green | 8.5 mm | R5 pin 2 | D1 pin 2 |
| w167 | 26 | green | 13.2 mm | Q2 pin 3 | C14 pin 2 |
| w170 | 26 | green | 23 mm | R6 pin 2 | Q4 pin 3 |
| w171 | 26 | green | 13.2 mm | C14 pin 2 | Q4 pin 3 |
| w172 | 26 | red | 51.7 mm | Q3 pin 1 | U5 pin 10 |
| w173 | 30 | yellow | 11.1 mm | D2 pin 1 | R6 pin 1 |
| w174 | 30 | yellow | 11.1 mm | D1 pin 1 | R5 pin 1 |
| w175 | 30 | yellow | 16.8 mm | Q4 pin 2 | R6 pin 1 |
| w176 | 30 | yellow | 29.4 mm | R5 pin 1 | Q2 pin 2 |
| w177 | 30 | white | 11.1 mm | R8 pin 2 | J1 pin 2 |
| w178 | 30 | white | 13.6 mm | J1 pin 1 | R7 pin 2 |
| w180 | 30 | yellow | 21.2 mm | R7 pin 1 | Q2 pin 1 |
| w181 | 30 | yellow | 20.8 mm | R8 pin 1 | Q4 pin 1 |
| w182 | 30 | yellow | 19.6 mm | Q2 pin 1 | Q1 pin 3 |
| w183 | 30 | yellow | 19.6 mm | Q4 pin 1 | Q3 pin 3 |
| w185 | 30 | yellow | 13.6 mm | U4 pin 2 | C12 pin 1 |
| w186 | 30 | yellow | 18.7 mm | C12 pin 1 | Q1 pin 2 |
| w187 | 30 | yellow | 27.8 mm | C12 pin 2 | Q2 pin 2 |
| w188 | 30 | yellow | 14 mm | U4 pin 4 | C13 pin 1 |
| w189 | 30 | yellow | 16.8 mm | Q3 pin 2 | C13 pin 1 |
| w190 | 30 | yellow | 27.4 mm | Q4 pin 2 | C13 pin 2 |
| w193 | 30 | yellow | 41.6 mm | Y1 pin 5 | U2 pin 2 |
| w194 | 30 | yellow | 15.2 mm | U2 pin 13 | U3 pin 2 |
| w196 | 30 | white | 8.5 mm | U2 pin 9 | U2 pin 10 |
| w197 | 30 | white | 56.8 mm | U6 pin 11 | U3 pin 1 |
| w198 | 30 | yellow | 39 mm | U6 pin 13 | hole M13 |
| w199 | 30 | yellow | 8.5 mm | U6 pin 12 | U6 pin 13 |
| w202 | 30 | white | 44.1 mm | U2 pin 1 | hole V2 |
| w203 | 30 | white | 23.8 mm | U2 pin 7 | hole V2 |
| w204 | 30 | white | 31.5 mm | U5 pin 9 | U6 pin 5 |
| w205 | 30 | white | 31.5 mm | U6 pin 4 | U5 pin 12 |
| w206 | 30 | yellow | 8.5 mm | U3 pin 13 | hole M13 |
| w207 | 30 | yellow | 36.6 mm | U5 pin 11 | U3 pin 13 |
| w208 | 30 | yellow | 14 mm | U5 pin 3 | U5 pin 11 |
| w210 | 30 | white | 18.7 mm | U6 pin 6 | R10 pin 2 |
| w213 | 30 | white | 35.2 mm | U4 pin 3 | R4 pin 2 |
| w214 | 30 | white | 20.8 mm | U4 pin 1 | R3 pin 2 |
| w215 | 26 | black | 11.1 mm | U6 pin 9 | hole F23 |
| w216 | 26 | black | 11.1 mm | U6 pin 10 | hole F22 |
| j2 | - | bare | - | R9 pin 2 | R3 pin 1 |
| j3 | - | bare | - | R4 pin 1 | R10 pin 2 |
| t1 | 6 mm tape, back | copper | 101.6 mm | E3 | F42 |
| t3 | 6 mm tape, back | copper | 91.44 mm | Y7 | Z42 |
| t4 | 6 mm tape, back | copper | 55.88 mm | E28 | Z29 |
| t6 | 6 mm tape, back | copper | 33.02 mm | I17 | J29 |
| t7 | 6 mm tape, back | copper | 33.02 mm | V17 | W29 |
| t9 | 6 mm tape, back | copper | 33.02 mm | I10 | U11 |
| t11 | 6 mm tape, back | copper | 12.7 mm | T7 | U11 |
| t12 | 6 mm tape, back | copper | 50.8 mm | S10 | T29 |
| t15 | 6 mm tape, back | copper | 55.88 mm | E14 | Z15 |
| t16 | 6 mm tape, back | copper | 35.56 mm | M33 | Z34 |
| t17 | 6 mm tape, back | copper | 17.78 mm | O28 | P34 |
| t18 | 6 mm tape, back | copper | 20.32 mm | R1 | S8 |
| t19 | 6 mm tape, back | copper | 33.02 mm | G1 | S2 |
| t20 | 6 mm tape, back | copper | 27.94 mm | J16 | T17 |
| t25 | 6 mm tape, back | copper | 43.18 mm | E7 | U8 |
| t26 | 6 mm tape, back | copper | 73.66 mm | A1 | B29 |
| t27 | 6 mm tape, back | copper | 53.34 mm | AB1 | AC21 |

## Solder order

Copper tape and its solder fills first, then ground (straps to ground too), then the supplies (their straps too), then the signal wires; the flattest first inside each. The direct wires last, whatever net they are on, the shortest first: they are laid over the rest.

1. Tape t1 (copper tape on the back: stick it down first)
2. Tape t3 (copper tape on the back: stick it down first)
3. Tape t4 (copper tape on the back: stick it down first)
4. Tape t6 (copper tape on the back: stick it down first)
5. Tape t7 (copper tape on the back: stick it down first)
6. Tape t9 (copper tape on the back: stick it down first)
7. Tape t11 (copper tape on the back: stick it down first)
8. Tape t12 (copper tape on the back: stick it down first)
9. Tape t15 (copper tape on the back: stick it down first)
10. Tape t16 (copper tape on the back: stick it down first)
11. Tape t17 (copper tape on the back: stick it down first)
12. Tape t18 (copper tape on the back: stick it down first, then pierce it at S8 (w133))
13. Tape t19 (copper tape on the back: stick it down first, then pierce it at J2 (w202), P2 (w203))
14. Tape t20 (copper tape on the back: stick it down first)
15. Tape t25 (copper tape on the back: stick it down first, then pierce it at S8 (w133))
16. Tape t26 (copper tape on the back: stick it down first)
17. Tape t27 (copper tape on the back: stick it down first)
18. Wire w10 (ground (GND), lies flat)
19. Wire w14 (ground (GND), lies flat)
20. Wire w15 (ground (GND), lies flat)
21. Wire w17 (ground (GND), lies flat)
22. Wire w20 (ground (GND), lies flat)
23. Wire w26 (ground (GND), lies flat)
24. Wire w27 (ground (GND), lies flat)
25. Wire w28 (ground (GND), lies flat)
26. Wire w29 (ground (GND), lies flat)
27. Wire w30 (ground (GND), lies flat)
28. Wire w31 (ground (GND), lies flat)
29. Wire w32 (ground (GND), lies flat)
30. Wire w33 (ground (GND), lies flat)
31. Wire w34 (ground (GND), lies flat)
32. Wire w35 (ground (GND), lies flat)
33. Wire w12 (ground (GND), lies flat)
34. Wire w215 (ground (GND), lies flat)
35. Wire w216 (ground (GND), lies flat)
36. Wire w25 (ground (GND), lies flat)
37. Wire w9 (ground (GND), lies flat)
38. Wire w7 (ground (GND), lies flat)
39. Wire w5 (ground (GND), lies flat)
40. Wire w6 (ground (GND), lies flat)
41. Wire w4 (ground (GND), lies flat)
42. Wire w1 (ground (GND), lies flat)
43. Wire w131 (supply (+5V), lies flat)
44. Wire w80 (supply (+5V), lies flat)
45. Wire w66 (supply (+5V), lies flat)
46. Wire w48 (supply (+5V), lies flat)
47. Wire w49 (supply (+5V), lies flat)
48. Wire w52 (supply (+5V), lies flat)
49. Wire w53 (supply (+5V), lies flat)
50. Wire w38 (supply (+5V), lies flat)
51. Wire w43 (supply (+5V), lies flat)
52. Wire w47 (supply (+5V), lies flat)
53. Wire w59 (supply (+5V), lies flat)
54. Wire w41 (supply (+5V), lies flat)
55. Wire w50 (supply (+5V), lies flat)
56. Wire w42 (supply (+5V), lies flat)
57. Wire w44 (supply (+5V), lies flat)
58. Wire w58 (supply (+5V), lies flat)
59. Wire w62 (supply (+5V), lies flat)
60. Wire w135 (supply (+5V), lies flat)
61. Wire w60 (supply (+5V), lies flat)
62. Wire w172 (supply (+5V), lies flat)
63. Wire w46 (supply (+5V), lies flat)
64. Wire w45 (supply (+5V), lies over 1 level of wire: after what it crosses)
65. Jumper j2 (lies flat)
66. Wire w196 (lies flat)
67. Wire w199 (lies flat)
68. Wire w173 (lies flat)
69. Wire w174 (lies flat)
70. Wire w210 (lies flat)
71. Wire w76 (lies flat)
72. Wire w180 (lies flat)
73. Wire w203 (lies flat)
74. Wire w133 (lies flat)
75. Wire w198 (lies flat)
76. Wire w202 (lies flat)
77. Wire w197 (lies flat)
78. Wire w193 (lies over 1 level of wire: after what it crosses)
79. Jumper j3 (lies over 3 levels of wire: after what it crosses)
80. Wire w158 (direct, on supply (+5V), lies on the board)
81. Wire w159 (direct, on supply (-10V), lies on the board)
82. Wire w160 (direct, on supply (-10V), lies on the board)
83. Wire w161 (direct, on supply (-10V), lies on the board)
84. Wire w162 (direct, on supply (-10V), lies on the board)
85. Wire w163 (direct, on supply (-10V), lies on the board)
86. Wire w206 (direct, lies on the board)
87. Wire w177 (direct, lies on the board)
88. Wire w156 (direct, on supply (+5V), lies on the board)
89. Wire w167 (direct, on supply (-10V), lies on the board)
90. Wire w171 (direct, on supply (-10V), lies on the board)
91. Wire w178 (direct, lies on the board)
92. Wire w185 (direct, lies over 1 level of wire: after what it crosses)
93. Wire w188 (direct, lies over 1 level of wire: after what it crosses)
94. Wire w208 (direct, lies on the board)
95. Wire w104 (direct, lies over 1 level of wire: after what it crosses)
96. Wire w155 (direct, on supply (+5V), lies on the board)
97. Wire w194 (direct, lies on the board)
98. Wire w175 (direct, lies on the board)
99. Wire w189 (direct, lies over 1 level of wire: after what it crosses)
100. Wire w186 (direct, lies over 2 levels of wire: after what it crosses)
101. Wire w95 (direct, lies over 2 levels of wire: after what it crosses)
102. Wire w214 (direct, lies on the board)
103. Wire w140 (direct, on supply (+5V), lies on the board)
104. Wire w170 (direct, on supply (-10V), lies on the board)
105. Wire w187 (direct, lies over 2 levels of wire: after what it crosses)
106. Wire w57 (direct, on supply (+5V), lies over 1 level of wire: after what it crosses)
107. Wire w176 (direct, lies over 1 level of wire: after what it crosses)
108. Wire w204 (direct, lies over 1 level of wire: after what it crosses)
109. Wire w205 (direct, lies on the board)
110. Wire w96 (direct, lies over 2 levels of wire: after what it crosses)
111. Wire w93 (direct, lies over 2 levels of wire: after what it crosses)
112. Wire w207 (direct, lies over 1 level of wire: after what it crosses)
113. Wire w105 (direct, lies over 3 levels of wire: after what it crosses)
114. Wire w81 (direct, on supply (+5V), lies on the board)
115. Wire w182 (direct, lies on the board)
116. Wire w183 (direct, lies on the board)
117. Wire w181 (direct, lies on the board)
118. Wire w152 (direct, on supply (+5V), lies on the board)
119. Wire w154 (direct, on supply (+5V), lies on the board)
120. Wire w190 (direct, lies over 1 level of wire: after what it crosses)
121. Wire w213 (direct, lies over 1 level of wire: after what it crosses)

## Advisories

- 4 things are soldered in V11 (R2 pin 1, wire w59, wire w80, wire w81); a hole takes about three
- 4 things are soldered in AA29 (R6 pin 2, wire w160, wire w162, wire w170); a hole takes about three

## Board

42 x 30 (perfboard, 42 x 30, rails none), 1260 holes.

DINO Proto card in the schematic: not present.

The schematic has changed since this layout was made.

Blockers: none.

## Placement

`Rotation` is clockwise as seen from the front of the board. Pin 1 is the part's origin.

| Part | Value | Footprint | Pin | Hole | Rotation |
|---|---|---|---|---|---|
| C7 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | I16 | 90 |
| C8 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H5 | 180 |
| C9 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | V16 | 90 |
| C10 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | K33 | 90 |
| C11 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H11 | 180 |
| C12 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | Q36 | 180 |
| C13 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | Q39 | 0 |
| C14 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | V38 | 180 |
| C15 | 1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | AB28 | 270 |
| D1 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | 1 | AC32 | 180 |
| D2 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | 1 | AB32 | 180 |
| J1 | Clock Out | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | 1 | AD34 | 180 |
| J2 | Power In | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | 1 | AB27 | 180 |
| Q1 | TP0606N3 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | T41 | 180 |
| Q2 | BS170 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | X41 | 180 |
| Q3 | TP0606N3 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | T37 | 180 |
| Q4 | BS170 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | X37 | 180 |
| R2 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | V11 | 180 |
| R3 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | M30 | 90 |
| R4 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | N27 | 90 |
| R5 | 100k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AD33 | 180 |
| R6 | 100k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AA33 | 180 |
| R7 | 100 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AD41 | 180 |
| R8 | 100 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AC40 | 180 |
| R9 | 4.7k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | H30 | 90 |
| R10 | 4.7k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | H27 | 90 |
| U2 | 74F163APC | Package_DIP:DIP-16_W7.62mm | 1 | J3 | 0 |
| U3 | 74F163APC | Package_DIP:DIP-16_W7.62mm | 1 | J9 | 0 |
| U4 | 74HC14 | Package_DIP:DIP-14_W7.62mm | 1 | N35 | 270 |
| U5 | DM74LS74AN | Package_DIP:DIP-14_W7.62mm | 1 | X18 | 270 |
| U6 | SN74LS00N | Package_DIP:DIP-14_W7.62mm | 1 | K18 | 270 |
| Y1 | 24.545MHz | Oscillator:Oscillator_DIP-8 | 1 | F2 | 0 |

## Every pin and its hole

| Part | pin:hole (net) |
|---|---|
| C7 | 1:I16 (+5V), 2:J16 (GND) |
| C8 | 1:H5 (+5V), 2:H4 (GND) |
| C9 | 1:V16 (+5V), 2:W16 (GND) |
| C10 | 1:K33 (+5V), 2:L33 (GND) |
| C11 | 1:H11 (+5V), 2:H10 (GND) |
| C12 | 1:Q36 (PH1), 2:Q35 (/GN1) |
| C13 | 1:Q39 (PH2), 2:Q40 (/GN2) |
| C14 | 1:V38 (+5V), 2:V37 (-10V) |
| C15 | 1:AB28 (+5V), 2:AA28 (-10V) |
| D1 | 1:AC32 (/GN1), 2:AC29 (-10V) |
| D2 | 1:AB32 (/GN2), 2:AB29 (-10V) |
| J1 | 1:AD34 (/PHI1_CLK), 2:AC34 (/PHI2_CLK) |
| J2 | 1:AB27 (+5V), 2:AA27 (-10V), 3:Z27 (GND) |
| Q1 | 1:T41 (+5V), 2:T40 (PH1), 3:T39 (/DOUT1) |
| Q2 | 1:X41 (/DOUT1), 2:X40 (/GN1), 3:X39 (-10V) |
| Q3 | 1:T37 (+5V), 2:T36 (PH2), 3:T35 (/DOUT2) |
| Q4 | 1:X37 (/DOUT2), 2:X36 (/GN2), 3:X35 (-10V) |
| R2 | 1:V11 (+5V), 2:V7 (/S163_HI) |
| R3 | 1:M30 (/PHI1_N), 2:Q30 (Net-(R3-Pad2)) |
| R4 | 1:N27 (/PHI2_N), 2:R27 (Net-(R4-Pad2)) |
| R5 | 1:AD33 (/GN1), 2:AD29 (-10V) |
| R6 | 1:AA33 (/GN2), 2:AA29 (-10V) |
| R7 | 1:AD41 (/DOUT1), 2:AD37 (/PHI1_CLK) |
| R8 | 1:AC40 (/DOUT2), 2:AC36 (/PHI2_CLK) |
| R9 | 1:H30 (+5V), 2:L30 (/PHI1_N) |
| R10 | 1:H27 (+5V), 2:L27 (/PHI2_N) |
| U2 | 1:J3 (/S163_HI), 2:K3 (/OSC), 3:L3 (GND), 4:M3 (GND), 5:N3 (GND), 6:O3 (GND), 7:P3 (/S163_HI), 8:Q3 (GND), 9:Q6 (/S163_HI), 10:P6 (/S163_HI), 11:O6, 12:N6, 13:M6 (/TICK6M), 14:L6, 15:K6, 16:J6 (+5V) |
| U3 | 1:J9 (/MOD3_CLR), 2:K9 (/TICK6M), 3:L9 (GND), 4:M9 (GND), 5:N9 (GND), 6:O9 (GND), 7:P9 (+5V), 8:Q9 (GND), 9:Q12 (+5V), 10:P12 (+5V), 11:O12, 12:N12, 13:M12 (/TICK), 14:L12, 15:K12, 16:J12 (+5V) |
| U4 | 1:N35 (Net-(R3-Pad2)), 2:N36 (PH1), 3:N37 (Net-(R4-Pad2)), 4:N38 (PH2), 5:N39 (GND), 6:N40, 7:N41 (GND), 8:K41, 9:K40 (GND), 10:K39, 11:K38 (GND), 12:K37, 13:K36 (GND), 14:K35 (+5V) |
| U5 | 1:X18 (+5V), 2:X19 (/QB_N), 3:X20 (/TICK), 4:X21 (+5V), 5:X22 (/QA), 6:X23 (/QA_N), 7:X24 (GND), 8:U24 (/QB_N), 9:U23 (/QB), 10:U22 (+5V), 11:U21 (/TICK), 12:U20 (/QA), 13:U19 (+5V), 14:U18 (+5V) |
| U6 | 1:K18 (/QA_N), 2:K19 (/QB_N), 3:K20 (/PHI1_N), 4:K21 (/QA), 5:K22 (/QB), 6:K23 (/PHI2_N), 7:K24 (GND), 8:H24, 9:H23 (GND), 10:H22 (GND), 11:H21 (/MOD3_CLR), 12:H20 (/TICK), 13:H19 (/TICK), 14:H18 (+5V) |
| Y1 | 1:F2, 4:F5 (GND), 5:C5 (/OSC), 8:C2 (+5V) |

## Solder points

Bare holes where wires or jumpers end. Each is on the net its wires bring to it; one with no net is only a wire end.

| Hole | Net | Wires and jumpers ending here |
|---|---|---|
| AB1 | +5V | w58 |
| AB10 | +5V | w47 |
| AB13 | +5V | w60 |
| AB14 | +5V | w62 |
| AB15 | +5V | w50 |
| AB18 | +5V | w48 |
| AB21 | +5V | w49, w140 |
| B1 | +5V | w46 |
| B2 | +5V | w131 |
| B3 | +5V | w45 |
| B6 | +5V | w44 |
| B11 | +5V | w43 |
| B12 | +5V | w42 |
| B16 | +5V | w41 |
| B18 | +5V | w38 |
| B29 | +5V | w135, w152, w154 |
| F4 | GND | w25 |
| F22 | GND | w216 |
| F23 | GND | w215 |
| F40 | GND | w7 |
| F42 | GND | w1 |
| I10 | GND | w26 |
| J17 | GND | w14 |
| J25 | GND | w12 |
| L2 | GND | w31 |
| L8 | GND | w27 |
| M2 | GND | w32 |
| M8 | GND | w28 |
| M13 | /TICK | w198, w206 |
| M33 | GND | w10 |
| M34 | GND | w6, w9 |
| N2 | GND | w33 |
| N8 | GND | w30 |
| O2 | GND | w34 |
| O8 | GND | w29 |
| O34 | GND | w5 |
| P34 | GND | w4 |
| Q2 | GND | w35 |
| Q10 | GND | w20 |
| T1 | +5V | w46, w57, w58 |
| V2 | /S163_HI | w76, w202, w203 |
| V10 | +5V | w47, w80 |
| W17 | GND | w15 |
| Y24 | GND | w17 |
| Y42 | GND | w1 |

## Copper tape

A strip of copper stuck on one face. It is joined to whatever is soldered into a hole under it, and to a tape it overlaps on the same face; it is on the net soldered to it. Lay it before the parts. Where a wire goes through the board under it, the tape is pierced: the wire passes through and is not on the tape.

| Id | Face | Width | Length | Corner holes | Net | Holes under it | Cut out around | Pierced at |
|---|---|---|---|---|---|---|---|---|
| t1 | back | 6 mm | 101.6 mm | E42 to F3 | GND | 80 |  |  |
| t3 | back | 6 mm | 91.44 mm | Y7 to Z42 | GND | 72 |  |  |
| t4 | back | 6 mm | 55.88 mm | E28 to Z29 | GND | 44 |  |  |
| t6 | back | 6 mm | 33.02 mm | I29 to J17 | GND | 26 |  |  |
| t7 | back | 6 mm | 33.02 mm | V29 to W17 | GND | 26 |  |  |
| t9 | back | 6 mm | 33.02 mm | I10 to U11 | GND | 26 |  |  |
| t11 | back | 6 mm | 12.7 mm | T7 to U11 | GND | 10 |  |  |
| t12 | back | 6 mm | 50.8 mm | S29 to T10 | GND | 40 |  |  |
| t15 | back | 6 mm | 55.88 mm | E14 to Z15 | GND | 44 |  |  |
| t16 | back | 6 mm | 35.56 mm | M33 to Z34 | GND | 28 |  |  |
| t17 | back | 6 mm | 17.78 mm | O34 to P28 | GND | 14 |  |  |
| t18 | back | 6 mm | 20.32 mm | R8 to S1 | GND | 16 |  | S8 (w133) |
| t19 | back | 6 mm | 33.02 mm | S1 to G2 | GND | 26 |  | J2 (w202), P2 (w203) |
| t20 | back | 6 mm | 27.94 mm | T16 to J17 | GND | 22 |  |  |
| t25 | back | 6 mm | 43.18 mm | U7 to E8 | GND | 34 |  | S8 (w133) |
| t26 | back | 6 mm | 73.66 mm | A1 to B29 | +5V | 58 |  |  |
| t27 | back | 6 mm | 53.34 mm | AB1 to AC21 | +5V | 42 |  |  |

## Wires and jumpers

A wire is soldered at its first and last hole only; points between are where it bends or passes through the board. A direct wire is laid straight from one to the other, at any angle, over what is between them. A pin of a chip is wired on the back: its socket covers the hole on the front.

| Id | Kind | From | To | Via |
|---|---|---|---|---|
| w1 | black 26 AWG | F42 (back) | Y42 (back) |  |
| w4 | black 26 AWG | N41 (back) | P34 (back) | P41 |
| w5 | black 26 AWG | N39 (back) | O34 (back) | O39 |
| w6 | black 26 AWG | K38 (back) | M34 (back) | M38 |
| w7 | black 26 AWG | K40 (back) | F40 (back) |  |
| w9 | black 26 AWG | K36 (back) | M34 (back) | L36 > 86.36,30.48 |
| w10 | black 26 AWG | L33 (back) | M33 (back) |  |
| w12 | black 26 AWG | K24 (back) | J25 (back) | K25 |
| w14 | black 26 AWG | J16 (back) | J17 (back) |  |
| w15 | black 26 AWG | W16 (back) | W17 (back) |  |
| w17 | black 26 AWG | X24 (back) | Y24 (back) |  |
| w20 | black 26 AWG | Q9 (back) | Q10 (back) |  |
| w25 | black 26 AWG | H4 (back) | F4 (back) |  |
| w26 | black 26 AWG | H10 (back) | I10 (back) |  |
| w27 | black 26 AWG | L9 (back) | L8 (back) |  |
| w28 | black 26 AWG | M9 (back) | M8 (back) |  |
| w29 | black 26 AWG | O9 (back) | O8 (back) |  |
| w30 | black 26 AWG | N9 (back) | N8 (back) |  |
| w31 | black 26 AWG | L3 (back) | L2 (back) |  |
| w32 | black 26 AWG | M3 (back) | M2 (back) |  |
| w33 | black 26 AWG | N3 (back) | N2 (back) |  |
| w34 | black 26 AWG | O3 (back) | O2 (back) |  |
| w35 | black 26 AWG | Q3 (back) | Q2 (back) |  |
| w38 | red 26 AWG | H18 (back) | B18 (back) |  |
| w41 | red 26 AWG | I16 (back) | B16 (back) |  |
| w42 | red 26 AWG | J12 (back) | B12 (back) |  |
| w43 | red 26 AWG | H11 (back) | B11 (back) |  |
| w44 | red 26 AWG | J6 (back) | B6 (back) |  |
| w45 | red 26 AWG | H5 (back) | B3 (back) | G5 > G3 |
| w46 | red 26 AWG | B1 (back) | T1 (back) |  |
| w58 | red 26 AWG | T1 (back) | AB1 (back) |  |
| w47 | red 26 AWG | V10 (back) | AB10 (back) |  |
| w48 | red 26 AWG | X18 (back) | AB18 (back) |  |
| w49 | red 26 AWG | X21 (back) | AB21 (back) |  |
| w50 | red 26 AWG | V16 (back) | AB15 (back) | V15 |
| w52 | red 26 AWG | U19 (back) | X18 (back) | W19 > 45.72,58.42 |
| w53 | red 26 AWG | U22 (back) | X21 (back) | V22 > 53.34,55.88 |
| w57 | red 26 AWG, direct | P9 (back) | T1 (back) |  |
| w59 | red 26 AWG | Q12 (back) | V11 (back) | V12 |
| w80 | red 26 AWG | V11 (back) | V10 (back) |  |
| w60 | red 26 AWG | P12 (back) | AB13 (back) | P13 |
| w62 | red 26 AWG | U18 (back) | AB14 (back) | U14 |
| w66 | red 26 AWG | K35 (back) | K33 (back) |  |
| w76 | white 30 AWG | V2 (front) | V7 (front) |  |
| w81 | red 30 AWG, direct | V16 (front) | V11 (front) |  |
| w93 | white 30 AWG, direct | U24 (back) | K19 (back) |  |
| w95 | white 30 AWG, direct | X19 (back) | U24 (back) |  |
| w96 | white 30 AWG, direct | M30 (back) | K20 (back) |  |
| w104 | white 30 AWG, direct | X22 (back) | U20 (back) |  |
| w105 | white 30 AWG, direct | X23 (back) | K18 (back) |  |
| w131 | red 26 AWG | C2 (back) | B2 (back) |  |
| w133 | white 30 AWG | P6 (back) | V7 (front) | 20.32,40.64 > S8 > S8 > 17.78,48.26 |
| w135 | red 26 AWG | K33 (back) | B29 (back) | B33 |
| w140 | red 26 AWG, direct | AB27 (back) | AB21 (back) |  |
| w152 | red 26 AWG, direct | H30 (front) | B29 (front) |  |
| w154 | red 26 AWG, direct | H27 (front) | B29 (front) |  |
| w155 | red 26 AWG, direct | T41 (back) | V38 (back) |  |
| w156 | red 26 AWG, direct | T37 (back) | V38 (back) |  |
| w158 | red 26 AWG, direct | AB28 (back) | AB27 (back) |  |
| w159 | green 26 AWG, direct | AC29 (back) | AB29 (back) |  |
| w160 | green 26 AWG, direct | AA29 (back) | AA28 (back) |  |
| w161 | green 26 AWG, direct | AA27 (back) | AA28 (back) |  |
| w162 | green 26 AWG, direct | AA29 (back) | AB29 (back) |  |
| w163 | green 26 AWG, direct | AD29 (back) | AC29 (back) |  |
| w167 | green 26 AWG, direct | X39 (back) | V37 (back) |  |
| w170 | green 26 AWG, direct | AA29 (back) | X35 (back) |  |
| w171 | green 26 AWG, direct | V37 (back) | X35 (back) |  |
| w172 | red 26 AWG | T37 (back) | U22 (back) | S37 > 55.88,48.26 |
| w173 | yellow 30 AWG | AB32 (front) | AA33 (front) | 83.82,71.12 |
| w174 | yellow 30 AWG | AC32 (front) | AD33 (front) | 83.82,73.66 |
| w175 | yellow 30 AWG, direct | X36 (back) | AA33 (back) |  |
| w176 | yellow 30 AWG, direct | AD33 (back) | X40 (back) |  |
| w177 | white 30 AWG, direct | AC36 (back) | AC34 (back) |  |
| w178 | white 30 AWG, direct | AD34 (back) | AD37 (back) |  |
| w180 | yellow 30 AWG | AD41 (front) | X41 (front) |  |
| w181 | yellow 30 AWG, direct | AC40 (front) | X37 (front) |  |
| w182 | yellow 30 AWG, direct | X41 (front) | T39 (front) | 104.975,59.125 > 98.225,53.355 |
| w183 | yellow 30 AWG, direct | X37 (front) | T35 (front) | 94.815,59.125 > 92.795,57.555 > 88.065,53.355 |
| w185 | yellow 30 AWG, direct | N36 (back) | Q36 (back) |  |
| w186 | yellow 30 AWG, direct | Q36 (back) | T40 (back) |  |
| w187 | yellow 30 AWG, direct | Q35 (back) | X40 (back) |  |
| w188 | yellow 30 AWG, direct | N38 (back) | Q39 (back) |  |
| w189 | yellow 30 AWG, direct | T36 (back) | Q39 (back) |  |
| w190 | yellow 30 AWG, direct | X36 (front) | Q40 (front) | 92.795,54.205 > 94.815,53.355 > 101.085,44.855 |
| w193 | yellow 30 AWG | C5 (back) | K3 (back) | C7 > K7 |
| w194 | yellow 30 AWG, direct | M6 (back) | K9 (back) |  |
| w196 | white 30 AWG | Q6 (back) | P6 (back) |  |
| w197 | white 30 AWG | H21 (back) | J9 (back) | G21 > G21 > E21 > E9 > I9 > I9 |
| w198 | yellow 30 AWG | H19 (back) | M13 (front) | G19 > G19 > G13 |
| w199 | yellow 30 AWG | H20 (back) | H19 (back) |  |
| w202 | white 30 AWG | J3 (back) | V2 (front) | J2 > J2 > J1 > V1 |
| w203 | white 30 AWG | P3 (back) | V2 (front) | P2 > P2 |
| w204 | white 30 AWG, direct | U23 (back) | K22 (back) |  |
| w205 | white 30 AWG, direct | K21 (back) | U20 (back) |  |
| w206 | yellow 30 AWG, direct | M12 (back) | M13 (back) |  |
| w207 | yellow 30 AWG, direct | U21 (back) | M12 (back) |  |
| w208 | yellow 30 AWG, direct | X20 (back) | U21 (back) |  |
| w210 | white 30 AWG | K23 (back) | L27 (front) | L23 > L23 |
| w213 | white 30 AWG, direct | N37 (back) | R27 (front) | O37 > O37 > 77.935,44.405 |
| w214 | white 30 AWG, direct | N35 (back) | Q30 (back) |  |
| w215 | black 26 AWG | H23 (back) | F23 (back) |  |
| w216 | black 26 AWG | H22 (back) | F22 (back) |  |
| j2 | bare jumper | L30 (back) | M30 (back) | |
| j3 | bare jumper | N27 (back) | L27 (back) | |

## Wire length per net

Longest single wire first. Long wires on strobes, clocks and resets are worth a look.

| Net | Wires | Total mm | Longest mm |
|---|---|---|---|
| /MOD3_CLR | w197 | 56.8 | 56.8 |
| GND | w1, w4, w5, w6, w7, w9, w10, w12, w14, w15, w17, w20, w25, w26, w27, w28, w29, w30, w31, w32, w33, w34, w35, w215, w216 | 332.9 | 54.3 |
| +5V | w38, w41, w42, w43, w44, w45, w46, w58, w47, w48, w49, w50, w52, w53, w57, w59, w80, w60, w62, w66, w81, w131, w135, w140, w152, w154, w155, w156, w158, w172 | 693.6 | 51.7 |
| /S163_HI | w76, w133, w196, w202, w203 | 124 | 44.1 |
| /OSC | w193 | 41.6 | 41.6 |
| /QA_N | w105 | 41.4 | 41.4 |
| /TICK | w198, w199, w206, w207, w208 | 106.7 | 39 |
| Net-(R4-Pad2) | w213 | 35.2 | 35.2 |
| /QB_N | w93, w95 | 55.2 | 34.4 |
| /PHI1_N | w96 | 31.9 | 31.9 |
| /QA | w104, w205 | 46.7 | 31.5 |
| /QB | w204 | 31.5 | 31.5 |
| /GN1 | w174, w176, w187 | 68.3 | 29.4 |
| /GN2 | w173, w175, w190 | 55.3 | 27.4 |
| -10V | w159, w160, w161, w162, w163, w167, w170, w171 | 92.1 | 23 |
| /DOUT1 | w180, w182 | 40.8 | 21.2 |
| /DOUT2 | w181, w183 | 40.4 | 20.8 |
| Net-(R3-Pad2) | w214 | 20.8 | 20.8 |
| PH1 | w185, w186 | 32.3 | 18.7 |
| /PHI2_N | w210 | 18.7 | 18.7 |
| PH2 | w188, w189 | 30.8 | 16.8 |
| /TICK6M | w194 | 15.2 | 15.2 |
| /PHI1_CLK | w178 | 13.6 | 13.6 |
| /PHI2_CLK | w177 | 11.1 | 11.1 |

## Footprint warnings

None.

## What this report does not check

- Solder bridges, shunts and links on the board (on the DINO Proto card: JP1, JP2, JP3): they are set by hand and are not in the layout.
- Whether a wire that lies flat along rows passes under or over a part's body. (A direct wire is laid round the parts, and a check warns of one that runs through a part.)
- Whether the circuit is right, its timing, or anything analog (wire length, routing beside a clock, decoupling).

`layout.json` sha256: `ae600d36f6880b720e3cec1451286baf1f4bbccac600eb2086e4b57a355826f6`
