# DECISIONES.md — Supuestos y decisiones (MANDO_PRO_THT)

Formato: fecha · qué se decidió · por qué · qué pasa si está mal.
Leyenda de origen: `[M]` medido o confirmado por Valentin · `[D]` documento oficial en `datasheets/` · `[S]` supuesto · `[P]` propuesto, pendiente de aprobar.

El proyecto es **solo `MANDO_PRO_THT/`**: una placa donde todo se suelda con patitas (agujero pasante). Cualquier diseño anterior se eliminó el 2026-10-27 (ver la última sección).

## Fase previa (2026-10-19 y 2026-10-20): decisiones tomadas con Valentin antes de abrir KiCad

### Decisiones firmes (no se discuten sin avisar)

1. **Micro en la cara inferior, horizontal, USB-C hacia +x.** Por qué: con los sticks, botones y tornillos donde están, el único hueco de 51 x 21 mm en la cara inferior es una franja a la altura de la pantalla (x de 29,0 a 80,0 en la PCB). En vertical no cabe en ninguna posición sin mover botones y la pantalla. Si está mal: hay que rediseñar la distribución de la cara inferior y la tapa. *(Desde 2026-10-23 el micro va con cabezales de 40 pines soldados; la posición es la misma. Ver "Decisiones de Valentin del 2026-10-23".)*
2. **El USB sale por un cable de extensión USB-C que fabrica Valentin; la PCB no lleva conector USB.** Por qué: la RP2350-Plus no saca D+/D− a sus pines, solo a 2 puntos de prueba diminutos (`[D]` esquema); poner un conector en la PCB exige soldar hilos finos a esos puntos. Si está mal: se añade un conector USB-C a la PCB (hay huellas en KiCad); implica cablear los 2 puntos de prueba.
3. **Select, Home y Start se quedan al centro** (fila a 10 mm entre sí). Se evaluó moverlos a una columna a la derecha de la pantalla para poder poner el micro en vertical y se descartó al volver al micro horizontal.
4. **4 ejes analógicos por un conversor externo por I²C.** Por qué: según el esquema oficial de Waveshare, GP29 no sale a los pines de la RP2350-Plus (lo usa la propia placa para medir la batería); solo hay GP26, GP27 y GP28 `[D]`. Dos sticks necesitan 4 entradas. La propuesta del ramo decía "4 canales ADC" y eso es cierto del chip, no de la placa.
   - **Decisión: módulo ADS1115** (placa tipo CJMCU-ADS1115, 10 pines en una sola fila: VDD, GND, SCL, SDA, ADDR, ALRT, A0–A3). Se eligió porque el ADS1115 es fácil y barato en Chile. Desde 2026-10-23 el módulo se **enchufa a la placa** en JA1 (ya no va por cables).
   - **Descartados:** ADS1220 (SPI, GP2040-CE no lo soporta); ADS1256 (GP2040-CE lo marca "beta temprana, sin ejemplos" y el módulo mide 60 mm de ancho: no cabe); cambiar de placa a una que saque las 4 entradas (RP2350-Zero, Adafruit Feather RP2350): obligaría a reemplazar la RP2350-Plus ya encargada.
   - **Latencia `[D]`:** los sticks no se actualizarán en menos de 1 ms; con el firmware actual, cada eje se refresca cada 32 ms (ver auditoría de firmware). Los botones no cambian. Corregir el texto de la propuesta del ramo.
5. **Sticks: módulos KY-023 conectados con cables Dupont a conectores de 5 pines (JS1, JS2). No se dibuja huella de stick.** Por qué: los sticks genéricos tipo PS3/Xbox 360 no tienen huella ni medidas publicadas; el paso entre patas varía según el fabricante; las piezas no estaban en mano y había que fabricar. Se descartó el ALPS RKJXV1224005 (sí tiene plano completo, 17,8 x 21,3 x 11,2 mm) porque el fabricante lo marca "no recomendado para diseños nuevos" y obligaba a rediseñar tapa y carcasa. Los módulos KY-023 se alimentan a 3V3 `[S]` (el módulo dice +5V: confirmar al llegar). Si está mal: el módulo no calza en la carcasa (placa de ~34 x 26 mm `[S]` y +1,6 mm de altura): habría que fijarlo distinto.
6. **Pantalla: módulo definitivo = el de la foto con calibre (2026-10-20), no el del plano de 27,4 x 27,7 mm.** Medido por Valentin `[M]`: 25,3 x 26,1 mm; agujeros Ø 2,0 mm; 20,7 mm entre centros a lo largo del cabezal y 21,3 mm en el otro sentido.
   - **Hallazgo: la tapa no coincide con este módulo.** Sus agujeros están a 23,2 mm a lo largo del cabezal (el módulo pide 20,7: 2,5 mm de diferencia) y a 21 mm en el otro sentido (el módulo pide 21,3: tolerable). Su rectángulo de referencia (27,3 x 25,4) tampoco es el del módulo. Hay que corregir la tapa (spec 11.1): agujeros superiores a x = 60 ± 10,35 e y = 9,1 (coordenadas de tapa; hoy y = 8,5).
   - Los 2 agujeros inferiores no se hacen (caerían dentro del micro, en y = 28,9 de la PCB): **aprobado por Valentin (2026-10-20)**. Si está mal: hay que mover el micro o sujetar la pantalla de otra forma.
   - Pines: base negra de 2,6 x 2,6 mm por pin, pegada al borde, centrados horizontalmente `[M]` → el centro de los pines está a 1,3 mm del borde. Agujeros centrados en la placa `[M]` (varilla de 2 mm: 3,4 mm del borde al lado lejano, o sea 2,4 mm al centro; 2,3 mm a los costados).
   - El plano anterior y las fotos del módulo anterior están en `archivo/`.
7. **Pulsadores de hombro (LB/RB): huella a medida** (no hay en KiCad uno que coincida). Medidas completas de Valentin `[M]` (2026-10-20): cuerpo 7,4 x 6,5 x 7,0 mm; émbolo Ø 3,25 con el centro a 3,0 mm de altura y 5,44 mm de sobresaliente; patas de señal de 0,6 x 0,3 mm a 4,4 mm entre centros, a 4 mm de la cara frontal; patas de soporte de 1,0 mm de ancho con 6,86 mm de espacio libre entre ellas (centros a ±3,93 mm) y a 2,4 mm de la fila de señal, sin conexión eléctrica; patas de 4,13 mm bajo el cuerpo (hay que recortarlas a ≈ 2,6 mm). Con el origen en (22,0; 4,5) la punta del émbolo queda 3,7 mm fuera de la PCB: confirmar con la carcasa.
8. **Pulsadores 6x6: `Button_Switch_THT:SW_PUSH_6mm`**, huella estándar de KiCad 10.0.6; decisión de Valentin: es un componente genérico y no se mide. Su origen está en el pin 1, no en el centro: la especificación da ambos. Los fabricantes no coinciden en qué patas se unen por dentro (lado de 6,5 mm o de 4,5 mm), así que la PCB conecta en diagonal (señal arriba-izquierda, GND abajo-derecha, las otras dos patas sin red) y no hace falta ninguna prueba con multímetro; para eso se renumeran los pads de la huella estándar (autorizado).
9. **Coordenadas.** Origen de la PCB = esquina de la PCB = esquina de la tapa + (1,5; 1,5). El DXF de la tapa tiene el eje y invertido (verificado): y de la tapa = 60 − y del DXF.
10. **JS1, JS2 y JA1 se ubican dentro de los rebajes que la tapa ya tiene bajo los sticks**, para no tocar la tapa.
11. **Flashear el firmware antes de soldar el micro.** Con la RP2350-Plus bajo la PCB queda tapado su botón BOOT.
12. **Fabricación.** JLCPCB, 2 capas, mínimo 5 placas, unas 2 semanas. No pedir hasta tener: prueba de impresión 1:1 con los componentes que tenga encima (confirma también la pantalla) y tapa corregida en los agujeros de la pantalla. **Valentin pedirá la PCB antes de que llegue la RP2350-Plus** (riesgo aceptado: su geometría sale del modelo 3D oficial).

### Hallazgos verificados (para no repetir la investigación)

- **RP2350-Plus** (`datasheets/RP2350_Plus_esquema_Waveshare.pdf` y `RP2350_Plus_STEP_Waveshare.zip`): su cabezal tiene GP0–GP22 y GP26–GP28 (26 GPIO); GP23, GP24, GP25 y GP29 son internos y no salen. Mismo orden de pines que la Pico. **Del modelo 3D (2026-10-20):** 20 agujeros por fila, Ø 1,0 mm, paso 2,54 mm, filas a x = 1,61 y x = 19,39 mm, es decir **17,78 mm entre filas**; el primer agujero a 1,37 mm del extremo; placa de 21,0 x 51,0 mm. El grosor y la altura del USB siguen sin leerse en el módulo real (no importan para la PCB).
- **GP2040-CE** (`gp2040-ce.info`): analógico interno solo en GP26–GP29; con la Pico, 3 pines = 1 stick. El soporte del ADS1115 está en la rama `main` pero no en la última versión publicada (ver auditoría de firmware).
- **Biblioteca de KiCad 10.0.6:** existen `Button_Switch_THT:SW_PUSH_6mm` (y variantes de altura), `Connector_PinHeader_2.54mm:PinHeader_1x04/1x05/1x10_P2.54mm_Vertical`, `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal`, `MountingHole:MountingHole_2.7mm_M2.5` y `MountingHole_2.2mm_M2`, varios conectores USB-C. **No existen:** símbolo de la RP2350-Plus / Pico (hay que dibujarlo), huella de stick PS3/Xbox 360, huella de la RP2350-Plus exacta ni del módulo ADS1115 (ambas se hicieron a medida).
- **DXF de la tapa verificado** contra el briefing: tornillos, agujeros de la pantalla y centros de stick coinciden (con y invertida). Rebajes: stick izquierdo x 5–31, y 11,25–32,75 (tapa); stick derecho fusionado con ABXY y botones centrales; hombros 11 x 8 mm; ranura de la pantalla 11 x 3,4 mm en x 54,5–65,5, y 6,3–9,7.
- **Cálculo de ubicación del micro** (`[S]`, rebajes y patas supuestos): horizontal cabe solo en una franja con borde izquierdo en x ≈ 30–44 (tapa); vertical no cabe en ninguna posición con la distribución actual (choca con botones centrales, separadores de la pantalla y su ranura).

### Pendientes que el agente no debe inventar

Todo lo que está en `ESPECIFICACION.md` sección 11. Resumen: corregir los agujeros de la pantalla en la tapa (23,2 → 20,7 mm en x; y de 8,5 a 9,1); medidas de la RP2350-Plus real (grosor y altura del USB, solo para la tapa); firmware compilado desde `main`; ventana, canal y abertura en tapa y carcasa.

## Fase 0 (2026-10-20): entorno y revisión

- Entorno verificado: `kicad-cli` 10.0.6; `pcbnew` del Python de KiCad 10.0.6; `verificar.py --help` arranca; Java 24.0.1.
- Huellas y símbolos oficiales confirmados en la biblioteca instalada: `Button_Switch_THT:SW_PUSH_6mm` (pads 1 y 2 duplicados; se renumeran según la especificación), `PinHeader_1x04/1x05/1x10_P2.54mm_Vertical`, `MountingHole_2.7mm_M2.5` y `_2.2mm_M2`. Símbolos: `Switch:SW_Push`, `Connector_Generic:Conn_01x04/05/10`, `Mechanical:MountingHole`. **No existen:** símbolo de la RP2350-Plus / Pico (hay que dibujarlo), huella del pulsador de hombro.
- Otros márgenes justos calculados: H5 a 0,31 mm de un pad de SW3; cuerpo de SW12 a 0,83 mm del borde curvo de la PCB.

## Fases 1 a 4 (2026-10-20): ejecutadas de corrido con autorización de Valentin

Valentin dio "total autonomía": "quiero el archivo listo para pedir; realiza todas las fases y pregúntame solo lo que no puedas resolver". Esa respuesta cuenta como la aprobación escrita para generar los archivos de fabricación (Fase 4). El pedido en sí sigue sujeto a su confirmación tras la prueba de impresión 1:1.

### Cambios respecto a la especificación (propuestos por el agente `[P]`, autorizados en bloque)

1. **U1 bajado a y = 10,5–31,5** (la especificación decía 8,75–29,75). Se bajó para repartir el margen entre los agujeros de la pantalla y los pads de SW1: 1,0 mm hasta el agujero de la pantalla y 1,36 mm hasta el pad de SW1. **Consecuencia para la tapa:** ventana pasante (no bolsillo: ver `CAMBIOS_TAPA_Y_CARCASA.md`) para el micro en x 29–80, y 10,5–31,5 de la PCB y zona del enchufe USB en x 80–92, y 16–26. Se dibujan en `MANDO_PRO_THT/fabricacion/contorno_y_zonas.dxf`, que ya viene en coordenadas de la tapa (origen en su esquina inferior izquierda, y hacia arriba): se superpone directo sobre `TAP-01_tapa_RevG.dxf`.
2. **JS2 movido** a pin 1 = (88,9; 47,5), pines hacia +x (la especificación proponía (80; 47); estaba marcado como libre). Sigue dentro del rebaje del stick derecho (x 88,05–99,91; y 46,65–48,35). Por qué: así sus salidas X/Y quedan justo bajo A2/A3 de JA1 y se evitan cruces.
3. **Pulsador 6x6** (`MANDO_PRO_THT:SW_PUSH_6mm_Diagonal`): además del renumerado autorizado, el patio se ajustó a pads + 0,25 mm. El oficial se solapaba con los vecinos a 10 mm (D-pad y rombo ABXY), aunque los cuerpos no se tocan.
4. **Serigrafía:** nombres de botones y conectores a 1,2 mm de alto con trazo de 0,18 mm; nombres de pines a 1,0 / 0,15 mm, porque no caben más grandes.
5. **Regla `min_resolved_spokes` = 1** (antes 2). Con 2, el DRC marcaba alivios térmicos incompletos en pads GND donde pasan pistas cerca; esos pads quedan unidos al plano por la otra cara.
6. **Nombre de la red de 3,3 V:** `+3V3` (el símbolo oficial de KiCad). Es la red "3V3" de la especificación.

### Asignación de pines para GP2040-CE `[P]` (configurar en la web de GP2040-CE)

| GPIO | Función | GPIO | Función |
| :--- | :--- | :--- | :--- |
| GP0 | A | GP11 | Derecha |
| GP1 | X | GP12 | Abajo |
| GP2 | B | GP13 | Arriba |
| GP3 | Y | GP14 | Izquierda |
| GP4 | R3 | GP15 | L3 |
| GP5 | Start | GP16 | LB |
| GP6 | I²C1 SDA (conversor) | GP20 | I²C0 SDA (pantalla) |
| GP7 | I²C1 SCL (conversor) | GP21 | I²C0 SCL (pantalla) |
| GP8 | Home | GP28 | RB |
| GP9 | "dato listo" del conversor (ALRT) | — | — |
| GP10 | Select | — | — |

- GP17, GP18, GP19, GP22, GP26 y GP27 quedan libres.
- Criterio: cada botón usa el pin del micro más cercano a él, ordenados para que las pistas no se crucen.
- Los botones van a GND y usan el pull-up interno.

### Ruteo y planos

- **Método:** router propio A* en 2 capas con negociación de congestión (algoritmo PathFinder: `scripts/rutear.py` y `scripts/rutear_negociado.py`). Freerouting no hizo falta (tampoco está instalado).
- **Resultado (versión actual, 2026-10-23):** 1008 mm de pistas y 50 vías, con el ruteo completo al primer intento. Vías: 14 de ruteo y 36 de unión de tierra entre las dos caras.
- **Cara inferior (B.Cu):** plano de GND. Se prohibió rutear por B.Cu bajo U1 y en la zona del enchufe USB.
- **Cara superior (F.Cu):** las señales, con relleno de GND en los huecos. Pistas de 0,2 mm para señales y 0,4 mm para 3V3.
- **Zonas sin cobre:** círculos de Ø 6,5 mm en ambas caras alrededor de los 6 tornillos. Sin pistas en un círculo de Ø 4 mm en la cara superior alrededor de los 2 separadores de la pantalla.
- **Comprobación automática de tierra:** el generador pasa el DRC y, si algún pad GND queda aislado en una isla del relleno, lo une al plano con una pista.
- **Alivios térmicos** en los pads de agujero pasante (soldadura a mano) en las dos caras.

### Alivios del USB-C bajo el micro

Huella a medida de U1 con 4 agujeros sin cobre de Ø 1,3 mm para las patas del USB-C y 2 de Ø 0,8 mm para sus pivotes `[D]`, datos leídos del STEP oficial:
- Las patas están a ±4,32 mm del eje largo, a 1,29 y 5,55 mm del extremo del USB; los pivotes a ±2,89 mm y 4,99 mm.
- Bajan 0,91 mm desde la cara de componentes del módulo. El STEP dibuja la placa de solo 0,41 mm (dato dudoso), así que podrían asomar hasta 0,5 mm más la soldadura: por eso los alivios.
- Con esos diámetros la pared mínima entre agujeros es de unos 0,49 mm, que el taladro de JLCPCB no rompe.

### Riesgos que quedan (no bloquean el archivo, sí el pedido si salen mal en la prueba 1:1)

1. **Altura de los conectores bajo los sticks `[S]`.** JS1 y JS2 están dentro de los rebajes de los sticks, es decir, debajo de donde irán los módulos KY-023. Un cabezal vertical con su conector Dupont mide unos 14–15 mm de alto. Si un módulo KY-023 queda encima, chocan. Alternativas: cabezales de ángulo recto (misma huella) o soldar los cables directo en los agujeros.
2. **Micro no recibido.** La posición de pines y de las patas del USB sale del modelo 3D oficial. Al llegar, compararlo contra la prueba 1:1 de la cara inferior.
3. **Tornillos de la pantalla.** Pasan cerca de los pines del micro por la cara inferior. Usar tornillos que entren desde abajo por la tapa, sin tuerca ni arandela metálica entre la tapa y la PCB, o tornillos de nylon.

### Pulsadores de hombro por cualquiera de las dos caras (pedido de Valentin, 2026-10-20)

- **Huella:** la de `SW_Hombro_AnguloRecto` tiene sus 4 agujeros simétricos respecto del eje del émbolo. Por eso el mismo pulsador puede soldarse por la cara superior (como está) o por la inferior, dado vuelta, con el émbolo también hacia el borde superior del mando.
- **Sin cambios en el cobre.** Los 2 contactos de señal no tienen polaridad.
- **Serigrafía:** se agregó el contorno del cuerpo, el patio y los textos LB/RB en la cara inferior.
- **Si se montan por abajo:**
  - El centro del émbolo queda 3,0 mm bajo la cara inferior, 4,6 mm más abajo que en la opción superior.
  - El cuerpo de 7 mm necesita un hueco pasante en la tapa: hoy solo hay un rebaje de 1,5 mm.
  - Las soldaduras quedan por la cara superior, sin nada alto cerca.
- **Supuesto `[S]`:** el émbolo está centrado entre las 2 patas de señal (la especificación lo marca como supuesto). Comprobarlo con el pulsador real antes de elegir la cara.

### Pull-ups de la pantalla

**R1 y R2 (4,7 kΩ, pull-ups de SDA/SCL de la pantalla) se sueldan siempre.** Que el módulo OLED traiga las suyas era un supuesto `[S]`; si no las trae, la pantalla no funciona. En paralelo con las del módulo quedan ~2,35 kΩ, que el SSD1306 tolera.

### Auditoría de ensamblaje y compras (2026-10-20), con verificación del agente

- **Firmware `[D]`, verificado en GitHub (rama main de OpenStickCommunity/GP2040-CE, 2026-10-20): el add-on del ADS1115 existe** (`src/addons/i2canalog1115.cpp`, `lib/ADS1115/`); la tarea de "modificar GP2040-CE" ya no es necesaria.
  - Dirección 0x48, 400 kHz, canales A0–A3 asignables a LX, LY, RX, RY (por defecto 0, 1, 2, 3).
  - Ganancia 1 (±4,096 V) con un factor de corrección para sticks a 3,3 V: el chip no se satura.
  - Zonas muertas por canal y por stick; sin calibración automática (marcada pendiente en el código).
  - La señal ALERT/RDY no se usa en el código (`TODO`): el cable a GP9 es inofensivo, solo reservado.
- **Latencia `[D]`:** el add-on lee un eje cada 8 ms (`uIntervalMS = 8`), así que cada eje se actualiza unas 30 veces por segundo. El hardware llega a 860 lecturas por segundo en total. Si se nota lento, hay que recompilar bajando ese intervalo; no hay que cambiar la placa. Quedó anotado en el README.
- **Mejoras al README (verificadas):** el micro se suelda **al final** del montaje; método para alinear y fijar el micro (prueba 1:1); plan de puesta en marcha y pruebas; advertencia del orden de pines de la pantalla (algunos módulos traen VCC y GND al revés y se queman `[S]`).
- "Funciona con cualquier fabricante sin probar" para los pulsadores 6x6 no es exagerado (la diagonal une siempre un contacto de cada par `[D]`). "Recortar patas a ~2,6 mm" es consistente con "asomar 1 mm" (placa 1,6 mm + 1 mm); se mide desde el cuerpo del componente.
- **Pendiente `[S]`:** si hay vía de recuperación (modo de carga) con el botón BOOT del micro tapado. GP2040-CE permite reiniciar al cargador desde su configurador web o con una combinación de botones; probarlo con el micro suelto, antes de soldarlo.

### Auditoría eléctrica (2026-10-20), hallazgos verificados y corregidos por el agente

Resultado: ningún bloqueante. Lo revisado y correcto: los 40 pines del micro (símbolo, huella y esquema de Waveshare), la netlist contra la placa (0 diferencias), los pares de I²C (GP6/GP7 en I2C1, GP20/GP21 en I2C0), los pines prohibidos, el pull-up interno de los botones en el firmware (`gp2040.cpp`), la diagonal de los pulsadores 6x6, la dirección 0x48 del ADS1115, y la alimentación (el regulador del micro entrega hasta 2 A frente a ~50–70 mA estimados `[S]`).

- Se agregó al README verificar el orden de pines de los KY-023 antes de armar, y no usar GP9 en el firmware (reservado a la señal del conversor).
- *Verificado, sin riesgo:* ALERT sin pull-up externo es seguro (salida en alta impedancia por defecto, y el firmware no la usa).
- *Pendiente de medir `[S]`:* que las 2 patas de señal de los pulsadores de hombro sean los contactos del interruptor y que las de soporte no tengan continuidad (Valentin ya lo midió, según la especificación 11.3); revisar la cara del micro cuando llegue por si hay puntos de prueba al descubierto.
- *Opcional, no incluido:* un condensador de reserva de ~10 µF junto a los cabezales de stick y pantalla.

### Auditoría de placa y fabricación (2026-10-20), hallazgos verificados y corregidos por el agente

Resultado: ningún bloqueante. Confirmado por 4 vías independientes (huella, Gerber de B.Cu, giro 3D y geometría del STEP) la orientación del pin 1 de U1: en el extremo del USB y en la fila inferior. Revisado y correcto: contorno cerrado de 122 x 57 con esquinas R20, 1,6 mm y 2 capas en el job, cobre a borde ≥ 0,3 mm.

Correcciones hechas:
1. **Anillo de los cabezales bajo el mínimo del proyecto `[D]` (medido con el DRC):** pad 1,7 / taladro 1,0 dejaba 0,35 mm; la especificación pide ≥ 0,40 mm para soldar a mano. Los cabezales pasan a copias propias de la huella oficial con pad de 1,8 mm (`PinHeader_1x05_P2.54mm_Vertical_Pad1.8`) y los 4 pads de la pantalla también. Ahora el anillo mínimo de toda la placa es 0,40 mm.
2. **Serigrafía por debajo del mínimo de JLCPCB:** trazos de 0,12 mm (contornos de huellas) subidos a 0,15 mm.
3. **PDF de prueba 1:1:** ahora son una hoja A4 con la placa centrada, solo contorno, pads y serigrafía, y una regla de 100 mm para comprobar la escala.
4. **Número de pedido de JLCPCB:** se agregó el texto `JLCJLCJLCJLC` en la cara inferior para elegir "Specify a location" y que no lo impriman donde estorbe.
5. **Regla de puente mínimo de máscara** (`solder_mask_min_width`) pasó de 0 (no comprobaba nada) a 0,10 mm.
6. **Alivios del USB-C reducidos:** patas Ø 1,3 mm y pivotes Ø 0,8 mm, para que la pared entre agujeros no se rompa al taladrar.

Hallazgos rechazados o aceptados sin cambio:
- *Rechazado:* "los 2 agujeros de Ø 1,0 mm del USB-C sobran". En el STEP los dos pivotes en x = ±2,89 mm sí sobresalen 0,2 mm bajo la cara de la placa del módulo, así que se mantienen, con el diámetro reducido.
- *Aceptado como dato `[D]` para la tapa:* con el micro plano, el USB-C sobresale **3,66 mm** bajo la cara inferior de la PCB y 1,30 mm por fuera del borde del módulo, hasta x ≈ 81,3. Con cabezales con plástico baja más (ver "Plástico de los cabezales").
- *Por definir en el pedido:* color de la máscara (verde da puente mínimo de 0,10 mm, negro o blanco 0,13 mm), cobre de 1 oz, y que el archivo de trabajo dice "Finish: None": el acabado HASL sin plomo se elige en el formulario de JLCPCB.

### Auditoría de firmware (2026-10-20), hallazgos verificados por el agente

Resultado: el diseño es viable en firmware, con una condición. Verificado el 2026-10-20: **el soporte del ADS1115 está en `main` pero NO en la última versión publicada (v0.7.12, 2025-11-10)**: `src/addons/i2canalog1115.cpp` da 404 en esa versión y 200 en `main`. La versión publicada trae `GP2040-CE_0.7.12_Pico2.uf2`. Hay que compilar `main` para Pico 2 (ver README, paso 1). **La placa no lleva ningún conversor de respaldo**: si no se logra compilar, no hay alternativa en la placa.

Hallazgos que cambiaron el README:
1. **Compilación `[S]`:** existe un flujo automático de compilación en el repositorio (`.github/workflows/cmake.yml`); que funcione en un fork para obtener el `.uf2` no está comprobado.
2. **Recuperación sin botón BOOT `[D]` (código de `src/gp2040.cpp`):** Select + X + Y mantenidos 4 s entran al modo de carga con el firmware funcionando; Select + Start + Arriba al enchufar. Si el firmware no arranca, solo sirve el BOOT físico. **Para la tapa:** agujeros de acceso sobre BOOT y RESET del micro. Posición aproximada `[S]`, estimada del STEP: hacia (58; 16,5) y (58; 25,5) de la placa, a confirmar con el micro real. El pin RUN queda sin conectar.
3. **Velocidad de los sticks `[D]`:** cada eje se actualiza cada 32 ms (el intervalo de 8 ms es entre lecturas de cualquier eje, y se lee un solo canal por vez). Propuesta 3 ms; riesgo `[S]` de leer el eje anterior si se baja de ~2,5 ms porque el código no comprueba "dato listo". No requiere cambio de placa; el cable de "dato listo" ya va a GP9.
4. **Pines de fábrica de Pico 2 que chocan con la asignación `[D]`:** GP9 (Select/L2), GP14 (turbo), GP15 (LED de turbo) y GP28 (LEDs). Se reconfiguran en el configurador web `[S]`.
5. **Sin configuración propia para la RP2350-Plus `[D]`:** se usa la de Pico 2 genérica. Es compatible: la flash es de 4 MB y el LED está en GP25. No hay que cambiar la placa.
6. **Riesgo de versiones:** GP2040-CE rompió compatibilidad de configuración en placas no Pico desde v0.5; guardar copia del `.uf2` y de la configuración antes de actualizar.

Confirmado `[D]` (código de `main`): dos buses I²C a la vez (GP20/21 y GP6/7 cumplen la regla del firmware; los dos bloques se activan en la web); la pantalla detecta sola 0x3C o 0x3D y tiene opción de girar 180°; L3/R3 en pines normales; canal, inversión, zonas muertas y autocalibración por eje. Pendiente `[S]`: que Windows reconozca el mando con el cable de extensión USB-C (no se espera problema).

### Auditoría mecánica (2026-10-20), hallazgos verificados por el agente

Resultado: la **placa no necesita cambios**; casi todo lo marcado como "bloqueante" son pendientes de la tapa y la carcasa que la especificación (11.8) ya daba por no hechos. Se reunieron, con coordenadas, en `CAMBIOS_TAPA_Y_CARCASA.md`.

Confirmado `[D]`: los 6 tornillos coinciden con la tapa (0,00 mm); los pulsadores 6x6 y sus patas caen en los rebajes; la ranura de la pantalla deja pasar los 4 pines; los agujeros de la pantalla en la tapa están a 23,2 mm y deben ir a 20,7 mm, y los 2 inferiores se quitan. Con el modelo 3D del micro, sus componentes bajan hasta ~2,9 mm bajo la placa y el USB-C **3,66 mm**, más que los 3 mm de la tapa: la zona del micro debe ser una **ventana pasante**, no un bolsillo.

Hallazgos rechazados:
- *"Las esquinas de la tapa son chaflanes rectos y la placa sobresale 4,8 mm":* **falso**. El DXF de la tapa trae arcos (radio 21,5 mm); la placa (R20) queda concéntrica y 1,5 mm adentro.
- *"Los sticks no caben, pisan los pulsadores A y Start":* parte de un supuesto equivocado: el módulo KY-023 no se apoya sobre la placa; va fijado a la carcasa y se conecta por cable (decisión firme). Lo que sí queda como riesgo `[S]` es la altura del conector Dupont bajo el módulo; solución sin cambiar la placa: no soldar el cabezal y soldar los cables directo en los agujeros.

### Auditoría de proceso y reproducibilidad (2026-10-20), hallazgos verificados por el agente

Ejecutando los pasos del README en una copia sin los archivos generados, todo terminó sin errores y `verificar.py` dio SIN ERRORES; esquemático, `BOM.csv` y `netlist.csv` salieron idénticos byte a byte.

Correcciones hechas:
1. **Nota equivocada en el esquemático `[D]`:** decía "I²C1 conversor: GP2 SDA, GP3 SCL" (restos de una asignación anterior; GP2 y GP3 son los botones B e Y). Corregida y regenerada.
2. **Reproducibilidad a nivel de archivo:** `gen_pcb.py` fija la semilla de identificadores (también tras cada relleno de zonas): dos corridas seguidas dan el **mismo archivo byte a byte**. Los Gerbers dentro del zip solo difieren en la línea de fecha de creación.

Pendiente `[S]`: abrir el proyecto en KiCad 10.0.6 con interfaz y ejecutar el DRC desde ahí (hasta hoy solo por terminal con `kicad-cli`, de la misma versión).

### Marca "Made in Chile by Chileans" (pedido de Valentin, 2026-10-20)

- **Qué es:** una bandera de Chile (proporción 3:2, 12 x 8 mm) en la serigrafía de la **cara superior**, con el texto "Made in Chile" y "by Chileans" en dos líneas debajo. Se genera con `scripts/gen_pcb.py` (función `marca_chile`), así que sale igual en cada regeneración.
- **Cómo se dibuja con tinta blanca (la serigrafía es de un solo color):** la franja blanca y la estrella llevan tinta maciza, la franja roja va rayada y el cantón azul queda sin tinta, es decir, del verde de la máscara.
- **Dónde:** en el espacio libre entre el stick izquierdo y la pantalla (bandera en x 29,5–41,5, y 14,8–22,8; texto hasta y ≈ 26).
- **Ojo `[S]`:** la cara superior queda dentro de la carcasa, así que la marca solo se verá con la tapa abierta, o si la carcasa tiene una ventana sobre esa zona.

### Orientación del micro confirmada con una foto (2026-10-20)

Valentin mandó la foto de la **cara posterior** de la RP2350-Plus (la que lleva los rótulos de los pines y va pegada a la placa). Con el USB-C arriba:
- Columna derecha, de arriba hacia abajo: GP0, GP1, GND, GP2, GP3, GP4, GP5, GND, GP6 ... GP15.
- Columna izquierda: VBUS, VSYS, GND, 3V3_EN, 3V3, ADC_VREF, GP28 ... GP16.
- Esto coincide con la tabla de pines del proyecto: con la placa vista desde arriba y el USB-C hacia la derecha, GP0 queda abajo a la derecha (pin 1 en (78,63; 29,89)) y VBUS arriba a la derecha (pin 40 en (78,63; 12,11)).
- Dato nuevo `[D]` de la foto: esa cara tiene al descubierto tres pads de depuración (SWDIO, GND, SWCLK) en el extremo contrario al USB-C y unos pocos puntos de prueba cerca del USB-C. Quedan contra la placa, cuyo cobre bajo el micro va cubierto con máscara de soldadura, así que no hay riesgo de corto. Opcional: un trozo de cinta Kapton entre ambos.

### Pedido a JLCPCB: sin ensamblaje (decisión de Valentin, 2026-10-20)

**La placa se pide sin ensamblaje y todo se suelda a mano.** En el formulario, "Mark on PCB" queda en "Remove Mark" (sin costo): el texto `JLCJLCJLCJLC` de la cara inferior queda como serigrafía normal. Parámetros del pedido: 2 capas, 122 x 57 mm, 1,6 mm, 5 placas, máscara verde, HASL sin plomo.

## Decisiones de Valentin del 2026-10-23: solo componentes de agujero pasante

La placa se rehízo para que **todo se suelde con patitas**. Se genera con `python scripts/gen_librerias.py`, `python scripts/gen_esquematico.py`, `python scripts/gen_pcb.py` (Python de KiCad) y `python scripts/verificar.py MANDO_PRO_THT`.

**Cambios `[P]`, pedidos por Valentin:**
1. **U1 con cabezales soldados, misma posición** (x 29–80, y 10,5–31,5). Huella `RP2350_Plus_THT`: 40 agujeros de 1,0 mm con pad de 1,8 mm, paso 2,54 mm, filas a 17,78 mm (x = ±8,89 mm; medido en el STEP oficial `[D]`). Los pines se recortan para no tocar la pantalla. Los pads del micro son agujeros pasantes, así que no hay pistas cortas ni vías bajo U1.
2. **Módulo ADS1115 de 10 pines en JA1:** huella `ADS1115_Modulo_25x9_Header`, pines a 2,54 mm, contorno 25 x 9 mm (de la foto del anuncio). Va en (75,5; 43,0), pin 1 a la izquierda, cuerpo hacia arriba (y 35,2–44,2). Dirección 0x48 (ADDR a GND).
3. **R1–R4 (4,7 kΩ) son resistencias axiales acostadas** (`R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal`, oficial de KiCad; pads a 5,08 mm). Posiciones (pad 1): R1 (82,0; 31,0), R2 (90,0; 31,0), R3 (75,5; 46,8), R4 (75,5; 49,8), todas con sus pads dentro de un rebaje de la tapa.
4. Se quita el rectángulo de serigrafía de la pantalla porque pasaría sobre pads del micro (sigue en User.Drawings).
5. Texto de la placa: `MANDO PRO v1.0-THT 2026`.

**Resultado de `verificar.py` (kicad-cli 10.0.6):** ERC 0 errores y 0 avisos; DRC 0 errores, 0 sin conectar, paridad 0. 1008 mm de pistas, 50 vías (14 de ruteo + 36 de costura). 26 posiciones fijas dentro de 0,1 mm.

**Avisos que quedan (30 en total, todos explicados):**
- 22 × `pth_inside_courtyard`: los pines del micro quedan bajo el contorno de la pantalla. Es lo pedido (los pines se recortan); esa regla se bajó a aviso en el `.kicad_pro`.
- 2 × `lib_footprint_mismatch` (DS1 y U1): se les cambió la serigrafía en la placa (DS1 sin el rectángulo; U1 con el contorno real del módulo).
- 6 × `silk_over_copper`: los nombres GND (x = 48,15), GP26, GP27, AGND, GP28 y 3V3 (x = 68,47), en la cara inferior, suben hasta tocar los pads o agujeros de la pantalla (y = 5,6–8,7) y la tinta queda recortada en la punta de las letras. Se aceptó: se leen igual.

**Supuestos `[S]` y riesgos (no medidos):**
- **Plástico de los cabezales.** La placa es la misma con o sin él. Con el plástico estándar el micro cuelga ~2,5 mm más bajo (su USB-C baja entonces unos 6,2 mm bajo la placa en vez de 3,66); sin plástico (pines sueltos) queda plano. Decidir antes de rehacer la tapa.
- **Altura sobre la cara superior.** Las puntas soldadas de los pines quedan bajo la pantalla (~1–1,5 mm sobre la placa tras recortar). Hay que comprobar que la pantalla quede más alta que eso.
- **Módulo ADS1115 (el violeta de la foto):** el orden de pines (VDD GND SCL SDA ADDR ALRT A0 A1 A2 A3) **`[M]` lo confirmó Valentin con el módulo real el 2026-10-27** ("coincide"). Sigue como supuesto `[S]` que la fila de pines esté centrada en el largo y a 1,2 mm del borde largo; verlo en la prueba 1:1.
- **Módulo a 2,5 mm sobre la placa**, en la zona del stick derecho: mismo riesgo de choque con el KY-023 ya anotado. Las resistencias acostadas (≈2 mm de alto) quedan junto al módulo.
- **R3/R4:** se mantienen por seguridad; si el módulo ya trae sus resistencias (no verificado), pueden omitirse.

**Adenda (2026-10-23): nombres de los pines del micro, pedido de Valentin.**
- Van en la **cara inferior** (donde se monta el micro), **fuera del rectángulo del módulo** (51 x 21 mm) para que se vean con el micro puesto: pines 21–40 sobre su borde superior (y = 10,2) y pines 1–20 bajo su borde inferior (y = 31,8), de abajo hacia arriba, espejados (se leen mirando la placa desde abajo). El nombre del pin 20 (GP15) va horizontal a la izquierda de la esquina, porque hacia abajo caía sobre un pad del pulsador SW1.
- Nombres abreviados: VREF y 3V3EN. Son los de la RP2350-Plus, iguales a los de la Pico `[D]`; comparar con la serigrafía del módulo real, como el pin 1.
- La cara superior no lleva nombres de pines del micro; la bandera y el texto OLED están en su lugar (el texto OLED a y = 20,5).
- El contorno de serigrafía que traía la huella del micro (a ±11,65 mm del eje) cruzaba los nombres: se reemplazó por el contorno real del módulo.

## 2026-10-27: proyecto orientado solo a MANDO_PRO_THT

- **Decisión de Valentin:** lo que se entrega y se fabrica es MANDO_PRO_THT. Se eliminó la placa anterior (la de chips y pasivos diminutos) con todos sus archivos de proyecto, fabricación y entrega, y se quitaron de los programas y de los documentos las referencias a ella. Los programas generan ahora solo esta placa, sin variable de entorno; los documentos describen solo esta placa. Se guardó una copia de seguridad fuera de la carpeta del proyecto.
- **`ESPECIFICACION.md` editada con autorización expresa de Valentin** (hasta ahora solo él la modificaba): se actualizó a la placa con patitas y a las decisiones de las fases 1 a 4 que la corregían (posición de U1, JS2, módulo ADS1115 enchufado, pull-ups de la pantalla).
- **Estructura de carpetas:** raíz (documentos, `scripts/`, `datasheets/`, `archivo/`), `MANDO_PRO_THT/` (proyecto KiCad, `BOM.csv`, `netlist.csv`, `fabricacion/` y `verificacion/`) y `entrega/` (carpeta para el profesor, se genera con `scripts/gen_entrega.py`).
- **Paquete de fabricación generado:** `MANDO_PRO_THT/fabricacion/MANDO_PRO_THT_gerbers.zip` (10 archivos: 7 Gerbers, taladros PTH y NPTH, archivo de trabajo), los dos PDF de prueba 1:1, el DXF de contorno y zonas, y `MANDO_PRO_THT/BOM.csv` y `netlist.csv`.
- **Comprobado:** taladros del Excellon = 174 PTH + 14 NPTH, igual que el informe de la placa. ERC y DRC repetidos sobre una copia: 0 errores, 0 sin conectar, paridad 0, los mismos 30 avisos de arriba. No se volvió a correr `verificar.py` (no se modificó el PCB).
- **Pedido:** 2 capas, 122 x 57 mm, 1,6 mm, 5 placas, verde, HASL sin plomo, sin ensamblaje, "Remove Mark".
- **Confirmado por Valentin (2026-10-27) `[M]`:** el orden de pines del módulo ADS1115 real coincide con el dibujo de la placa.
- **Pendiente (no bloquea el archivo, sí el pedido):** prueba de impresión 1:1 de esta placa, decisión sobre el plástico de los cabezales del micro, ajustes de tapa y carcasa (ventana del micro, canal del cable USB, agujeros de la pantalla a 20,7 mm), y compilar el firmware desde `main` (la placa no tiene conversor de respaldo).

### Carpeta de entrega al profesor (2026-10-27)

- El profesor pidió una carpeta comprimida con todo el proyecto: diseño KiCad, Gerber para producción y carpeta de instrucciones. `scripts/gen_entrega.py` arma `entrega/MANDO_PRO_THT_entrega.zip` con `01_DISENO_KICAD`, `02_GERBER` y `03_INSTRUCCIONES` (instrucciones de montaje y pruebas, parámetros del pedido, plantillas 1:1, BOM, netlist, esquemático en PDF, informes ERC/DRC, documentación y programas).
- Comprobado sobre el zip extraído: DRC 0 errores, 0 sin conectar, paridad 0 (30 avisos de serigrafía y contorno, explicados arriba); ERC 0; el zip de Gerbers es idéntico al de `MANDO_PRO_THT/fabricacion/`.

## 2026-11-12: paquete de montaje para el equipo (`PAQUETE_EQUIPO/1_MONTAJE/`)

- **Qué se hizo:** 6 guías PDF (léeme, probar piezas, práctica de soldadura, firmware y banco, montaje, pruebas finales) con una subcarpeta `archivos/` (plantillas 1:1, BOM, netlist, `mapa_de_pines.csv`, imágenes y referencias). Se genera con `scripts/gen_guias_equipo.py` (usa `scripts/geometria.json`, que escribe `scripts/extraer_geometria.py` con el Python de KiCad). No se tocó el diseño ni la especificación. El paquete de diseño 3D (`2_DISENO_3D`) queda pendiente.
- **Cambio de orden `[P]`:** el firmware se carga y se prueba **antes** de soldar el micro (guía 03, con el micro suelto en protoboard), no después del montaje. Motivo: el botón BOOT queda bajo la placa y así se confirma el micro y el ADS1115 sin comprometer la placa.
- **Verificado en el repositorio oficial de GP2040-CE (2026-11-12) `[D]`:** última versión publicada v0.7.12 (10-nov-2025), sus notas **no mencionan el ADS1115** (solo ADS1256 en v0.7.8/0.7.11); la documentación oficial publicada solo trae la página del ADS1219. En la rama `main` **sí existe** `src/addons/i2canalog1115.cpp` (escanea la dirección y el bus; canales lx/ly/rx/ry por opciones; lee un eje cada 8 ms) y la carpeta `configs/Pico2`. El flujo `.github/workflows/cmake.yml` tiene ejecución manual con la opción `board_config` (incluye Pico2).
- **Riesgo nuevo `[S]` (importa antes de soldar):** no se pudo confirmar que el configurador web muestre las opciones del ADS1115 (el código las lee de la configuración, pero no se vio la pantalla). La guía 03 lo trata como **punto de parada**: si no aparece, se detiene el montaje. Tampoco se probó la compilación por GitHub Actions para Pico2 ni la ruta local.
- **Configuración de fábrica de la Pico2 que choca con este diseño `[D]`:** pantalla en I2C0 con GP0/GP1; GP0, GP1, GP15 y GP28 reservados a complementos; GP14 = turbo; START (S2) = GP17 (sirve para entrar al configurador con el micro suelto, uniendo GP17 a GND al enchufar). Hay que mover I2C0 a GP20/GP21 y reasignar todos los botones; no activar el complemento «Analog» normal (usa GP26–28 y GP28 es RB). El modo USB por defecto no se pudo confirmar; la guía manda elegir XInput.
- **Supuestos `[S]` en las guías:** dirección de la pantalla 0x3C (el puente «0x78» del reverso); pruebas con multímetro del KY-023 (≈5 kΩ entre +5V y GND) y del ADS1115 (resistencias hacia VDD); el pin SW del KY-023 con resistencia a «+5V» no daña porque ese pin recibe 3,3 V en esta placa; temperaturas de soldadura de referencia; nombres de menús del configurador web.

## 2026-11-16: paquete 3D para el equipo de diseño (`PAQUETE_EQUIPO/2_DISENO_3D/`)

- **Qué es:** carpeta pensada para que los compañeros trabajen con agentes de IA: `AGENTS.md` (reglas), `manifest.json` (índice), datos en JSON/CSV/Markdown, STEP de la placa y modelos aproximados. Se regenera con `scripts/gen_paquete_3d.py` (usa `scripts/step_basico.py`); los textos `.md` son a mano y el script no los reescribe. Las carpetas 01 a 05 son de solo lectura; el equipo escribe en `06_trabajo/`.
- **STEP de la placa `[D]`:** exportado con `kicad-cli` desde `MANDO_PRO_THT.kicad_pcb`. Marco: x igual que la placa, **y invertida** (y_step = −y_pcb), z = 0 en la cara inferior; el cuerpo mide 1,51 mm y los componentes se apoyan en z = 1,6 (diferencia 0,09 = cobre y máscara, no exportados). Medido con STL: placa x 0 a 122, y −57 a 0; con componentes z de −3,75 a 10,14.
- **Modelos aproximados `[S]`:** pantalla, ADS1115, pulsador de hombro, KY-023 y conector Dupont, hechos con prismas rectos (cilindros de 32 lados). Verificado que KiCad los carga y que quedan en su sitio: la pantalla coincide con el contorno de la especificación (x 45,85 a 71,15; y 5,2 a 31,3) y los pulsadores de hombro con (22,0; 4,5) y (100,0; 4,5). Planta de la pantalla y del pulsador de hombro son `[M]`; **las alturas del plástico del cabezal (2,5), del vidrio (1,2) y todo el KY-023 y el Dupont son supuestos**, marcados así en `piezas.json`. Si están mal, solo cambia la comprobación de ajuste, no la placa.
- **No incluido por falta de datos:** cable USB-C (enchufe y cable), separadores y tornillos de la pantalla, modelos 3D de carcasa, tapa, tapas de botón y bumpers (solo hay planos 2D; la tarea T0 manda preguntar si ya existen en Fusion).
- **Comprobado:** `contorno_y_zonas.dxf` está en coordenadas de la tapa con y invertida (Edge.Cuts x 1,5 a 123,5; y 1,5 a 58,5; tornillo H1 en (36,5; 54)).
- **No verificado:** importación en Fusion (no hay Fusion en este equipo); el nombre exacto del menú de orientación de modelado queda marcado como no verificado en `AGENTS.md`.
- **Sigue abierto (decisiones de Valentin, ahora en `05_pendientes/decisiones_y_medidas.md`):** plástico de los cabezales del micro; si caben los conectores Dupont de los sticks; LB/RB por arriba o por abajo; sujeción de pantalla y de los KY-023; cable USB-C.
- **2026-11-16, auditoría del paquete 3D (hecha por el mismo agente, sin revisor independiente):** (1) corregido un error propio: la altura de 8,54 mm que figuraba como «pulsador 6x6 de KiCad» era la del cabezal de los sticks; el pulsador 6x6 del modelo mide **4,3 mm** sobre la placa, mientras que las tapas de botón de los planos (hoja 6) solo cuadran con un émbolo a **9,5 mm** `[S]`. Queda advertido en `piezas.json`, `AGENTS.md` y `tareas_3d.md`. (2) Alto de las resistencias corregido a 1,6 mm `[D]` (antes 2,0 supuesto). (3) Comprobado sin diferencias: 28 posiciones contra la especificación, los 6 agujeros de tornillo en el STEP, volúmenes de los modelos aproximados (todos positivos y iguales al cálculo), punta del émbolo de LB/RB en y = −3,74, rutas citadas e índice. (4) Sin verificar: apertura en Fusion y que los colores de los modelos se conserven.

## 2026-11-16 (tarde): carpetas de trabajo del diseño 3D y corrección de coordenadas

- **Hallazgo y corrección [D]:** los planos de la carcasa usan **dos sistemas**: la hoja 5 (tapa) en coordenadas de la tapa y las hojas 2, 3, 4 y 9 en coordenadas de la **carcasa** (= tapa + 12,5; 6,0). El paquete 3D decía que todo estaba en el sistema de la tapa y marcaba el centro del stick izquierdo (30,5; 28) como "tapa" (es carcasa; en tapa es (18; 22)). Corregidos `sistemas_de_coordenadas.md` (ahora 5 sistemas), `piezas.json`, `planos_exterior_texto.md`, `AGENTS.md`, `LEEME.md`, `manifest.json` y el generador. Verificado con H1 (carcasa (49; 12) = poste CB-1) y con el stick (carcasa (30,5; 28) = centro del rebaje TP-RL).
- **Ambigüedad señalada [S]:** el alto del conector Dupont (14,5 mm) no aclara si es el conjunto cabezal + conector sobre la placa o el conector solo (en ese caso ~17 mm contra 18,4 útiles). Anotado en `piezas.json` y en los briefs.
- **Creado** `PAQUETE_EQUIPO/2_DISENO_3D/06_trabajo/`: `ORQUESTACION.md` (flujo de una sesión con subagentes: fichas en paralelo sin tocar Fusion, modelado de a una pieza por el director), `00_coordinacion/` (`INTERFACES.md` con números compartidos y decisiones por defecto D1 a D6 [P]; `MEDIDAS.md` con 3 medidas prioritarias y supuestos) y una carpeta por pieza con `BRIEF.md`: tapa, carcasa, soportes, botones_bumpers, cables.
- **Pendiente:** la conexión a Fusion está registrada pero la sesión actual no la ve (hay que reiniciar Claude Code); no se ha probado el modelado. Las decisiones por defecto D1 a D6 son propuestas y la persona debe confirmarlas.
- **Movido** el trabajo de diseño 3D (ORQUESTACION, 00_coordinacion, carpetas por pieza, registro) de `PAQUETE_EQUIPO/2_DISENO_3D/06_trabajo/` a `Proyecto final/Diseno 3D/` por pedido de la persona. `06_trabajo/` queda como puntero; rutas y referencias del paquete actualizadas y comprobadas.
