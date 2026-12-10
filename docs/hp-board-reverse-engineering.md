# HP MCS-4 Exerciser COS-2: reverse engineering plan

## Status, 2026-12-09

The static plan below is done and the board is powered. Since 2026-12-09 it is the project's 4004 test rig; the 3.3 V FPGA harness is abandoned.

- Rails from two bench supply channels, common = board GND: VSS +4.99 V, VDD −10.01 V at the 4004 socket. M11 closed: GND is 0 V.
- Clock is HP's own (9602 one-shots, a transistor push-pull stage per phase). Gaps come out short of the datasheet minimums, probably aged 9602 timing capacitors; the resting clock sits up to 0.4 V above VSS for about 120 ns after the other phase rises. Scope captures on the scope machine, prefix `2026-12-08_hp-board-`.
- 4004 alone fitted: SYNC toggles at 91.42 kHz (10.94 µs, 8 clocks of about 1.37 µs). Board draws 0.11 A with the 4004 in.
- Next: fit the 4001, then a logic analyzer on D0–D3; read out the 4001's ROM and disassemble it. Do not claim the system runs until ROM and RAM are proven.

### First bus decode, 2026-12-09 (4004 + 4001, no 4002)

Scope, SYNC on CH1 as trigger, two runs of two data lines (D1 D0, then D3 D2), each bit read at period start + 1.15 µs, below −1 V = 1, above +2 V = 0. Captures on the scope machine, prefixes `2026-12-09_hp-board-sync-d0-d1-clean-` and `2026-12-09_hp-board-sync-d2-d3-` (the long record's full 640-cycle table is `…-long_decode.txt`). Period labels assume SYNC low marks X3, so the seven periods after the SYNC fall are A1 A2 A3 M1 M2 X1 X2.

Electrical: 5,504 periods (192 + 192 + 5,120) with no sample between −1 V and +2 V, and no line changing state after 300 ns into a period. Highs +5.0 V, lows −6.8 to −7.2 V driven (to −10.6 V floating). Edges about 50 ns rising, 80 to 95 ns falling, all four lines. The D0 probe had read clipped earlier because it was dividing by 1 with the scope set to 10×; fixed before these runs.

The two runs were taken at different times; they are merged by loop position (A1 low bits, the carry into D2, and the jump target agree).

| Address | Byte | Instruction | Check |
|---|---|---|---|
| 059 | 21 | SRC P0 | |
| 05A | 84 | ADD R4 | |
| 05B | 85 | ADD R5 | |
| 05C | E0 | WRM | X2 at this position changes between passes: the accumulator being written |
| 05D | F6 | RAR | |
| 05E–05F | 74 59 | ISZ R4, 059 | next fetch is 059; 16 passes between exits, which is ISZ's wrap count |
| 060–061 | 7? 59 (D3 D2 only: 01xx 01xx, 01xx 10xx) | fits ISZ R5, 059 (75 59) | program returns to 059 in phase; recurs every 114 cycles = 16 × 7 + 2 |
| 062–063 | D3 D2 only: 01xx 00xx, 11xx 11xx | fits JUN/JMS into 0Cx–0Fx | after the fifth pass the program leaves to A2 = 11xx, then returns to 05x–06x into an 11-cycle loop |

So the 4004 fetches, executes and branches correctly and the 4001 returns consistent bytes. RAM is untested: with no 4002 fitted, the WRM writes go nowhere. A separate short shot caught a 5-cycle loop with A2 = 10xx, another part of the program; not decoded.

### With both 4002s fitted (2026-12-09)

Scope, CH1 SYNC, CH2–CH4 D0–D2, 7 ms record, 639 cycles, prefix `2026-12-09_hp-board-4002-d0-d2-` (table in `…-long_decode.txt`). No marginal samples, no late changes in 5,112 periods; levels unchanged (+5.0 V, −6.8 to −7.2 V), so the 4002s do not load the bus. SYNC period 10.935 µs (10.922 µs in the earlier long run).

The loop is unchanged: every A and M value matches the 4004 + 4001 runs, 16 passes between outer breaks, 114 cycles (1.2466 ms) break to break. The outer break now reads in full: 060–061 = **75 59, ISZ R5, 059** (D3 from the earlier run).

X2 and X3 show the 4004's internal values during execution:

| Addr | Instruction | X2 / X3 |
|---|---|---|
| 059 | SRC P0 | 000 / 000: R0, R1 |
| 05A | ADD R4 | X2 counts up one per pass: R4 |
| 05B | ADD R5 | X2 steps once per outer pass: R5 |
| 05C | WRM | X2 irregular: the accumulator being written (sum, rotate, carry) |
| 05E | ISZ R4 | X2 = R4, X3 = R4 + 1 |
| 060 | ISZ R5 | X2 = R5, X3 = R5 + 1 |

RAM is still unverified: this loop only writes (WRM) and a write never puts the 4002 on the bus. No outer exit in this record. R5's low three bits wrapped 111 → 000 at the fourth break without exiting, so D3 went 0 → 1 there; ISZ R5 falls through when R5 wraps 1111 → 0000, every 16 outer passes (about 20 ms). The earlier run's exit at its fifth break was the same event at a different phase, not a difference caused by the 4002s. Reading RAM back needs the code after the exit (the A2 = 11xx excursion and the 11-cycle loop) and all four data lines: logic analyzer work.

### DSLogic capture and decode, all four chips (2026-12-09)

DSLogic Plus behind the five-line 541 receiver (inputs wired direct, no series resistors), 500 ms at 10 MHz, untriggered, decoded with `tools/dec4004.py` (scope machine: `scope-captures/2026-12-09_hp-board-dslogic-01*`, CSV, trace, summary). 45,735 cycles, 38,368 instructions, SYNC period 10.900 to 11.000 µs (mean 10.933). 266 addresses read, **no address ever returned two different bytes**.

The program is a memory exerciser. Write loops fill RAM through SRC P0 + WRM: 059–061 (ADD R4, ADD R5, RAR) and 068–070 (SUB R4, SUB R5, CLB). Read loops read it back, and the 4002s answer:

| Addr | Instruction | X2 X3 seen (first values) |
|---|---|---|
| 0A4 | RDM | 11 22 33 … FF, then from 33: counting patterns; X3 = X2, the value landing in the accumulator |
| 0A7–0AA | RD0–RD3 (status characters) | 00 33 66 99 / 11 44 77 AA / 22 55 88 BB / 33 66 99 CC |
| 0B3, 0B6 | SBM | counting sequences |
| 0C2, 0C5 | ADM | counting and mixed sequences |
| 0FB | RDR (4001 input port) | F every time |

RAM reads return structured data, so both 4002s read and write. Other loops at 075–07F, 081–086, 088–08C, 09C–0A0, 0B2–0B9, 0C1–0C8; JUN 002 from 0D6 and 0DD.

The trace also runs code at 320–323, 71A–71F, 824–84E, C18–C19 and FFF. All eleven addresses there that were also read in page 0 return the same byte, so the 4001 ignores A3 and appears in every page; the program walks those pages on purpose. 255 of the ROM's 256 bytes are recovered in `hp-4001-0009-rom.md`.

Soak run, 5 s (456,582 cycles, 382,801 instructions, SYNC 10.900 to 11.000 µs): no address ever read two different bytes, the same 266 addresses and 75 jumps as the 500 ms run, every RAM read row the same as before. RDM, RD0–RD3, SBM and ADM return the same repeating sequences on every pass.

### Supply current, all four chips fitted (2026-12-09)

4004 + 4001 + 2 × 4002, bench supply readout: +5 V 0.28 A, −10 V 0.16 A. The +5 V figure also carries the board's 9602s, transistor stages and LED; the −10 V figure is the MOS load plus the clock pull-downs. Both 4002s went in together, so there is no per-chip split. The earlier 0.11 A with the 4004 alone was not recorded against a rail.

LED output: still not working with all chips fitted. Known broken, repair not attempted; not a sign of the 4002s' state.

Status lamp driver, from Rico's own trace (2026-12-09). The indicator is a small glass lamp or glass LED at the board edge beside the S.PASS / CON labels, one end to GND, the other to Q10's collector. Q10 ('348 NPN, E–B–C) takes U7 O3 on its base through a resistor, with resistors to −10 V. Q8 ('331 PNP, E–B–C) has its collector on −10 V. Between them is an empty 3-pad site, labelled S.PASS and CON, with adhesive residue on the top pad: one pad to +5 V, the middle pad through a resistor to Q8's base, the last pad to U7 O3. An earlier guess called it a missing PNP; the labels and the glue point to a switch or jumper instead, which would select +5 V or O3 for Q8's base. Traced further (Rico, 2026-12-09):

| Part | E | B | C |
|---|---|---|---|
| Q10 PNP | +5 V | U7 O3 through 4.7 k | lamp, other end GND (trace gap) |
| Q8 PNP | +5 V | U7 O0 through 10 k, and 8.3 k to the middle pad of the S.PASS / CON site | about 2.6 k to −10 V; 26 k to Q9 base |
| Q9 PNP | +5 V | 26 k from Q8 collector | TEST (measured 2026-12-09) |

TEST net: 4004 pin 10, Q9's collector and the TEST / U4-10 edge pin, nothing else on the board (no pull-down resistor found). Q9 only pulls TEST to +5 V (logic 0). Yet the captures took both JCN T1 at 045 and JCN T0 at 04B, so TEST did read 1 while Q9 was off with the edge pin unconnected: something pulls it toward −10 V, probably inside the 4004 or a leakage path. Check: scope the TEST edge pin while running. Do not tie the TEST pin straight to −10 V while the board runs: when Q9 is on it shorts +5 V to −10 V through Q9; use 10 k or more.

The lamp is incandescent: 6 Ω both ways, no diode drop. **Fault found: a gap in the lamp's trace leaves it out of circuit.** Bridged 2026-12-10 (Rico): the lamp now flickers, very faintly, with the site open, as predicted for continuous running (about 5.9 ms on every 115 ms). Q10 lights the lamp when O3 = 1 (pulled low).

Q8 and Q9 form two inverting stages, so Q9 is on (its pin at +5 V) when O0 = 0, and off when O0 = 1. Q9's output is on TEST (U4-10, the 4004's pin 10), so this is a loopback: the WALK loop writes the chip 0 port at 040 and branches on TEST at 045 and 04B, which matches TEST changing in the captures.

The empty site, read against the code (inferred): middle pad to O3 adds O3 into Q8's base (about −3 V with O0 = 0 and O3 = 1, so Q8 on), making TEST = 1 whenever O3 = 1. The pass that writes 8 sets O3 and then loops at 0D3 while TEST = 1, so the board would stop there with the lamp lit: a single-pass mode, which fits the S.PASS label. Middle pad to +5 V, or open as now, leaves O3 out and the program runs continuously, as captured (0D3 never looped).

Switch played through the code (inferred, from the ROM and the traced circuit). WALK, every pass: STC, then three steps writing U7's port 0001, 0010, 0000. Step 1 sets O0, Q8 on, Q9 off, TEST reads 1, JCN T1 at 045 taken; step 2 clears O0, Q9 on, TEST reads 0, JCN T0 at 04B taken; step 3 exits at 049 with A = 0. The capture counts match: 03F/83F three times per pass, 045 and 04B once each. WALK never sets O3, so the switch does not change it. Q8's base with the switch: to +5 V, Q8 still follows O0 (O0 = 1 gives about −1.8 V at the base); to O3, Q8 is on if O0 or O3 is 1.

| | Middle to +5 V (S.PASS pad) or open | Middle to O3 (CON pad) |
|---|---|---|
| End of pass, flag 0 | port 0010, flag set, restart | same |
| End of pass, flag 1 | port 1000: lamp on; O0 = 0 so TEST = 0, 0D3 falls through, restart; WALK clears O3 5.9 ms later | port 1000: lamp on; O3 pulls Q8 on, Q9 off, TEST = 1, the 4004 loops at 0D3 with the lamp lit |
| Result | runs forever, lamp flashes about 5.9 ms every 115 ms | stops after one or two passes (depends on the flag after reset), lamp steady | Clock stage Q1–Q6: Q2/Q5 2N3904, Q3/Q6 '348 NPN, Q1 '344 and Q4 '331 PNP, all E–B–C, diode-tested matched in pairs. Q7 and Q9 not yet described.

Silkscreen (photo IMG_2559, 2026-12-09): S.PASS sits by the pad nearer Q8/Q9, the second label by the pad nearer Q10. The second label is CON, not COM (confirmed on the board by Rico): continuous. So the site is an SPDT switch, common in the middle, S.PASS (single pass) and CON (continuous) throws. Pads measured (Rico, 2026-12-09): **S.PASS pad = +5 V, CON pad = U7 O3.** That is the opposite of the model above, which predicts the halt on the O3 throw. The capture fixes the polarities: WALK step 1 writes O0 = 1 and the 4004 then takes JCN T1, so a 1 on a 4002 output is the low voltage and Q9 off reads as TEST = 1, as assumed. Worked backwards: the only halt in the ROM is 0D3, which needs TEST = 1 after the 1000 write, so Q8 must be pulled on while O0 sits at +5 V. Middle at +5 V can never do that, whatever the drive strengths; only middle on O3 can. So the O3 pad is the single-pass connection. The likely reason the label sits by the other pad: a toggle switch connects its common to the terminal opposite the lever, and the silkscreen marks the lever direction. Open: settle on the bench, clip the middle pad to each throw in turn and watch for the 0D3 loop on the DSLogic. The table above is the model's prediction, not a result.

What the ROM writes to the 4002 output ports (from `hp-4001-0009.asm`). Bank: the only `DCL` is in `PORT` (0F7), called five times from 039 with R4 = 0 and carry set; it selects CM-RAM1, 2, 3, 0, 0 and leaves bank 0, so every RAM instruction runs on CM-RAM0. Both 4002s answer there: chip 0 returns the RDM data, chip 1 returns the RD0 flag at 0CA. Chip number is X2 bits 3–2 of the SRC, matched against each 4002's P0 pin (both are P4002-1, so P0 low = chip 0, P0 high = chip 1).

- Chip 1 (P5 = 41/42, SRC X2 = 4, seen in the trace): `STEP` writes 1 at 004, 2 at 066, 4 at 062; 028, 073, 095 and 0C0 write 0. O0 is 1 only from 004 to 028, about 60 cycles (0.65 ms) of each 57 ms pass. O3 is never written 1. Status character 0 of register 0 holds the pass toggle (WR0 at 0D2/0D8, RD0 at 0CA).
- Chip 0 (P0 = 10 at 0CE/0DA, P2 = 00 at 03D): the WALK loop at 03F–051 shifts a bit across the port, and the end of each pass writes 8 (O3 = 1) or 2 (O1 = 1), alternating, held into the next pass until WALK at 040, 541 cycles (5.9 ms) later, measured in the trace from 0CF to 840. All the RAM data tests run in chip 0.

U7, the 4002 whose O0 and O3 feed the LED driver, has P0 tied to +5 V (Rico, 2026-12-09), so it is chip 0. The LED driver therefore sees the WALK pattern and the end-of-pass toggle: O3 = 1 from the 8 write until WALK, about 5.9 ms of every second pass (115 ms), so the lamp gives a short flash about 9 times a second in continuous running; O0 = 1 only in WALK's first step. The O3 pad of the empty S.PASS / CON site is the easy place to scope it. The other 4002 (P0 to −10 V) is chip 1.

### Watching the bus: levels and the receiver

- On a scope, ground clip on board GND: highs about +5 V, lows between −1.5 and −10 V (−7 to −1.5 V at the datasheet's 0.5 mA load; deeper unloaded). Negative logic: a 1 is the negative level.
- Test points are raw bus: continuity confirmed from the DATA test points to the chip pins (Rico, 2026-12-09). The board's discrete transistors are level shifters for the two clock phases and for an LED output, not test-point buffers.
- Receiver from parts on hand, for the DSLogic Plus (rated −0.9 to +6 V, so it cannot take the raw bus): per line, 20 k in series (two 10 k from the drawer) from the test point into a 74AHCT541 input. 541: VCC +5 V, GND to board GND, OE pins 1 and 19 to GND, unused inputs to GND, 0.1 µF at the pins. Two 541s (both harness spares) take 12 lines: D0–D3, SYNC, CM-ROM, CM-RAM0–3, φ1, φ2. The 541's input clamp holds its pin near −0.6 V. 20 k sets the load on a driven low at about 0.32 mA, inside the 0.5 mA the 4004's VOL is rated at, and lets a floating low line drift only about 0.5 V in the 150 ns bus hold time. Edge delay is small because the 541 side only swings −0.6 to +5 V: about 0.1 to 0.2 µs to cross the threshold. (An earlier version said 10 k for edge speed; 10 k loads a low at about 0.64 mA, past the rated 0.5 mA.) TI's IIK limit of −20 mA is from memory; confirm in the datasheet. Output is non-inverting; a 541 low is a 4004 logic 1. Analyzer GND to board GND; 541 outputs are 0 / 5 V, so any TTL or 3.3 V threshold works.
- First build, as built and captured 2026-12-09: five lines, D0–D3 and SYNC, wired **direct** from the test points into 541 pins 2–6 (no series resistors), outputs 18–14 to DSLogic ch0–4, OE to GND, VCC and GND from the HP board. Without the resistors the 541's input clamp diodes sit on the bus and hold every logic 1 near −0.6 V on those five lines, against the −0.5 V the MCS-4 chips need (VSS − 5.5 V). Both captures (500 ms, 5 s) still decoded with zero conflicts, so it worked on about 0.1 V of margin. Since 2026-12-10: 47 k in series on each of the five lines, at the 541 end (the HP edge pins won't take a clip-on part); the bus reads normally on the scope with them in. The clamp level was not measured.
- Minimum build, one 541 (preferred): 8 lines, one resistor each from the harness pull list. Pins 2→18 D0, 3→17 D1, 4→16 D2, 5→15 D3, 6→14 SYNC, 7→13 CM-ROM (47 k each), 8→12 the CM-RAM line the 4002s use (beep 4002 pin 11 to the edge test points to find it), 9→11 φ2 (22 k each). 47 k loads a driven low at about 0.14 mA; threshold crossing about 0.2 µs. SYNC alone gives period boundaries (clock steady to about 0.1 %); φ2's rising edge is the bus latch point. DSLogic ch 0–7 on pins 18–11.
- Goal: shift D0–D3 (then SYNC, CM-ROM, CM-RAM) into a 5 V IC, part not picked, for a clean TTL read to analyze. A modern logic analyzer or MCU input cannot take the negative swing. Not designed yet; receive only, one direction.
- **Do not clamp the bus itself** (the first build did, and ran on the margin below). A diode or CD4049 input straight on a DATA line holds the low near −0.6 V, and the 4004 needs −0.5 V or lower (VIL max, VSS − 5.5 V) to read a 1, so the clamp breaks the board being watched. Put a series resistor (22 k to 47 k) at each test point first, then the clamp or the CD4049 input on the far side. Output is inverted.

the boards' owner has no documentation for this board. The board is the only source. Goal: a complete schematic and a parts list with every part identified, before any power. All work power off, with a multimeter, a magnifier and good light. Same method afterwards for the Pro-Log card.

## 0. Record before touching

- Photograph both sides, square on, high resolution, good lighting. Also each IC, transistor and passive close up for markings.
- Build a reference designator map. The silkscreen has U1 to U7 and Q1 to Q10; give every unlabelled part a designator (R1.., C1.., D1..) on a printout of the photo.
- Note the edge test points by name: ground symbol, +5V, DATA 0 to 3, CM-RAM 0 to 3, CM-ROM, TEST, U4-10, S.PASS, CON, SYNC, CLOCK φ1, φ2.

## 1. Known parts first

Pinouts from datasheets, so they anchor the tracing:

| Ref | Part | Datasheet source |
|---|---|---|
| U4 | C4004 | Intel 4004 datasheet ([bitsavers](http://www.bitsavers.org/components/intel/MCS4/)) |
| U5 | P4001-0009 | MCS-4 User's Manual, Feb 1973 ([bitsavers](http://www.bitsavers.org/components/intel/MCS4/)) |
| U6, U7 | P4002-1 | MCS-4 User's Manual |
| U1, U2, U3 | 9602 dual one-shot (Fairchild, F7328) | Fairchild 9602 / National DM9602; the shelf has DM9602N to compare |

MOS supply pins to trace from: 4004 pin 5 VSS, pin 12 VDD. 4001 and 4002: confirm VSS and VDD pin numbers from the manual before probing (16-pin, VSS and VDD are not in the same positions as the 4004). 9602: pin 16 VCC, pin 8 GND.

## 2. Supply nets

Continuity mode, power off, all chips in place is fine for continuity (resistances will be odd, beeps on true copper only).

1. Ground-symbol pin to: 9602 pin 8, 4004 pin 12, 4004 pin 5. Record which beeps.
2. +5V pin to: 9602 pin 16, 4004 pin 5, 4004 pin 12.
3. 4004 pin 12 (VDD) to every edge pin, CON and S.PASS included, and to every pad of the top-right glass diode and the large axial cap.
4. Confirm 4001 and 4002 VDD and VSS land on the same nets as the 4004's.
5. Result: a table of nets (0 V, +5, VDD) and where each enters the board. Answers whether ground is TTL 0 V or VDD.

## 3. Identify unknown parts with the meter

**Transistors with unknown markings (Q1 to Q10).** Out of circuit is ideal but desoldering is not on the table, so in circuit with care, and confirm anything odd by comparing two identical positions.

- Diode-test mode. A bipolar transistor is two diodes sharing the base. Find the pin that conducts (about 0.5 to 0.7 V) to both other pins in one polarity: that is the base.
- Red probe on base conducting to both: **NPN**. Black probe on base conducting to both: **PNP**.
- Of the two junctions, base-emitter usually reads a few millivolts higher than base-collector. That separates emitter from collector.
- If the meter has an hFE socket and a part ever does come out, it confirms type and gain.
- No diode behaviour, or conduction one way only between two pins: likely a JFET or MOSFET. Note it, do not guess.
- Record type, pinout and the marking (house numbers like HP 1854-xxxx are NPN and 1853-xxxx PNP in HP's numbering; look for the marking under magnification).

**Resistors:** read colour bands, then confirm in circuit with ohms; in circuit readings come out low when other paths are in parallel. Note both.

**Capacitors:** read the markings (the dipped tantalums, one partly reads "20 ... 15"). In circuit, ohms only to check for a short. No capacitance readings in circuit.

**Diodes:** diode test both ways. A zener reads as a normal diode forward; its zener voltage cannot be read with a meter, only with a current-limited supply later, out of the pre-power phase.

**The 6.8 axial (grey) and the dipped tantalums:** check each for a short across its leads. Tantalums of this age fail short. Any short is a replacement before power.

## 4. Trace the signals

From each 4004 pin outward, then from each test point inward. Continuity mode, one net at a time, highlight on a printout of the photo as you go. Order:

1. Clock: φ1 and φ2 test points back through the transistor drivers to the 9602 outputs. Note the timing R and C on each 9602 (pins for external R and C from the 9602 datasheet).
2. RESET: button, any RC, transistor, to 4004 pin 9 and the 4001/4002 reset pins.
3. TEST: U4-10 test point and its driver.
4. Bus: DATA 0 to 3 to 4004, 4001, 4002 (expect direct copper, no parts).
5. SYNC, CM-ROM, CM-RAM 0 to 3 to their test points; note any series resistors or buffers.
6. S.PASS and CON: what they connect to. That answers what S.PASS is.

## 5. Draw it

Redraw as a schematic, KiCad through Konnect (or on paper first). Commit the drawing and the parts table here. Send to the boards' owner for a second pair of eyes; they can check the logic while the meter work continues.

## Exit criteria before any power

- Every supply net known and its entry point identified.
- Every transistor typed and pinned.
- Every capacitor checked for shorts; failed ones replaced.
- Clock circuit drawn with its R and C values, with a predicted period and pulse width to compare against the scope later.
- Schematic reviewed with the boards' owner.
