import ctypes, sys
L = ctypes.CDLL('/Applications/KiCad/KiCad.app/Contents/Frameworks/libngspice.0.dylib')
out=[]
CB = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)
def pr(s,i,p): out.append(s.decode()); return 0
cb=CB(pr)
L.ngSpice_Init(cb, cb, None, None, None, None, None)
import glob
for cm in glob.glob('/Applications/KiCad/KiCad.app/Contents/PlugIns/sim/ngspice/*.cm'):
    L.ngSpice_Command(('codemodel '+cm).encode())
L.ngSpice_Command(b'set ngbehavior=psa')
L.ngSpice_Command(('source '+sys.argv[1]).encode())
for l in out:
    if any(k in l.lower() for k in ("error","warning","vmax","vmin","ref","tin_","tout_","unknown","fail","vin_at","t_fall","t_rise","innhi","meas")): print(l)
