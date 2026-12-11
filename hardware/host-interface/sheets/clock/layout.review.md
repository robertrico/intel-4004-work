# Build verification: host-interface / 2 Clock / main

**FAIL** · fingerprint `7de6e575-f45a8ae7` · 2026-12-11 18:14 UTC

31 nets, 31 verified, 0 shorts, 0 open, 0 parts unplaced, 81 wires, 0 jumpers.

## Blockers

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
- Wire w128 cannot be soldered to U1 pin 5 (G35) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w129 cannot be soldered to U4 pin 3 (N37) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin
- Wire w130 cannot be soldered to U4 pin 1 (N35) on the front: the chip's socket covers that hole. Move this end to the back, or to the hole beside the pin

## Nets

| Net | Status | Pins |
|---|---|---|
| +15V | ok | C6.1, U1.16 · solder point C31 |
| +3V3 | ok | C10.1, U4.14 · solder point J35 |
| +5V | ok | C11.1, C5.1, C7.1, C8.1, C9.1, R2.1, U1.1, U1.13, U2.16, U3.10, U3.16, U3.7, U3.9, U5.1, U5.10, U5.13, U5.14, U5.4, U6.14, Y1.8 · solder points A29, AB1, AB10, AB13, AB14, AB15, AB18, AB21, B1, B2, B3, B6, B11, B12, B16, B18, B28, T1, V10 |
| 2 Clock/MOD3_CLR | ok | U3.1, U6.11 |
| 2 Clock/OSC | ok | U2.2, Y1.5 |
| 2 Clock/PHI1_N | ok | R3.1, U1.3, U6.3 |
| 2 Clock/PHI2_N | ok | R4.1, U1.5, U6.6 |
| 2 Clock/QA | ok | U5.12, U5.5, U6.4 |
| 2 Clock/QA_N | ok | U5.6, U6.1 |
| 2 Clock/QB | ok | U5.9, U6.5 |
| 2 Clock/QB_N | ok | U5.2, U5.8, U6.2 |
| 2 Clock/S163_HI | ok | R2.2, U2.1, U2.10, U2.7, U2.9 · solder point V2 |
| 2 Clock/TICK | ok | U3.13, U5.11, U5.3, U6.12, U6.13 · solder point M13 |
| 2 Clock/TICK6M | ok | U2.13, U3.2 |
| GND | ok | C10.2, C11.2, C5.2, C6.2, C7.2, C8.2, C9.2, U1.8, U2.3, U2.4, U2.5, U2.6, U2.8, U3.3, U3.4, U3.5, U3.6, U3.8, U4.11, U4.13, U4.5, U4.7, U4.9, U5.7, U6.7, Y1.4 · solder points F4, F39, F40, F42, I10, I29, I30, J17, J25, L2, L8, M2, M8, M33, M34, N2, N8, O2, O8, O34, P34, Q2, Q10, W17, Y24, Y42 |
| HS0 | ok | U1.7 |
| HS1 | ok | U1.9 |
| HS2 | ok | U1.11 |
| HS3 | ok | U1.14 |
| Net-(R3-Pad2) | ok | R3.2, U4.1 |
| Net-(R4-Pad2) | ok | R4.2, U4.3 |
| PG0 | ok | U1.6 |
| PG1 | ok | U1.10 |
| PG2 | ok | U1.12 |
| PG3 | ok | U1.15 |
| PH1 | ok | U4.2 |
| PH2 | ok | U4.4 |
| PHI1_PIN | ok | U1.2 |
| PHI2_PIN | ok | U1.4 |
| RESET_INV | ok | U6.8 |
| RUN_5V | ok | U6.10, U6.9 · solder point D23 |

## Beep list

Meter on continuity, power off. Each should beep:

- [ ] hole F42 to hole Y42  (wire w1, 26 AWG black)
- [ ] U1 pin 8 to hole F39  (wire w3, 26 AWG black)
- [ ] U4 pin 7 to hole P34  (wire w4, 26 AWG black)
- [ ] U4 pin 5 to hole O34  (wire w5, 26 AWG black)
- [ ] U4 pin 11 to hole M34  (wire w6, 26 AWG black)
- [ ] U4 pin 9 to hole F40  (wire w7, 26 AWG black)
- [ ] U4 pin 13 to hole M34  (wire w9, 26 AWG black)
- [ ] C10 pin 2 to hole M33  (wire w10, 26 AWG black)
- [ ] hole I30 to hole I29  (wire w11, 26 AWG black)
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
- [ ] U1 pin 13 to hole A29  (wire w37, 26 AWG red)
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
- [ ] U4 pin 14 to hole J35  (wire w67, 26 AWG red)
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
- [ ] R3 pin 1 to U1 pin 3  (wire w98, 30 AWG white)
- [ ] U5 pin 5 to U5 pin 12  (wire w104, 30 AWG white)
- [ ] U5 pin 6 to U6 pin 1  (wire w105, 30 AWG white)
- [ ] U3 pin 13 to hole M13  (wire w109, 30 AWG yellow)
- [ ] U5 pin 11 to hole M13  (wire w112, 30 AWG yellow)
- [ ] hole M13 to U6 pin 13  (wire w113, 30 AWG yellow)
- [ ] U5 pin 3 to hole M13  (wire w114, 30 AWG yellow)
- [ ] C6 pin 1 to U1 pin 16  (wire w118, 26 AWG red)
- [ ] U1 pin 16 to hole C31  (wire w119, 26 AWG red)
- [ ] U1 pin 1 to hole B28  (wire w121, 26 AWG red)
- [ ] C5 pin 1 to U1 pin 1  (wire w122, 26 AWG red)
- [ ] U6 pin 6 to R4 pin 1  (wire w127, 30 AWG white)
- [ ] U1 pin 5 to R4 pin 1  (wire w128, 30 AWG white)
- [ ] R4 pin 2 to U4 pin 3  (wire w129, 30 AWG white)
- [ ] R3 pin 2 to U4 pin 1  (wire w130, 30 AWG white)
- [ ] Y1 pin 8 to hole B2  (wire w131, 26 AWG red)
- [ ] Y1 pin 5 to U2 pin 2  (wire w132, 30 AWG yellow)
- [ ] U2 pin 10 to R2 pin 2  (wire w133, 30 AWG white)

None of these should beep:

- [ ] +5V rail to GND rail
- [ ] C6 pin 1 to +5V rail
- [ ] C6 pin 1 to GND rail
- [ ] C10 pin 1 to +5V rail
- [ ] C10 pin 1 to GND rail
- [ ] C5 pin 1 to +5V rail
- [ ] C5 pin 1 to GND rail
- [ ] U3 pin 1 to +5V rail
- [ ] U3 pin 1 to GND rail
- [ ] U2 pin 2 to +5V rail
- [ ] U2 pin 2 to GND rail
- [ ] R3 pin 1 to +5V rail
- [ ] R3 pin 1 to GND rail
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
- [ ] C5 pin 2 to +5V rail
- [ ] C5 pin 2 to GND rail
- [ ] U1 pin 7 to +5V rail
- [ ] U1 pin 7 to GND rail
- [ ] U1 pin 9 to +5V rail
- [ ] U1 pin 9 to GND rail
- [ ] U1 pin 11 to +5V rail
- [ ] U1 pin 11 to GND rail
- [ ] U1 pin 14 to +5V rail
- [ ] U1 pin 14 to GND rail
- [ ] R3 pin 2 to +5V rail
- [ ] R3 pin 2 to GND rail
- [ ] R4 pin 2 to +5V rail
- [ ] R4 pin 2 to GND rail
- [ ] U1 pin 6 to +5V rail
- [ ] U1 pin 6 to GND rail
- [ ] U1 pin 10 to +5V rail
- [ ] U1 pin 10 to GND rail
- [ ] U1 pin 12 to +5V rail
- [ ] U1 pin 12 to GND rail
- [ ] U1 pin 15 to +5V rail
- [ ] U1 pin 15 to GND rail
- [ ] U4 pin 2 to +5V rail
- [ ] U4 pin 2 to GND rail
- [ ] U4 pin 4 to +5V rail
- [ ] U4 pin 4 to GND rail
- [ ] U1 pin 2 to +5V rail
- [ ] U1 pin 2 to GND rail
- [ ] U1 pin 4 to +5V rail
- [ ] U1 pin 4 to GND rail
- [ ] U6 pin 8 to +5V rail
- [ ] U6 pin 8 to GND rail
- [ ] U6 pin 9 to +5V rail
- [ ] U6 pin 9 to GND rail

## Cut list

| Wire | Gauge | Colour | Length | From | To |
|---|---|---|---|---|---|
| w1 | 26 | black | 54.3 mm | hole F42 | hole Y42 |
| w3 | 26 | black | 11.1 mm | U1 pin 8 | hole F39 |
| w4 | 26 | black | 28.9 mm | U4 pin 7 | hole P34 |
| w5 | 26 | black | 21.2 mm | U4 pin 5 | hole O34 |
| w6 | 26 | black | 21.2 mm | U4 pin 11 | hole M34 |
| w7 | 26 | black | 18.7 mm | U4 pin 9 | hole F40 |
| w9 | 26 | black | 16.2 mm | U4 pin 13 | hole M34 |
| w10 | 26 | black | 8.5 mm | C10 pin 2 | hole M33 |
| w11 | 26 | black | 8.5 mm | hole I30 | hole I29 |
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
| w37 | 26 | red | 26.3 mm | U1 pin 13 | hole A29 |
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
| w67 | 26 | red | 8.5 mm | U4 pin 14 | hole J35 |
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
| w98 | 30 | white | 23 mm | R3 pin 1 | U1 pin 3 |
| w104 | 30 | white | 15.2 mm | U5 pin 5 | U5 pin 12 |
| w105 | 30 | white | 41.4 mm | U5 pin 6 | U6 pin 1 |
| w109 | 30 | yellow | 8.5 mm | U3 pin 13 | hole M13 |
| w112 | 30 | yellow | 34.7 mm | U5 pin 11 | hole M13 |
| w113 | 30 | yellow | 39 mm | hole M13 | U6 pin 13 |
| w114 | 30 | yellow | 56.8 mm | U5 pin 3 | hole M13 |
| w118 | 26 | red | 11.1 mm | C6 pin 1 | U1 pin 16 |
| w119 | 26 | red | 8.5 mm | U1 pin 16 | hole C31 |
| w121 | 26 | red | 26.3 mm | U1 pin 1 | hole B28 |
| w122 | 26 | red | 11.1 mm | C5 pin 1 | U1 pin 1 |
| w127 | 30 | white | 18.7 mm | U6 pin 6 | R4 pin 1 |
| w128 | 30 | white | 33 mm | U1 pin 5 | R4 pin 1 |
| w129 | 30 | white | 33.8 mm | R4 pin 2 | U4 pin 3 |
| w130 | 30 | white | 20.8 mm | R3 pin 2 | U4 pin 1 |
| w131 | 26 | red | 8.5 mm | Y1 pin 8 | hole B2 |
| w132 | 30 | yellow | 31.4 mm | Y1 pin 5 | U2 pin 2 |
| w133 | 30 | white | 28.9 mm | U2 pin 10 | R2 pin 2 |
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
19. Wire w11 (ground (GND), lies flat)
20. Wire w14 (ground (GND), lies flat)
21. Wire w15 (ground (GND), lies flat)
22. Wire w17 (ground (GND), lies flat)
23. Wire w20 (ground (GND), lies flat)
24. Wire w26 (ground (GND), lies flat)
25. Wire w27 (ground (GND), lies flat)
26. Wire w28 (ground (GND), lies flat)
27. Wire w29 (ground (GND), lies flat)
28. Wire w30 (ground (GND), lies flat)
29. Wire w31 (ground (GND), lies flat)
30. Wire w32 (ground (GND), lies flat)
31. Wire w33 (ground (GND), lies flat)
32. Wire w34 (ground (GND), lies flat)
33. Wire w35 (ground (GND), lies flat)
34. Wire w12 (ground (GND), lies flat)
35. Wire w25 (ground (GND), lies flat)
36. Wire w3 (ground (GND), lies flat)
37. Wire w9 (ground (GND), lies flat)
38. Wire w7 (ground (GND), lies flat)
39. Wire w5 (ground (GND), lies flat)
40. Wire w6 (ground (GND), lies flat)
41. Wire w4 (ground (GND), lies flat)
42. Wire w1 (ground (GND), lies flat)
43. Wire w119 (supply (+15V), lies flat)
44. Wire w131 (supply (+5V), lies flat)
45. Wire w67 (supply (+3V3), lies flat)
46. Wire w80 (supply (+5V), lies flat)
47. Wire w118 (supply (+15V), lies flat)
48. Wire w122 (supply (+5V), lies flat)
49. Wire w66 (supply (+3V3), lies flat)
50. Wire w48 (supply (+5V), lies flat)
51. Wire w49 (supply (+5V), lies flat)
52. Wire w52 (supply (+5V), lies flat)
53. Wire w53 (supply (+5V), lies flat)
54. Wire w38 (supply (+5V), lies flat)
55. Wire w43 (supply (+5V), lies flat)
56. Wire w47 (supply (+5V), lies flat)
57. Wire w59 (supply (+5V), lies flat)
58. Wire w41 (supply (+5V), lies flat)
59. Wire w50 (supply (+5V), lies flat)
60. Wire w121 (supply (+5V), lies flat)
61. Wire w37 (supply (+5V), lies flat)
62. Wire w42 (supply (+5V), lies flat)
63. Wire w44 (supply (+5V), lies flat)
64. Wire w58 (supply (+5V), lies flat)
65. Wire w62 (supply (+5V), lies flat)
66. Wire w57 (supply (+5V), lies flat)
67. Wire w60 (supply (+5V), lies flat)
68. Wire w46 (supply (+5V), lies flat)
69. Wire w45 (supply (+5V), lies over 1 level of wire: after what it crosses)
70. Wire w109 (lies flat)
71. Wire w83 (lies flat)
72. Wire w85 (lies flat)
73. Wire w86 (lies flat)
74. Wire w76 (lies flat)
75. Wire w90 (lies flat)
76. Wire w113 (lies flat)
77. Wire w89 (lies flat)
78. Wire w82 (lies flat)
79. Wire w114 (lies flat)
80. Wire w77 (lies over 1 level of wire: after what it crosses)
81. Wire w133 (lies over 1 level of wire: after what it crosses)
82. Wire w132 (lies over 2 levels of wire: after what it crosses)
83. Wire w104 (direct, lies over 1 level of wire: after what it crosses)
84. Wire w95 (direct, lies over 2 levels of wire: after what it crosses)
85. Wire w98 (direct, lies on the board)
86. Wire w96 (direct, lies on the board)
87. Wire w93 (direct, lies on the board)
88. Wire w105 (direct, lies over 3 levels of wire: after what it crosses)
89. Wire w70 (direct, lies on the board)
90. Wire w81 (direct, on supply (+5V), lies on the board)
91. Wire w127 (direct, lies on the board)
92. Wire w79 (direct, on supply (+5V), lies on the board)
93. Wire w130 (direct, lies on the board)
94. Wire w91 (direct, lies on the board)
95. Wire w92 (direct, lies on the board)
96. Wire w128 (direct, lies on the board)
97. Wire w129 (direct, lies on the board)
98. Wire w112 (direct, lies over 1 level of wire: after what it crosses)

## Advisories

- 5 things are soldered in V11 (R2 pin 1, wire w59, wire w80, wire w79, wire w81); a hole takes about three
- 4 things are soldered in V7 (R2 pin 2, wire w76, wire w77, wire w133); a hole takes about three
- 4 things are soldered in M13 (wire w109, wire w112, wire w113, wire w114); a hole takes about three
- Wire w11 ends in an empty hole (I30)
- Wire w67 ends in an empty hole (J35)
- Wire w86 ends in an empty hole (D23)
- Wire w119 ends in an empty hole (C31)

## Board

42 x 30 (perfboard, 42 x 30, rails none), 1260 holes.

DINO Proto card in the schematic: not present.

## Placement

`Rotation` is clockwise as seen from the front of the board. Pin 1 is the part's origin.

| Part | Value | Footprint | Pin | Hole | Rotation |
|---|---|---|---|---|---|
| C5 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H30 | 180 |
| C6 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | D29 | 90 |
| C7 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | I16 | 90 |
| C8 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H5 | 180 |
| C9 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | V16 | 90 |
| C10 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | K33 | 90 |
| C11 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H11 | 180 |
| R2 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | V11 | 180 |
| R3 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | M30 | 90 |
| R4 | 1k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | N27 | 90 |
| U1 | CD4504B | Package_DIP:DIP-16_W7.62mm | 1 | G31 | 270 |
| U2 | 74F163APC | Package_DIP:DIP-16_W7.62mm | 1 | J3 | 0 |
| U3 | 74F163APC | Package_DIP:DIP-16_W7.62mm | 1 | J9 | 0 |
| U4 | 74HC14 | Package_DIP:DIP-14_W7.62mm | 1 | N35 | 270 |
| U5 | DM74LS74AN | Package_DIP:DIP-14_W7.62mm | 1 | X18 | 270 |
| U6 | SN74LS00N | Package_DIP:DIP-14_W7.62mm | 1 | K18 | 270 |
| Y1 | 24.545MHz | Oscillator:Oscillator_DIP-8 | 1 | F2 | 0 |

## Every pin and its hole

| Part | pin:hole (net) |
|---|---|
| C5 | 1:H30 (+5V), 2:H29 (GND) |
| C6 | 1:D29 (+15V), 2:E29 (GND) |
| C7 | 1:I16 (+5V), 2:J16 (GND) |
| C8 | 1:H5 (+5V), 2:H4 (GND) |
| C9 | 1:V16 (+5V), 2:W16 (GND) |
| C10 | 1:K33 (+3V3), 2:L33 (GND) |
| C11 | 1:H11 (+5V), 2:H10 (GND) |
| R2 | 1:V11 (+5V), 2:V7 (/2 Clock/S163_HI) |
| R3 | 1:M30 (/2 Clock/PHI1_N), 2:Q30 (Net-(R3-Pad2)) |
| R4 | 1:N27 (/2 Clock/PHI2_N), 2:R27 (Net-(R4-Pad2)) |
| U1 | 1:G31 (+5V), 2:G32 (PHI1_PIN), 3:G33 (/2 Clock/PHI1_N), 4:G34 (PHI2_PIN), 5:G35 (/2 Clock/PHI2_N), 6:G36 (PG0), 7:G37 (HS0), 8:G38 (GND), 9:D38 (HS1), 10:D37 (PG1), 11:D36 (HS2), 12:D35 (PG2), 13:D34 (+5V), 14:D33 (HS3), 15:D32 (PG3), 16:D31 (+15V) |
| U2 | 1:J3 (/2 Clock/S163_HI), 2:K3 (/2 Clock/OSC), 3:L3 (GND), 4:M3 (GND), 5:N3 (GND), 6:O3 (GND), 7:P3 (/2 Clock/S163_HI), 8:Q3 (GND), 9:Q6 (/2 Clock/S163_HI), 10:P6 (/2 Clock/S163_HI), 11:O6, 12:N6, 13:M6 (/2 Clock/TICK6M), 14:L6, 15:K6, 16:J6 (+5V) |
| U3 | 1:J9 (/2 Clock/MOD3_CLR), 2:K9 (/2 Clock/TICK6M), 3:L9 (GND), 4:M9 (GND), 5:N9 (GND), 6:O9 (GND), 7:P9 (+5V), 8:Q9 (GND), 9:Q12 (+5V), 10:P12 (+5V), 11:O12, 12:N12, 13:M12 (/2 Clock/TICK), 14:L12, 15:K12, 16:J12 (+5V) |
| U4 | 1:N35 (Net-(R3-Pad2)), 2:N36 (PH1), 3:N37 (Net-(R4-Pad2)), 4:N38 (PH2), 5:N39 (GND), 6:N40, 7:N41 (GND), 8:K41, 9:K40 (GND), 10:K39, 11:K38 (GND), 12:K37, 13:K36 (GND), 14:K35 (+3V3) |
| U5 | 1:X18 (+5V), 2:X19 (/2 Clock/QB_N), 3:X20 (/2 Clock/TICK), 4:X21 (+5V), 5:X22 (/2 Clock/QA), 6:X23 (/2 Clock/QA_N), 7:X24 (GND), 8:U24 (/2 Clock/QB_N), 9:U23 (/2 Clock/QB), 10:U22 (+5V), 11:U21 (/2 Clock/TICK), 12:U20 (/2 Clock/QA), 13:U19 (+5V), 14:U18 (+5V) |
| U6 | 1:K18 (/2 Clock/QA_N), 2:K19 (/2 Clock/QB_N), 3:K20 (/2 Clock/PHI1_N), 4:K21 (/2 Clock/QA), 5:K22 (/2 Clock/QB), 6:K23 (/2 Clock/PHI2_N), 7:K24 (GND), 8:H24 (RESET_INV), 9:H23 (RUN_5V), 10:H22 (RUN_5V), 11:H21 (/2 Clock/MOD3_CLR), 12:H20 (/2 Clock/TICK), 13:H19 (/2 Clock/TICK), 14:H18 (+5V) |
| Y1 | 1:F2, 4:F5 (GND), 5:C5 (/2 Clock/OSC), 8:C2 (+5V) |

## Solder points

Bare holes where wires or jumpers end. Each is on the net its wires bring to it; one with no net is only a wire end.

| Hole | Net | Wires and jumpers ending here |
|---|---|---|
| A29 | +5V | w37 |
| AB1 | +5V | w58 |
| AB10 | +5V | w47 |
| AB13 | +5V | w60 |
| AB14 | +5V | w62 |
| AB15 | +5V | w50 |
| AB18 | +5V | w48 |
| AB21 | +5V | w49 |
| B1 | +5V | w46 |
| B2 | +5V | w131 |
| B3 | +5V | w45 |
| B6 | +5V | w44 |
| B11 | +5V | w43 |
| B12 | +5V | w42 |
| B16 | +5V | w41 |
| B18 | +5V | w38 |
| B28 | +5V | w121 |
| C31 | +15V | w119 |
| D23 | RUN_5V | w86 |
| F4 | GND | w25 |
| F39 | GND | w3 |
| F40 | GND | w7 |
| F42 | GND | w1 |
| I10 | GND | w26 |
| I29 | GND | w11 |
| I30 | GND | w11 |
| J17 | GND | w14 |
| J25 | GND | w12 |
| J35 | +3V3 | w67 |
| L2 | GND | w31 |
| L8 | GND | w27 |
| M2 | GND | w32 |
| M8 | GND | w28 |
| M13 | /2 Clock/TICK | w109, w112, w113, w114 |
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
| V2 | /2 Clock/S163_HI | w76, w89, w90 |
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
| t19 | back | 6 mm | 33.02 mm | S1 to G2 | GND | 26 |  |  |
| t20 | back | 6 mm | 27.94 mm | T16 to J17 | GND | 22 |  |  |
| t25 | back | 6 mm | 43.18 mm | U7 to E8 | GND | 34 |  | S8 (w133) |
| t26 | back | 6 mm | 73.66 mm | A1 to B29 | +5V | 58 |  |  |
| t27 | back | 6 mm | 53.34 mm | AB1 to AC21 | +5V | 42 |  |  |

## Wires and jumpers

A wire is soldered at its first and last hole only; points between are where it bends or passes through the board. A direct wire is laid straight from one to the other, at any angle, over what is between them. A pin of a chip is wired on the back: its socket covers the hole on the front.

| Id | Kind | From | To | Via |
|---|---|---|---|---|
| w1 | black 26 AWG | F42 (back) | Y42 (back) |  |
| w3 | black 26 AWG | G38 (back) | F39 (back) | 99.06,17.78 |
| w4 | black 26 AWG | N41 (back) | P34 (back) | P41 |
| w5 | black 26 AWG | N39 (back) | O34 (back) | O39 |
| w6 | black 26 AWG | K38 (back) | M34 (back) | M38 |
| w7 | black 26 AWG | K40 (back) | F40 (back) |  |
| w9 | black 26 AWG | K36 (back) | M34 (back) | L36 > 86.36,30.48 |
| w10 | black 26 AWG | L33 (back) | M33 (back) |  |
| w11 | black 26 AWG | I30 (back) | I29 (back) |  |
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
| w37 | red 26 AWG | D34 (back) | A29 (back) | A34 |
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
| w67 | red 26 AWG | K35 (back) | J35 (back) |  |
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
| w98 | white 30 AWG, direct | M30 (back) | G33 (back) |  |
| w104 | white 30 AWG, direct | X22 (back) | U20 (back) |  |
| w105 | white 30 AWG, direct | X23 (back) | K18 (back) |  |
| w109 | yellow 30 AWG | M12 (front) | M13 (front) |  |
| w112 | yellow 30 AWG, direct | U21 (front) | M13 (front) |  |
| w113 | yellow 30 AWG | M13 (front) | H19 (front) | G13 > G19 |
| w114 | yellow 30 AWG | X20 (front) | M13 (front) | Y20 > Y17 > M17 |
| w118 | red 26 AWG | D29 (back) | D31 (back) |  |
| w119 | red 26 AWG | D31 (back) | C31 (back) |  |
| w121 | red 26 AWG | G31 (back) | B28 (back) | 71.12,17.78 > F28 |
| w122 | red 26 AWG | H30 (back) | G31 (back) | 78.74,20.32 |
| w127 | white 30 AWG, direct | K23 (front) | N27 (front) |  |
| w128 | white 30 AWG, direct | G35 (front) | N27 (front) |  |
| w129 | white 30 AWG, direct | R27 (front) | N37 (front) | 77.935,44.405 |
| w130 | white 30 AWG, direct | Q30 (front) | N35 (front) | 87.475,36.785 |
| w131 | red 26 AWG | C2 (back) | B2 (back) |  |
| w132 | yellow 30 AWG | C5 (back) | K3 (back) | K5 |
| w133 | white 30 AWG | P6 (back) | V7 (front) | 20.32,40.64 > S8 > S8 > 17.78,48.26 |

## Wire length per net

Longest single wire first. Long wires on strobes, clocks and resets are worth a look.

| Net | Wires | Total mm | Longest mm |
|---|---|---|---|
| /2 Clock/TICK | w83, w109, w112, w113, w114 | 147.6 | 56.8 |
| GND | w1, w3, w4, w5, w6, w7, w9, w10, w11, w12, w14, w15, w17, w20, w25, w26, w27, w28, w29, w30, w31, w32, w33, w34, w35 | 330.3 | 54.3 |
| +5V | w37, w38, w41, w42, w43, w44, w45, w46, w58, w47, w48, w49, w50, w52, w53, w57, w59, w80, w60, w62, w79, w81, w121, w122, w131 | 582.9 | 51.7 |
| /2 Clock/MOD3_CLR | w82 | 51.7 | 51.7 |
| /2 Clock/S163_HI | w76, w77, w89, w90, w133 | 136.7 | 44.1 |
| /2 Clock/QA_N | w105 | 41.4 | 41.4 |
| /2 Clock/QB_N | w93, w95 | 55.2 | 34.4 |
| Net-(R4-Pad2) | w129 | 33.8 | 33.8 |
| /2 Clock/PHI2_N | w127, w128 | 51.7 | 33 |
| /2 Clock/PHI1_N | w96, w98 | 54.9 | 31.9 |
| /2 Clock/QB | w91 | 31.5 | 31.5 |
| /2 Clock/QA | w92, w104 | 46.7 | 31.5 |
| /2 Clock/OSC | w132 | 31.4 | 31.4 |
| Net-(R3-Pad2) | w130 | 20.8 | 20.8 |
| RUN_5V | w85, w86 | 24.7 | 16.2 |
| /2 Clock/TICK6M | w70 | 15.2 | 15.2 |
| +3V3 | w66, w67 | 19.6 | 11.1 |
| +15V | w118, w119 | 19.6 | 11.1 |

## Footprint warnings

None.

## What this report does not check

- Solder bridges, shunts and links on the board (on the DINO Proto card: JP1, JP2, JP3): they are set by hand and are not in the layout.
- Whether a wire that lies flat along rows passes under or over a part's body. (A direct wire is laid round the parts, and a check warns of one that runs through a part.)
- Whether the circuit is right, its timing, or anything analog (wire length, routing beside a clock, decoupling).

`layout.json` sha256: `b72256695e649fedc695d072dc262311f6079f527a51678dce60669de547750f`
