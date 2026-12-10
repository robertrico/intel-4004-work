"""Parametric enclosure for the 4004 calculator (first pass).

Run headless:
    /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd -c \
        "exec(open('calc_enclosure.py').read())"
or open it as a macro in the FreeCAD GUI (colors are applied when the GUI is up).

Axes: x to the right, y away from the user (front edge at y=0), z up. Units mm.

Printed parts: tray (bottom plate), shell (deck and walls), hood (raised,
tilted LCD housing that screws onto the back of the shell).
Ghost parts (not printed) stand in for the LCD, keypad, PCBs and the tallest
components, so the fit check can catch collisions.

Numbers marked MEASURE come from guesses, not from a datasheet or a part in hand.
"""

import math
import os

import FreeCAD as App
import Part
from FreeCAD import Vector as V

OUT = os.environ.get(
    "CALC_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else ".", "out"),
)
if not os.path.isdir(OUT):
    OUT = "/Users/hackbook/Development/intel-4004-work/hardware/calculator/enclosure/out"

# ---------------------------------------------------------------- parameters
WALL = 2.4          # side wall (6 perimeters at 0.4 mm)
CORNER_R = 5.0      # outer corner radius
T_FLOOR = 2.0       # tray plate
T_DECK = 2.0        # top deck of the shell
MARGIN = 4.0        # inside clearance from wall to the nearest part
GAP = 5.0           # between the left column and the keypad
KP_FRONT = 8.0      # wall to keypad front edge; clears the front corner screw bosses

# Logic and power PCBs sit on standoffs on the tray.
STANDOFF_H = 5.0    # clears through-hole leads on the PCB underside
PCB_HOLE_D = 3.2    # M3 clearance
PCB_HOLE_EDGE = 6.0 # hole center from the board edge (4.4 mm of board outside the hole)
# Logic board front corners are rounded (R10), clear of the front corner posts.
LOGIC_CORNER_R = 10.0
LOGIC_W = 125.0
LOGIC_FRONT_GAP = 3.0     # front edge to the front wall (the R10 corners clear the posts)
# Power board: hardware/mcs-power (2026-12-10). Square corners, M3 holes 6 mm in from
# both edges, plated and on GND. The case is sized around it, not the other way round.
POWER_W, POWER_D = 125.0, 52.5
POWER_CORNER_R = 0.0
POWER_J1_X = 108.4        # barrel jack center from the board's left edge (KiCad J1 x 208.4)
POWER_PARTS = "power_parts"   # per-part STEP ghosts exported from KiCad, see export_power_parts.sh
POST_CLEAR = 0.5          # square board corner to a corner post
LEAD_TRIM = 2.5           # power-part leads trimmed to this below the board
SCREW_HEAD = (5.5, 2.0)  # M3 pan head diameter, height
PCB_T = 1.6

# Surplus Sales 18R keypad: 2-3/4" x 3-3/4", 4 x 5 keys.
KP_W, KP_D = 69.85, 95.25
# It is a finished module with its own printed faceplate: it drops into a
# pocket in the deck and rests on a lip at its bottom edge.
KP_BODY_H = 8.0     # MEASURE: faceplate top to module underside
KP_FACE_ABOVE = 0.0 # faceplate top above the deck (0 = flush)
KP_UNDER = 2.5      # MEASURE: header pins below the module
KP_KEY_W, KP_KEY_D, KP_KEY_H = 9.5, 6.0, 3.0   # MEASURE: key caps, from the listing photo
KP_KEY_PITCH = (15.0, 15.5)                    # MEASURE
KP_KEY_ORIGIN = (12.0, 13.0)                   # MEASURE: first key center from left / top
KP_COLS, KP_ROWS = 4, 5
KP_CLEAR = 0.3      # per side, module to pocket
KP_LIP = 2.0        # support lip width under the module edge
KP_LIP_T = 1.5
KP_FRAME_T = 1.6    # pocket wall hanging from the deck
UNDER_KP_CLEAR = 8.5  # tallest part on the logic PCB under the keypad (socketed DIP)

# Left column: label on top, clear window below.
LC_W = 48.0
LABEL_W, LABEL_D, LABEL_DEPTH = 42.0, 14.0, 0.6
WIN_W, WIN_D = 40.0, 70.0
WIN_LEDGE, WIN_T = 2.0, 1.5   # 1.5 mm clear acrylic or PETG, flush with the deck

# Palm MC1602J-SYL, from the datasheet outline drawing.
LCD_W, LCD_D, LCD_PCB_T = 122.0, 44.0, 1.6
LCD_FRAME_H = 9.0             # PCB top to bezel top
LCD_BACK_H = 4.4              # below the PCB (15.0 max total)
LCD_HOLE = (3.5, 3.5)         # hole centers from the left and top edges; pitch 115 x 37
LCD_HOLE_PITCH = (115.0, 37.0)
LCD_BEZEL = (4.4, 1.3, 106.2, 35.6)   # x, y-from-top, w, h
LCD_VA = (8.0, 4.6, 99.0, 24.0)       # viewing area
LCD_CENTER_VA = True          # center the viewing area (not the module) in the case

# Hood
HOOD_D = 58.0       # depth along y (56 -> 58 so the deck edge clears L1 on the power board)
HOOD_TILT = 12.0    # degrees, display face tilted toward the user
HOOD_FRONT = float(os.environ.get("CALC_HOOD_FRONT", 20.0))  # front edge above the deck; raised for the power board's 22 mm parts
HOOD_T = 2.4        # wall and plate thickness
VA_OPEN_MARGIN = 1.0
LCD_BOSS_D = 5.0

# Fasteners: M3 throughout, plus a little glue for the window, label and keypad.
#   tray -> shell corners      M3 x 10 flat head, from underneath (countersunk tray)
#   shell tab -> hood          M3 x 8 pan head, from inside the shell (fit before the boards)
#   LCD PCB -> hood standoffs  M3 x 6 pan head
#   PCBs -> tray standoffs     M3 x 6 pan head
HOOD_BOSS_D = 6.0     # hood screw bosses on the inside of the hood front wall
HOOD_BOSS_H = 7.0
HOOD_SCREW_X = (0.22, 0.78)   # fraction of the case width
HOOD_TAB_W = 11.0     # shell tab the hood screw passes through
LCD_V_SHIFT = 1.0     # move the LCD up the face, clear of the hood bosses
FOOT_D, FOOT_DEPTH = 8.5, 1.0  # recesses for 8 mm stick-on rubber feet
JACK_CBORE_D, JACK_CBORE = 12.0, 1.2   # outside counterbore around the barrel jack hole
# Display face, below the screen: square ribs running left to right, full width.
# Cut as square grooves so the face stays flat on the bed (the hood prints face-down).
RIB = 1.2             # groove width = rib width
RIB_DEPTH = 1.0       # into the 2.4 mm plate
RIB_MARGIN = 1.6      # plain band at the front edge and under the screen opening
# Vents: square-ended slots, cool air in low at the front, warm air out high at the back.
VENT_W = 2.4          # slot width (narrower slots close up when printed)
VENT_PITCH = 4.8
INTAKE_Z = (9.5, 17.0)     # side intakes beside the chips: logic PCB top (8.6) to chip tops
POWER_Z = (6.0, 21.0)      # side slots beside the power board
FLOOR_SLOT_L = 18.0        # bottom-plate slots run front to back, rows of this length
FLOOR_ROW_GAP = 4.0        # solid band between rows keeps the 2 mm plate stiff
FLOOR_KEEPOUT = 1.5        # clearance from posts and feet
EXHAUST_MARGIN = 3.0       # hood back wall exhaust, inset from its bottom/top/sides
FIT = 0.2             # per-side clearance for drop-in printed inserts
SCREW_HOLE_D = 2.5  # M3 thread-forming into PLA/PETG
SCREW_CLEAR_D = 3.4
BOSS_D = 7.0
# Board edge to the inside of the side wall. Set by the corner posts: a square power-board
# corner must clear the post (which reaches BOSS_D - 0.5 in from the wall). Also lets air
# rise past the boards.
PCB_EDGE_GAP = BOSS_D - 0.5 + POST_CLEAR

# ---------------------------------------------------------------- derived layout
X0 = WALL + MARGIN
Y0 = WALL + MARGIN
LC_X0, LC_X1 = X0, X0 + LC_W
KP_X0 = LC_X1 + GAP
KP_X1 = KP_X0 + KP_W
KP_Y0, KP_Y1 = WALL + KP_FRONT, WALL + KP_FRONT + KP_D

PCB_Z0 = T_FLOOR + STANDOFF_H
PCB_Z1 = PCB_Z0 + PCB_T
KP_Z0 = PCB_Z1 + UNDER_KP_CLEAR + KP_UNDER       # keypad module underside
KP_Z1 = KP_Z0 + KP_BODY_H                        # faceplate top
H = KP_Z1 - KP_FACE_ABOVE                        # deck top = overall body height

LABEL_X0 = LC_X0 + (LC_W - LABEL_W) / 2
LABEL_Y1 = KP_Y1
LABEL_Y0 = LABEL_Y1 - LABEL_D
WIN_X0 = LC_X0 + (LC_W - WIN_W) / 2
WIN_Y1 = LABEL_Y0 - 5.0
WIN_Y0 = WIN_Y1 - WIN_D

HOOD_Y0 = KP_Y1 + 6.0
D = HOOD_Y0 + HOOD_D

a = math.radians(HOOD_TILT)
PLATE_L = HOOD_D / math.cos(a)
VA_CX = LCD_VA[0] + LCD_VA[2] / 2
lcd_left_need = (VA_CX if LCD_CENTER_VA else LCD_W / 2) + HOOD_T + 1.0
lcd_right_need = (LCD_W - VA_CX if LCD_CENTER_VA else LCD_W / 2) + HOOD_T + 1.0
W = max(KP_X1 + MARGIN + WALL, 2 * max(lcd_left_need, lcd_right_need),
        POWER_W + 2 * (WALL + PCB_EDGE_GAP))
# Recenter the front layout if the LCD forced a wider case.
_shift = (W - (KP_X1 + MARGIN + WALL)) / 2
LC_X0 += _shift; LC_X1 += _shift; KP_X0 += _shift; KP_X1 += _shift
LABEL_X0 += _shift; WIN_X0 += _shift

LCD_U0 = W / 2 - (VA_CX if LCD_CENTER_VA else LCD_W / 2)
LCD_V0 = (PLATE_L - LCD_D) / 2 + LCD_V_SHIFT
HOOD_Z0 = H + HOOD_FRONT


# ---------------------------------------------------------------- helpers
def rbox(x, y, z, dx, dy, dz, r=0.0):
    b = Part.makeBox(dx, dy, dz, V(x, y, z))
    if r <= 0:
        return b
    es = [e for e in b.Edges
          if abs(e.Vertexes[0].Point.x - e.Vertexes[1].Point.x) < 1e-6
          and abs(e.Vertexes[0].Point.y - e.Vertexes[1].Point.y) < 1e-6]
    return b.makeFillet(r, es)


def cyl(x, y, z, d, h):
    return Part.makeCylinder(d / 2, h, V(x, y, z), V(0, 0, 1))


def to_plate(s):
    """Map a shape from the hood plate frame (u along x, v up the tilted face,
    w out of the face; origin at the front-top edge) into case coordinates."""
    s = s.copy()
    s.rotate(V(0, 0, 0), V(1, 0, 0), HOOD_TILT)
    s.translate(V(0, HOOD_Y0, HOOD_Z0))
    return s


def lcd_xy(x_from_left, y_from_top):
    """LCD datasheet coordinates (from the left and top edges) to plate u, v."""
    return LCD_U0 + x_from_left, LCD_V0 + (LCD_D - y_from_top)


def corner_boss_xy():
    o = WALL + BOSS_D / 2 - 0.5
    return [(o, o), (W - o, o), (o, D - o), (W - o, D - o)]


def key_centers():
    px, py = KP_KEY_PITCH
    ox, oy = KP_KEY_ORIGIN
    return [(KP_X0 + ox + px * c, KP_Y1 - oy - py * r)
            for r in range(KP_ROWS) for c in range(KP_COLS)]


# ---------------------------------------------------------------- printed parts
def make_tray():
    t = rbox(0, 0, 0, W, D, T_FLOOR, CORNER_R)
    for x, y in corner_boss_xy():
        t = t.cut(cyl(x, y, -1, SCREW_CLEAR_D, T_FLOOR + 2))
        t = t.cut(Part.makeCone(3.2, SCREW_CLEAR_D / 2, 1.5, V(x, y, -0.01)))
    for x, y in pcb_standoff_xy():
        t = t.fuse(cyl(x, y, T_FLOOR - 0.01, 6.0, STANDOFF_H + 0.01))
        t = t.cut(cyl(x, y, 0.5, SCREW_HOLE_D, T_FLOOR + STANDOFF_H))
    for x, y in foot_xy():
        t = t.cut(cyl(x, y, -0.01, FOOT_D, FOOT_DEPTH))
    for sx, sy, l in floor_slots():
        t = t.cut(Part.makeBox(VENT_W, l, T_FLOOR + 2, V(sx, sy, -1)))
    return t.removeSplitter()


def floor_slots():
    """Slot grid in the bottom plate under the chips, the keypad and the power board."""
    keep = [(x, y, SCREW_CLEAR_D / 2 + 3.5) for x, y in corner_boss_xy()]
    keep += [(x, y, 3.0) for x, y in pcb_standoff_xy()]
    keep += [(x, y, FOOT_D / 2) for x, y in foot_xy()]
    areas = [(LC_X0, WIN_Y0, LC_X1, WIN_Y1),                 # under the 4004 / 4002s
             (KP_X0, KP_Y0, KP_X1, KP_Y1),                   # under the 4289, EPROM, PLD
             (WALL + 6, HOOD_Y0 + 4, W - WALL - 6, D - WALL - 6)]  # under the power board
    slots = []
    for x0, y0, x1, y1 in areas:
        for sx in slot_starts(x0, x1):
            y = y0
            while y + FLOOR_SLOT_L <= y1 + 1e-6:
                ok = all(not (sx - FLOOR_KEEPOUT - r < kx < sx + VENT_W + FLOOR_KEEPOUT + r and
                              y - FLOOR_KEEPOUT - r < ky < y + FLOOR_SLOT_L + FLOOR_KEEPOUT + r)
                         for kx, ky, r in keep)
                if ok:
                    slots.append((sx, y, FLOOR_SLOT_L))
                y += FLOOR_SLOT_L + FLOOR_ROW_GAP
    return slots


def foot_xy():
    o = 14.0
    return [(o, o), (W - o, o), (o, D - o), (W - o, D - o)]


def slot_starts(y0, y1):
    """Evenly spaced slot starts, centered in the span y0..y1."""
    n = int((y1 - y0 - VENT_W) // VENT_PITCH) + 1
    start = (y0 + y1) / 2 - ((n - 1) * VENT_PITCH + VENT_W) / 2
    return [start + i * VENT_PITCH for i in range(n)]


def hood_boss_xy():
    y = HOOD_Y0 + HOOD_T + HOOD_BOSS_D / 2 - 0.5
    return [(W * f, y) for f in HOOD_SCREW_X]


def make_window():
    w, d = WIN_W + 2 * WIN_LEDGE - 2 * FIT, WIN_D + 2 * WIN_LEDGE - 2 * FIT
    return rbox(WIN_X0 - WIN_LEDGE + FIT, WIN_Y0 - WIN_LEDGE + FIT, H - WIN_T, w, d, WIN_T, 3.0 - FIT)


def make_label():
    return rbox(LABEL_X0 + FIT, LABEL_Y0 + FIT, H - LABEL_DEPTH, LABEL_W - 2 * FIT,
                LABEL_D - 2 * FIT, LABEL_DEPTH, 1.0 - FIT)


def make_shell():
    outer = rbox(0, 0, T_FLOOR, W, D, H - T_FLOOR, CORNER_R)
    inner = rbox(WALL, WALL, T_FLOOR - 1, W - 2 * WALL, D - 2 * WALL,
                 (H - T_DECK) - (T_FLOOR - 1), CORNER_R - WALL)
    s = outer.cut(inner)
    for x, y in corner_boss_xy():
        s = s.fuse(cyl(x, y, T_FLOOR, BOSS_D, H - T_DECK - T_FLOOR + 0.01))
        s = s.cut(cyl(x, y, T_FLOOR - 1, SCREW_HOLE_D, 13))
    zc = H - T_DECK - 1
    # keypad pocket: a wall hanging from the deck with a lip at the bottom
    c = KP_CLEAR
    px0, py0, pw, pd = KP_X0 - c, KP_Y0 - c, KP_W + 2 * c, KP_D + 2 * c
    zl = KP_Z0 - KP_LIP_T
    frame = rbox(px0 - KP_FRAME_T, py0 - KP_FRAME_T, zl, pw + 2 * KP_FRAME_T,
                 pd + 2 * KP_FRAME_T, H - zl - 0.5)
    frame = frame.cut(rbox(px0 + KP_LIP, py0 + KP_LIP, zl - 1, pw - 2 * KP_LIP, pd - 2 * KP_LIP, H))
    frame = frame.cut(rbox(px0, py0, KP_Z0, pw, pd, H))
    s = s.fuse(frame)
    s = s.cut(rbox(px0, py0, KP_Z0, pw, pd, H))
    # window: through opening plus a ledge recess for the clear insert
    s = s.cut(rbox(WIN_X0, WIN_Y0, zc, WIN_W, WIN_D, T_DECK + 2, 2.0))
    s = s.cut(rbox(WIN_X0 - WIN_LEDGE, WIN_Y0 - WIN_LEDGE, H - WIN_T,
                   WIN_W + 2 * WIN_LEDGE, WIN_D + 2 * WIN_LEDGE, WIN_T + 1, 3.0))
    # label recess
    s = s.cut(rbox(LABEL_X0, LABEL_Y0, H - LABEL_DEPTH, LABEL_W, LABEL_D, 1, 1.0))
    # opening under the hood
    s = s.cut(rbox(HOOD_T, HOOD_Y0 + HOOD_T, zc, W - 2 * HOOD_T,
                   D - HOOD_Y0 - 2 * HOOD_T, T_DECK + 2, CORNER_R - HOOD_T))
    # back corner posts sit inside the hood opening: run them up to the deck surface
    # so they start on the bed when the shell prints deck-down
    for x, y in corner_boss_xy():
        if y > HOOD_Y0:
            s = s.fuse(cyl(x, y, T_FLOOR, BOSS_D, H - T_FLOOR))
            s = s.cut(cyl(x, y, T_FLOOR - 1, SCREW_HOLE_D, 13))
    # tabs under the hood screws, at deck level
    for x, y in hood_boss_xy():
        y0 = HOOD_Y0 + HOOD_T - 0.5
        tab = rbox(x - HOOD_TAB_W / 2, y0, H - T_DECK, HOOD_TAB_W, y + 3.8 - y0, T_DECK)
        s = s.fuse(tab).cut(cyl(x, y, H - T_DECK - 1, SCREW_CLEAR_D, T_DECK + 2))
    # side vents: low intakes beside the chips, taller slots beside the power board
    groups = [(WIN_Y0, WIN_Y1, INTAKE_Z),
              (HOOD_Y0 + 2.0, D - WALL - BOSS_D - 2.0, POWER_Z)]
    for y0, y1, (z0, z1) in groups:
        for y in slot_starts(y0, y1):
            for x in (-1, W - WALL - 1):
                s = s.cut(Part.makeBox(WALL + 2, VENT_W, z1 - z0, V(x, y, z0)))
    # barrel jack in the back wall
    jx, jz = jack_xz()
    s = s.cut(Part.makeCylinder(4.5, WALL + 2, V(jx, D - WALL - 1, jz), V(0, 1, 0)))
    # counterbore so the plug's barrel reaches full depth through the wall
    s = s.cut(Part.makeCylinder(JACK_CBORE_D / 2, JACK_CBORE + 1, V(jx, D - JACK_CBORE, jz), V(0, 1, 0)))
    return s.removeSplitter()


def make_hood():
    top = lambda y: HOOD_Z0 + (y - HOOD_Y0) * math.tan(a)
    def wedge(x0, x1, y0, y1, zb, inset):
        pts = [V(x0, y0, zb), V(x0, y1, zb), V(x0, y1, top(y1) - inset / math.cos(a)),
               V(x0, y0, top(y0) - inset / math.cos(a)), V(x0, y0, zb)]
        return Part.Face(Part.makePolygon(pts)).extrude(V(x1 - x0, 0, 0))
    outer = wedge(0, W, HOOD_Y0, D, H, 0)
    back = [e for e in outer.Edges
            if abs(e.Vertexes[0].Point.x - e.Vertexes[1].Point.x) < 1e-6
            and abs(e.Vertexes[0].Point.y - e.Vertexes[1].Point.y) < 1e-6
            and abs(e.Vertexes[0].Point.y - D) < 1e-6]
    outer = outer.makeFillet(CORNER_R, back)
    inner = wedge(HOOD_T, W - HOOD_T, HOOD_Y0 + HOOD_T, D - HOOD_T, H - 1, HOOD_T)
    h = outer.cut(inner)
    # viewing opening, chamfered outward
    u, v = lcd_xy(LCD_VA[0], LCD_VA[1] + LCD_VA[3])
    m = VA_OPEN_MARGIN
    opening = rbox(u - m, v - m, -HOOD_T - 1, LCD_VA[2] + 2 * m, LCD_VA[3] + 2 * m, HOOD_T + 2, 1.0)
    bevel = Part.makeLoft([
        Part.makePolygon([V(u - m, v - m, -0.8), V(u + LCD_VA[2] + m, v - m, -0.8),
                          V(u + LCD_VA[2] + m, v + LCD_VA[3] + m, -0.8),
                          V(u - m, v + LCD_VA[3] + m, -0.8), V(u - m, v - m, -0.8)]),
        Part.makePolygon([V(u - m - 1.5, v - m - 1.5, 0.01), V(u + LCD_VA[2] + m + 1.5, v - m - 1.5, 0.01),
                          V(u + LCD_VA[2] + m + 1.5, v + LCD_VA[3] + m + 1.5, 0.01),
                          V(u - m - 1.5, v + LCD_VA[3] + m + 1.5, 0.01),
                          V(u - m - 1.5, v - m - 1.5, 0.01)])], True)
    h = h.cut(to_plate(opening)).cut(to_plate(bevel))
    # LCD standoffs hang from the plate to the LCD PCB; notched around the bezel
    bezel_env = lcd_bezel_plate(clear=0.3)
    for hx, hy in lcd_holes():
        u, v = lcd_xy(hx, hy)
        boss = Part.makeCylinder(LCD_BOSS_D / 2, LCD_FRAME_H + 0.01,
                                 V(u, v, -HOOD_T - LCD_FRAME_H), V(0, 0, 1))
        boss = boss.cut(bezel_env)
        boss = boss.cut(Part.makeCylinder(SCREW_HOLE_D / 2 - 0.25, LCD_FRAME_H - 1,
                                          V(u, v, -HOOD_T - LCD_FRAME_H - 0.01), V(0, 0, 1)))
        h = h.fuse(to_plate(boss))
    # ribs on the display face below the screen opening
    _, va_v = lcd_xy(0, LCD_VA[1] + LCD_VA[3])
    v_top = va_v - VA_OPEN_MARGIN - 1.5 - RIB_MARGIN
    v = RIB_MARGIN + RIB      # start with a rib at the front edge, then a groove
    while v + RIB <= v_top - RIB + 1e-6:
        h = h.cut(to_plate(Part.makeBox(W - 2.0, RIB, RIB_DEPTH + 1, V(1.0, v, -RIB_DEPTH))))
        v += 2 * RIB
    # exhaust slots in the hood back wall
    zb, zt = H + EXHAUST_MARGIN, HOOD_Z0 + HOOD_D * math.tan(a) - EXHAUST_MARGIN - 1.0
    for x in slot_starts(CORNER_R + EXHAUST_MARGIN, W - CORNER_R - EXHAUST_MARGIN):
        h = h.cut(Part.makeBox(VENT_W, HOOD_T + 2, zt - zb, V(x, D - HOOD_T - 1, zb)))
    for x, y in hood_boss_xy():
        h = h.fuse(cyl(x, y, H, HOOD_BOSS_D, HOOD_BOSS_H))
        h = h.cut(cyl(x, y, H - 0.01, SCREW_HOLE_D, HOOD_BOSS_H - 1))
    return h.removeSplitter()


def lcd_holes():
    hx, hy = LCD_HOLE
    px, py = LCD_HOLE_PITCH
    return [(hx, hy), (hx + px, hy), (hx, hy + py), (hx + px, hy + py)]


def lcd_bezel_plate(clear=0.0):
    bx, by, bw, bh = LCD_BEZEL
    u, v = lcd_xy(bx, by + bh)
    return rbox(u - clear, v - clear, -HOOD_T - LCD_FRAME_H - 0.5,
                bw + 2 * clear, bh + 2 * clear, LCD_FRAME_H + 0.5)


# ---------------------------------------------------------------- ghosts
def pcb_holes():
    """M3 mounting holes, by board. Each sits on a tray standoff."""
    lx0, ly0, lx1, ly1 = logic_pcb_rect()
    px0, py0, px1, py1 = power_pcb_rect()
    e = PCB_HOLE_EDGE
    lr = LOGIC_CORNER_R
    return {
        # every hole sits outside its board's corner-radius zone
        "logic": [(lx0 + e, ly0 + lr + e), (lx1 - e, ly0 + lr + e), (lx0 + lr + e, ly1 - e), (lx1 - lr - e, ly1 - e)],
        # KiCad H1..H4: back-left, back-right, front-left, front-right
        "power": [(px0 + e, py1 - e), (px1 - e, py1 - e), (px0 + e, py0 + e), (px1 - e, py0 + e)],
    }


def pcb_standoff_xy():
    return [xy for holes in pcb_holes().values() for xy in holes]


def logic_pcb_rect():
    # 125 mm wide, centered; front edge LOGIC_FRONT_GAP from the front wall
    x0 = (W - LOGIC_W) / 2
    return (x0, WALL + LOGIC_FRONT_GAP, x0 + LOGIC_W, HOOD_Y0 - 0.5)


def power_pcb_rect():
    # back edge stays near the wall: the barrel jack's front pins are 3 mm behind its face
    x0 = (W - POWER_W) / 2
    y1 = D - WALL - 0.6
    assert y1 - POWER_D >= HOOD_Y0 + 0.5 - 1e-6, "power board runs into the logic board"
    return (x0, y1 - POWER_D, x0 + POWER_W, y1)


def pcb_shape(x0, y0, x1, y1, r, holes=()):
    p = rbox(x0, y0, PCB_Z0, x1 - x0, y1 - y0, PCB_T, r)
    for x, y in holes:
        p = p.cut(cyl(x, y, PCB_Z0 - 1, PCB_HOLE_D, PCB_T + 2))
    return p


def dip(x, y, length, width, socketed=True, rot90=False, body_h=3.8):
    """DIP standing on the logic PCB, centered at x, y."""
    sl, sw = length + 1.5, width + 2.5
    if rot90:
        length, width, sl, sw = width, length, sw, sl
    parts = []
    z = PCB_Z1
    if socketed:
        parts.append(Part.makeBox(sl, sw, 3.5, V(x - sl / 2, y - sw / 2, z)))
        z += 3.5
    parts.append(Part.makeBox(length, width, body_h, V(x - length / 2, y - width / 2, z)))
    return parts


def jack_xz():
    # Same Sky PJ-102AH drawing (2024-09-12): body 9.0 W x 11.0 H x 14.4 L,
    # plug axis 6.50 above the PCB, mating plug insertion depth 9.5.
    return power_pcb_rect()[0] + POWER_J1_X, PCB_Z1 + 6.5


def power_parts():
    """Power-board parts from KiCad, one STEP per reference (origin KiCad (100, 100),
    y up, board top at z = 1.6), placed on the power board ghost."""
    import glob
    px0, py0, px1, py1 = power_pcb_rect()
    d = os.path.join(OUT, POWER_PARTS)
    parts = {}
    for f in sorted(glob.glob(os.path.join(d, "*.step"))):
        s = Part.read(f)
        s.translate(V(px0, py1, PCB_Z0))
        # KiCad models carry full-length leads; real ones are trimmed after soldering
        trim = PCB_Z0 - LEAD_TRIM
        if s.BoundBox.ZMin < trim:
            bb = s.BoundBox
            s = s.cut(Part.makeBox(bb.XLength + 2, bb.YLength + 2, trim - bb.ZMin + 1,
                                   V(bb.XMin - 1, bb.YMin - 1, bb.ZMin - 1)))
        parts[os.path.basename(f)[:-5]] = s
    assert parts, "no power-part STEPs in " + d + ": run export_power_parts.sh"
    return parts


def make_ghosts():
    g = {}
    lx0, ly0, lx1, ly1 = logic_pcb_rect()
    px0, py0, px1, py1 = power_pcb_rect()
    g["logic_pcb"] = [pcb_shape(lx0, ly0, lx1, ly1, LOGIC_CORNER_R, pcb_holes()["logic"])]
    g["power_pcb"] = [pcb_shape(px0, py0, px1, py1, POWER_CORNER_R, pcb_holes()["power"])]
    g["pcb_screws"] = [cyl(x, y, PCB_Z1, *SCREW_HEAD) for x, y in pcb_standoff_xy()]

    # Under the window: 4004 flanked by the two 4002s, standing upright.
    wcx, wcy = WIN_X0 + WIN_W / 2, WIN_Y0 + WIN_D / 2
    g["4004"] = dip(wcx, wcy + 8, 20.3, 7.6, rot90=True)
    g["4002s"] = dip(wcx - 12.5, wcy + 8, 20.3, 7.6, rot90=True) + \
        dip(wcx + 12.5, wcy + 8, 20.3, 7.6, rot90=True)

    # Under the keypad: 4289, EPROM, 22V10, HCT logic.
    kcx = (KP_X0 + KP_X1) / 2
    g["4289"] = dip(kcx - 14, KP_Y0 + 50, 52.0, 15.2, rot90=True)
    g["eprom"] = dip(kcx + 14, KP_Y0 + 60, 37.0, 15.2, rot90=True)
    g["22v10"] = dip(kcx + 14, KP_Y0 + 22, 32.0, 7.6, rot90=False)
    g["hct"] = dip(LC_X0 + 14, Y0 + 24, 19.3, 6.4, socketed=False) + \
        dip(LC_X0 + 38, Y0 + 24, 19.3, 6.4, socketed=False)

    # Keypad module
    g["keypad"] = [Part.makeBox(KP_W, KP_D, KP_BODY_H, V(KP_X0, KP_Y0, KP_Z0))]
    g["keypad_keys"] = [rbox(x - KP_KEY_W / 2, y - KP_KEY_D / 2, KP_Z1, KP_KEY_W, KP_KEY_D, KP_KEY_H, 1.0)
                        for x, y in key_centers()]
    g["keypad_pins"] = [Part.makeBox(9 * 2.54, 2.6, KP_UNDER, V(KP_X0 + 20, KP_Y0 + 8, KP_Z0 - KP_UNDER))]

    # Power board parts, under the hood (real KiCad 3D models)
    for ref, s in power_parts().items():
        g["pwr_" + ref] = [s]

    # LCD in the plate frame
    lcd = []
    u, v = lcd_xy(0, LCD_D)
    zpcb = -HOOD_T - LCD_FRAME_H - LCD_PCB_T
    lcd.append(to_plate(Part.makeBox(LCD_W, LCD_D, LCD_PCB_T, V(u, v, zpcb))))
    bzu, bzv = lcd_xy(LCD_BEZEL[0], LCD_BEZEL[1] + LCD_BEZEL[3])
    lcd.append(to_plate(Part.makeBox(LCD_BEZEL[2], LCD_BEZEL[3], LCD_FRAME_H,
                                     V(bzu, bzv, -HOOD_T - LCD_FRAME_H))))
    bu, bv = lcd_xy(10, 38)
    lcd.append(to_plate(Part.makeBox(100, 30, LCD_BACK_H, V(bu, bv, zpcb - LCD_BACK_H))))
    g["lcd"] = lcd
    va_u, va_v = lcd_xy(LCD_VA[0], LCD_VA[1] + LCD_VA[3])
    g["lcd_va"] = [to_plate(Part.makeBox(LCD_VA[2], LCD_VA[3], 0.05, V(va_u, va_v, -HOOD_T - 0.06)))]
    # screw heads under the shell tabs (pan head 5.5 x 2)
    g["screw_heads"] = [cyl(x, y, H - T_DECK - 2.0, 5.5, 2.0) for x, y in hood_boss_xy()]
    return g


# ---------------------------------------------------------------- checks
def fit_check(printed, ghosts):
    issues = []
    flat_g = {k: Part.makeCompound(v) for k, v in ghosts.items()}
    same = {("lcd", "lcd_va"), ("keypad", "keypad_pins"), ("keypad", "keypad_keys"),
            ("pcb_screws", "logic_pcb"), ("pcb_screws", "power_pcb")}
    for pn, ps in printed.items():
        for gn, gs in flat_g.items():
            if gn == "lcd_va":
                continue
            vol = ps.common(gs).Volume
            if vol > 0.01:
                issues.append(f"{gn} hits {pn}: {vol:.1f} mm^3")
    names = list(flat_g)
    for i, a_ in enumerate(names):
        for b_ in names[i + 1:]:
            if (a_, b_) in same or (b_, a_) in same:
                continue
            # power parts against each other and their own board: KiCad's DRC covers those
            if a_.startswith("pwr_") and (b_.startswith("pwr_") or b_ == "power_pcb") or \
               b_.startswith("pwr_") and a_ == "power_pcb":
                continue
            vol = flat_g[a_].common(flat_g[b_]).Volume
            if vol > 0.01:
                issues.append(f"{a_} hits {b_}: {vol:.1f} mm^3")
    return issues


# ---------------------------------------------------------------- render
COLORS = {
    "tray": (0.35, 0.35, 0.38), "shell": (0.88, 0.85, 0.78), "hood": (0.80, 0.77, 0.70),
    "logic_pcb": (0.10, 0.45, 0.20), "power_pcb": (0.10, 0.45, 0.20),
    "4004": (0.85, 0.75, 0.40), "4002s": (0.75, 0.70, 0.55), "4289": (0.20, 0.20, 0.22),
    "eprom": (0.20, 0.20, 0.22), "22v10": (0.20, 0.20, 0.22), "hct": (0.20, 0.20, 0.22),
    "keypad": (0.93, 0.91, 0.84), "keypad_keys": (0.80, 0.35, 0.22), "keypad_pins": (0.7, 0.7, 0.7),
    "lcd": (0.25, 0.45, 0.25), "lcd_va": (0.62, 0.78, 0.25),
    "window": (0.75, 0.88, 0.95), "label": (0.55, 0.15, 0.12), "screw_heads": (0.6, 0.6, 0.62),
}


# ---------------------------------------------------------------- main
def main():
    printed = {"tray": make_tray(), "shell": make_shell(), "hood": make_hood(),
               "window": make_window(), "label": make_label()}
    ghosts = make_ghosts()

    doc = App.newDocument("calc_enclosure")
    for n, s in printed.items():
        doc.addObject("Part::Feature", n).Shape = s
    for n, ss in ghosts.items():
        doc.addObject("Part::Feature", "ghost_" + n).Shape = Part.makeCompound(ss)
    if App.GuiUp:
        for o in doc.Objects:
            key = o.Name.replace("ghost_", "")
            if key in COLORS:
                o.ViewObject.ShapeColor = COLORS[key]
    doc.recompute()
    doc.saveAs(os.path.join(OUT, "calc_enclosure.FCStd"))

    import MeshPart
    for n, s in printed.items():
        s.exportStep(os.path.join(OUT, f"{n}.step"))
        MeshPart.meshFromShape(Shape=s, LinearDeflection=0.05, AngularDeflection=0.2).write(
            os.path.join(OUT, f"{n}.stl"))

    # print-ready copies: shell deck-down, hood display-face-down, all sitting on z=0
    def on_bed(sh, rot_x=0.0):
        sh = sh.copy()
        if rot_x:
            sh.rotate(V(0, 0, 0), V(1, 0, 0), rot_x)
        b = sh.optimalBoundingBox()   # the quick BoundBox is loose around fillets
        sh.translate(V(-b.XMin, -b.YMin, -b.ZMin))
        return sh
    oriented = {"tray": on_bed(printed["tray"]), "shell": on_bed(printed["shell"], 180),
                "hood": on_bed(printed["hood"], 180 - HOOD_TILT),
                "window": on_bed(printed["window"]), "label": on_bed(printed["label"])}
    for n, sh in oriented.items():
        MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.05, AngularDeflection=0.2).write(
            os.path.join(OUT, f"{n}_print.stl"))

    # mounting-hole table for KiCad: origin at each board's back-left corner, y down
    rows = ["board,hole,x_mm,y_mm,drill_mm,board_w_mm,board_h_mm,corner_r_mm"]
    radius = {"logic": LOGIC_CORNER_R, "power": POWER_CORNER_R}
    rects = {"logic": logic_pcb_rect(), "power": power_pcb_rect()}
    for b, holes in pcb_holes().items():
        x0, y0, x1, y1 = rects[b]
        for i, (x, y) in enumerate(holes, 1):
            rows.append(f"{b},H{i},{x - x0:.2f},{y1 - y:.2f},{PCB_HOLE_D},{x1 - x0:.2f},{y1 - y0:.2f},{radius[b]}")
    open(os.path.join(OUT, "pcb_mounting.csv"), "w").write("\n".join(rows) + "\n")

    issues = fit_check(printed, ghosts)

    # clearance from the power parts to the LCD and the hood above them
    lcd_low = min(v.Point.z for sh in ghosts["lcd"] for v in sh.Vertexes)
    pwr = {k[4:]: Part.makeCompound(v) for k, v in ghosts.items() if k.startswith("pwr_")}
    tallest = sorted(((s.BoundBox.ZMax - PCB_Z1, r) for r, s in pwr.items()), reverse=True)[:4]
    above = Part.makeCompound(ghosts["lcd"] + [printed["hood"]])
    clear = sorted((s.distToShape(above)[0], r) for r, s in pwr.items())[:3]
    hood_back = HOOD_Z0 + HOOD_D * math.tan(a)

    report = [
        f"case footprint      {W:.1f} x {D:.1f} mm",
        f"body height (deck)  {H:.1f} mm",
        f"hood front / back   {HOOD_Z0:.1f} / {hood_back:.1f} mm above the table",
        f"logic PCB           {logic_pcb_rect()[2]-logic_pcb_rect()[0]:.1f} x {logic_pcb_rect()[3]-logic_pcb_rect()[1]:.1f} mm",
        f"power PCB           {power_pcb_rect()[2]-power_pcb_rect()[0]:.1f} x {power_pcb_rect()[3]-power_pcb_rect()[1]:.1f} mm",
        f"PCB edge to wall    {PCB_EDGE_GAP:.1f} mm (square power-board corners clear the corner posts by {POST_CLEAR} mm)",
        f"LCD low point       z={lcd_low:.1f}",
        "tallest power parts " + ", ".join(f"{r} {h:.1f}" for h, r in tallest) + " mm above the PCB",
        "closest to LCD/hood " + ", ".join(f"{r} {d:.1f}" for d, r in clear) + " mm",
        "height stack: floor {0} + standoff {1} + PCB {2} + under-keypad {3} + keypad pins {4} "
        "+ keypad module {5} - faceplate above deck {6} = {7:.1f}".format(
            T_FLOOR, STANDOFF_H, PCB_T, UNDER_KP_CLEAR, KP_UNDER, KP_BODY_H, KP_FACE_ABOVE, H),
        "fit check: " + ("clean" if not issues else f"{len(issues)} collisions"),
    ] + ["  " + i for i in issues]
    txt = "\n".join(report)
    print(txt)
    open(os.path.join(OUT, "report.txt"), "w").write(txt + "\n")



main()
