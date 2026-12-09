# Calculator enclosure (FreeCAD, parametric)

Full design context, dimensions, height budget and open items: `docs/calculator-design.md`.

## Build

```
/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd -c "exec(open('calc_enclosure.py').read())"
/Applications/FreeCAD.app/Contents/MacOS/FreeCAD render_gui.py   # PNG renders, needs the GUI
find out -name '*.FCBak' -delete
```

Run both from this folder. `calc_enclosure.py` must end with `main()`.

## Files

| File | What |
|---|---|
| `calc_enclosure.py` | All geometry. Constants at the top; `MEASURE` marks guesses (keypad depth, key layout). Builds the printed parts, ghost parts, fit check, exports |
| `render_gui.py` | Opens the FCStd in the FreeCAD GUI and saves views to `out/*.png` |
| `out/report.txt` | Sizes, height stack, LCD-to-power-part gap, fit-check result |
| `out/pcb_mounting.csv` | PCB outlines and M3 hole positions (origin: board back-left corner, y down). Must match the KiCad boards |
| `out/<part>.step/.stl` | Parts in assembly position |
| `out/<part>_print.stl` | Parts rotated for printing, sitting on z = 0 |
| `out/calc_enclosure.FCStd` | Assembled model with ghosts, for viewing |

Printed parts: shell, tray, hood, window (better as cut 1.5 mm acrylic), label.

## Rules

- Fit check must print `fit check: clean` after any change.
- If a PCB constant changes (`PCB_HOLE_EDGE`, `PCB_EDGE_GAP`, `LOGIC_CORNER_R`, `POWER_CORNER_R`), move the KiCad holes/outlines to the new `pcb_mounting.csv` values (KiCad origin (100, 100), top edge = back of case).
- If renders don't update, kill a stale GUI instance: `pkill -f "FreeCAD.app/Contents/Resources/bin/freecad$"`.
- Use `optimalBoundingBox()`, not `BoundBox`, when placing parts on the bed.
