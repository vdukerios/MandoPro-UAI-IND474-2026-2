# Bring-up y montaje de la PCB — Mando Pro

Placa `MANDO_PRO v1.0-THT`, 122 × 57 mm, 2 capas. Instrumentos: multímetro, lupa, cautín, PC con Windows.

## 1. Orden de montaje

1. **Resistencias R1–R4** (4,7 kΩ), acostadas. Patas a ≤ 1 mm bajo la placa.
2. **Pulsadores 6×6 (SW1–SW11)** y **de hombro (SW12–SW13)**, soldando por abajo. Recortar patas a ~2,6 mm desde el cuerpo.
3. **Cabezales JS1, JS2** (sticks) y **módulo ADS1115 en JA1** (pin 1 = VDD a la izquierda).
4. **Cabezales hembra del micro** (2 × 20) por la cara inferior. El micro se enchufa al final.
5. **Pantalla** (orden de pines GND, VCC, SCL, SDA: verificarlo con su serigrafía antes de soldar).

## 2. Procedimiento de puesta en marcha

| Paso | Qué se hace | Valor esperado |
| :-- | :-- | :-- |
| 1 | Revisión con lupa de puentes de estaño | Sin puentes |
| 2 | Continuidad 3V3 – GND en la placa, sin micro | Abierto (sin corto) |
| 3 | Continuidad VDD – GND en el módulo ADS1115 | Abierto |
| 4 | Resistencia RUN – GND en el micro suelto | Abierto (RUN tiene pull-up interno) |
| 5 | Micro suelto: cargar el `.uf2` y probar los 15 GPIO puenteando a GND | Cada botón aparece solo |
| 6 | Enchufar el micro en la placa y el USB | 3,3 V entre pin 36 y GND; Windows detecta un mando |
| 7 | Probar los 15 botones con `firmware/herramientas/probar_vivo.py` | Cada uno se activa solo, sin activar otros |
| 8 | Probar sticks de punta a punta | Los 4 ejes llegan al máximo y vuelven al centro |
| 9 | Probar reposo 60 s con `probar_reposo.py` | Ninguna entrada apretada sin tocar |
| 10 | Pantalla | Enciende y muestra el menú (Select + Start) |

## 3. Registro de mediciones y fallas del prototipo

| Fecha | Punto | Medido | Resultado | Acción |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11 | RUN – GND, micro n.º 1 | **1,7 Ω** | ✘ Corto: micro detenido | Limpieza con alcohol |
| 2026-11 | RUN – GND, micro n.º 1 tras limpiar | **≈ 8 kΩ** | ✘ Fuga: sigue sin arrancar | Micro descartado |
| 2026-11 | 3V3 tras limpiar con alcohol | Tensión baja (no anotada) | ✘ Humedad hundía 3V3 | Secar bien antes de alimentar |
| 2026-11-27 | Micro n.º 2 (reciclado) suelto | Sin cortos; BOOT, carga de firmware y 15 GPIO | ✔ | Montado |
| 2026-11-27 | Módulo ADS1115 n.º 1: VDD – GND | Corto | ✘ Sticks no leían | Módulo reemplazado |
| 2026-11-27 | Módulo ADS1115 n.º 2 | Responde en 0x48; 4 ejes de punta a punta | ✔ | — |
| 2026-11-27 | 15 botones en el mando armado | Cada uno en su pin, sin cruces | ✔ | — |
| 2026-11-27 | Reposo sin tocar | LB/RB apretados 1–3 % del tiempo (una corrida) | ⚠ Sin explicar | Repetir medición |
| 2026-11-29 | Pantalla y menú | Funcionan | ✔ | — |
| posterior | Pantalla OLED | Falla temporal | ⚠ | Ajustes por configurador web mientras tanto |
| 2026-12-11 | Mando armado completo | Windows lo reconoce como control Xbox; pantalla muestra el menú | ✔ | Video en `firmware/video/` |

> **Completar antes de entregar:** voltaje medido en 3V3 con el mando armado (pin 36 – GND) y corriente por USB si tienen un medidor USB. Agregarlos a la tabla con fecha.

## 4. Fotos de la placa

En [`fotos/`](fotos/):

| Archivo | Qué muestra |
| :-- | :-- |
| [`01_placa_en_base_cara_inferior.jpg`](fotos/01_placa_en_base_cara_inferior.jpg) | Cara inferior de la PCB dentro de la BASE: micro RP2350-Plus enchufado, soldaduras, cables Dupont de los sticks, enchufe USB-C acodado e insertos de bronce de los tornillos |
| [`02_micro_en_zocalo_y_RB.jpg`](fotos/02_micro_en_zocalo_y_RB.jpg) | Micro en sus cabezales hembra (zócalo), soldaduras del pulsador RB y el bumper RB |
| [`03_placa_montada_LB_RB.jpg`](fotos/03_placa_montada_LB_RB.jpg) | Placa montada con los dos bumpers LB y RB y la salida del cable USB |

> Falta, si se puede: una foto con el multímetro midiendo 3V3 (pin 36 – GND) con el mando armado.
