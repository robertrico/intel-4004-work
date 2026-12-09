# SPICE lessons (KiCad simulator)

> **Status 2026-12-09:** the power sheet simulated here is the harness's 0 / 15 V sheet; the harness is abandoned. The lessons and the ngspice method stand. The calculator's power sheet (`hardware/calculator/power.kicad_sch`) has not been simulated.

Self-taught sequence. Tool: KiCad 10's built-in simulator (ngspice). LTspice was tried first on 2026-11-25 and dropped: the Mac build is the Windows program under CrossOver, menus render as "...", batch mode hangs on a Z: path, and the input state got stuck. KiCad is already the schematic tool here, so the simulator lives where the drawings live.

Scratch project: `hardware/spice-tests/` (root sheet holds lessons 1 and 2, sub-sheet `power` holds lesson 3) (not the host-interface project; that one has parts with no SPICE models and the simulator runs the whole hierarchy).

## How it works

- Inspect > Simulator opens the simulator window. It simulates the **whole project** from the root sheet, never one sheet.
- "New simulation tab" (first toolbar icon) picks the analysis. Transient (TRAN): time step and final time. Run is the play button.
- Probes: voltage probe icon then click a wire; current probe icon then click a part. Signals list on the right: Plot checkbox shows or hides a trace. Right-click a signal > Add measurement for max, min, average.
- Power symbols (`+5V`, `GND`) are **names only**. They supply nothing. Only `Simulation_SPICE` sources (VDC, VPULSE, VSIN, ISOURCE...) make volts. `GND` is the exception: it is SPICE node 0 and every circuit needs one.
- Net labels (`L`) name the traces: `V(/vc)` instead of `V(Net-_R1-Pad1_)`.
- `Device:R`, `Device:C`, `Device:L` simulate with no setup. Diodes, FETs, and anything exotic need a model: symbol Properties > Simulation Model tab.
- Source parameters appear in the Sim.Params field as short names. VPULSE: `y1` initial, `y2` pulsed, `td` delay, `tr` rise, `tf` fall, `tw` width, `per` period.
- Units: `k`, `Meg`, `u`, `n`, `p`, `m` (milli). `10M` is 10 milliohm. Mega is `Meg`.
- No `.step` in ngspice. Change the value, rerun. Sweeps from the command line use a shell loop.

## Lesson 1: 5 V and a resistor

`Simulation_SPICE:VDC` value 5, `Device:R` 1k, `power:GND`. TRAN 1u step, 1m stop. Probe: 5 V, 5 mA, 25 mW.

First attempt used a `+5V`-style power symbol instead of VDC and read 0 V everywhere: see "names only" above. Done 2026-11-25.

## Lesson 2: RC charge and VPULSE

VPULSE `y1=0 y2=5 td=0.1m tr=1u tf=1u tw=0.4m per=1m`, R in series, 1u to ground, label the cap node `vc`.

- R = 1k: tau = 1 ms, pulse is 0.4 ms, so vc ramps almost straight to 5 x (1 - e^-0.4) = 1.65 V (sim: 1.62 V), then decays.
- R = 100: tau = 0.1 ms, full charge by 4 tau = 0.4 ms, flat top, mirror-image discharge. P(V1) peaks at -250 mW = 5 V x 50 mA inrush at the edge.

That inrush is what the TMR 1-0513 sees charging the 47 uF on the 15 V rail. Done 2026-11-25.

## Lesson 3: the power sheet

Sheet 1 of the host interface rebuilt with simulation parts, in sub-sheet `power` of the scratch project.

Stand-ins: VDC 5 V, `R` 1 ohm (polyfuse MF-R025 cold), `C` 100u; the TMR 1-0513 as VDC 15 V behind `ROUT1` 1.25 ohm (0.5 % load regulation as ohms; no vendor model exists, and the 80..87 mA foldback, 110 mVp-p ripple and UVLO are not modelled, they are Stage 0 bench tests); `C` 1u, `C` 47u with a separate 0.5 ohm `R` for ESR (ngspice's ideal capacitor takes no `esr=` parameter); `D_Zener` D1 as the 1N4745A clamp, model `is=1n rs=2 bv=16 ibv=15.5m`; LED string `D_Zener` D2 `is=1n rs=1 bv=5.6 ibv=45m`, `LED` D3 `is=1e-18 n=1.8 rs=5`, `R` 1k; dummy load `R` 1k (one Stage 0 load, change it by hand for 2 to 4); `IPULSE` `y1=0 y2=40m td=2m tr=1u tf=1u tw=2m per=10m` as the 4004 starting to draw. TRAN 5u step, 5m stop.

Snags hit, in order, each read off the simulator log:
1. A resistor still valued `R`: "can't find model 'r'". Every part needs a number.
2. `esr=0.5` on a capacitor: "unknown parameter". Use a series resistor.
3. Diode parameters typed into Sim.Params with no device type: "could not find a valid modelname". Use Simulation Model tab, Built-in, Device Diode, so KiCad writes the `.model` line.
4. IPULSE parameters named `i1 i2`: KiCad's pulse names are `y1 y2 td tr tf tw per` for current sources too.
5. Rail at 9.44 V with 4.4 A through D1: the diode conducting forward although the drawing had the bar on the rail. Field **Sim.Pins** read `1=A 2=K` while the symbol's pin 1 is K. KiCad's default diode mapping had the pins backwards for `Device:D_Zener`. Fix: Sim.Pins `1=K 2=A` on every diode. Also `ibv=15.5` meant 15.5 amps; `15.5m`.
6. LED string at 12.7 mA with 0.44 V across D2: a forward drop, not a 5.6 V zener. D2 still had the pins swapped.

Results, all matching pencil: v15 14.972 V idle, 14.922 V during the 40 mA pulse (50 mV = 40 mA x 1.25 ohm), I(Rout) 22.6 to 62.6 mA, LED 7.67 mA, D2 drop 5.56 V, LED drop 1.74 V, D1 1 nA. Step corners rounded by tau = 1.25 ohm x 47 uF = 60 us.

Done 2026-11-25.

### Lesson 3 experiment: the clamp zener's tolerance

D1 breakdown voltage stepped by hand through the 1N4745A band (15.2 to 16.8 V at 15.5 mA) and below it. Rail 14.97 V, one dummy load, no chip. Unit trap on the way: `bv=15.2m` is 15.2 millivolts and silently does nothing; volts take no suffix.

| bv | D1 current | D1 power | Rout total |
|---|---|---|---|
| 16.0 | 1 nA | 0 | 22.6 mA |
| 15.2 | 2.3 uA | 34 uW | 22.6 mA |
| 15.0 | 3.4 mA | 51 mW | 26.0 mA |
| 14.9 | 20 mA | 300 mW | 42.6 mA |

Three tenths of a volt of zener tolerance spans "off" to "eating the supply".

Datasheet check, 2026-12-01 (`datasheets/1N4728A-1N4758A-onsemi.pdf`): the 1N4745A row gives Zz 16 ohm at 15.5 mA and Zzk 700 ohm at 0.25 mA. Z x I is about 0.2 V at both points, so the real knee runs roughly I = 15.5 mA x exp((V - Vz) / 0.2 V). ngspice's default diode breakdown uses the 26 mV thermal voltage, about eight times steeper, which is why the table above shows 2.3 uA for a 15.2 V part at 14.97 V where the datasheet slope predicts about 5 mA. Shape right, magnitude wrong by three decades. A truer model would set `nbv` so the breakdown slope matches 0.2 V per factor e. Datasheet-slope estimates at the TMR's worst-case peak of 15.28 V: top-of-band part (16.8 V) 8 uA, typical (16 V) 0.4 mA, bottom (15.2 V) 10 mA. Bench, same day: zener A read under 50 nA all the way to 15.2 V, 146 uA at 15.39 V and 623 uA at 15.41 V. Knee near 15.4 V, about 14 mV per factor e. So the datasheet-maximum slope was a worst case by an order of magnitude, ngspice's 26 mV default was closer to this part than the 0.2 V estimate, and a part near the bottom of its band still draws nothing 200 mV below its knee. The risk in the table above needed 0.3 V of margin; the real part has it. With the 4004's 40 mA on top of the last row, 83 mA, inside the TMR's 80 to 87 mA foldback band. SPICE's knee is a sharp exponential and a real zener's is softer, so the sim gives the shape of the risk, not the number. Decision pending one bench measurement: D1 current at 15.0 V in Stage 0 Part A. Tens of uA, keep it. Milliamps, swap to 1N4746A (18 V, still under the 4004's 20 V absolute maximum) or leave the clamp off and trust the regulated TMR.

Done 2026-11-25.

## Lesson 4: comparator level shift, both directions

Goal: see the receive stage work in simulation before the clock sheet. Done first from the command line against KiCad's own `libngspice` (`hardware/spice-tests/cli/ngrun.py <netlist>`, same engine as the GUI, loads the code models by hand), then to be rebuilt as sub-sheets `shift_down` and `shift_up` of the scratch project.

**Comparator model.** `Simulation_SPICE` has no comparator and no open-collector part; its `OPAMP` is push-pull with POLE 20 Hz (slews 9 V/us, a fake delay; `POLE=2k` if you use it). TI's LM2901 model downloads with no login: literature number SLCJ010C, "LM2901 and LM339 PSpice Model (Rev. C)", saved as `hardware/spice-tests/models/lm2901.lib`. Subckt `LM2901 IN+ IN- Vcc GND OUT`. It needs PSpice compatibility (Simulator > Settings, or `set ngbehavior=psa`) for its `VALUE={IF()}` sources and VSWITCH models. KiCad symbol `Comparator:LM2901` unit A maps 5=IN+ 4=IN- 3=Vcc 12=GND 2=OUT.

What the model is, read from the file:
- Behavioural. The propagation delay is a transmission line with `TD=1u`: 1.0 us every edge, whatever the overdrive. Datasheet: 1.3 us typical at 5 mV overdrive, about 300 ns at large overdrive. The sim delay is the model's number, not physics. M8 stays on the bench.
- An input-range check: any input above Vcc minus 2 V or below GND minus 110 mV floats the output to mid supply. TI's own comment: "The real device will NOT do this." A 15 V input into a 15 V comparator trips it (output sat at 7.4 to 9.8 V). 13.0 V also trips, right at the edge. 12.5 V is clean.
- Output transistor 60 ohm, 0.5 pF on each pin, 3.5 nA input bias, 0.37 mV offset.

**Down, 15 V in to 5 V out** (sheet 5 of the host interface). VPULSE through 10k into IN-, reference 3.0k/10k from 15 V on IN+ (11.538 V), 2.2k pull-up to 5 V, 1M from output to IN+. Pulse top 12.5 V to stay inside the model's range check.

| | |
|---|---|
| output high / low | 5.01 / 0.14 V |
| reference with output high / low | 11.523 / 11.512 V |
| threshold, slow ramp, input rising / falling | 11.524 / 11.512 V, 12 mV hysteresis |
| input crossing to output edge, both directions | 1.01 us (the model's fixed TD) |

Hysteresis is 12 mV, not the 33 mV in the plan. Pencil: Thevenin of 3.0k/10k is 2.31k, shift = output swing x 2.31k / 1M = 5 V x 0.0023 = 11.5 mV. The 33 mV figure assumed a 15 V output swing. With a 3.3 V pull-up: 7.6 mV. The reference also sits about 20 mV below its no-feedback value in both states, since the output is always below it.

A fast ramp fakes extra hysteresis: 35 mV/us x 1 us delay adds 35 mV each side. Use a ramp under 1 mV/us when measuring thresholds, in the sim and on the bench.

**Variant: divided input.** 15 V straight into the LM2901 is outside the datasheet common-mode range (Vcc minus 1.5 V = 13.5 V). The chip is rated to take it (inputs to 36 V, and the output stays correct while the other input is in range) but it is uncharacterised territory, and the model refuses to say. Tried 10k series plus 47k to ground on the input (15 V becomes 12.37 V) with the reference moved to 5.6k/10k (9.60 V) to hold the threshold:

| | |
|---|---|
| threshold, input rising / falling | 11.642 / 11.620 V, 22 mV hysteresis |
| delay | 1.01 us, unchanged |

Threshold lands 0.1 V above the original, from the E24 ratio. Hysteresis doubles because the divider scales the reference step back up by 57/47 and the stiffer 5.6k/10k Thevenin (3.6k) moves more. Whether the divider is needed is bench item M12.

**Up, 5 V in to 15 V out.** VPULSE 0 to 5 V through 10k into IN+, 2.5 V reference from two 10k on IN-, 4.7k pull-up to 15 V, load capacitor on the output.

| load | rise 10 to 90 % | fall 90 to 10 % |
|---|---|---|
| none (model's 1 pF) | 11 ns | under 1 ns |
| 20 pF | 216 ns | 3 ns |
| 100 pF | 992 ns | 14 ns |

2.2 x RC to the nanosecond. The fall is the 60 ohm output transistor; the rise is the pull-up alone and nothing else helps it. That asymmetry is why the bus lines get a P-FET.

**KiCad build, sub-sheet `shifter`, 2026-11-25.** Same circuit in the GUI. Snags: VPULSE minus pin left floating (log showed `unconnected-_v6-pad2_ 99.67 V` and the input nodes riding at 99.67 V with it; a floating source node takes any voltage the solver likes); D1 on the power sheet still at `bv=14.9` from the lesson 3 experiment, eating 20 mA; and the power sheet's 47 uF / ESR pair aborting at the first step with "Timestep too small". The simulator always runs the whole hierarchy, and there is no sheet-level exclude, so: select everything on the other sheets, right-click > Attributes > Exclude from Simulation. GUI readings matched the command line: vout low 138 mV, ref 11.512 / 11.523 V, delay 1.01 us each way. Delay read with two cursors (Cursor 1 on vin, Cursor 2 on vout, the Diff row), pairing the input rising edge with the output falling edge; the first attempt paired unlike edges and read 3.02 us. Swapping IN+ and IN- as an experiment made the stage non-inverting, same levels and delay, with the 1M feedback then working against itself.

With y2=15 the model does what it warned about: vout jumps to 7.5 V the instant vin reaches 15 V (the range check bypasses the delay line), spikes to 9 V, sits at 7.5 V, then on release drops to 0.14 V for 1 us (the delayed "input high" state arriving) before rising to 5 V, with 340 mV undershoot. None of it is the chip. Bench item M12.

**The delay, in context.** 1.0 us is two of the host's 489 ns ticks and most of a 1.35 us 4004 clock period. The datasheet puts the real part near 300 ns at this overdrive (3.5 V) and 1.3 us at 5 mV. A constant delay is a pipeline the host waits out; skew between channels and delay that grows on soft 4004 edges are what hurt. If the bench (M8) reads over 500 ns, the swap is LM311 (165 ns, 36 V supply, open collector). Anything faster needs a 5 V comparator and a divided input.

Netlists: `hardware/spice-tests/cli/lesson4_*.cir`. Down done in the GUI 2026-11-25; `shift_up` still to build.

## Lesson 5: the clock edge at the 4004 pin

Sub-sheet `clock_edge`. The counter chain has no models in KiCad and gets checked on the scope; this lesson is the analog end, the CD4504B output into the clock pin, which is where the timing margin is spent.

**Source.** Two VPULSE as the LS00 outputs: y1=5 y2=0 (rest high, pulse low), tw=489n, per=1.956u, tr=tf=5n, td 1u for /phi1 and 1.978u for /phi2 (two ticks later). Checked alone first: fall to fall 978 ns, phi1 rise to phi2 fall 489 ns. Traps hit: y1/y2 backwards twice, a round 2u delay that the edge cursor exposed as 22 ns late, a space in `1.956 u`, a 10k load wired under the source instead of across it, and the pin capacitors landing on the TTL nets. Edge time of the source: not in any doc, so tested for sensitivity instead of hunted (5n and 15n give the same answer).

**Stand-in for the CD4504B.** TI has no model (Harris design). SCHS069D static table at 15 V: IOL and IOH 3.4 mA min, 6.8 typ at 1.5 V from the rail, giving 440 / 220 ohm. Dynamic table: transition time 40 typ / 80 max into 50 pF, which is 364 / 727 ohm by 2.2 RC, about 1.65 x the static figure because a MOSFET near the rails delivers less than its 1.5 V point. The dynamic numbers reproduce a measured datasheet point, so the stand-in uses them. Built as two `Simulation_SPICE:SWITCH` per phase (pins 1,2 contact, 3,4 control, closes when V(3) - V(4) > thr): top switch v15k to the pin, control phi against GND, `thr=2`; bottom switch pin to GND, control a 2 V VDC (`vth`) against phi, `thr=0`. A negative `thr` on a reversed control did not work; the reference source does. 30 pF on each pin (4004 pin 14 to 20 pF plus wiring). TRAN 1n step and 1n max step; the default max step put 30 ns between points and hid the edges.

**Reference levels.** The clocks are low-going pulses. Width is measured 90 % of the way to low, at 1.5 V; the gaps 10 % of the way, at 13.5 V. Measured the other way round the same pulse reads 517 ns, longer than the tick, because an RC edge is asymmetric about its midpoint. Measurements go in the Measurement table by editing the cell text; KiCad 10 has no typed console.

| | typical, 364 ohm | worst, 727 ohm | 4004 limit | worst-case margin |
|---|---|---|---|---|
| edge, 90 to 10 % | 24 ns | 48 ns | 50 max | 2 ns |
| tφPW at 1.5 V | 469 ns | 445 ns | 380 to 480 | 65 |
| tφD1 at 13.5 V | 461 ns | 437 ns | 400 to 550 | 37 |
| tφD2 at 13.5 V | 461 ns | 437 ns | 150 min | 287 |

Predicted before the run: 24 / 48 ns edges, 465 / 441 for the intervals. Landed within 4 ns. The 489 ns tick holds at the worst-case driver, and the 30 pF pin buys about 28 ns over the doc's 50 pF estimate. The thin number is the edge: 48 ns against the 4004's 50 ns maximum, with the pin capacitance a guess. M6 becomes an edge-time measurement first. Done 2026-12-01.

Then: the DC sweep (sweep I1 from 0 to 100m, plot v15 against load current), and the clock sheet with a CD4504B stand-in.
