# Build verification: 4004-clock-shifted / as-built

**FAIL** · fingerprint `3ab15229-e21e7503` · 2026-12-11 19:51 UTC

26 nets, 13 verified, 1 shorts, 12 open, 1 parts unplaced, 81 wires, 0 jumpers.

## Blockers

- C4 is not placed on the card
- Nets "+5V" and "-10V" and "GN1" and "GND" and "PH2" are joined (C10.2, C11.2, C13.1, C14.1, C14.2, C15.2, C7.2, C8.2, C9.2, J2.3, R5.1, R5.2, U2.3, U2.4, U2.5, U2.6, U2.8, U3.3, U3.4, U3.5, U3.6, U3.8, U4.11, U4.13, U4.5, U4.7, U4.9, U5.7, U6.7, Y1.4)
- Net "+5V" is not connected: C10.1 + C11.1 + C7.1 + C8.1 + C9.1 + J2.1 + Q1.1 + Q3.1 + R2.1 + U2.16 + U3.10 + U3.16 + U3.7 + U3.9 + U4.14 + U5.1 + U5.10 + U5.13 + U5.14 + U5.4 + U6.14 + Y1.8  |  C14.1  |  C15.1  |  R9.1  |  R10.1
- Net "-10V" is not connected: C14.2 + C15.2 + R5.2  |  J2.2 + Q2.3 + Q4.3  |  R6.2
- Net "DOUT1" is not connected: Q1.3 + Q2.1  |  R7.1
- Net "DOUT2" is not connected: Q3.3 + Q4.1  |  R8.1
- Net "GN1" is not connected: C12.2  |  Q2.2  |  R5.1
- Net "GN2" is not connected: C13.2  |  Q4.2  |  R6.1
- Net "PH1" is not connected: C12.1  |  Q1.2 + U4.2
- Net "PH2" is not connected: C13.1  |  Q3.2 + U4.4
- Net "PHI1_CLK" is not connected: J1.1  |  R7.2
- Net "PHI1_N" is not connected: R3.1 + U6.3  |  R9.2
- Net "PHI2_CLK" is not connected: J1.2  |  R8.2
- Net "PHI2_N" is not connected: R4.1 + U6.6  |  R10.2
- Wires w132 and w45 lie over each other along column 5; a row takes two 30 AWG wires, or one 26 AWG (a 26 AWG is in the way)
- Wires w133 and w57 lie over each other along row P; a row takes two 30 AWG wires, or one 26 AWG (a 26 AWG is in the way)
- Wire w70 cannot be soldered to U2 pin 13 (M6) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w70 cannot be soldered to U3 pin 2 (K9) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w77 cannot be soldered to U2 pin 9 (Q6) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w79 cannot be soldered to U3 pin 9 (Q12) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w82 cannot be soldered to U6 pin 11 (H21) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w82 cannot be soldered to U3 pin 1 (J9) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w83 cannot be soldered to U6 pin 12 (H20) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w83 cannot be soldered to U6 pin 13 (H19) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w85 cannot be soldered to U6 pin 9 (H23) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w85 cannot be soldered to U6 pin 10 (H22) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w86 cannot be soldered to U6 pin 9 (H23) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w89 cannot be soldered to U2 pin 1 (J3) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w90 cannot be soldered to U2 pin 7 (P3) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w91 cannot be soldered to U6 pin 5 (K22) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w91 cannot be soldered to U5 pin 9 (U23) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w92 cannot be soldered to U5 pin 12 (U20) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w92 cannot be soldered to U6 pin 4 (K21) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w109 cannot be soldered to U3 pin 13 (M12) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w112 cannot be soldered to U5 pin 11 (U21) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w113 cannot be soldered to U6 pin 13 (H19) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w114 cannot be soldered to U5 pin 3 (X20) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w127 cannot be soldered to U6 pin 6 (K23) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w129 cannot be soldered to U4 pin 3 (N37) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w130 cannot be soldered to U4 pin 1 (N35) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin

## Nets

| Net | Status | Pins |
|---|---|---|
| +5V | short with -10V, GN1, GND, PH2 | C10.1, C11.1, C14.1, C15.1, C7.1, C8.1, C9.1, J2.1, Q1.1, Q3.1, R10.1, R2.1, R9.1, U2.16, U3.10, U3.16, U3.7, U3.9, U4.14, U5.1, U5.10, U5.13, U5.14, U5.4, U6.14, Y1.8 · solder points AB1, AB10, AB13, AB14, AB15, AB18, AB21, B1, B2, B3, B6, B11, B12, B16, B18, B29, F4, F40, F42, I10, J17, J25, L2, L8, M2, M8, M33, M34, N2, N8, O2, O8, O34, P34, Q2, Q10, T1, V10, W17, Y24, Y42 |
| -10V | short with +5V, GN1, GND, PH2 | C14.2, C15.2, J2.2, Q2.3, Q4.3, R5.2, R6.2 · solder points F4, F40, F42, I10, J17, J25, L2, L8, M2, M8, M33, M34, N2, N8, O2, O8, O34, P34, Q2, Q10, W17, Y24, Y42 |
| DOUT1 | open | Q1.3, Q2.1, R7.1 |
| DOUT2 | open | Q3.3, Q4.1, R8.1 |
| GN1 | short with +5V, -10V, GND, PH2 | C12.2, Q2.2, R5.1 · solder points F4, F40, F42, I10, J17, J25, L2, L8, M2, M8, M33, M34, N2, N8, O2, O8, O34, P34, Q2, Q10, W17, Y24, Y42 |
| GN2 | open | C13.2, Q4.2, R6.1 |
| GND | short with +5V, -10V, GN1, PH2 | C10.2, C11.2, C7.2, C8.2, C9.2, J2.3, U2.3, U2.4, U2.5, U2.6, U2.8, U3.3, U3.4, U3.5, U3.6, U3.8, U4.11, U4.13, U4.5, U4.7, U4.9, U5.7, U6.7, Y1.4 · solder points F4, F40, F42, I10, J17, J25, L2, L8, M2, M8, M33, M34, N2, N8, O2, O8, O34, P34, Q2, Q10, W17, Y24, Y42 |
| MOD3_CLR | ok | U3.1, U6.11 |
| Net-(R3-Pad2) | ok | R3.2, U4.1 |
| Net-(R4-Pad2) | ok | R4.2, U4.3 |
| OSC | ok | U2.2, Y1.5 |
| PH1 | open | C12.1, Q1.2, U4.2 |
| PH2 | short with +5V, -10V, GN1, GND | C13.1, Q3.2, U4.4 · solder points F4, F40, F42, I10, J17, J25, L2, L8, M2, M8, M33, M34, N2, N8, O2, O8, O34, P34, Q2, Q10, W17, Y24, Y42 |
| PHI1_CLK | open | J1.1, R7.2 |
| PHI1_N | open | R3.1, R9.2, U6.3 |
| PHI2_CLK | open | J1.2, R8.2 |
| PHI2_N | open | R10.2, R4.1, U6.6 |
| QA | ok | U5.12, U5.5, U6.4 |
| QA_N | ok | U5.6, U6.1 |
| QB | ok | U5.9, U6.5 |
| QB_N | ok | U5.2, U5.8, U6.2 |
| RESET_INV | ok | U6.8 |
| RUN_5V | ok | U6.10, U6.9 · solder point D23 |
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
- [ ] U2 pin 13 to U3 pin 2  (wire w70, 30 AWG yellow)
- [ ] hole V2 to R2 pin 2  (wire w76, 30 AWG white)
- [ ] U2 pin 9 to R2 pin 2  (wire w77, 30 AWG white)
- [ ] R2 pin 1 to U3 pin 9  (wire w79, 30 AWG red)
- [ ] C9 pin 1 to R2 pin 1  (wire w81, 30 AWG red)
- [ ] U6 pin 11 to U3 pin 1  (wire w82, 30 AWG yellow)
- [ ] U6 pin 12 to U6 pin 13  (wire w83, 30 AWG yellow)
- [ ] U6 pin 9 to U6 pin 10  (wire w85, 30 AWG red)
- [ ] U6 pin 9 to hole D23  (wire w86, 30 AWG red)
- [ ] U2 pin 1 to hole V2  (wire w89, 30 AWG white)
- [ ] U2 pin 7 to hole V2  (wire w90, 30 AWG white)
- [ ] U6 pin 5 to U5 pin 9  (wire w91, 30 AWG white)
- [ ] U5 pin 12 to U6 pin 4  (wire w92, 30 AWG white)
- [ ] U5 pin 8 to U6 pin 2  (wire w93, 30 AWG white)
- [ ] U5 pin 2 to U5 pin 8  (wire w95, 30 AWG white)
- [ ] R3 pin 1 to U6 pin 3  (wire w96, 30 AWG white)
- [ ] U5 pin 5 to U5 pin 12  (wire w104, 30 AWG white)
- [ ] U5 pin 6 to U6 pin 1  (wire w105, 30 AWG white)
- [ ] U3 pin 13 to hole M13  (wire w109, 30 AWG yellow)
- [ ] U5 pin 11 to hole M13  (wire w112, 30 AWG yellow)
- [ ] hole M13 to U6 pin 13  (wire w113, 30 AWG yellow)
- [ ] U5 pin 3 to hole M13  (wire w114, 30 AWG yellow)
- [ ] U6 pin 6 to R4 pin 1  (wire w127, 30 AWG white)
- [ ] R4 pin 2 to U4 pin 3  (wire w129, 30 AWG white)
- [ ] R3 pin 2 to U4 pin 1  (wire w130, 30 AWG white)
- [ ] Y1 pin 8 to hole B2  (wire w131, 26 AWG red)
- [ ] Y1 pin 5 to U2 pin 2  (wire w132, 30 AWG yellow)
- [ ] U2 pin 10 to R2 pin 2  (wire w133, 30 AWG white)
- [ ] C10 pin 1 to hole B29  (wire w135, 26 AWG red)
- [ ] Q2 pin 3 to Q4 pin 3  (wire w137, 26 AWG green)
- [ ] Q4 pin 3 to J2 pin 2  (wire w138, 26 AWG green)
- [ ] J2 pin 1 to hole AB21  (wire w140, 26 AWG red)
- [ ] Q1 pin 1 to Q3 pin 1  (wire w141, 26 AWG red)
- [ ] Q3 pin 1 to J2 pin 1  (wire w143, 26 AWG red)
- [ ] Q2 pin 1 to Q1 pin 3  (wire w145, 30 AWG yellow)
- [ ] Q3 pin 3 to Q4 pin 1  (wire w146, 30 AWG yellow)
- [ ] Q1 pin 2 to U4 pin 2  (wire w148, 30 AWG yellow)
- [ ] Q3 pin 2 to U4 pin 4  (wire w149, 30 AWG yellow)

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
- [ ] U6 pin 8 to +5V rail
- [ ] U6 pin 8 to GND rail
- [ ] U6 pin 9 to +5V rail
- [ ] U6 pin 9 to GND rail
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
| w57 | 26 | red | 36.5 mm | U3 pin 7 | hole T1 |
| w59 | 26 | red | 21.2 mm | U3 pin 9 | R2 pin 1 |
| w80 | 26 | red | 8.5 mm | R2 pin 1 | hole V10 |
| w60 | 26 | red | 39 mm | U3 pin 10 | hole AB13 |
| w62 | 26 | red | 33.9 mm | U5 pin 14 | hole AB14 |
| w66 | 26 | red | 11.1 mm | U4 pin 14 | C10 pin 1 |
| w70 | 30 | yellow | 15.2 mm | U2 pin 13 | U3 pin 2 |
| w76 | 30 | white | 18.7 mm | hole V2 | R2 pin 2 |
| w77 | 30 | white | 21.2 mm | U2 pin 9 | R2 pin 2 |
| w79 | 30 | red | 19.8 mm | R2 pin 1 | U3 pin 9 |
| w81 | 30 | red | 18.7 mm | C9 pin 1 | R2 pin 1 |
| w82 | 30 | yellow | 51.7 mm | U6 pin 11 | U3 pin 1 |
| w83 | 30 | yellow | 8.5 mm | U6 pin 12 | U6 pin 13 |
| w85 | 30 | red | 8.5 mm | U6 pin 9 | U6 pin 10 |
| w86 | 30 | red | 16.2 mm | U6 pin 9 | hole D23 |
| w89 | 30 | white | 44.1 mm | U2 pin 1 | hole V2 |
| w90 | 30 | white | 23.8 mm | U2 pin 7 | hole V2 |
| w91 | 30 | white | 31.5 mm | U6 pin 5 | U5 pin 9 |
| w92 | 30 | white | 31.5 mm | U5 pin 12 | U6 pin 4 |
| w93 | 30 | white | 34.4 mm | U5 pin 8 | U6 pin 2 |
| w95 | 30 | white | 20.8 mm | U5 pin 2 | U5 pin 8 |
| w96 | 30 | white | 31.9 mm | R3 pin 1 | U6 pin 3 |
| w104 | 30 | white | 15.2 mm | U5 pin 5 | U5 pin 12 |
| w105 | 30 | white | 41.4 mm | U5 pin 6 | U6 pin 1 |
| w109 | 30 | yellow | 8.5 mm | U3 pin 13 | hole M13 |
| w112 | 30 | yellow | 34.7 mm | U5 pin 11 | hole M13 |
| w113 | 30 | yellow | 39 mm | hole M13 | U6 pin 13 |
| w114 | 30 | yellow | 56.8 mm | U5 pin 3 | hole M13 |
| w127 | 30 | white | 18.7 mm | U6 pin 6 | R4 pin 1 |
| w129 | 30 | white | 33.8 mm | R4 pin 2 | U4 pin 3 |
| w130 | 30 | white | 20.8 mm | R3 pin 2 | U4 pin 1 |
| w131 | 26 | red | 8.5 mm | Y1 pin 8 | hole B2 |
| w132 | 30 | yellow | 31.4 mm | Y1 pin 5 | U2 pin 2 |
| w133 | 30 | white | 28.9 mm | U2 pin 10 | R2 pin 2 |
| w135 | 26 | red | 39 mm | C10 pin 1 | hole B29 |
| w137 | 26 | green | 11.1 mm | Q2 pin 3 | Q4 pin 3 |
| w138 | 26 | green | 16.8 mm | Q4 pin 3 | J2 pin 2 |
| w140 | 26 | red | 21.2 mm | J2 pin 1 | hole AB21 |
| w141 | 26 | red | 11.1 mm | Q1 pin 1 | Q3 pin 1 |
| w143 | 26 | red | 40.5 mm | Q3 pin 1 | J2 pin 1 |
| w145 | 30 | yellow | 21.2 mm | Q2 pin 1 | Q1 pin 3 |
| w146 | 30 | yellow | 21.2 mm | Q3 pin 3 | Q4 pin 1 |
| w148 | 30 | yellow | 27.7 mm | Q1 pin 2 | U4 pin 2 |
| w149 | 30 | yellow | 31.5 mm | Q3 pin 2 | U4 pin 4 |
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
13. Tape t19 (copper tape on the back: stick it down first)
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
34. Wire w25 (ground (GND), lies flat)
35. Wire w9 (ground (GND), lies flat)
36. Wire w7 (ground (GND), lies flat)
37. Wire w5 (ground (GND), lies flat)
38. Wire w6 (ground (GND), lies flat)
39. Wire w4 (ground (GND), lies flat)
40. Wire w1 (ground (GND), lies flat)
41. Wire w131 (supply (+5V), lies flat)
42. Wire w80 (supply (+5V), lies flat)
43. Wire w66 (supply (+5V), lies flat)
44. Wire w48 (supply (+5V), lies flat)
45. Wire w49 (supply (+5V), lies flat)
46. Wire w52 (supply (+5V), lies flat)
47. Wire w53 (supply (+5V), lies flat)
48. Wire w38 (supply (+5V), lies flat)
49. Wire w43 (supply (+5V), lies flat)
50. Wire w47 (supply (+5V), lies flat)
51. Wire w59 (supply (+5V), lies flat)
52. Wire w41 (supply (+5V), lies flat)
53. Wire w50 (supply (+5V), lies flat)
54. Wire w42 (supply (+5V), lies flat)
55. Wire w44 (supply (+5V), lies flat)
56. Wire w58 (supply (+5V), lies flat)
57. Wire w62 (supply (+5V), lies flat)
58. Wire w57 (supply (+5V), lies flat)
59. Wire w135 (supply (+5V), lies flat)
60. Wire w60 (supply (+5V), lies flat)
61. Wire w46 (supply (+5V), lies flat)
62. Wire w45 (supply (+5V), lies over 1 level of wire: after what it crosses)
63. Wire w109 (lies flat)
64. Wire w83 (lies flat)
65. Wire w85 (lies flat)
66. Wire w86 (lies flat)
67. Wire w76 (lies flat)
68. Wire w90 (lies flat)
69. Wire w113 (lies flat)
70. Wire w89 (lies flat)
71. Wire w82 (lies flat)
72. Wire w114 (lies flat)
73. Wire w77 (lies over 1 level of wire: after what it crosses)
74. Wire w133 (lies over 1 level of wire: after what it crosses)
75. Wire w132 (lies over 2 levels of wire: after what it crosses)
76. Wire w137 (direct, on supply (-10V), lies on the board)
77. Wire w141 (direct, on supply (+5V), lies on the board)
78. Wire w104 (direct, lies over 1 level of wire: after what it crosses)
79. Wire w138 (direct, on supply (-10V), lies on the board)
80. Wire w95 (direct, lies over 2 levels of wire: after what it crosses)
81. Wire w140 (direct, on supply (+5V), lies on the board)
82. Wire w145 (direct, lies on the board)
83. Wire w146 (direct, lies on the board)
84. Wire w148 (direct, lies over 1 level of wire: after what it crosses)
85. Wire w149 (direct, lies over 2 levels of wire: after what it crosses)
86. Wire w96 (direct, lies on the board)
87. Wire w93 (direct, lies on the board)
88. Wire w143 (direct, on supply (+5V), lies on the board)
89. Wire w105 (direct, lies over 3 levels of wire: after what it crosses)
90. Wire w70 (direct, lies on the board)
91. Wire w81 (direct, on supply (+5V), lies on the board)
92. Wire w127 (direct, lies on the board)
93. Wire w79 (direct, on supply (+5V), lies on the board)
94. Wire w130 (direct, lies on the board)
95. Wire w91 (direct, lies on the board)
96. Wire w92 (direct, lies on the board)
97. Wire w129 (direct, lies on the board)
98. Wire w112 (direct, lies over 1 level of wire: after what it crosses)

## Advisories

- 5 things are soldered in V11 (R2 pin 1, wire w59, wire w80, wire w79, wire w81); a hole takes about three
- 4 things are soldered in V7 (R2 pin 2, wire w76, wire w77, wire w133); a hole takes about three
- 4 things are soldered in M13 (wire w109, wire w112, wire w113, wire w114); a hole takes about three
- Wire w86 ends in an empty hole (D23)

## Board

42 x 30 (perfboard, 42 x 30, rails none), 1260 holes.

DINO Proto card in the schematic: not present.

The schematic has changed since this layout was made.

## Placement

`Rotation` is clockwise as seen from the front of the board. Pin 1 is the part's origin.

| Part | Value | Footprint | Pin | Hole | Rotation |
|---|---|---|---|---|---|
| C7 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | I16 | 90 |
| C8 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H5 | 180 |
| C9 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | V16 | 90 |
| C10 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | K33 | 90 |
| C11 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H11 | 180 |
| C12 | 1nF C0G | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm | 1 | S39 | 0 |
| C13 | 1nF C0G | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm | 1 | R33 | 0 |
| C14 | 0.1uF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm | 1 | W26 | 0 |
| C15 | 1uF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm | 1 | U26 | 0 |
| J1 | Clock Out | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | 1 | AD35 | 90 |
| J2 | Power In | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | 1 | AB27 | 180 |
| Q1 | TP0606N3 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | V40 | 180 |
| Q2 | BS170 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | V32 | 180 |
| Q3 | TP0606N3 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | X40 | 180 |
| Q4 | BS170 | Package_TO_SOT_THT:TO-92_Inline_Wide | 1 | X32 | 180 |
| R2 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | V11 | 180 |
| R3 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | M30 | 90 |
| R4 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | N27 | 90 |
| R5 | 100k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | Z35 | 0 |
| R6 | 100k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AB35 | 0 |
| R7 | 100 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AD17 | 0 |
| R8 | 100 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AD22 | 0 |
| R9 | 4.7k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | T31 | 0 |
| R10 | 4.7k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | AD38 | 0 |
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
| C12 | 1:S39 (PH1), 2:S41 (/GN1) |
| C13 | 1:R33 (PH2), 2:R35 (/GN2) |
| C14 | 1:W26 (+5V), 2:W28 (-10V) |
| C15 | 1:U26 (+5V), 2:U28 (-10V) |
| J1 | 1:AD35 (/PHI1_CLK), 2:AD34 (/PHI2_CLK) |
| J2 | 1:AB27 (+5V), 2:AA27 (-10V), 3:Z27 (GND) |
| Q1 | 1:V40 (+5V), 2:V39 (PH1), 3:V38 (/DOUT1) |
| Q2 | 1:V32 (/DOUT1), 2:V31 (/GN1), 3:V30 (-10V) |
| Q3 | 1:X40 (+5V), 2:X39 (PH2), 3:X38 (/DOUT2) |
| Q4 | 1:X32 (/DOUT2), 2:X31 (/GN2), 3:X30 (-10V) |
| R2 | 1:V11 (+5V), 2:V7 (/S163_HI) |
| R3 | 1:M30 (/PHI1_N), 2:Q30 (Net-(R3-Pad2)) |
| R4 | 1:N27 (/PHI2_N), 2:R27 (Net-(R4-Pad2)) |
| R5 | 1:Z35 (/GN1), 2:Z39 (-10V) |
| R6 | 1:AB35 (/GN2), 2:AB39 (-10V) |
| R7 | 1:AD17 (/DOUT1), 2:AD21 (/PHI1_CLK) |
| R8 | 1:AD22 (/DOUT2), 2:AD26 (/PHI2_CLK) |
| R9 | 1:T31 (+5V), 2:T35 (/PHI1_N) |
| R10 | 1:AD38 (+5V), 2:AD42 (/PHI2_N) |
| U2 | 1:J3 (/S163_HI), 2:K3 (/OSC), 3:L3 (GND), 4:M3 (GND), 5:N3 (GND), 6:O3 (GND), 7:P3 (/S163_HI), 8:Q3 (GND), 9:Q6 (/S163_HI), 10:P6 (/S163_HI), 11:O6, 12:N6, 13:M6 (/TICK6M), 14:L6, 15:K6, 16:J6 (+5V) |
| U3 | 1:J9 (/MOD3_CLR), 2:K9 (/TICK6M), 3:L9 (GND), 4:M9 (GND), 5:N9 (GND), 6:O9 (GND), 7:P9 (+5V), 8:Q9 (GND), 9:Q12 (+5V), 10:P12 (+5V), 11:O12, 12:N12, 13:M12 (/TICK), 14:L12, 15:K12, 16:J12 (+5V) |
| U4 | 1:N35 (Net-(R3-Pad2)), 2:N36 (PH1), 3:N37 (Net-(R4-Pad2)), 4:N38 (PH2), 5:N39 (GND), 6:N40, 7:N41 (GND), 8:K41, 9:K40 (GND), 10:K39, 11:K38 (GND), 12:K37, 13:K36 (GND), 14:K35 (+5V) |
| U5 | 1:X18 (+5V), 2:X19 (/QB_N), 3:X20 (/TICK), 4:X21 (+5V), 5:X22 (/QA), 6:X23 (/QA_N), 7:X24 (GND), 8:U24 (/QB_N), 9:U23 (/QB), 10:U22 (+5V), 11:U21 (/TICK), 12:U20 (/QA), 13:U19 (+5V), 14:U18 (+5V) |
| U6 | 1:K18 (/QA_N), 2:K19 (/QB_N), 3:K20 (/PHI1_N), 4:K21 (/QA), 5:K22 (/QB), 6:K23 (/PHI2_N), 7:K24 (GND), 8:H24 (RESET_INV), 9:H23 (RUN_5V), 10:H22 (RUN_5V), 11:H21 (/MOD3_CLR), 12:H20 (/TICK), 13:H19 (/TICK), 14:H18 (+5V) |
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
| B29 | +5V | w135 |
| D23 | RUN_5V | w86 |
| F4 | +5V + -10V + /GN1 + GND + PH2 | w25 |
| F40 | +5V + -10V + /GN1 + GND + PH2 | w7 |
| F42 | +5V + -10V + /GN1 + GND + PH2 | w1 |
| I10 | +5V + -10V + /GN1 + GND + PH2 | w26 |
| J17 | +5V + -10V + /GN1 + GND + PH2 | w14 |
| J25 | +5V + -10V + /GN1 + GND + PH2 | w12 |
| L2 | +5V + -10V + /GN1 + GND + PH2 | w31 |
| L8 | +5V + -10V + /GN1 + GND + PH2 | w27 |
| M2 | +5V + -10V + /GN1 + GND + PH2 | w32 |
| M8 | +5V + -10V + /GN1 + GND + PH2 | w28 |
| M13 | /TICK | w109, w112, w113, w114 |
| M33 | +5V + -10V + /GN1 + GND + PH2 | w10 |
| M34 | +5V + -10V + /GN1 + GND + PH2 | w6, w9 |
| N2 | +5V + -10V + /GN1 + GND + PH2 | w33 |
| N8 | +5V + -10V + /GN1 + GND + PH2 | w30 |
| O2 | +5V + -10V + /GN1 + GND + PH2 | w34 |
| O8 | +5V + -10V + /GN1 + GND + PH2 | w29 |
| O34 | +5V + -10V + /GN1 + GND + PH2 | w5 |
| P34 | +5V + -10V + /GN1 + GND + PH2 | w4 |
| Q2 | +5V + -10V + /GN1 + GND + PH2 | w35 |
| Q10 | +5V + -10V + /GN1 + GND + PH2 | w20 |
| T1 | +5V | w46, w57, w58 |
| V2 | /S163_HI | w76, w89, w90 |
| V10 | +5V | w47, w80 |
| W17 | +5V + -10V + /GN1 + GND + PH2 | w15 |
| Y24 | +5V + -10V + /GN1 + GND + PH2 | w17 |
| Y42 | +5V + -10V + /GN1 + GND + PH2 | w1 |

## Copper tape

A strip of copper stuck on one face. It is joined to whatever is soldered into a hole under it, and to a tape it overlaps on the same face; it is on the net soldered to it. Lay it before the parts. Where a wire goes through the board under it, the tape is pierced: the wire passes through and is not on the tape.

| Id | Face | Width | Length | Corner holes | Net | Holes under it | Cut out around | Pierced at |
|---|---|---|---|---|---|---|---|---|
| t1 | back | 6 mm | 101.6 mm | E42 to F3 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 80 |  |  |
| t3 | back | 6 mm | 91.44 mm | Y7 to Z42 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 72 |  |  |
| t4 | back | 6 mm | 55.88 mm | E28 to Z29 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 44 |  |  |
| t6 | back | 6 mm | 33.02 mm | I29 to J17 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 26 |  |  |
| t7 | back | 6 mm | 33.02 mm | V29 to W17 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 26 |  |  |
| t9 | back | 6 mm | 33.02 mm | I10 to U11 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 26 |  |  |
| t11 | back | 6 mm | 12.7 mm | T7 to U11 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 10 |  |  |
| t12 | back | 6 mm | 50.8 mm | S29 to T10 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 40 |  |  |
| t15 | back | 6 mm | 55.88 mm | E14 to Z15 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 44 |  |  |
| t16 | back | 6 mm | 35.56 mm | M33 to Z34 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 28 |  |  |
| t17 | back | 6 mm | 17.78 mm | O34 to P28 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 14 |  |  |
| t18 | back | 6 mm | 20.32 mm | R8 to S1 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 16 |  | S8 (w133) |
| t19 | back | 6 mm | 33.02 mm | S1 to G2 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 26 |  |  |
| t20 | back | 6 mm | 27.94 mm | T16 to J17 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 22 |  |  |
| t25 | back | 6 mm | 43.18 mm | U7 to E8 | SHORT: +5V + -10V + /GN1 + GND + PH2 | 34 |  | S8 (w133) |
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
| w57 | red 26 AWG | P9 (back) | T1 (back) | P7 > T7 |
| w59 | red 26 AWG | Q12 (back) | V11 (back) | V12 |
| w80 | red 26 AWG | V11 (back) | V10 (back) |  |
| w60 | red 26 AWG | P12 (back) | AB13 (back) | P13 |
| w62 | red 26 AWG | U18 (back) | AB14 (back) | U14 |
| w66 | red 26 AWG | K35 (back) | K33 (back) |  |
| w70 | yellow 30 AWG, direct | M6 (front) | K9 (front) |  |
| w76 | white 30 AWG | V2 (front) | V7 (front) |  |
| w77 | white 30 AWG | Q6 (front) | V7 (front) | U6 > V6 |
| w79 | red 30 AWG, direct | V11 (front) | Q12 (front) | 31.705,44.605 |
| w81 | red 30 AWG, direct | V16 (front) | V11 (front) |  |
| w82 | yellow 30 AWG | H21 (front) | J9 (front) | 53.34,15.24 > 22.86,15.24 |
| w83 | yellow 30 AWG | H20 (front) | H19 (front) |  |
| w85 | red 30 AWG | H23 (front) | H22 (front) |  |
| w86 | red 30 AWG | H23 (front) | D23 (front) |  |
| w89 | white 30 AWG | J3 (front) | V2 (front) | 2.54,25.4 > V1 |
| w90 | white 30 AWG | P3 (front) | V2 (front) | 5.08,40.64 |
| w91 | white 30 AWG, direct | K22 (front) | U23 (front) |  |
| w92 | white 30 AWG, direct | U20 (front) | K21 (front) |  |
| w93 | white 30 AWG, direct | U24 (back) | K19 (back) |  |
| w95 | white 30 AWG, direct | X19 (back) | U24 (back) |  |
| w96 | white 30 AWG, direct | M30 (back) | K20 (back) |  |
| w104 | white 30 AWG, direct | X22 (back) | U20 (back) |  |
| w105 | white 30 AWG, direct | X23 (back) | K18 (back) |  |
| w109 | yellow 30 AWG | M12 (front) | M13 (front) |  |
| w112 | yellow 30 AWG, direct | U21 (front) | M13 (front) |  |
| w113 | yellow 30 AWG | M13 (front) | H19 (front) | G13 > G19 |
| w114 | yellow 30 AWG | X20 (front) | M13 (front) | Y20 > Y17 > M17 |
| w127 | white 30 AWG, direct | K23 (front) | N27 (front) |  |
| w129 | white 30 AWG, direct | R27 (front) | N37 (front) | 77.935,44.405 |
| w130 | white 30 AWG, direct | Q30 (front) | N35 (front) | 87.475,36.785 |
| w131 | red 26 AWG | C2 (back) | B2 (back) |  |
| w132 | yellow 30 AWG | C5 (back) | K3 (back) | K5 |
| w133 | white 30 AWG | P6 (back) | V7 (front) | 20.32,40.64 > S8 > S8 > 17.78,48.26 |
| w135 | red 26 AWG | K33 (back) | B29 (back) | B33 |
| w137 | green 26 AWG, direct | V30 (back) | X30 (back) |  |
| w138 | green 26 AWG, direct | X30 (back) | AA27 (back) |  |
| w140 | red 26 AWG, direct | AB27 (back) | AB21 (back) |  |
| w141 | red 26 AWG, direct | V40 (back) | X40 (back) |  |
| w143 | red 26 AWG, direct | X40 (back) | AB27 (back) |  |
| w145 | yellow 30 AWG, direct | V32 (back) | V38 (back) |  |
| w146 | yellow 30 AWG, direct | X38 (back) | X32 (back) |  |
| w148 | yellow 30 AWG, direct | V39 (back) | N36 (back) |  |
| w149 | yellow 30 AWG, direct | X39 (back) | N38 (back) |  |

## Wire length per net

Longest single wire first. Long wires on strobes, clocks and resets are worth a look.

| Net | Wires | Total mm | Longest mm |
|---|---|---|---|
| /TICK | w83, w109, w112, w113, w114 | 147.6 | 56.8 |
| GND | w1, w4, w5, w6, w7, w9, w10, w12, w14, w15, w17, w20, w25, w26, w27, w28, w29, w30, w31, w32, w33, w34, w35 | 310.7 | 54.3 |
| +5V | w38, w41, w42, w43, w44, w45, w46, w58, w47, w48, w49, w50, w52, w53, w57, w59, w80, w60, w62, w66, w79, w81, w131, w135, w140, w141, w143 | 642.1 | 51.7 |
| /MOD3_CLR | w82 | 51.7 | 51.7 |
| /S163_HI | w76, w77, w89, w90, w133 | 136.7 | 44.1 |
| /QA_N | w105 | 41.4 | 41.4 |
| /QB_N | w93, w95 | 55.2 | 34.4 |
| Net-(R4-Pad2) | w129 | 33.8 | 33.8 |
| /PHI1_N | w96 | 31.9 | 31.9 |
| /QB | w91 | 31.5 | 31.5 |
| /QA | w92, w104 | 46.7 | 31.5 |
| PH2 | w149 | 31.5 | 31.5 |
| /OSC | w132 | 31.4 | 31.4 |
| PH1 | w148 | 27.7 | 27.7 |
| /DOUT1 | w145 | 21.2 | 21.2 |
| /DOUT2 | w146 | 21.2 | 21.2 |
| Net-(R3-Pad2) | w130 | 20.8 | 20.8 |
| /PHI2_N | w127 | 18.7 | 18.7 |
| -10V | w137, w138 | 27.9 | 16.8 |
| RUN_5V | w85, w86 | 24.7 | 16.2 |
| /TICK6M | w70 | 15.2 | 15.2 |

## Footprint warnings

None.

## What this report does not check

- Solder bridges, shunts and links on the board (on the DINO Proto card: JP1, JP2, JP3): they are set by hand and are not in the layout.
- Whether a wire that lies flat along rows passes under or over a part's body. (A direct wire is laid round the parts, and a check warns of one that runs through a part.)
- Whether the circuit is right, its timing, or anything analog (wire length, routing beside a clock, decoupling).

`layout.json` sha256: `ee3ad6989bb56aafa4792ab557e53ad5232771abff1b130e44b1a650787ad081`
