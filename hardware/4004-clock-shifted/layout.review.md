# Build verification: 4004-clock-shifted / Layout 3

**PASS** · fingerprint `292cccf0-d92488df` · 2026-12-14 20:00 UTC

14 nets, 14 verified, 0 shorts, 0 open, 0 parts unplaced, 33 wires, 5 jumpers.

## Nets

| Net | Status | Pins |
|---|---|---|
| +5V | ok | C14.1, C15.1, C7.1, J2.1, J3.1, Q1.1, Q3.1, U2.24, Y1.8 |
| -10V | ok | C14.2, C15.2, D1.2, D2.2, J2.2, Q2.3, Q4.3, R5.2, R6.2 · solder point J9 |
| DOUT1 | ok | Q1.3, Q2.1, R7.1 |
| DOUT2 | ok | Q3.3, Q4.1, R8.1 |
| GN1 | ok | C12.2, D1.1, Q2.2, R5.1 |
| GN2 | ok | C13.2, D2.1, Q4.2, R6.1 |
| GND | ok | C7.2, J2.3, R3.2, U2.10, U2.11, U2.12, U2.13, U2.3, U2.4, U2.5, U2.6, U2.7, U2.8, U2.9, Y1.4 · solder points D2, D13, G5, M4, N4 |
| Net-(U2-I1{slash}CLK) | ok | R2.2, U2.1 · solder point F2 |
| OSC | ok | R2.1, Y1.5 |
| PH1 | ok | C12.1, Q1.2, U2.23 |
| PH2 | ok | C13.1, Q3.2, U2.22 |
| PHI1_CLK | ok | J1.1, R7.2 |
| PHI2_CLK | ok | J1.2, R8.2 |
| S | ok | J3.2, R3.1, U2.2 |

## Beep list

Meter on continuity, power off. Each should beep:

- [ ] Y1 pin 4 to hole M4  (wire w1, 26 AWG black)
- [ ] J2 pin 3 to hole N4  (wire w2, 26 AWG black)
- [ ] hole G5 to R3 pin 2  (wire w3, 26 AWG black)
- [ ] C7 pin 2 to hole D2  (wire w5, 26 AWG black)
- [ ] U2 pin 13 to hole D13  (wire w6, 26 AWG black)
- [ ] Q2 pin 3 to Q4 pin 3  (wire w8, 26 AWG green)
- [ ] Q4 pin 3 to hole J9  (wire w9, 26 AWG green)
- [ ] Q1 pin 1 to Q3 pin 1  (wire w10, 26 AWG red)
- [ ] J2 pin 1 to Y1 pin 8  (wire w12, 26 AWG red)
- [ ] J3 pin 1 to Y1 pin 8  (wire w13, 26 AWG red)
- [ ] U2 pin 24 to C7 pin 1  (wire w14, 26 AWG red)
- [ ] C7 pin 1 to J3 pin 1  (wire w15, 26 AWG red)
- [ ] J2 pin 1 to C15 pin 1  (wire w16, 26 AWG red)
- [ ] Y1 pin 5 to R2 pin 1  (wire w20, 30 AWG yellow)
- [ ] Q2 pin 1 to R7 pin 1  (wire w22, 30 AWG white)
- [ ] R7 pin 1 to Q1 pin 3  (wire w23, 30 AWG white)
- [ ] Q3 pin 3 to R8 pin 1  (wire w24, 30 AWG white)
- [ ] R8 pin 1 to Q4 pin 1  (wire w25, 30 AWG white)
- [ ] Q2 pin 2 to C12 pin 2  (wire w26, 30 AWG white)
- [ ] Q2 pin 2 to D1 pin 1  (wire w28, 30 AWG white)
- [ ] D1 pin 1 to R5 pin 1  (wire w29, 30 AWG white)
- [ ] C13 pin 2 to Q4 pin 2  (wire w30, 30 AWG white)
- [ ] Q4 pin 2 to R6 pin 1  (wire w31, 30 AWG white)
- [ ] D2 pin 1 to R6 pin 1  (wire w32, 30 AWG white)
- [ ] Q1 pin 2 to C12 pin 1  (wire w33, 30 AWG yellow)
- [ ] C12 pin 1 to U2 pin 23  (wire w34, 30 AWG yellow)
- [ ] C13 pin 1 to U2 pin 22  (wire w35, 30 AWG yellow)
- [ ] Q3 pin 2 to C13 pin 1  (wire w36, 30 AWG yellow)
- [ ] U2 pin 2 to J3 pin 2  (wire w37, 30 AWG white)
- [ ] R3 pin 1 to J3 pin 2  (wire w38, 30 AWG white)
- [ ] Y1 pin 8 to Q3 pin 1  (wire w43, 26 AWG red)
- [ ] C14 pin 1 to Q3 pin 1  (wire w44, 26 AWG red)
- [ ] C14 pin 2 to Q4 pin 3  (wire w45, 26 AWG green)
- [ ] J2 pin 2 to D2 pin 2  (jumper j1, bare jumper)
- [ ] J1 pin 1 to R7 pin 2  (jumper j2, bare jumper)
- [ ] R8 pin 2 to J1 pin 2  (jumper j3, bare jumper)
- [ ] U2 pin 1 to hole F2  (jumper j4, bare jumper)
- [ ] hole F2 to R2 pin 2  (jumper j5, bare jumper)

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
- [ ] R2 pin 2 to +5V rail
- [ ] R2 pin 2 to GND rail
- [ ] R2 pin 1 to +5V rail
- [ ] R2 pin 1 to GND rail
- [ ] C12 pin 1 to +5V rail
- [ ] C12 pin 1 to GND rail
- [ ] C13 pin 1 to +5V rail
- [ ] C13 pin 1 to GND rail
- [ ] J1 pin 1 to +5V rail
- [ ] J1 pin 1 to GND rail
- [ ] J1 pin 2 to +5V rail
- [ ] J1 pin 2 to GND rail
- [ ] J3 pin 2 to +5V rail
- [ ] J3 pin 2 to GND rail

## Cut list

| Wire | Gauge | Colour | Length | From | To |
|---|---|---|---|---|---|
| w1 | 26 | black | 8.5 mm | Y1 pin 4 | hole M4 |
| w2 | 26 | black | 13.6 mm | J2 pin 3 | hole N4 |
| w3 | 26 | black | 11.1 mm | hole G5 | R3 pin 2 |
| w5 | 26 | black | 8.5 mm | C7 pin 2 | hole D2 |
| w6 | 26 | black | 11.1 mm | U2 pin 13 | hole D13 |
| w8 | 26 | green | 28.9 mm | Q2 pin 3 | Q4 pin 3 |
| w9 | 26 | green | 16.2 mm | Q4 pin 3 | hole J9 |
| w10 | 26 | red | 23.8 mm | Q1 pin 1 | Q3 pin 1 |
| w12 | 26 | red | 19.7 mm | J2 pin 1 | Y1 pin 8 |
| w13 | 26 | red | 14 mm | J3 pin 1 | Y1 pin 8 |
| w14 | 26 | red | 9.6 mm | U2 pin 24 | C7 pin 1 |
| w15 | 26 | red | 16.2 mm | C7 pin 1 | J3 pin 1 |
| w16 | 26 | red | 11.1 mm | J2 pin 1 | C15 pin 1 |
| w20 | 30 | yellow | 17.4 mm | Y1 pin 5 | R2 pin 1 |
| w22 | 30 | white | 9.6 mm | Q2 pin 1 | R7 pin 1 |
| w23 | 30 | white | 11.1 mm | R7 pin 1 | Q1 pin 3 |
| w24 | 30 | white | 11.1 mm | Q3 pin 3 | R8 pin 1 |
| w25 | 30 | white | 9.6 mm | R8 pin 1 | Q4 pin 1 |
| w26 | 30 | white | 21.5 mm | Q2 pin 2 | C12 pin 2 |
| w28 | 30 | white | 31.4 mm | Q2 pin 2 | D1 pin 1 |
| w29 | 30 | white | 9.6 mm | D1 pin 1 | R5 pin 1 |
| w30 | 30 | white | 21.5 mm | C13 pin 2 | Q4 pin 2 |
| w31 | 30 | white | 21.2 mm | Q4 pin 2 | R6 pin 1 |
| w32 | 30 | white | 9.6 mm | D2 pin 1 | R6 pin 1 |
| w33 | 30 | yellow | 21.2 mm | Q1 pin 2 | C12 pin 1 |
| w34 | 30 | yellow | 51.7 mm | C12 pin 1 | U2 pin 23 |
| w35 | 30 | yellow | 41.6 mm | C13 pin 1 | U2 pin 22 |
| w36 | 30 | yellow | 21.2 mm | Q3 pin 2 | C13 pin 1 |
| w37 | 30 | white | 11.7 mm | U2 pin 2 | J3 pin 2 |
| w38 | 30 | white | 8.5 mm | R3 pin 1 | J3 pin 2 |
| w43 | 26 | red | 37.4 mm | Y1 pin 8 | Q3 pin 1 |
| w44 | 26 | red | 9.6 mm | C14 pin 1 | Q3 pin 1 |
| w45 | 26 | green | 8.5 mm | C14 pin 2 | Q4 pin 3 |
| j1 | - | bare | - | J2 pin 2 | D2 pin 2 |
| j2 | - | bare | - | J1 pin 1 | R7 pin 2 |
| j3 | - | bare | - | R8 pin 2 | J1 pin 2 |
| j4 | - | bare | - | U2 pin 1 | hole F2 |
| j5 | - | bare | - | hole F2 | R2 pin 2 |
| t1 | 6 mm tape, back | copper | 30.48 mm | C2 | D13 |
| t6 | 6 mm tape, back | copper | 17.78 mm | C4 | I5 |
| t7 | 6 mm tape, back | copper | 17.78 mm | H3 | N4 |
| t8 | 6 mm tape, back | copper | 22.86 mm | D5 | E13 |
| t9 | 6 mm tape, back | copper | 15.24 mm | I8 | N9 |

## Solder order

Copper tape and its solder fills first, then ground (straps to ground too), then the supplies (their straps too), then the signal wires; the flattest first inside each. A direct wire goes with its net, after the wires along the rows of that group, the shortest first: no signal lies under a supply or ground wire.

1. Tape t1 (copper tape on the back: stick it down first)
2. Tape t6 (copper tape on the back: stick it down first)
3. Tape t7 (copper tape on the back: stick it down first)
4. Tape t8 (copper tape on the back: stick it down first)
5. Tape t9 (copper tape on the back: stick it down first)
6. Wire w1 (ground (GND), lies flat)
7. Wire w5 (ground (GND), lies flat)
8. Wire w3 (ground (GND), lies flat)
9. Wire w6 (ground (GND), lies flat)
10. Wire w2 (ground (GND), lies flat)
11. Jumper j1 (supply (-10V), lies flat)
12. Wire w9 (supply (-10V), lies flat)
13. Wire w10 (supply (+5V), lies flat)
14. Wire w8 (supply (-10V), lies flat)
15. Wire w45 (direct, on supply (-10V), lies on the board)
16. Wire w14 (direct, on supply (+5V), lies on the board)
17. Wire w44 (direct, on supply (+5V), lies on the board)
18. Wire w16 (direct, on supply (+5V), lies on the board)
19. Wire w13 (direct, on supply (+5V), lies on the board)
20. Wire w15 (direct, on supply (+5V), lies over 1 level of wire: after what it crosses)
21. Wire w12 (direct, on supply (+5V), lies on the board)
22. Wire w43 (direct, on supply (+5V), lies on the board)
23. Jumper j2 (lies flat)
24. Jumper j3 (lies flat)
25. Jumper j4 (lies flat)
26. Jumper j5 (lies flat)
27. Wire w33 (lies flat)
28. Wire w36 (lies flat)
29. Wire w34 (lies flat)
30. Wire w28 (lies over 1 level of wire: after what it crosses)
31. Wire w35 (lies over 1 level of wire: after what it crosses)
32. Wire w31 (lies over 2 levels of wire: after what it crosses)
33. Wire w38 (direct, lies on the board)
34. Wire w22 (direct, lies on the board)
35. Wire w25 (direct, lies on the board)
36. Wire w29 (direct, lies on the board)
37. Wire w32 (direct, lies on the board)
38. Wire w23 (direct, lies over 1 level of wire: after what it crosses)
39. Wire w24 (direct, lies over 1 level of wire: after what it crosses)
40. Wire w37 (direct, lies on the board)
41. Wire w20 (direct, lies over 1 level of wire: after what it crosses)
42. Wire w26 (direct, lies over 1 level of wire: after what it crosses)
43. Wire w30 (direct, lies over 1 level of wire: after what it crosses)

## Advisories

- 4 things are soldered in G14 (Q3 pin 1, wire w10, wire w43, wire w44); a hole takes about three
- 4 things are soldered in J13 (Q4 pin 3, wire w8, wire w9, wire w45); a hole takes about three
- 4 things are soldered in J2 (Y1 pin 8, wire w12, wire w13, wire w43); a hole takes about three

## Board

20 x 14 (perfboard, 20 x 14, rails none), 280 holes.

DINO Proto card in the schematic: not present.

Blockers: none.

## Placement

`Rotation` is clockwise as seen from the front of the board. Pin 1 is the part's origin.

| Part | Value | Footprint | Pin | Hole | Rotation |
|---|---|---|---|---|---|
| C7 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | C1 | 90 |
| C12 | 10nF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | C18 | 90 |
| C13 | 10nF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | C15 | 90 |
| C14 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | H13 | 90 |
| C15 | 1uF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | 1 | J7 | 0 |
| D1 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | 1 | L11 | 180 |
| D2 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | 1 | M11 | 180 |
| J1 | Clock Out | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | 1 | N17 | 90 |
| J2 | Power In | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | 1 | L7 | 0 |
| J3 | 20 MHz | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | 1 | G1 | 270 |
| Q1 | TP0606N3 | 4004_clock:TO-92_Inline_Wide_TP0606N3 | 1 | G19 | 180 |
| Q2 | BS170 | 4004_clock:TO-92_Inline_Wide_BS170 | 1 | J18 | 0 |
| Q3 | TP0606N3 | 4004_clock:TO-92_Inline_Wide_TP0606N3 | 1 | G14 | 0 |
| Q4 | BS170 | 4004_clock:TO-92_Inline_Wide_BS170 | 1 | J15 | 180 |
| R2 | 33 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | F7 | 180 |
| R3 | 10k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | G3 | 0 |
| R5 | 100k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | K12 | 180 |
| R6 | 100k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | N12 | 180 |
| R7 | 100 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | I17 | 90 |
| R8 | 100 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | 1 | I16 | 90 |
| U2 | ATF22V10C | 4004_clock:DIP-24_W7.62mm_ATF22V10C | 1 | E2 | 270 |
| Y1 | 24.545MHz | Oscillator:Oscillator_DIP-8 | 1 | M2 | 0 |

## Every pin and its hole

| Part | pin:hole (net) |
|---|---|
| C7 | 1:C1 (+5V), 2:D1 (GND) |
| C12 | 1:C18 (PH1), 2:D18 (/GN1) |
| C13 | 1:C15 (PH2), 2:D15 (/GN2) |
| C14 | 1:H13 (+5V), 2:I13 (-10V) |
| C15 | 1:J7 (+5V), 2:J8 (-10V) |
| D1 | 1:L11 (/GN1), 2:L8 (-10V) |
| D2 | 1:M11 (/GN2), 2:M8 (-10V) |
| J1 | 1:N17 (/PHI1_CLK), 2:N16 (/PHI2_CLK) |
| J2 | 1:L7 (+5V), 2:M7 (-10V), 3:N7 (GND) |
| J3 | 1:G1 (+5V), 2:G2 (/S) |
| Q1 | 1:G19 (+5V), 2:G18 (PH1), 3:G17 (/DOUT1) |
| Q2 | 1:J18 (/DOUT1), 2:J19 (/GN1), 3:J20 (-10V) |
| Q3 | 1:G14 (+5V), 2:G15 (PH2), 3:G16 (/DOUT2) |
| Q4 | 1:J15 (/DOUT2), 2:J14 (/GN2), 3:J13 (-10V) |
| R2 | 1:F7 (/OSC), 2:F3 (Net-(U2-I1{slash}CLK)) |
| R3 | 1:G3 (/S), 2:G7 (GND) |
| R5 | 1:K12 (/GN1), 2:K8 (-10V) |
| R6 | 1:N12 (/GN2), 2:N8 (-10V) |
| R7 | 1:I17 (/DOUT1), 2:M17 (/PHI1_CLK) |
| R8 | 1:I16 (/DOUT2), 2:M16 (/PHI2_CLK) |
| U2 | 1:E2 (Net-(U2-I1{slash}CLK)), 2:E3 (/S), 3:E4 (GND), 4:E5 (GND), 5:E6 (GND), 6:E7 (GND), 7:E8 (GND), 8:E9 (GND), 9:E10 (GND), 10:E11 (GND), 11:E12 (GND), 12:E13 (GND), 13:B13 (GND), 14:B12, 15:B11, 16:B10, 17:B9, 18:B8, 19:B7, 20:B6, 21:B5, 22:B4 (PH2), 23:B3 (PH1), 24:B2 (+5V) |
| Y1 | 1:M2, 4:M5 (GND), 5:J5 (/OSC), 8:J2 (+5V) |

## Solder points

Bare holes where wires or jumpers end. Each is on the net its wires bring to it; one with no net is only a wire end.

| Hole | Net | Wires and jumpers ending here |
|---|---|---|
| D2 | GND | w5 |
| D13 | GND | w6 |
| F2 | Net-(U2-I1{slash}CLK) | j4, j5 |
| G5 | GND | w3 |
| J9 | -10V | w9 |
| M4 | GND | w1 |
| N4 | GND | w2 |

## Copper tape

A strip of copper stuck on one face. It is joined to whatever is soldered into a hole under it, and to a tape it overlaps on the same face; it is on the net soldered to it. Lay it before the parts. Where a wire goes through the board under it, the tape is pierced: the wire passes through and is not on the tape.

| Id | Face | Width | Length | Corner holes | Net | Holes under it | Cut out around | Pierced at |
|---|---|---|---|---|---|---|---|---|
| t1 | back | 6 mm | 30.48 mm | C2 to D13 | GND | 24 |  |  |
| t6 | back | 6 mm | 17.78 mm | I4 to C5 | GND | 14 |  |  |
| t7 | back | 6 mm | 17.78 mm | N3 to H4 | GND | 14 |  |  |
| t8 | back | 6 mm | 22.86 mm | D13 to E5 | GND | 18 |  |  |
| t9 | back | 6 mm | 15.24 mm | N8 to I9 | -10V | 12 |  |  |

## Wires and jumpers

A wire is soldered at its first and last hole only; points between are where it bends or passes through the board. A direct wire is laid straight from one to the other, at any angle, over what is between them. A pin of a chip is wired on the back: its socket covers the hole on the front.

| Id | Kind | From | To | Via |
|---|---|---|---|---|
| w1 | black 26 AWG | M5 (back) | M4 (back) |  |
| w2 | black 26 AWG | N7 (back) | N4 (back) |  |
| w3 | black 26 AWG | G5 (back) | G7 (back) |  |
| w5 | black 26 AWG | D1 (back) | D2 (back) |  |
| w6 | black 26 AWG | B13 (back) | D13 (back) |  |
| w8 | green 26 AWG | J20 (back) | J13 (back) | K20 > K13 |
| w9 | green 26 AWG | J13 (back) | J9 (back) |  |
| w10 | red 26 AWG | G19 (back) | G14 (back) | H19 > 35.56,20.32 |
| w12 | red 26 AWG, direct | L7 (back) | J2 (back) |  |
| w13 | red 26 AWG, direct | G1 (back) | J2 (back) |  |
| w14 | red 26 AWG, direct | B2 (back) | C1 (back) |  |
| w15 | red 26 AWG, direct | C1 (back) | G1 (back) |  |
| w16 | red 26 AWG, direct | L7 (back) | J7 (back) |  |
| w20 | yellow 30 AWG, direct | J5 (back) | F7 (back) |  |
| w22 | white 30 AWG, direct | J18 (back) | I17 (back) |  |
| w23 | white 30 AWG, direct | I17 (back) | G17 (back) |  |
| w24 | white 30 AWG, direct | G16 (back) | I16 (back) |  |
| w25 | white 30 AWG, direct | I16 (back) | J15 (back) |  |
| w26 | white 30 AWG, direct | J19 (back) | D18 (back) |  |
| w28 | white 30 AWG | J19 (back) | L11 (back) | L19 |
| w29 | white 30 AWG, direct | L11 (back) | K12 (back) |  |
| w30 | white 30 AWG, direct | D15 (back) | J14 (back) |  |
| w31 | white 30 AWG | J14 (back) | N12 (back) | N14 |
| w32 | white 30 AWG, direct | M11 (back) | N12 (back) |  |
| w33 | yellow 30 AWG | G18 (front) | C18 (front) | F18 > F19 > C19 |
| w34 | yellow 30 AWG | C18 (front) | B3 (back) | A18 > A18 > 7.62,2.54 |
| w35 | yellow 30 AWG | C15 (front) | B4 (back) | A15 > A4 > A4 |
| w36 | yellow 30 AWG | G15 (front) | C15 (front) | F15 > F14 > C14 |
| w37 | white 30 AWG, direct | E3 (back) | G2 (back) |  |
| w38 | white 30 AWG, direct | G3 (back) | G2 (back) |  |
| w43 | red 26 AWG, direct | J2 (back) | G14 (back) |  |
| w44 | red 26 AWG, direct | H13 (back) | G14 (back) |  |
| w45 | green 26 AWG, direct | I13 (back) | J13 (back) |  |
| j1 | bare jumper | M7 (back) | M8 (back) | |
| j2 | bare jumper | N17 (back) | M17 (back) | |
| j3 | bare jumper | M16 (back) | N16 (back) | |
| j4 | bare jumper | E2 (back) | F2 (back) | |
| j5 | bare jumper | F2 (front) | F3 (front) | |

## Wire length per net

Longest single wire first. Long wires on strobes, clocks and resets are worth a look.

| Net | Wires | Total mm | Longest mm |
|---|---|---|---|
| PH1 | w33, w34 | 73 | 51.7 |
| PH2 | w35, w36 | 62.8 | 41.6 |
| +5V | w10, w12, w13, w14, w15, w16, w43, w44 | 141.3 | 37.4 |
| /GN1 | w26, w28, w29 | 62.4 | 31.4 |
| -10V | w8, w9, w45 | 53.6 | 28.9 |
| /GN2 | w30, w31, w32 | 52.3 | 21.5 |
| /OSC | w20 | 17.4 | 17.4 |
| GND | w1, w2, w3, w5, w6 | 52.9 | 13.6 |
| /S | w37, w38 | 20.2 | 11.7 |
| /DOUT1 | w22, w23 | 20.7 | 11.1 |
| /DOUT2 | w24, w25 | 20.7 | 11.1 |

## Footprint warnings

None.

## What this report does not check

- Solder bridges, shunts and links on the board (on the DINO Proto card: JP1, JP2, JP3): they are set by hand and are not in the layout.
- Whether a wire that lies flat along rows passes under or over a part's body. (A direct wire is laid round the parts, and a check warns of one that runs through a part.)
- Whether the circuit is right, its timing, or anything analog (wire length, routing beside a clock, decoupling).

`layout.json` sha256: `d3311d5432703baab6fe44a7bb2b73ef4d0f9442152aa9fa53302a5c4b201bed`
