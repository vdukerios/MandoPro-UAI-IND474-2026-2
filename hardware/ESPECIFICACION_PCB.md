# ESPECIFICACION.md — Especificación de la PCB

Nombre del proyecto (sin espacios ni tildes, se usará como nombre de archivo): `MANDO_PRO_THT`

Autor: `Valentin (equipo Valentin · Antonio · Cristian · Goran, IND 474)`   Fecha: `2026-10-27`   Versión de la especificación: `1.2 (placa con todos los componentes de agujero pasante; actualizada con las decisiones de DECISIONES.md)`

Para retomar el proyecto en otra sesión, empezar por `CONTEXTO.md`. El historial de decisiones está en `DECISIONES.md`. Los archivos de referencia están en `datasheets/` (índice en `datasheets/LEEME.md`).

**Leyenda de origen de cada dato.** `[M]` medido o confirmado por Valentin con calibre, regla o la pieza real · `[D]` sacado de una hoja de datos, plano o documento oficial (archivo en `datasheets/`) · `[S]` supuesto, sin medir ni verificar · `[P]` propuesto por el asistente, pendiente de que Valentin lo apruebe. Todo dato `[S]` o `[P]` que bloquee el diseño aparece de nuevo como pregunta en la sección 11.

---

## 0. Entorno

| Dato | Valor |
| :--- | :--- |
| Sistema operativo | `Windows 11` |
| Versión de KiCad y ruta de `kicad-cli` | `10.0.6 — C:\Program Files\KiCad\10.0\bin\kicad-cli.exe` `[M]` |
| Agente y modelo | `Claude Code` |
| Fabricante y servicio | `JLCPCB, PCB de 2 capas, 1.6 mm, sin ensamblaje. Todos los componentes son de agujero pasante y se sueldan a mano` |
| Fuentes autorizadas para descargar huellas, símbolos y documentos que no estén en KiCad | `files.waveshare.com y waveshare.com (RP2350-Plus)`, `gp2040-ce.info y github.com/OpenStickCommunity/GP2040-CE (firmware)`. Nada más |

## 1. Objetivo del circuito

Mando Pro: gamepad USB-C de alto desempeño para PC (proyecto final del ramo IND 474, categoría Videojuegos). La PCB lleva el microcontrolador RP2350-Plus de Waveshare con el firmware GP2040-CE (XInput), 13 pulsadores (D-pad, ABXY, Select/Home/Start, LB/RB), conectores para dos módulos de joystick con su pulsador L3/R3, una pantalla OLED de 0,96" por I²C y un **módulo ADS1115** enchufado a la placa que lee los 4 ejes de los sticks. No hay gatillos analógicos (sin LT/RT). **Todos los componentes son de agujero pasante.**

La PCB no lleva conector USB: Valentin fabrica un cable de extensión USB-C que se enchufa al USB-C del propio micro y sale a un puerto fijo en la pared superior de la carcasa.

```
[PC] <-USB-C- [puerto en la carcasa] <-cable de Valentin- [U1 RP2350-Plus, cara inferior de la PCB]
U1 --13 GPIO--> 13 pulsadores (cada uno a GND)
U1 --2 GPIO---> L3 / R3 (pulsador de cada módulo KY-023, a GND)
U1 --I2C0-----> DS1 pantalla OLED SSD1306
U1 --I2C1-----> JA1 (módulo ADS1115 enchufado) <-- 4 ejes (X/Y de JS1 y JS2), sticks a 3V3
```

Firmware: GP2040-CE compilado desde la rama `main`, que trae el add-on del ADS1115 (la última versión publicada, v0.7.12, no lo trae). Ver 11.6.

Los dos sticks no se sueldan a la PCB: son módulos KY-023 (Arduino) fijados a la carcasa y conectados a JS1 y JS2 con 5 cables Dupont hembra-hembra cada uno (decisión de Valentin, ver sección 11).

## 2. Microcontrolador o módulo principal

| Dato | Valor |
| :--- | :--- |
| Modelo exacto | Waveshare RP2350-Plus, RP2350A, 3,3 V, USB-C `[D]` (`datasheets/RP2350_Plus_esquema_Waveshare.pdf`), con cabezales de 40 pines soldados. Valentin ya lo encargó |
| Cómo va montado | Con sus 2 cabezales de 40 pines soldados a los agujeros de la PCB (2 filas de 20 pines). Las puntas soldadas asoman por la cara superior, bajo la pantalla, y se recortan para no tocarla |
| Cara y orientación | Cara **inferior** (B.Cu). Ocupa el rectángulo de 51 x 21 mm indicado en la sección 6. Visto desde arriba, a través de la PCB, el USB-C del micro queda en el extremo derecho (+x) |
| Paso de pines | 2,54 mm `[D]` (compatible con Raspberry Pi Pico 2) |
| Separación entre filas | **17,78 mm** entre centros de los agujeros de pines `[D]`, leída del modelo 3D oficial de Waveshare (`RP2350_Plus_STEP_Waveshare.zip`: 20 agujeros por fila, Ø 1,0 mm, a 1,61 mm del borde de cada lado, paso 2,54 mm; el primero a 1,37 mm del extremo, placa de 21,0 x 51,0 mm). Igual a la Pico. Se confirma de todos modos en la prueba de impresión |
| Pines por fila y orden del pin 1 | 20 por fila. Misma numeración que la Raspberry Pi Pico: pines 1 a 20 en una fila (GP0 en el pin 1) y 21 a 40 en la otra, con el USB-C hacia el lado opuesto a los pads de depuración `[D]` (`datasheets/Pico2_pinout.pdf`; el esquema de Waveshare muestra el mismo orden en su bloque "Pin Out"). Confirmado con una foto de la cara posterior del módulo real `[M]` |
| Fuente del pinout verificado | Esquema oficial de Waveshare, diagrama Pico 2 y modelo 3D oficial, todos en `datasheets/`. Al llegar la placa, comparar la serigrafía impresa en ella con el diagrama: es solo una confirmación |
| ¿El módulo trae regulador, USB y desacoplos? | Sí. Trae USB-C, regulador de 3,3 V y todos los desacoplos. La PCB no añade nada de alimentación ni de USB |
| Huella KiCad | `MANDO_PRO_THT:RP2350_Plus_THT` (a medida): 40 agujeros de Ø 1,0 mm con pad de Ø 1,8 mm, paso 2,54 mm, filas a 17,78 mm, más los alivios sin cobre del USB-C del módulo. Colocada en B.Cu |

Pines según el esquema oficial `[D]`:

| Pin del micro | Función | Uso en este proyecto |
| :--- | :--- | :--- |
| 1, 2, 4 a 7, 9 a 12, 14 a 17, 19 a 22, 24 a 27, 29 | GP0 a GP22, en orden (pin 1 = GP0, pin 29 = GP22) | **Libres para asignar** |
| 31, 32, 34 | GP26, GP27, GP28 | Libres. Ya no se usan como entradas analógicas (las lee el conversor externo) |
| 36 | 3V3 (salida) | Alimenta sticks, pantalla, conversor ADC y pull-ups |
| 3, 8, 13, 18, 23, 28, 33 (AGND), 38 | GND | A GND |
| 30 (RUN), 35 (ADC_VREF), 37 (3V3_EN) | Sistema | Sin conectar |
| 39 (VSYS), 40 (VBUS) | Alimentación | **PROHIBIDO.** Sin conectar |
| GP23, GP24, GP25, GP29 | Los usa la propia placa (modo de alimentación, detección de VBUS, LED, medición de VSYS) | **No salen a los pines.** No usar |
| Pads SWCLK, GND, SWDIO (3 pads de depuración) | Depuración | Sin conectar |

Pares válidos de I²C en estos pines `[D]`: I²C0 = (GP0, GP1), (GP4, GP5), (GP8, GP9), (GP12, GP13), (GP16, GP17), (GP20, GP21), con SDA en el primero de cada par. I²C1 = (GP2, GP3), (GP6, GP7), (GP10, GP11), (GP14, GP15), (GP18, GP19), (GP26, GP27).

## 3. Alimentación

| Dato | Valor |
| :--- | :--- |
| Fuente de energía y conector | USB del PC a través del USB-C del propio micro (por el cable de Valentin). La PCB no tiene conector de alimentación |
| Tensión de entrada | 5 V USB. En la PCB solo existe el riel de 3,3 V |
| Rieles necesarios y corriente | Un solo riel, 3V3, tomado del pin 36 del micro. Consumo estimado `[S]`: pantalla ≈ 20 mA, conversor ADC ≈ 1 mA, 4 potenciómetros de 10 kΩ ≈ 1,3 mA. Total < 30 mA |
| ¿Hace falta regulador? | No |
| Protecciones | No |
| Capacitores de desacople | Ninguno en la PCB: el módulo ADS1115 trae los suyos |

## 4. Lista de componentes

| Ref | Cant. | Descripción / valor | Encapsulado | Cara | Huella KiCad | Hoja de datos / enlace | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| U1 | 1 | Waveshare RP2350-Plus con cabezales de 40 pines soldados | 51 x 21 mm, 2 filas de 20 pines | **Bottom** | `MANDO_PRO_THT:RP2350_Plus_THT` (a medida) | `RP2350_Plus_esquema_Waveshare.pdf`, `RP2350_Plus_STEP_Waveshare.zip` | Se compra aparte. Cargar el firmware antes de soldar. Recortar los pines que quedan bajo la pantalla |
| SW1–SW11 | 11 | Pulsador táctil 6x6 mm, 4 patas, émbolo vertical, genérico | 6x6 THT | Top | `Button_Switch_THT:SW_PUSH_6mm` con los pads renumerados para conectar en diagonal (`MANDO_PRO_THT:SW_PUSH_6mm_Diagonal`). **Decisión de Valentin: usar la huella estándar, sin medirla** | `foto_pulsador_6x6_*.jpg` | Los fabricantes no coinciden en qué patas se unen por dentro (unos unen las del lado de 6,5 mm y otros las del lado de 4,5 mm), así que **no se usa el par de pads 1–1 / 2–2 de la huella**: señal en la pata de arriba a la izquierda (pad 1) y GND en la de abajo a la derecha (pad 2); las otras dos patas quedan sin red. Funciona con cualquier fabricante, sin pruebas. Los 11 con la misma orientación (rotación 0°) |
| SW12–SW13 | 2 | Pulsador táctil de ángulo recto, para LB y RB | A medida | Top | **A medida: ver la tabla "Huella a medida del pulsador de hombro" en la sección 6** (`MANDO_PRO_THT:SW_Hombro_AnguloRecto`) | `pulsador_hombro_foto*_calibre.jpg`, `pulsadores_medidas.png` | Medidas de Valentin `[M]`: cuerpo 7,4 x 6,5 x 7,0 mm; émbolo Ø 3,25 con el centro a 3,0 mm sobre la PCB, sobresale 5,44 mm; 2 patas de señal de 0,6 x 0,3 mm a 4,4 mm entre centros; 2 patas de soporte de 1,0 mm de ancho con 6,86 mm de espacio libre entre ellas (sin conexión eléctrica); las patas miden 4,13 mm bajo el cuerpo (**hay que recortarlas**, ver sección 6) |
| JS1, JS2 | 2 | Cabezal macho 1x5, paso 2,54 mm, vertical, para cable Dupont hacia el módulo KY-023 | THT | Top | `MANDO_PRO_THT:PinHeader_1x05_P2.54mm_Vertical_Pad1.8` (copia de `Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical` con pad de 1,8 mm) | `joystick_KY-023_publicacion.png` | Orden de pines igual al del módulo KY-023 `[M: leído de la foto de la publicación]`: 1 GND, 2 3V3 (el módulo dice +5V; se alimenta a 3V3), 3 VRx, 4 VRy, 5 SW |
| DS1 | 1 | Pantalla OLED 0,96" I²C, SSD1306, módulo definitivo de 25,3 x 26,1 mm `[M]` | Cabezal 1x4 más 2 agujeros | Top | A medida: `MANDO_PRO_THT:OLED_SSD1306_0.96_I2C_25.3x26.1` (4 pads de cabezal con pad de 1,8 mm y 2 agujeros NPTH de Ø 2,2 mm; holgura para tornillo M2, los agujeros del módulo miden Ø 2,0 mm `[M]`) | `oled_definitivo_foto_calibre.jpg` | Orden de pines en la serigrafía `[M]` (foto): GND, VCC, SCL, SDA, de izquierda a derecha con el cabezal arriba y el texto legible. Agujeros del módulo: 20,7 mm entre centros a lo largo del cabezal y 21,3 mm en el otro sentido `[M]`. Cabezal centrado en el ancho del módulo: desde el extremo del plástico del cabezal (4 x 2,54 = 10,16 mm) hasta el borde hay 7,52 mm `[M]`. El centro de los pines está a 1,3 mm del borde y los agujeros a 2,4 mm del borde `[M]`. El espesor de la placa del módulo es ≈ 1,05 a 1,13 mm `[M]`. Este módulo reemplaza al del plano de 27,4 x 27,7 mm (descartado) |
| H1–H6 | 6 | Agujero de tornillo M2,5, sin cobre | NPTH Ø 2,7 mm | — | `MountingHole:MountingHole_2.7mm_M2.5` (existe) | `Mando_Pro_Planos_Exterior.pdf`, `TAP-01_tapa_RevG.dxf` | Zona libre de componentes de Ø 6,5 mm alrededor, en ambas caras |
| JA1 | 1 | Módulo ADS1115 de 10 pines (placa tipo CJMCU-ADS1115) con cabezal macho 1x10, enchufado a la placa | THT, contorno 25 x 9 mm | Top | `MANDO_PRO_THT:ADS1115_Modulo_25x9_Header` (a medida) | `ads1115_modulo_publicacion.png` | Pines a 2,54 mm en una sola fila, en este orden: 1 VDD, 2 GND, 3 SCL, 4 SDA, 5 ADDR, 6 ALRT, 7 A0, 8 A1, 9 A2, 10 A3. VDD de 2,0 a 5,5 V. Orden confirmado por Valentin con el módulo real (2026-10-27) `[M]`. El contorno de 25 x 9 mm sale de la foto del anuncio; que la fila de pines esté centrada en el largo y a 1,2 mm del borde largo es `[S]` |
| R1, R2 | 2 | Resistencia axial 4,7 kΩ 1/4 W, pull-up de SDA/SCL de la pantalla (I²C0) | DIN0204, paso 5,08 mm, acostada | Top | `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal` | — | **Se sueldan siempre**, en paralelo con las del módulo OLED (~2,35 kΩ, que el SSD1306 tolera). En `oled_definitivo_reverso_calibre.jpg` se ven en el reverso las resistencias R5 a R10 del módulo y el puente de dirección en 0x78 |
| R3, R4 | 2 | Resistencia axial 4,7 kΩ 1/4 W, pull-up de SDA/SCL del conversor (I²C1) | DIN0204, paso 5,08 mm, acostada | Top | Ídem | — | Se sueldan por seguridad; pueden omitirse si el módulo ADS1115 ya trae sus pull-ups (no verificado) |

Regla: **todo componente es de agujero pasante (THT)**, en la cara `Top`, salvo U1, que va en `Bottom`.

**Cables y módulos fuera de la PCB (no van en el BOM de la PCB):** 2 módulos joystick KY-023, cables Dupont hembra-hembra (5 hilos por stick), cable de extensión USB-C que fabrica Valentin.

## 5. Conexiones (netlist funcional)

Asignación de GPIO: la hizo el agente entre los pines libres de la sección 2, justificando la elección por facilidad de ruteo, y está en `MANDO_PRO_THT/netlist.csv` y `DECISIONES.md`. Restricciones: la pareja SDA/SCL de la pantalla debe ser un par I²C0 válido; la del conversor ADC, un par I²C1 válido; ningún pin repetido; nada de los pines prohibidos.

Los pulsadores van entre el GPIO y GND; el firmware usa la resistencia pull-up interna del micro (pulsado = nivel bajo). No hay resistencias externas en los botones.

| Red | Desde (ref.pin) | Hasta (ref.pin) | Tipo | Requisito |
| :--- | :--- | :--- | :--- | :--- |
| BTN_UP | SW1.1 | U1, GPIO libre | señal | — |
| BTN_DOWN | SW2.1 | U1, GPIO libre | señal | — |
| BTN_LEFT | SW3.1 | U1, GPIO libre | señal | — |
| BTN_RIGHT | SW4.1 | U1, GPIO libre | señal | — |
| BTN_A | SW5.1 | U1, GPIO libre | señal | — |
| BTN_B | SW6.1 | U1, GPIO libre | señal | — |
| BTN_X | SW7.1 | U1, GPIO libre | señal | — |
| BTN_Y | SW8.1 | U1, GPIO libre | señal | — |
| BTN_SELECT | SW9.1 | U1, GPIO libre | señal | — |
| BTN_HOME | SW10.1 | U1, GPIO libre | señal | — |
| BTN_START | SW11.1 | U1, GPIO libre | señal | — |
| BTN_LB | SW12 (pata de señal 1) | U1, GPIO libre | señal | — |
| BTN_RB | SW13 (pata de señal 1) | U1, GPIO libre | señal | — |
| BTN_L3 | JS1.5 | U1, GPIO libre | señal | — |
| BTN_R3 | JS2.5 | U1, GPIO libre | señal | — |
| GND | SW1–SW11 pata 2 (abajo a la derecha), SW12–SW13 pata de señal 2, JS1.1, JS2.1, DS1.GND, JA1.2, JA1.5 (ADDR), todos los pines GND de U1 | — | GND | Plano continuo en ambas caras |
| 3V3 | U1.36 | JS1.2, JS2.2, JA1.1, DS1.VCC, R1–R4 | potencia | Pista de 0,40 mm o más |
| STK_L_X | JS1.3 | JA1.7 | analógica | Corta. Lejos de las pistas I²C |
| STK_L_Y | JS1.4 | JA1.8 | analógica | Ídem |
| STK_R_X | JS2.3 | JA1.9 | analógica | Ídem |
| STK_R_Y | JS2.4 | JA1.10 | analógica | Ídem. Asignación izquierdo = canales 0 y 1, derecho = 2 y 3 |
| OLED_SDA / OLED_SCL | DS1.SDA / DS1.SCL | U1 (par I²C0), con R1 / R2 a 3V3 | señal | Pull-ups soldados |
| ADC_SDA / ADC_SCL | JA1.4 / JA1.3 | U1 (par I²C1), con R3 / R4 a 3V3 | señal | — |
| ADC_ADDR | JA1.5 | GND | señal | Dirección I²C 0x48 del ADS1115 (ADDR a GND) |
| ADC_RDY | JA1.6 | U1, GPIO libre | señal | "Conversión lista" (ALRT) reservada para el firmware. Sin pull-up externo (se usa el del micro) |

Pines sin uso de U1 (todos los GPIO libres restantes, RUN, 3V3_EN, ADC_VREF, VSYS, VBUS, pads de depuración): marcarlos como no conectados en el esquemático.

## 6. Mecánica y posiciones

**Sistema de coordenadas de esta PCB:** origen en la esquina superior izquierda de la PCB, x hacia la derecha, y hacia abajo, en mm. Las coordenadas de la tapa (briefing original en `archivo/`, y el DXF `TAP-01_tapa_RevG.dxf`) tienen su origen en la esquina superior izquierda de la tapa y se convierten a esta PCB restando 1,5 mm a x e y. **Todos los valores de esta sección ya están convertidos; no se vuelve a restar nada.** Ojo con el DXF: **tiene el eje y hacia arriba** (origen en la esquina inferior izquierda de la tapa), así que y de la tapa = 60 − y del DXF. Comprobación hecha: el DXF, con esa inversión, coincide con las coordenadas del briefing (tornillos, agujeros de la pantalla, centros de los sticks).

| Dato | Valor |
| :--- | :--- |
| Dimensiones exteriores | 122 x 57 mm `[P]` (centrada en la tapa de 125 x 60) |
| Forma | Rectángulo con esquinas redondeadas. Sin DXF de la PCB; Valentin compara el DXF exportado (`MANDO_PRO_THT/fabricacion/contorno_y_zonas.dxf`) contra la tapa |
| Radio de esquinas | 20 mm `[P]` |
| Origen de coordenadas | Esquina superior izquierda de la PCB = (0, 0), y hacia abajo |
| Agujeros de montaje | 6 x NPTH Ø 2,7 mm en las posiciones de la tabla de abajo. Tornillos M2,5 x 10 desde abajo `[D]` |
| Altura máxima de componentes sobre la cara superior | 18,4 mm hasta la cara interior de la carcasa `[D]`. Los módulos KY-023 no van sobre la PCB |
| Zonas prohibidas | Ø 6,5 mm alrededor de cada tornillo, en ambas caras `[D]` (poste de la carcasa arriba, tornillo abajo) |
| Cara inferior, zona de U1 | Rectángulo de x 29,0 a 80,0 e y 10,5 a 31,5: **solo U1**. Ninguna soldadura ni componente de otra pieza en esa zona. Las puntas soldadas de sus pines asoman por la cara superior |
| Cara inferior, zona del enchufe USB-C | Rectángulo de x 80,0 a 92,0 e y 16,0 a 26,0 `[S]`: reservada para el enchufe y el cable que fabrica Valentin. Sin soldaduras que sobresalgan |
| Soldaduras que sobresalen por abajo | Máximo 1,0 mm. La tapa solo tiene rebaje bajo los pulsadores, los hombros y las zonas de sticks (ver nota) |
| Espesor de placa | `1.6 mm` |

Nota sobre los rebajes de la tapa: los rebajes que la tapa ya tiene bajo los sticks (26 x 21,5 mm) se reutilizan para las soldaduras de JS1, JS2, JA1 y las resistencias R3 y R4 (están dentro). Las soldaduras de DS1 caen en la ranura de 11 x 3,4 mm que la tapa ya tiene; las de R1 y R2, en un rebaje. Falta añadir en la tapa una ventana pasante para U1 y el canal del cable USB (ver 11.8).

Posiciones fijas. **Nada de esto se mueve** salvo lo marcado como "libre". Los pulsadores 6x6 se dan por su **centro**; el origen de la huella `SW_PUSH_6mm` está en su pin 1 (esquina superior izquierda de las 4 patas), a (−3,25; −2,25) del centro. La columna "origen de la huella" ya trae esa resta hecha:

| Ref | Botón | Centro x | Centro y | Origen de la huella x | Origen de la huella y | Rotación | Cara | Por qué es fija |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SW1 | D-pad arriba | 27,5 | 36,9 | 24,25 | 34,65 | 0° | Top | Encaja con la tapa de botones |
| SW2 | D-pad abajo | 27,5 | 51,1 | 24,25 | 48,85 | 0° | Top | Ídem |
| SW3 | D-pad izquierda | 20,4 | 44,0 | 17,15 | 41,75 | 0° | Top | Ídem |
| SW4 | D-pad derecha | 34,6 | 44,0 | 31,35 | 41,75 | 0° | Top | Ídem |
| SW5 | A | 105,5 | 28,6 | 102,25 | 26,35 | 0° | Top | Ídem (rombo ABXY, 10 mm entre vecinos) |
| SW6 | B | 112,6 | 21,5 | 109,35 | 19,25 | 0° | Top | Ídem |
| SW7 | X | 98,4 | 21,5 | 95,15 | 19,25 | 0° | Top | Ídem |
| SW8 | Y | 105,5 | 14,4 | 102,25 | 12,15 | 0° | Top | Ídem |
| SW9 | Select | 48,5 | 41,5 | 45,25 | 39,25 | 0° | Top | Fila central, 10 mm entre vecinos |
| SW10 | Home | 58,5 | 41,5 | 55,25 | 39,25 | 0° | Top | Ídem |
| SW11 | Start | 68,5 | 41,5 | 65,25 | 39,25 | 0° | Top | Ídem |
| SW12 | LB | 22,0 | 4,5 | — | — | 0° (émbolo hacia −y) | Top | Origen de la huella = centro del grupo de 4 patas, en el eje del émbolo `[S]`. Bajo el bumper izquierdo |
| SW13 | RB | 100,0 | 4,5 | — | — | 0° (émbolo hacia −y) | Top | Ídem. Bajo el bumper derecho |
| H1 | Tornillo | 35,0 | 4,5 | — | — | — | — | Poste de la carcasa |
| H2 | Tornillo | 87,0 | 4,5 | — | — | — | — | Ídem |
| H3 | Tornillo | 5,0 | 40,0 | — | — | — | — | Ídem |
| H4 | Tornillo | 117,0 | 40,0 | — | — | — | — | Ídem |
| H5 | Tornillo | 15,5 | 50,5 | — | — | — | — | Ídem (ya corregido de x = 18,5 a 17 en la tapa) |
| H6 | Tornillo | 105,0 | 50,5 | — | — | — | — | Ídem |
| U1 | RP2350-Plus | esquina superior izquierda del rectángulo en x = 29,0 | y = 10,5 | — | — | USB-C hacia +x | **Bottom** | Única franja libre de 51 x 21 mm en la cara inferior que no choca con soldaduras de botones ni con tornillos. Bajada de y = 8,75 a 10,5 en la Fase 1 (ver DECISIONES.md) |
| DS1 | Pantalla, pin GND | 54,69 | 6,5 | — | — | pines en fila hacia +x | Top | Pines a 2,54 mm: GND 54,69 · VCC 57,23 · SCL 59,77 · SDA 62,31 (centro del cabezal en x = 58,5) `[M]` el orden de la serigrafía; `[S]` que el mando use la pantalla con el cabezal arriba y la imagen derecha (el firmware puede girar la imagen 180° si hiciera falta) |
| DS1 | Contorno del módulo (solo referencia, no se fabrica) | x de 45,85 a 71,15 | y de 5,2 a 31,3 | — | — | — | Top | 25,3 x 26,1 mm `[M]`, con el borde del cabezal arriba, centrado en x = 58,5. El borde superior (y = 5,2) sale de que la base negra del cabezal (2,6 x 2,6 mm por pin `[M]`) queda pegada al borde: el centro de los pines está a 1,3 mm del borde `[M]` |
| DS1 | Agujero superior izquierdo | 48,15 | 7,6 | — | — | — | — | NPTH Ø 2,2. x = 58,5 − 20,7/2 `[M]`. y = borde del módulo (5,2) + 2,4 mm `[M]` |
| DS1 | Agujero superior derecho | 68,85 | 7,6 | — | — | — | — | NPTH Ø 2,2. x = 58,5 + 20,7/2 `[M]`. Mismo y que el izquierdo |
| DS1 | Agujeros inferiores | — | — | — | — | — | — | **NO se hacen**: estarían en y = 28,9 (21,3 mm bajo los superiores), dentro del rectángulo de U1. Ver 11.2 |

**Huella a medida del pulsador de hombro (SW12, SW13).** Origen de la huella = punto medio entre la fila de patas de señal y la de soporte, sobre el eje del émbolo. Visto desde arriba, el émbolo apunta hacia −y (borde superior de la PCB) y +y es hacia atrás. Medidas de Valentin `[M]`, salvo lo marcado. Coordenadas relativas al origen, en mm:

| Elemento | x | y | Medida |
| :--- | :--- | :--- | :--- |
| Patas de señal (2) | −2,2 y +2,2 | +1,2 | 0,6 de ancho x 0,3 de grosor `[M]` (ancho derivado de 5,0 − 3,8 = 1,2 entre dos patas) |
| Patas de soporte (2) | −3,93 y +3,93 | −1,2 | 1,0 de ancho `[M]`, grosor 0,3 `[S]` (igual que las de señal). x = (6,86 de espacio libre + 1,0 de ancho) / 2 `[M]`. Sobresalen 0,73 mm de cada costado del cuerpo (que mide ±3,7). **Sin conexión eléctrica** `[M]`: pads con cobre pero sin red |
| Cuerpo | de −3,7 a +3,7 | de −2,8 a +3,7 | 7,4 x 6,5 mm, alto 7,0 mm sobre la PCB |
| Émbolo | eje en x = 0 `[S]` | de −2,8 a −8,24 | Ø 3,25 mm, centro a 3,0 mm sobre la PCB, sobresale 5,44 mm del cuerpo |
| Orificios para las patas | — | — | Señal: Ø 0,9 mm con pad de Ø 1,7 mm. Soporte: Ø 1,3 mm con pad de Ø 2,1 mm y sin red (el agujero cubre la diagonal de la pata más 0,2 mm) |

Por las mismas medidas: la fila de señal queda a 4 mm de la cara frontal del cuerpo (y = +1,2 − 4 = −2,8) y la de soporte a 1,6 mm (y = −1,2). Con el origen en (22,0; 4,5) el cuerpo ocupa de y = 1,7 a 8,2 dentro de la PCB y la punta del émbolo llega a y = −3,74, **3,7 mm más allá del borde de la PCB**: Valentin debe comprobar con la carcasa que el bumper alcanza esa punta.

**Las patas de este pulsador miden 4,13 mm bajo el cuerpo.** Con la PCB de 1,6 mm, sobresaldrían 2,5 mm por debajo, y la tapa solo tolera 1,0 mm de soldadura que sobresalga (el rebaje tiene 1,5 mm de profundidad). **Valentin debe recortar las patas con alicate a ≈ 2,6 mm antes de soldar** (o a ras después de soldar). Lo mismo vale para el resto de los componentes THT.

Posiciones libres (ya resueltas; el agente puede moverlas si avisa), con estas restricciones:

| Ref | Posición actual | Restricción |
| :--- | :--- | :--- |
| JS1 | pin 1 en (10,0; 13,0), pines hacia +y a 2,54 mm (el pin 5 queda en y = 23,16) | Debe seguir dentro del rebaje de la tapa del stick izquierdo (x de 3,5 a 29,5, y de 9,75 a 31,25), fuera de U1 |
| JS2 | pin 1 en (88,9; 47,5), pines hacia +x a 2,54 mm | Debe seguir dentro del rebaje de la tapa del stick derecho (x de 74,0 a 100,0, y de 29,75 a 51,25), a más de 2 mm de los pulsadores del centro |
| JA1 | pin 1 en (75,5; 43,0), pines hacia +x a 2,54 mm (el pin 10 queda en x = 98,36); contorno del módulo de y 35,2 a 44,2 | Dentro del rebaje de la tapa del stick derecho (x de 74,0 a 100,0, y de 29,75 a 51,25), a más de 3 mm de JS2 y de los pulsadores del centro |
| R1, R2 | pad 1 en (82,0; 31,0) y (90,0; 31,0), acostadas | Pads dentro de un rebaje de la tapa |
| R3, R4 | pad 1 en (75,5; 46,8) y (75,5; 49,8), acostadas | Pads dentro del rebaje del stick derecho |

## 7. Fabricante y reglas de diseño (DFM)

| Parámetro | Mi valor | Mínimo del fabricante (JLCPCB 2 capas) |
| :--- | :--- | :--- |
| Número de capas | 2 | — |
| Ancho mínimo de pista (señal) | 0.20 mm | 0.127 mm |
| Ancho de pistas de potencia | 0.40 mm (3V3) | — |
| Separación mínima cobre-cobre | 0.20 mm | 0.127 mm |
| Vía: diámetro / taladro | 0.60 / 0.30 mm | 0.45 / 0.20 mm |
| Anillo anular THT (soldadura manual) | ≥ 0.40 mm | 0.15 mm |
| Cobre a borde de placa | 0.30 mm | 0.20 mm |
| Agujero a agujero | 0.25 mm | — |
| Serigrafía: trazo / alto de texto | 0.15 / 1.0 mm | 0.15 mm |
| Acabado superficial | HASL sin plomo | — |
| Color de máscara | verde | — |
| ¿Ensamblaje por el fabricante? | No (se sueldan a mano) | — |

## 8. Estrategia de ruteo

| Dato | Valor |
| :--- | :--- |
| Capa de señales preferente | `F.Cu`. Los pads de U1 son agujeros pasantes, así que sus señales salen directo a `F.Cu` sin vías |
| Plano de masa | GND en `B.Cu` (continuo, salvo donde pasen pistas) y en `F.Cu` rellenando los huecos, unidos con vías |
| ¿Se permiten vías? Máximo aproximado | Sí, hasta unas 80 `[S]`; el diseño usa 50. Evitar vías dentro de los rebajes de la tapa |
| Ancho de pistas por tipo de red | 0.20 mm señal · 0.40 mm 3V3 · 0.30 mm GND hacia el plano |
| Redes críticas | Las 4 analógicas de los sticks (STK_*): cortas y lejos de I²C. Nada de pares diferenciales ni USB en la PCB |
| ¿Se permite autorouter (Freerouting)? | Sí, en ambas capas, solo después de dos intentos fallidos del script propio. Necesita Java 17 o superior (Java 24 instalado) |
| ¿Puede el agente reasignar pines libres del micro? | Sí, avisando y actualizando `netlist.csv` y `DECISIONES.md` |
| Ángulos permitidos | 45° y 90° |
| Observación | Pulsadores 6x6: conexión en diagonal. El pad 1 (arriba a la izquierda, origen de la huella) va a la señal, el pad 2 (abajo a la derecha) a GND, y las otras dos patas no se conectan. Así el botón funciona con cualquier fabricante, sea cual sea la pareja de patas unida por dentro. Para lograrlo el agente renumera los pads de la huella estándar (arriba-izquierda 1, abajo-derecha 2, arriba-derecha 3, abajo-izquierda 4) y marca los pads 3 y 4 como sin conexión |

## 9. Serigrafía y marcas

- `F.SilkS`: nombre de cada botón (UP, DOWN, LEFT, RIGHT, A, B, X, Y, SELECT, HOME, START, LB, RB) junto a su pulsador, 1.0 mm de alto y 0.15 mm de trazo (1,2 / 0,18 donde caben). Referencias SW1… pueden ocultarse si estorban.
- `F.SilkS`: junto a JS1 y JS2 el texto "L-STICK" y "R-STICK" y, junto a cada uno de los 5 pines, GND, 3V3, X, Y, SW. Junto a DS1: GND, VCC, SCL, SDA.
- `F.SilkS`: junto a JA1 el contorno del módulo con el texto "MODULO ADS1115" y, junto a cada uno de los 10 pines, VDD, GND, SCL, SDA, ADDR, ALRT, A0, A1, A2, A3.
- `F.SilkS`: marca de pin 1 en JS1, JS2, JA1 y DS1.
- `B.SilkS`: contorno del módulo U1 y, fuera de él, el nombre de cada uno de sus 40 pines (espejados, se leen mirando la placa desde abajo). Marca de pin 1 de U1.
- `F.SilkS`: `MANDO PRO v1.0-THT 2026`, bandera de Chile con "Made in Chile by Chileans" (ver DECISIONES.md).
- `B.SilkS`: `JLCJLCJLCJLC` (para el número de pedido de JLCPCB).

## 10. Entregables que espero del agente

- [ ] Proyecto KiCad completo (`.kicad_pro`, `.kicad_sch`, `.kicad_pcb`) en `MANDO_PRO_THT/` que abre sin errores en KiCad 10.0.6.
- [ ] ERC y DRC con 0 errores, con los mínimos DFM de la sección 7 escritos en el proyecto.
- [ ] `MANDO_PRO_THT/BOM.csv`, `MANDO_PRO_THT/netlist.csv`, `DECISIONES.md`, `README.md` del proyecto.
- [ ] Imágenes de verificación (`MANDO_PRO_THT/verificacion/`).
- [ ] Comprobación de que cada componente fijo cae en su coordenada de la sección 6, con tolerancia de 0,1 mm (tabla en `verificacion/`).
- [ ] DXF del contorno de la PCB (`Edge.Cuts`) y de las zonas de U1 y del enchufe USB, para cotejar con la tapa `TAP-01_tapa_RevG.dxf`.
- [ ] PDF a escala 1:1 de `F.SilkS` y `Edge.Cuts` (cara superior) y de `B.SilkS` (cara inferior), para la prueba de impresión con los componentes reales encima.
- [ ] Paquete de fabricación (`MANDO_PRO_THT/fabricacion/*.zip`) **solo cuando yo lo apruebe por escrito**.
- [ ] Scripts reproducibles en `scripts/` para generar esquemático y PCB.

## 11. Decisiones ya tomadas y preguntas abiertas

Decisiones que ya tomé y no quiero que el agente discuta:

- Placa de 2 capas, USB-C, firmware GP2040-CE (XInput), sin gatillos LT/RT; hombros solo LB y RB.
- **Todos los componentes de la placa son de agujero pasante** y se sueldan a mano. La RP2350-Plus va con cabezales soldados.
- La RP2350-Plus va en la cara inferior, horizontal, con el USB-C hacia +x, sobre la franja de la sección 6. Valentin fabrica un cable de extensión USB-C. **No hay conector USB en la PCB.**
- 4 ejes analógicos por un conversor externo por I²C, porque la RP2350-Plus solo saca 3 entradas analógicas a sus pines: GP29 no sale (se verificó en el esquema oficial). Los sticks se alimentan a 3V3.
- **Conversor: módulo ADS1115** (fácil de conseguir en Chile), enchufado a la placa en JA1. **Firmware: GP2040-CE compilado desde `main`**, que trae el add-on del ADS1115.
- Sticks: dos módulos KY-023 conectados a JS1 y JS2 con cables Dupont. No se dibuja huella de stick.
- Select, Home y Start redondos, juntos en el centro y a 10 mm entre sí. D-pad y ABXY con 10 mm entre vecinos. L3 y R3 se conservan.
- El tornillo H5 queda en la posición corregida (x = 15,5 en esta PCB).
- Las dimensiones de los componentes sin hoja de datos se miden con calibre, no se estiman.

Preguntas abiertas. **Bloquea** = el agente no puede cerrar el diseño sin la respuesta:

1. **Pantalla (resuelta salvo la corrección de la tapa).** Medido por Valentin `[M]`: módulo de 25,3 x 26,1 mm; agujeros de Ø 2,0 mm con 20,7 mm entre centros a lo largo del cabezal y 21,3 mm en el otro sentido; los agujeros están centrados (2,3 mm a los costados y 2,4 mm arriba y abajo); la base negra de cada pin mide 2,6 x 2,6 mm, pegada al borde, con el cabezal centrado (centro de los pines a 1,3 mm del borde; los agujeros de arriba quedan 1,1 mm más adentro que la fila de pines). Espesor de la placa ≈ 1,05 a 1,13 mm. **La tapa no coincide**: tiene los agujeros a 23,2 mm a lo largo del cabezal (2,5 mm de diferencia, cada agujero queda 1,25 mm desplazado) y 21 mm en el otro sentido (0,3 mm de diferencia, tolerable); su rectángulo de referencia de la pantalla (27,3 x 25,4 mm) tampoco es el del módulo. Hay que corregir en la tapa los agujeros superiores de la pantalla a x = 60 ± 10,35 e y = 9,1 (coordenadas de tapa; hoy están a y = 8,5, o sea 0,6 mm más arriba), y los inferiores se eliminan. Quedan sin medir, y no bloquean: cuánto sobresalen los pines por detrás del módulo y si los agujeros son metalizados.
2. **Pantalla, sujeción (APROBADA por Valentin el 2026-10-20).** Los 2 agujeros inferiores del módulo caerían dentro de U1 (en y = 28,9 de la PCB, y 30,4 en coordenadas de tapa), así que esta especificación no los hace ni en la PCB ni en la tapa. La pantalla queda sujeta por 2 separadores en los agujeros superiores y por los 4 pines soldados al cabezal. Cómo se sujeta la pantalla por debajo (postes de la carcasa o cinta) lo resuelve Valentin en la carcasa; la PCB no cambia.
3. **Pulsadores de hombro (resuelto en la PCB).** Valentin entregó todas las medidas (tabla de la sección 6), aclaró que los 6,86 mm son el espacio libre entre las patas de soporte y comprobó con el multímetro que esas patas no tienen continuidad con ninguna otra: se sueldan solo como anclaje mecánico. Queda una comprobación fuera de la PCB: que (22,0; 4,5) y (100,0; 4,5) sean el centro del grupo de patas, y que el bumper alcance la punta del émbolo (3,7 mm más allá del borde de la PCB).
4. **Pulsador 6x6 (resuelto).** Decidido por Valentin: se usa la huella estándar `SW_PUSH_6mm` de KiCad (componente genérico). Como las hojas de datos de distintos fabricantes no coinciden en qué patas se unen por dentro, la PCB conecta en diagonal y no necesita ninguna prueba con multímetro (sección 8). La altura del émbolo (9,5 mm supuesta) y el resto no afectan a la PCB, solo a las tapas de botón.
5. **RP2350-Plus.** No bloquea la PCB. La separación entre filas, el paso, el diámetro de los agujeros y el tamaño de la placa ya están confirmados con el modelo 3D oficial (sección 2), y el pinout con el esquema oficial. **Plástico de los cabezales `[S]`:** con el plástico estándar el micro cuelga ~2,5 mm más bajo (su USB-C baja unos 6,2 mm bajo la placa en vez de 3,66); sin plástico queda plano. Hay que decidirlo antes de rehacer la tapa. Cuando llegue la placa real: comparar la serigrafía impresa en ella con el diagrama de pines, y medir el espesor y la altura del conector USB-C (esto último es para la ventana de la tapa).
6. **Conversor analógico: módulo ADS1115 (definido).**
   - **Módulo.** Placa tipo CJMCU-ADS1115 (`datasheets/ads1115_modulo_publicacion.png`) con 10 pines en una sola fila: VDD, GND, SCL, SDA, ADDR, ALRT, A0, A1, A2, A3. Orden de pines confirmado con el módulo real `[M]` (2026-10-27). Falta confirmar que los pines están a 2,54 mm y, con multímetro, si trae pull-ups de I²C (R3 y R4 pueden omitirse si los trae).
   - **Firmware.** El add-on del ADS1115 existe en la rama `main` de GP2040-CE (`src/addons/i2canalog1115.cpp`), pero **no** en la última versión publicada (v0.7.12): hay que compilar `main` para Pico 2. La placa no lleva conversor de respaldo. Latencia: el add-on lee un eje cada 8 ms, así que cada eje se actualiza cada 32 ms; el hardware llega a 860 lecturas por segundo en total. Se puede acelerar recompilando (ver README).
7. **Módulos KY-023.** Comprobar al llegar que el orden de pines es GND, +5V, VRx, VRy, SW, que funcionan alimentados a 3,3 V y que el pin SW no tiene una resistencia a +5V. El módulo mide unos 34 x 26 mm `[S]` y su placa suma 1,6 mm de altura: Valentin debe comprobar contra el margen de 1,9 mm sobre el stick y diseñar cómo se fija a la carcasa (fuera del alcance de la PCB).
8. **Tapa y carcasa (fuera de la PCB, para que Valentin no lo olvide).** Falta: ventana pasante en la tapa para U1 (51 x 21 mm; sus componentes bajan hasta ~2,9 mm y su USB-C 3,66 mm, más que los 3 mm de la tapa); canal para el cable USB; abertura en la pared superior de la carcasa para el puerto USB-C; sujeción de los módulos KY-023; quitar los 2 agujeros inferiores de la pantalla; y corregir la pantalla en la tapa: sus agujeros superiores deben ir a 20,7 mm entre sí a lo largo del cabezal (no a 23,2 mm) y a y = 9,1 en coordenadas de tapa (no a 8,5), ver 11.1. Todo con coordenadas en `CAMBIOS_TAPA_Y_CARCASA.md`.
9. **Flasheo del firmware.** Con U1 bajo la PCB queda inaccesible su botón BOOT. El firmware inicial debe cargarse **antes de soldar U1**, y después se actualiza desde la web de GP2040-CE o con la combinación de botones.

## 12. Restricciones adicionales para el agente

- No cambiar las posiciones de la sección 6 salvo las marcadas "libres". Si algo choca, avisar y mostrar las dos lecturas.
- Todos los componentes deben ser de agujero pasante.
- No descargar nada de internet salvo de las fuentes de la sección 0, y avisar antes de cada descarga.
- Preguntar antes de modificar cualquier huella de la librería oficial. Excepciones ya autorizadas: renumeración de los 4 pads de `SW_PUSH_6mm` para la conexión en diagonal; pad de 1,8 mm en los cabezales y la pantalla; huellas a medida del micro, del módulo ADS1115 y del pulsador de hombro.
- No inventar medidas, pinouts ni huellas: si falta un dato, preguntar (ver sección 11).
- Los scripts que generen el esquemático y el PCB deben poder ejecutarse de nuevo y dar el mismo resultado.
- Marcar siempre en `DECISIONES.md` qué dato es medido, cuál oficial y cuál supuesto, con la misma leyenda `[M]` `[D]` `[S]` `[P]` de esta especificación.
