"""Mando Pro: gira el stick derecho 90 grados en el sentido del reloj y lo centra,
sin usar la pantalla del mando, todo desde el configurador web.

El mando debe estar en modo configuracion web (mantener Start al enchufar):
    http://192.168.7.1

Requiere el firmware con los cambios de esta rama:
  - Las claves invertEnabled / channel*Center / ... expuestas en get/setAddonOptions.
  - El endpoint GET /api/getStickRaw (lectura cruda del ADS1115 en vivo).
  - El add-on ADS1115 sigue corriendo en modo web (firmware/src/src/gp2040.cpp).

Uso:
  python centrar_stick_derecho.py                # rotar 90 grados y calibrar el centro
  python centrar_stick_derecho.py --rot 270      # otro angulo (0/90/180/270)
  python centrar_stick_derecho.py --solo-rotar   # no toca el centro
  python centrar_stick_derecho.py --modo-mando   # al terminar reinicia como mando (XInput)
"""
import json
import sys
import statistics
import time
import urllib.request

API = "http://192.168.7.1/api/"

# Canales por defecto del stick derecho (BoardConfig.h / i2canalog1115.h)
RX_DEF, RY_DEF = 2, 3
# Un bit por canal: el bit del canal n es 0b1000 >> n (canal 0 = 8, 1 = 4, 2 = 2, 3 = 1)
CH_BIT = lambda ch: 0b1000 >> ch


def llamar(ruta, datos=None, timeout=10):
    cuerpo = None if datos is None else json.dumps(datos).encode()
    req = urllib.request.Request(API + ruta, data=cuerpo,
                                 method="POST" if cuerpo else "GET",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        texto = r.read().decode()
    return json.loads(texto) if texto.strip() else {}


def rotacion_derecho(k):
    """Misma tabla que el menu en pantalla (MainMenuScreen.cpp): k 0/1/2/3 = grados 0/90/180/270.
    Devuelve (cx, cy, inv, bits): canal para X, canal para Y, bits a poner, bits de ambos canales."""
    a, b = RX_DEF, RY_DEF
    swap = k & 1
    cx = b if swap else a
    cy = a if swap else b
    inv = ((CH_BIT(cx) if k in (1, 2) else 0) | (CH_BIT(cy) if k in (2, 3) else 0))
    bits = CH_BIT(cx) | CH_BIT(cy)
    return cx, cy, inv, bits


def rotacion_actual(stick):
    a, b = RX_DEF, RY_DEF
    bits = CH_BIT(a) | CH_BIT(b)
    rx, ry = stick["rxChannel"], stick["ryChannel"]
    inv = stick["invertEnabled"]
    for k in range(4):
        cx, cy, i, _ = rotacion_derecho(k)
        if rx == cx and ry == cy and (inv & bits) == i:
            return k
    return -1


def muestrear_reposo(seg=2.0, canal=(2, 3), tolerancia=250):
    """Lee /api/getStickRaw varias veces con el stick suelto y devuelve medianas por canal."""
    muestras = {c: [] for c in canal}
    t0 = time.time()
    while time.time() - t0 < seg:
        r = llamar("getStickRaw")
        for c in canal:
            muestras[c].append(r["rawPins"][c])
        time.sleep(0.08)
    res = {}
    for c in canal:
        m = muestras[c]
        rango = max(m) - min(m)
        if rango > tolerancia:
            print("OJO: se movio el stick (canal %d rango %d). Vuelve a soltarlo." % (c, rango))
        res[c] = int(statistics.median(m))
    return res


def main():
    arg = sys.argv[1:]
    angulo = 90
    i = 0
    while i < len(arg):
        if arg[i] == "--rot":
            angulo = int(arg[i + 1]); i += 2
        else:
            i += 1
    solo_rotar = "--solo-rotar" in arg
    solo_centrar = "--solo-centrar" in arg
    modo_mando = "--modo-mando" in arg
    if angulo not in (0, 90, 180, 270):
        print("Angulo invalido: %s (usa 0, 90, 180 o 270)" % angulo); return 1
    k = angulo // 90

    try:
        opciones = llamar("getAddonsOptions")
    except Exception as e:
        print("No conecta con el mando (%s)." % e)
        print("Enchufa el mando manteniendo Start para entrar en modo configuracion web.")
        return 1

    if "invertEnabled" not in opciones or "rxChannel" not in opciones:
        print("Este firmware no tiene las claves nuevas (invertEnabled / channel*Center).")
        print("Flashea el firmware compilado de esta rama y vuelve a intentarlo.")
        return 1

    stick = {
        "I2CAnalog1115InputEnabled": opciones.get("I2CAnalog1115InputEnabled"),
        "lxChannel": opciones.get("lxChannel"), "lyChannel": opciones.get("lyChannel"),
        "rxChannel": opciones.get("rxChannel"), "ryChannel": opciones.get("ryChannel"),
        "invertEnabled": opciones.get("invertEnabled"),
        "channel_enabled": opciones.get("channel_enabled", 0b1111),
        "leftStickDeadzoneEnable": opciones.get("leftStickDeadzoneEnable"),
        "rightStickDeadzoneEnable": opciones.get("rightStickDeadzoneEnable"),
        "leftStickDeadzone": opciones.get("leftStickDeadzone"),
        "rightStickDeadzone": opciones.get("rightStickDeadzone"),
        "leftStickOuter": opciones.get("leftStickOuter"),
        "rightStickOuter": opciones.get("rightStickOuter"),
        "leftStickCurve": opciones.get("leftStickCurve"),
        "rightStickCurve": opciones.get("rightStickCurve"),
        "channel0Center": opciones.get("channel0Center"),
        "channel1Center": opciones.get("channel1Center"),
        "channel2Center": opciones.get("channel2Center"),
        "channel3Center": opciones.get("channel3Center"),
        "pollIntervalMs": opciones.get("pollIntervalMs"),
    }
    if not stick["I2CAnalog1115InputEnabled"]:
        print("ADS1115 desactivado (I2CAnalog1115InputEnabled=false). Activalo en el configurador web.")
        return 1

    print("Estado actual del stick derecho:")
    print("  canales X/Y: %s / %s  invert: 0b%04b (%d)" % (
        stick["rxChannel"], stick["ryChannel"], stick["invertEnabled"], stick["invertEnabled"]))
    print("  centros crudos: ch2=%s ch3=%s" % (stick["channel2Center"], stick["channel3Center"]))
    print("  zona centro %s%%  borde %s%%  curva %s" % (
        stick["rightStickDeadzone"], stick["rightStickOuter"], stick["rightStickCurve"]))
    ka = rotacion_actual(stick)
    nombres = {0: "0 grados", 1: "90 grados", 2: "180 grados", 3: "270 grados"}
    print("  rotacion del stick derecho: %s" % (nombres[ka] if ka >= 0 else "configuracion personalizada"))

    bits_req = CH_BIT(RX_DEF) | CH_BIT(RY_DEF)
    if not (stick["channel_enabled"] & bits_req):
        print("OJO: los canales %d/%d estan deshabilitados; activarlos para que el stick se lea." % (RX_DEF, RY_DEF))

    cambio = {}

    if not solo_centrar:
        cx, cy, inv, bits = rotacion_derecho(k)
        nuevo_inv = (stick["invertEnabled"] & ~bits) | inv
        print("\nRotar el stick derecho %d grados: X->canal %d, Y->canal %d, invert nuevo 0b%04b" % (
            angulo, cx, cy, nuevo_inv))
        cambio["rxChannel"] = cx
        cambio["ryChannel"] = cy
        cambio["invertEnabled"] = nuevo_inv

    if not solo_rotar:
        print("\nSuelta el stick derecho (tiene que quedar libre y centrado).")
        try:
            input("Pulsa Enter cuando este suelto... ")
        except EOFError:
            time.sleep(1)
        print("  midiendo %.2f s..." % 2.0)
        centros = muestrear_reposo(2.0, canal=(RX_DEF, RY_DEF))
        print("  centro crudo: canal %d=%d  canal %d=%d" % (
            RX_DEF, centros[RX_DEF], RY_DEF, centros[RY_DEF]))
        cambio["channel%dCenter" % RX_DEF] = centros[RX_DEF]
        cambio["channel%dCenter" % RY_DEF] = centros[RY_DEF]

    if not cambio:
        print("Nada que hacer."); return 0

    # Enviar solo las claves del ADS1115: lo que no se menciona se mantiene en el mando.
    cuerpo = {k: v for k, v in stick.items() if k != "channel_enabled"}
    cuerpo.update(cambio)
    print("\nGuardando...")
    llamar("setAddonsOptions", cuerpo)

    # Verificar lo guardado
    leido = llamar("getAddonsOptions")
    ok = True
    for kk, v in cambio.items():
        if leido.get(kk) != v:
            print("NO se guardo %s (esperado %s, leido %s)" % (kk, v, leido.get(kk)))
            ok = False
    if ok:
        print("Guardado y verificado:")
        print("  X=canal %s  Y=canal %s  invert=0b%04b" % (
            leido["rxChannel"], leido["ryChannel"], leido["invertEnabled"]))
        print("  centros: ch2=%s ch3=%s" % (leido["channel2Center"], leido["channel3Center"]))

    if modo_mando and ok:
        try:
            llamar("reboot", {"bootMode": 0}, timeout=3)
            print("El mando se reinicia como mando; comprobar en el PC con 'probar_vivo.py'.")
        except Exception:
            print("Mando reiniciando...")
    else:
        print("\nListo. Desenchufa o reinicia a modo mando para comprobar con probar_vivo.py.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())