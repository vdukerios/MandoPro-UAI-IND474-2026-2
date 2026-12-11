"""Deja Select+Start como atajo para abrir/cerrar el menu en pantalla y quita
los atajos Select+Start+flecha. El mando debe estar en modo configuracion web
(mantener Start al enchufar). Uso: python ajustar_atajos.py [--carga]
  --carga: al terminar reinicia el mando en modo de carga (unidad RP2350).
"""
import json
import sys
import urllib.request

API = "http://192.168.7.1/api/"


def llamar(ruta, datos=None):
    cuerpo = None if datos is None else json.dumps(datos).encode()
    req = urllib.request.Request(API + ruta, data=cuerpo, method="POST" if cuerpo else "GET",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        texto = r.read().decode()
    return json.loads(texto) if texto.strip() else {}


opciones = llamar("getGamepadOptions")
opciones["hotkey01"] = {"auxMask": 0, "buttonsMask": 768, "action": 50}  # Select+Start = menu
for n in ("hotkey02", "hotkey03", "hotkey04"):
    opciones[n] = {"auxMask": 0, "buttonsMask": 0, "action": 0}
llamar("setGamepadOptions", opciones)

leido = llamar("getGamepadOptions")
ok = leido["hotkey01"]["action"] == 50 and all(leido[n]["action"] == 0 for n in ("hotkey02", "hotkey03", "hotkey04"))
print("Atajos guardados" if ok else "No se guardaron los atajos: " + json.dumps({n: leido[n] for n in ("hotkey01", "hotkey02", "hotkey03", "hotkey04")}))

if ok and "--carga" in sys.argv:
    try:
        llamar("reboot", {"bootMode": 2})
    except Exception:
        pass  # el mando se reinicia antes de responder
    print("Mando reiniciando en modo de carga")
