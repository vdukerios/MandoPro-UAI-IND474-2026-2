"""Ventana en vivo: muestra que boton detecta el mando. Sin limite de tiempo.
Termina sola cuando se detectaron los 15, o con Ctrl+C. Guarda el resumen en resultado_pines.txt."""
import ctypes, time, os
class PAD(ctypes.Structure):
    _fields_=[("wButtons",ctypes.c_ushort),("lt",ctypes.c_ubyte),("rt",ctypes.c_ubyte),("lx",ctypes.c_short),("ly",ctypes.c_short),("rx",ctypes.c_short),("ry",ctypes.c_short)]
class S(ctypes.Structure): _fields_=[("pkt",ctypes.c_ulong),("pad",PAD)]
get=ctypes.WinDLL("xinput1_4.dll")[100]; get.argtypes=[ctypes.c_ulong,ctypes.POINTER(S)]
PIN={"A":"GP0","X":"GP1","B":"GP2","Y":"GP3","R3":"GP4","Start":"GP5","Home":"GP8","Select":"GP10",
     "Derecha":"GP11","Abajo":"GP12","Arriba":"GP13","Izquierda":"GP14","L3":"GP15","LB":"GP16","RB":"GP28"}
N={0x1000:"A",0x4000:"X",0x2000:"B",0x8000:"Y",0x80:"R3",0x10:"Start",0x400:"Home",0x20:"Select",
   0x8:"Derecha",0x2:"Abajo",0x1:"Arriba",0x4:"Izquierda",0x40:"L3",0x100:"LB",0x200:"RB"}
s=S(); vistos=set(); juntos=set(); previo=-1; ejes={}
salida=os.path.join(os.path.dirname(os.path.abspath(__file__)),"resultado_pines.txt")
try:
    while len(vistos)<15:
        if get(0,ctypes.byref(s))!=0:
            print("\n*** No veo el mando ***"); time.sleep(1); continue
        w=s.pad.wButtons
        ej=tuple(int(getattr(s.pad,e)/3277) for e in ("lx","ly","rx","ry"))  # -10..10
        for e,v in zip(("stickIzqX","stickIzqY","stickDerX","stickDerY"),ej):
            if abs(v)>=3: ejes[e]=max(ejes.get(e,0),abs(v))
        if (w,ej)!=previo:
            act=[n for m,n in N.items() if w&m]
            vistos.update(act)
            if len(act)>1: juntos.add("+".join(act))
            falta=[PIN[n] for n in PIN if n not in vistos]
            os.system("cls")
            print("TOCA CADA PIN CONTRA GND, A TU RITMO\n")
            print("Detectado ahora:", ", ".join("%s (%s)"%(PIN[n],n) for n in act) or "nada")
            print("\nYa funcionan (%d/15): %s"%(len(vistos)," ".join(PIN[n] for n in PIN if n in vistos)))
            print("Faltan: %s"%(" ".join(falta) or "-"))
            if juntos: print("\nOJO, se activaron varios juntos:", "; ".join(sorted(juntos)))
            print("\nSticks (-10 a 10): izq X %d Y %d | der X %d Y %d" % ej)
            if ejes: print("OJO, se movio un stick:", ", ".join(ejes))
            previo=(w,ej)
        time.sleep(0.005)
except KeyboardInterrupt: pass
with open(salida,"w",encoding="utf8") as f:
    f.write("funcionan: %s\n"%" ".join(PIN[n] for n in PIN if n in vistos))
    f.write("faltan: %s\n"%" ".join(PIN[n] for n in PIN if n not in vistos))
    f.write("varios juntos: %s\n"%("; ".join(sorted(juntos)) or "-"))
print("\nTERMINADO. Resultado guardado. Puedes cerrar esta ventana."); time.sleep(3600)
