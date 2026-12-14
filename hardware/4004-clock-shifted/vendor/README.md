# Vendor CAD downloads

Symbol, footprint and STL for three parts, as downloaded 2026-12-14 (KiCad v6 export), unchanged. They are kept
for reference. The schematic does not use them: its parts come from `../4004_clock.kicad_sym` and
`../4004_clock.pretty`, and neither library table points here.

| Folder | Part | Why it is not used as it came |
|---|---|---|
| `ATF22V10C_15PU/` | U2 | Footprint `24P3_ATM` has the same pads as KiCad's `DIP-24_W7.62mm`. The symbol types pin 5 as an output; it is an input. |
| `BS170/` | Q2, Q4 | **The symbol's pin numbers are wrong: G=1, D=2, S=3.** The onsemi datasheet (`datasheets/BS170-onsemi.pdf`) is drain 1, gate 2, source 3. The footprint's legs are 1.27 mm apart, which fits no perfboard. |
| `TP0606N3_G_P003/` | Q1, Q3 | Pin numbers are right (source 1, gate 2, drain 3). The footprint is the formed-lead triangle, middle leg 1.27 mm forward: no perfboard hole there. |

What was taken from them: the TO-92 body's size, 5.19 x 3.67 x 5.33 mm in both STLs, which is what ProtoSnap now
draws, and the 24P3 package name.
