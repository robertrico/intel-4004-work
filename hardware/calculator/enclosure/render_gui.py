"""Render views of out/calc_enclosure.FCStd with FreeCAD's own renderer.
Run: /Applications/FreeCAD.app/Contents/MacOS/FreeCAD render_gui.py"""
import os
import FreeCAD as App
import FreeCADGui as Gui
from PySide import QtCore

HERE = "/Users/hackbook/Development/intel-4004-work/hardware/calculator/enclosure"
OUT = os.path.join(HERE, "out")
_src = open(os.path.join(HERE, "calc_enclosure.py")).read()
COLORS = eval(_src.split("COLORS = ")[1].split("\n}\n")[0] + "\n}")

def go():
    prm = App.ParamGet("User parameter:BaseApp/Preferences/NaviCube")
    vprm = App.ParamGet("User parameter:BaseApp/Preferences/View")
    old = vprm.GetBool("ShowNaviCube", True)
    vprm.SetBool("ShowNaviCube", False)
    doc = App.openDocument(os.path.join(OUT, "calc_enclosure.FCStd"))
    Gui.activeDocument()
    v = Gui.ActiveDocument.ActiveView
    for o in doc.Objects:
        key = o.Name.replace("ghost_", "")
        o.ViewObject.ShapeColor = COLORS.get(key, (0.25, 0.25, 0.3) if key.startswith("pwr_") else (0.6, 0.6, 0.6))
        o.ViewObject.LineColor = (0.2, 0.2, 0.2)
        o.ViewObject.LineWidth = 1.0
        if o.Name == "window":
            o.ViewObject.Transparency = 65
    def show(names):
        for o in doc.Objects:
            o.ViewObject.Visibility = o.Name in names
    def shot(name, rot, w=1800, h=1350, cam="Perspective"):
        v.setCameraType(cam)
        v.setCameraOrientation(rot)
        v.fitAll()
        v.saveImage(os.path.join(OUT, name), w, h, "White")
    front = {"tray", "shell", "hood", "ghost_lcd_va", "ghost_keypad", "ghost_keypad_keys", "ghost_4004", "ghost_4002s", "window", "label"}
    R = App.Rotation
    iso = R(App.Vector(0, 0, 1), -28).multiply(R(App.Vector(1, 0, 0), 58))
    show(front); shot("iso.png", iso)
    show(front); shot("top.png", R(), cam="Orthographic")
    side = R(App.Vector(0, 0, 1), 90).multiply(R(App.Vector(1, 0, 0), 90))
    show({o.Name for o in doc.Objects}); 
    for o in doc.Objects:
        if o.Name in ("shell", "hood"):
            o.ViewObject.Transparency = 70
    shot("xray.png", iso)
    for o in doc.Objects:
        o.ViewObject.Transparency = 65 if o.Name == "window" else 0
    show({o.Name for o in doc.Objects} - {"shell", "hood"}); shot("inside.png", iso)
    under = R(App.Vector(0, 0, 1), 200).multiply(R(App.Vector(1, 0, 0), 130))
    show({"tray", "shell", "hood"}); shot("bottom.png", under)
    hood_under = R(App.Vector(0, 0, 1), 160).multiply(R(App.Vector(1, 0, 0), 125))
    show({"hood"}); shot("hood_inside.png", hood_under)
    back = R(App.Vector(0, 0, 1), 155).multiply(R(App.Vector(1, 0, 0), 75))
    show({"tray", "shell", "hood", "ghost_jack", "ghost_power_pcb", "ghost_lcd", "ghost_lcd_va"}); shot("back.png", back)
    left = R(App.Vector(0, 0, 1), -65).multiply(R(App.Vector(1, 0, 0), 72))
    show({"tray", "shell", "hood"}); shot("left.png", left)
    show({o.Name for o in doc.Objects}); shot("side.png", side, cam="Orthographic")
    vprm.SetBool("ShowNaviCube", old)
    os._exit(0)

QtCore.QTimer.singleShot(1500, go)
