import FreeCAD as App, Part, Import
from FreeCAD import Vector as V
import os; out=os.path.dirname(os.path.abspath(__file__))+'/'
def save(name, shapes, colors=None):
    doc=App.newDocument('m'); objs=[]
    for i,s in enumerate(shapes):
        o=doc.addObject('Part::Feature',f'p{i}'); o.Shape=s; objs.append(o)
    Import.export(objs, out+name+'.step'); App.closeDocument(doc.Name)
def lead(x,y,z0,z1,d=0.8):
    return Part.makeCylinder(d/2, z1-z0, V(x,y,z0))
# Abracon AIUR-06: 13.0 dia x 18.0 high, leads 0.8 at 7.5 mm, 9.5 lead length; origin pad 1
body=Part.makeCylinder(6.5,17.5,V(3.75,0,0.5))
save('L_Radial_D13.5mm_P7.50mm_Abracon_AIUR-06',[body, lead(0,0,-3.5,0.6), lead(7.5,0,-3.5,0.6)])
# Littelfuse RXEF185: disc 17.5 dia x 3.0 thick, vertical, 22.4 seated height, leads 5.08
disc=Part.makeCylinder(8.75,3.0,V(2.54,-1.5,22.4-8.75),V(0,1,0))
save('Fuse_Littelfuse_RXEF185_D17.5mm_P5.08mm',[disc, lead(0,0,-3.5,6.0,0.65), lead(5.08,0,-3.5,6.0,0.65)])
print('done')
# Same Sky PJ-102AH (datasheet 09/12/2024): body 9.0 W x 11.0 H x 14.4 L, bore 6.5 dia on an axis
# 6.5 above PCB, 9.5 deep, centre pin 2.0 dia. KiCad footprint origin = pin 1; face at footprint y=+13.7.
# STEP y = -footprint y.
body=Part.makeBox(9.0,14.4,11.0,V(-4.5,-13.7,0))
bore=Part.makeCylinder(3.25,9.5,V(0,-13.7,6.5),V(0,1,0))
body=body.cut(bore)
cpin=Part.makeCylinder(1.0,9.0,V(0,-13.7,6.5),V(0,1,0))
legs=[Part.makeBox(1.0,3.0,4.0,V(x-0.5,-y-1.5,-3.5)) for x,y in ((0,0),(0,6),(4.7,3))]
save('BarrelJack_CUI_PJ-102AH_Horizontal',[body,cpin]+legs)
print('jack done')
# JST B3P-VH: body from KiCad footprint fab outline (x -2.86..10.37, y -4.2..5.3), insulation height 9.4,
# posts 3.7 below the board (DigiKey params). Origin = pin 1. STEP y = -footprint y.
hb=Part.makeBox(13.23,9.5,9.4,V(-2.86,-5.3,0))
hb=hb.cut(Part.makeBox(11.6,6.4,8.4,V(-2.05,-3.7,1.0)))
pins=[Part.makeBox(1.14,1.14,13.1,V(x-0.57,-0.57,-3.7)) for x in (0,3.96,7.92)]
save('JST_VH_B3P-VH_1x03_P3.96mm_Vertical',[hb]+pins)
# Keystone 5010-5014 multipurpose test point: 11.3 tall, loop 3.2 OD / 1.8 ID (Keystone K75p62).
# Base from KiCad fab outline (x -1.25..2.0), 3.0 tall; wire post to the loop.
tb=Part.makeBox(3.25,1.6,3.0,V(-1.25,-0.8,0))
post=Part.makeBox(0.38,0.81,5.0,V(-0.19,-0.405,-3.0+3.0))
ring=Part.makeTorus(1.25,0.35,V(0,0,9.7),V(0,1,0))
leg=Part.makeBox(0.38,0.81,4.0,V(-0.19,-0.405,-3.5))
save('TestPoint_Keystone_5010-5014_Multipurpose',[tb,post,ring,leg])
print('conn done')
