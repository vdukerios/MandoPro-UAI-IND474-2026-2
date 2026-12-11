"""Escucha el mando QUIETO N segundos y dice cuanto tiempo aparecio apretada cada entrada. Uso: python probar_reposo.py [segundos]"""
import ctypes, time, sys
class PAD(ctypes.Structure):
    _fields_=[("wButtons",ctypes.c_ushort),("lt",ctypes.c_ubyte),("rt",ctypes.c_ubyte),("lx",ctypes.c_short),("ly",ctypes.c_short),("rx",ctypes.c_short),("ry",ctypes.c_short)]
class S(ctypes.Structure): _fields_=[("pkt",ctypes.c_ulong),("pad",PAD)]
get=ctypes.WinDLL("xinput1_4.dll")[100]; get.argtypes=[ctypes.c_ulong,ctypes.POINTER(S)]
N={0x1:"Arriba",0x2:"Abajo",0x4:"Izquierda",0x8:"Derecha",0x10:"Start",0x20:"Select",0x40:"L3",0x80:"R3",0x100:"LB",0x200:"RB",0x400:"Home",0x1000:"A",0x2000:"B",0x4000:"X",0x8000:"Y"}
s=S()
if get(0,ctypes.byref(s))!=0: sys.exit("No hay mando XInput conectado")
seg=int(sys.argv[1]) if len(sys.argv)>1 else 15
cuenta={n:0 for n in N.values()}; total=0; t0=time.time()
while time.time()-t0<seg:
    get(0,ctypes.byref(s)); w=s.pad.wButtons; total+=1
    for m,n in N.items():
        if w&m: cuenta[n]+=1
    time.sleep(0.005)
falla={n:c for n,c in cuenta.items() if c}
print("lecturas:",total)
print("Entradas apretadas sin tocar:" if falla else "TODAS LIMPIAS: ninguna entrada aparecio apretada.")
for n,c in falla.items(): print("  %-10s %3d%% del tiempo"%(n,100*c//total))
