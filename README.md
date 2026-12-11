# Mando Pro — gamepad USB-C de alto desempeño para PC

IND 474 · Diseño y Desarrollo de Dispositivos Interactivos · Categoría Videojuegos
Equipo: Valentin · Antonio · Cristian · Goran · Entrega: diciembre 2026

Mando de PC con PCB propia, microcontrolador RP2350, dos sticks analógicos, 15 botones y una pantalla OLED con un menú para ajustar el mando **sin instalar programas en el PC**. Firmware GP2040-CE (código abierto, MIT) con cambios propios. Carcasa impresa en PLA.

> **Proyecto final** de **IND 474 · Diseño y Desarrollo de Dispositivos Interactivos** (categoría Videojuegos). Este repositorio reúne la entrega completa: diseño de la electrónica (PCB en KiCad), firmware, CAD de la carcasa y documentación de decisiones.

### Características
- **USB-C plug-and-play**: Windows lo reconoce como control Xbox (XInput) sin drivers.
- **Pantalla OLED con menú en el propio mando**: zona muerta, curva de los sticks, rotación, calibración del centro y frecuencia de lectura — todo ajustable sin aplicaciones en el PC.
- **15 entradas** (13 botones + L3/R3) y **2 sticks analógicos** de 4 ejes leídos por un conversor externo ADS1115.
- **Lectura de sticks configurable** en 32 / 20 / 12 ms por eje.
- Diseño **abierto y reproducible**: Gerbers listos para JLCPCB y archivos STL/3MF para imprimir la carcasa en PLA.

**Render (Fusion 360):**

![Render tres cuartos](cad/render/01_tres_cuartos.png)

**Prototipo real:**

| Vista superior | Frente: bumpers LB/RB y salida USB-C | Mangos |
| :-: | :-: | :-: |
| ![Vista superior](docs/fotos/01_vista_superior.jpg) | ![Frente](docs/fotos/02_frente_bumpers_y_usb.jpg) | ![Mangos](docs/fotos/03_vista_superior_mangos.jpg) |

> **Video funcionando:** [`firmware/video/MandoPro_funcionando.mp4`](firmware/video/MandoPro_funcionando.mp4) (19 s: Windows lo reconoce como control Xbox y la pantalla muestra el menú)

---

## 1. Perfil de usuario

| | |
| :-- | :-- |
| **Quién** | Jugador competitivo de PC (shooters y juegos de pelea) que ya usa un mando dedicado |
| **Qué busca** | Precisión y ventaja competitiva: entrada sin retardo perceptible y ajustes finos de sticks y botones |
| **Dolor actual** | Para ver o cambiar el estado del mando (zona muerta, curva, modo) depende de aplicaciones externas en el PC |
| **Qué le damos** | Pantalla integrada con menú, lectura de sticks configurable, cuerpo redondeado para sesiones largas |

Cómo se evaluó la experiencia (solo a nivel de concepto): [`experiencia/`](experiencia/).

## 2. Requisitos

| ID | Requisito | Cómo se verifica | Estado |
| :-- | :-- | :-- | :-- |
| R1 | 13 botones digitales + L3/R3 (15 entradas), cada uno en su pin | Prueba botón por botón con `firmware/herramientas/probar_vivo.py` | ✔ Cumple (15/15 en el mando armado) |
| R2 | 2 sticks analógicos con lectura de 4 ejes | Mover cada eje de punta a punta en `probar_vivo.py` | ✔ Cumple (por ADS1115, dirección 0x48) |
| R3 | USB-C, reconocido por Windows como mando Xbox (XInput) sin drivers | Enchufar y abrir la prueba de mandos de Windows | ✔ Cumple |
| R4 | Ver y cambiar ajustes del mando en el propio mando, sin apps | Menú en pantalla (Select + Start) | ◐ Parcial: ajustes de sticks hechos; reasignar botones y perfiles pendientes |
| R5 | La pantalla y el menú no retrasan los botones | Pantalla en el núcleo 1; botones y USB en el núcleo 0 (arquitectura de GP2040-CE) | ✔ Por diseño (no medido con instrumento) |
| R6 | Lectura de sticks más rápida que la de fábrica (32 ms por eje) | Opción del menú: 32 / 20 / 12 ms por eje | ✔ Cumple (12 ms) |
| R7 | Forma de mano: cómodo en sesiones largas, alcance de pulgares a sticks y botones | Estudio de referencias y medidas de manos publicadas | ◐ Solo evaluado como concepto: no hubo pruebas con personas jugando |
| R8 | Fabricable por el equipo: PCB 2 capas sin ensamblaje, componentes con patitas, carcasa PLA en cama de 225 mm | Pedido a JLCPCB, soldado a mano, impresión | ✔ Cumple |

Requisitos de la PCB al detalle: [`hardware/ESPECIFICACION_PCB.md`](hardware/ESPECIFICACION_PCB.md).

## 3. Pinout

Micro: Waveshare **RP2350-Plus** (RP2350A, 3,3 V, misma numeración que Raspberry Pi Pico 2), en la cara inferior de la PCB, enchufado en cabezales hembra. Archivo de pines del firmware: [`firmware/MandoPro/BoardConfig.h`](firmware/MandoPro/BoardConfig.h).

| GPIO | Función | GPIO | Función |
| :-- | :-- | :-- | :-- |
| GP0 | A | GP11 | Derecha |
| GP1 | X | GP12 | Abajo |
| GP2 | B | GP13 | Arriba |
| GP3 | Y | GP14 | Izquierda |
| GP4 | R3 (pulsador stick derecho) | GP15 | L3 (pulsador stick izquierdo) |
| GP5 | Start | GP16 | LB |
| GP8 | Home | GP28 | RB |
| GP10 | Select | GP9 | ALRT del ADS1115 (cableado, sin uso) |
| GP20 / GP21 | I2C0 SDA / SCL → pantalla OLED SSD1306 | GP6 / GP7 | I2C1 SDA / SCL → ADS1115 (0x48) |

- Botones: cada uno entre su GPIO y GND (pull-up interno).
- ADS1115: A0/A1 = stick izquierdo X/Y, A2/A3 = stick derecho X/Y. Sticks KY-023 alimentados a 3,3 V.
- Pull-ups de 4,7 kΩ en ambos buses I²C (R1–R4).
- Red por red: [`hardware/kicad/netlist.csv`](hardware/kicad/netlist.csv).

## 4. Bring-up (primera puesta en marcha)

Procedimiento completo, mediciones y fallas encontradas: [`hardware/bringup/BRINGUP.md`](hardware/bringup/BRINGUP.md). Resumen:

1. **Sin alimentar:** revisión con lupa; continuidad 3V3–GND, VDD–GND del ADS1115 y RUN–GND del micro (ninguna debe estar en corto).
2. **Micro suelto:** cargar el firmware y probar los 15 GPIO antes de enchufarlo a la placa.
3. **Al enchufar:** 3,3 V entre el pin 36 y GND; Windows lo reconoce como mando.
4. **Botones**, luego **sticks** (el conversor debe responder en 0x48), luego **pantalla**.

## 5. Montaje

Guía con fotos de referencia y orden de soldadura: [`hardware/bringup/BRINGUP.md`](hardware/bringup/BRINGUP.md) §1. Orden del producto completo:

1. **PCB:** resistencias → pulsadores, cabezales JS1/JS2, ADS1115 → cabezales hembra del micro. Recortar patas a ≤ 1 mm bajo la placa.
2. **Imprimir** las 5 placas de impresión de [`cad/impresion_3mf/`](cad/impresion_3mf/) (orientación, soportes y colores ya puestos; ver su `LEEME.txt`). Antes, imprimir la [probeta de holguras](cad/probeta/).
3. **TAPA boca abajo:** colocar los 11 botones y los 2 bumpers; atornillar la pantalla (M2 × 3) y los dos KY-023 (M3 por los 4 postes de cada stick).
4. **Bajar la PCB** sobre la TAPA: los pines de la pantalla entran en su cabezal; conectar los sticks con cables Dupont a JS1/JS2.
5. **Enchufar el micro** en sus cabezales hembra y conectar el extensor USB-C; enrollar el cable bajo la cruceta y fijar la hembra de panel bajo LB.
6. **Cerrar** con BASE_SUPERIOR + BASE_INFERIOR; tornillos M2,5 ocultos por abajo.

## 6. Carga del firmware

Detalle, compilación y recuperación: [`firmware/README.md`](firmware/README.md).

1. Poner el mando en **modo de carga**: desde el configurador web (`http://192.168.7.1`, entrar manteniendo **Start** al enchufar) → reiniciar en modo carga; o mantener **Select + X + Y** ~4 s con el mando funcionando.
2. Aparece una unidad llamada `RP2350`: copiar [`firmware/GP2040-CE_MandoPro.uf2`](firmware/GP2040-CE_MandoPro.uf2).
3. El mando se reinicia solo. Al enchufar con **B** apretado queda en modo Xbox (XInput).
4. Menú en pantalla: **Select + Start** abre y cierra; sticks o cruceta navegan, **R3/A** elige, **Home/B** vuelve.

## 7. Qué hay en el repositorio

| Carpeta | Contenido |
| :-- | :-- |
| [`DECISIONES.md`](DECISIONES.md) | Cada decisión con el requisito que la pide y la evidencia que la respalda |
| [`hardware/`](hardware/) | Proyecto KiCad del paquete de producción, Gerbers, BOM con MPN, `CAMBIOS.md`, bring-up con mediciones |
| [`firmware/`](firmware/) | Archivo de pines, cambios sobre GP2040-CE, `.uf2` listo, cómo compilar y cargar, herramientas de prueba |
| [`cad/`](cad/) | STEP de la PCB, STL por pieza, archivos de impresión, probeta de holguras, ficha CMF |
| [`experiencia/`](experiencia/) | Evaluación de concepto de la experiencia, cambios antes/después y qué faltaría probar |
| [`docs/`](docs/) | Presentación en PDF |

## 8. Estado honesto y limitaciones

- En reposo, LB/RB aparecieron apretados un 1–3 % del tiempo en una prueba; no se reprodujo ni se explicó.
- La experiencia de uso se evaluó solo como concepto: no se hicieron pruebas con personas jugando con el mando.
- Menú: falta la etapa 2 (reasignar botones, turbo) y 3 (perfiles, modo, pantalla).
