#!/bin/sh
# Export each power-board part as its own STEP (KiCad origin (100, 100)) for the
# enclosure fit check. Re-run after any change to hardware/mcs-power/mcs-power.kicad_pcb.
set -e
cd "$(dirname "$0")"
K=/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli
PY=/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3
PCB=../../mcs-power/mcs-power.kicad_pcb
rm -rf out/power_parts && mkdir -p out/power_parts
REFS=$("$PY" -c "
import pcbnew
b = pcbnew.LoadBoard('$PCB')
print(' '.join(f.GetReference() for f in b.GetFootprints()
               if not f.GetReference().startswith('H') and not f.IsDNP()))" 2>/dev/null | tail -1)
for r in $REFS; do
  "$K" pcb export step --no-board-body --no-dnp --user-origin 100x100mm \
    --component-filter "$r" -f -o "out/power_parts/$r.step" "$PCB" >/dev/null 2>&1
done
ls out/power_parts | wc -l
