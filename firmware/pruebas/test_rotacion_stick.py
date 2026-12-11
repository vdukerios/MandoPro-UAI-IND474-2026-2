import sys
sys.path.insert(0, r"d:\Archivos\2026\Segundo Semestre\Dis. Prototipos\Proyecto final\firmware")
import centrar_stick_derecho as c

for k in range(4):
    cx, cy, inv, bits = c.rotacion_derecho(k)
    print("k=%d -> X=canal %d Y=canal %d inv=0b%04d bits=0b%04d" % (k, cx, cy, inv, bits))

# Estado "0 grados"
s0 = {"rxChannel": 2, "ryChannel": 3, "invertEnabled": 0}
# Estado "90 grados" (el que pedimos): X lee el canal Y original invertido, Y lee el X original
s90 = {"rxChannel": 3, "ryChannel": 2, "invertEnabled": 1}
s180 = {"rxChannel": 2, "ryChannel": 3, "invertEnabled": 3}
s270 = {"rxChannel": 3, "ryChannel": 2, "invertEnabled": 2}

assert c.rotacion_actual(s0) == 0, c.rotacion_actual(s0)
assert c.rotacion_actual(s90) == 1, c.rotacion_actual(s90)
assert c.rotacion_actual(s180) == 2, c.rotacion_actual(s180)
assert c.rotacion_actual(s270) == 3, c.rotacion_actual(s270)

# Aplicar rotacion k=1 sobre el estado actual 0 grados
cx, cy, inv, bits = c.rotacion_derecho(1)
nuevo_inv = (s0["invertEnabled"] & ~bits) | inv
assert (cx, cy, nuevo_inv) == (3, 2, 1), (cx, cy, nuevo_inv)
print("rotacion k=1 aplicada sobre 0 grados -> X=3 Y=2 invert=0b0001  OK")

# Comprobar que no toca los bits de los canales del stick izquierdo (0 y 1)
s_izq = {"rxChannel": 3, "ryChannel": 2, "invertEnabled": 0b1100}  # bits ch0/ch1 puestos
nuevo_inv = (s_izq["invertEnabled"] & ~bits) | inv
assert nuevo_inv == 0b1101, bin(nuevo_inv)
print("los bits del stick izquierdo (0b1100) se conservan -> 0b1101  OK")

print("TODAS LAS COMPROBACIONES OK")