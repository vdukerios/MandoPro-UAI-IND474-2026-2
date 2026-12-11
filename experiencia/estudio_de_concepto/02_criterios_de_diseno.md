# 02 · Criterios de diseño de la forma de un control de juego

Investigación en la web, consultada el 2026-11-17 (búsquedas generales de diseño de mandos; sin datos de la persona ni del proyecto). Fiabilidad de cada fuente: **oficial** (fabricante) · **técnica** (reseña, norma, universidad, organismo público) · **foro/comercio** (listados de tiendas, blogs, foros). Marcas: **[D]** dato oficial o fiable · **[S]** supuesto o fuente poco fiable · **[M]** medido por mí en las imágenes de la persona · **[P]** propuesta.

Límites de lo encontrado, dicho sin suavizar: **no hay en la web fuentes fiables** para la separación entre sticks, la separación entre ABXY, la altura de los sticks, el diámetro del mango ni el ángulo de los mangos de los mandos comerciales. Para esos datos uso lo medido en el dibujo de la patente (en fracción del ancho) y lo multiplico por el ancho oficial; queda marcado [M] y no es una cota oficial.

---

## A. Dimensiones de mandos reales

Ancho = de mango a mango. Profundidad = de los bumpers a la punta de los mangos (vista de arriba). Alto = de la cara de arriba a la punta del mango, sin sticks. Los listados de tiendas confunden profundidad con alto; aquí los ordené con las fuentes buenas.

| Mando | Ancho | Profundidad | Alto | Peso | Fuente (fiabilidad) |
| :-- | -: | -: | -: | -: | :-- |
| DualShock 4 (modelo de 2016) | 161 | 100 | 57 | 210 g | ficha de Sony citada en resumen de búsqueda y dimensions.com (**fiable**, medio) [D] |
| DualShock 4 (preventa 2013) | 162 | 98 | 52 | 210 g | nota de prensa de Sony 2013, vía Wikipedia/Kotaku (cifras "provisionales") [D] |
| DualSense (PS5) | 160 | 106 | 66 | 280 g | PlayStation Blog 2020, vía Wikipedia y dimensions.com (**fiable**) [D] |
| Xbox (línea One/Series) | 153 | 102 | 61 | ~280 ± 15 g | infobox de Wikipedia sin cita; peso de una reseña de TechPowerUp (no pude abrirla: leída en resumen de búsqueda) [S] |
| Switch Pro (original) | 152 | 106 | 60 | 246 g | página oficial de Nintendo [D] |

Proporciones calculadas [D→cuenta]: profundidad/ancho 0,62 (DS4), 0,66 (DualSense), 0,67 (Xbox), 0,70 (Switch Pro); alto/ancho 0,35 (DS4), 0,41 (DualSense), 0,40 (Xbox), 0,39 (Switch Pro). **La patente da 0,34 W de alto y 0,61 de profundidad/ancho [M], coherente con el DS4.**

Datos no encontrados en fuentes buenas: se dan en fracción [M] de la patente "New Application" y se escalan a 160 mm solo como orden de magnitud [S]:

| Dato | Fracción [M] | A 160 mm de ancho [S] |
| :-- | -: | -: |
| Separación entre centros de sticks | 0,317 W | ≈ 51 mm |
| Separación cruceta–ABXY (centros) | 0,60 W | ≈ 96 mm |
| Separación entre botones opuestos del ABXY | 0,14 W | ≈ 22 mm |
| Altura de los sticks | no medible en planta | no encontrada |
| Ancho del mango en planta, a media altura | 0,24–0,30 W | ≈ 38–48 mm |
| Mango: abertura hacia afuera de la pared exterior | ~16° | — |

Una fuente comercial sin método (blog de ratones/mandos) dice "78 mm entre sticks en DualSense": **la descarto**, contradice la patente (0,317 W ≈ 51 mm) y no cita medición [S].

### Cómo cambian los mangos entre modelos
- **DS4 → DualSense:** más grande, más redondo y más pesado (+70 g); mangos más abiertos hacia afuera; superficie con microtextura en los mangos; mide más de alto (57 → 66). Wikipedia y reseñas (técnica/foro) [S/D].
- **Xbox One → Xbox Series:** cuerpo "ligeramente más pequeño", agarre texturizado en gatillos, bumpers y parte trasera, cruz híbrida, USB-C en lugar de micro-USB. Wikipedia; página oficial de Xbox (sólo texto cualitativo) [S].
- **DS4 → "New Application" (patente), medido [M]:** mangos algo más largos (0,34 D contra 0,36 D del DS4 medidos desde el centro de la cintura; ver 01), cintura algo más cerrada en la raíz (0,45 W contra 0,49 W), mismo borde de arriba recto.
- **Switch Pro:** misma idea de sticks escalonados que Xbox, cuerpo más grueso y plano (0,70 de profundidad/ancho) [D].

Fuentes: https://www.dimensions.com/element/dualshock-4-controller · https://www.dimensions.com/element/playstation-5-dualsense-controller · https://en.wikipedia.org/wiki/DualSense · https://en.wikipedia.org/wiki/Xbox_Wireless_Controller · https://nintendo.com/ph/hardware/switch/accessories/procon.html · https://kotaku.com/detailed-specs-on-the-ps4s-new-controller-and-camera-5985814 (todas consultadas 2026-11-17).

---

## B. Ergonomía

### Mano (ANSUR II, 6.068 adultos del ejército de EE. UU.; tabla calculada por un sitio de diseño que declara coincidir con Gordon et al. 2014, NATICK/TR-15/007 a 1 mm) [D, fuente secundaria]

| Medida (mm) | Mujer P5 | P50 | P95 | Hombre P5 | P50 | P95 |
| :-- | -: | -: | -: | -: | -: | -: |
| Largo de mano | 165 | 180 | 199 | 177 | 193 | 210 |
| Ancho de palma (a nivel de nudillos) | 72 | 78 | 85 | 81 | 88 | 96 |
| Circunferencia de la mano | 173 | 187 | 202 | 195 | 212 | 230 |

Fuente: https://madegooddesigns.com/tools/hand-size-chart/ (2026-11-17). **Es una muestra militar, no la población general**; otra tabla colombiana (adultos de 20 a 59 años) da hombres 168/183/199 y mujeres 154/166/180 de largo de mano (técnica, vía resumen de búsqueda) [S].

### Diámetro de agarre
- Mango de agarre de fuerza: **30–50 mm, ideal ≈ 40 mm**; de precisión 8–16 mm; largo del mango ≥ 100 mm, ~120 mm recomendado. CCOHS (Canadá, organismo oficial) https://ccohs.ca/oshanswers/ergonomics/handtools/tooldesign.html [D].
- Kong y Lowe (2005, *Int. J. Industrial Ergonomics*, vía resumen de búsqueda): comodidad máxima con **37–44 mm (mujeres) y 41–48 mm (hombres), o sea 23,3 % del largo de la mano**; torque máximo con 45–50 mm; otra prueba de agarre pone el más cómodo en 35–40 mm [S: no pude abrir el artículo].
- Cuenta [P]: 23,3 % × 180 mm (mujer P50) = 42 mm; × 193 mm (hombre P50) = 45 mm. **Objetivo de diámetro de agarre del mango: 40–46 mm.**
- Comparación: el mango de la patente mide 0,24–0,30 W de ancho en planta (≈ 40–50 mm a W = 168) [M]: **cae justo en el rango recomendado**.

### Cuánto debe abarcar la mano
Los cuatro dedos se enrollan a lo largo de la profundidad del mango; el ancho de palma es 72–96 mm, y la profundidad de los mandos comerciales es 100–106 mm [D]. Una profundidad total menor de ~95 mm dejaría al meñique sin apoyo en manos grandes [P, razonamiento].

### Muñeca, dedos y pulgar
- Principio: "doblar la herramienta, no las muñecas"; mantener la muñeca recta (CCOHS) [D].
- Una patente de mando ergonómico (US 9.504.912) usa: muñeca ≈ 10° fuera de la recta, metacarpo del índice ≈ 25° y ≈ 15° para alcanzar un gatillo trasero, metacarpo del pulgar ≈ 20° [S: cifras de un solo documento, leídas en resumen de búsqueda; no pude leer el PDF escaneado].
- Largo del pulgar: ≈ 73 % del índice; punta de pulgar ≈ 68–69 % de la falange proximal del índice (dos estudios clínicos, vía resumen de búsqueda) [S]. No encontré tablas de alcance del pulgar a sticks en mm.
- Guía de tienda sin cita: ≥ 38 mm (1,5 in) entre centros de sticks para no forzar el pulgar [S]. En el Mando Pro hay 70,5 mm en x entre sticks (de la lista de coordenadas de la TAPA); no hay problema [cuenta].
- Alcance del índice a los bumpers: no encontré cifra fiable. En la referencia los bumpers están sobre los hombros (x 0,19 y 0,81 W) para que el índice caiga sobre ellos con la mano en el mango [M].

### Peso y centro de gravedad
Mandos comerciales: 210–287 g [D/S]. No hallé fuente para el centro de gravedad; criterio de diseño usual: que quede entre las dos manos, casi sobre el centro de la cintura [P, sin fuente]. En PLA (1,24 g/cm³) [cuenta]: la TAPA (17.483 mm³) pesa ≈ 22 g y la BASE v3c (72.347 mm³) ≈ 90 g, o sea ≈ 110 g sin electrónica; con la placa, los joysticks y la pantalla queda dentro del rango de 210–287 g de los comerciales sólo si se agrega masa; no hay problema de peso por exceso.

---

## C. Modelado de la forma en CAD

### Continuidad de superficies
- G0 = se tocan; **G1 = misma tangente** (no se ve la arista); **G2 = misma curvatura** (el reflejo no se rompe). Definición en Onshape y PTC Creo (técnica) https://cad.onshape.com/help/Content/PartStudio/surface_modeling.htm · https://support.ptc.com/help/creo/creo_pma/usascii/surfacing/style/About_Surface_Connections.html [D].
- Se comprueba con **rayas de cebra**: cambio brusco de color en la unión = sólo G1 o G2 forzado (NOVEDGE/Rhino, Onshape) [S/técnica].
- Un foro de Autodesk reporta que el loft de Fusion no ofrece G1/G2 si se selecciona un borde de boceto, y que los rieles fallan si no cortan todos los perfiles https://forums.autodesk.com/t5/fusion-design-validate-document/what-in-the-heck-does-g0-g1-and-g2-mean-and-other-loft-problems/td-p/6884255 [foro, verificar en Fusion].
- **Criterio [P]:** G1 en todas las uniones visibles (mango–cuerpo, aro–mango, cara de arriba–pared); G2 sólo donde se vea reflejo largo (la "silla" de la cintura y la cara de abajo del mango).

### Cómo se construye la silueta de un control
Flujo documentado (curso de SOLIDWORKS para electrónica de consumo y guías de Rhino) [S, técnica]: 1) bloque de la forma base; 2) **loft de los mangos con perfiles en varias estaciones** (añadir perfiles donde la curvatura cambia fuerte); 3) redondeos grandes; 4) espejar (un lado se modela y se copia); 5) hueco de botones y sticks; 6) vaciado de la pared al final; el **orden de redondeo y vaciado cambia el resultado**. Para pieles complejas: lofts por bandas y unirlas con G1/G2 https://grabcad.com/tutorials/gamepad-modeling · https://novedge.com/blogs/design-news/rhino-3d-tip-loft-workflow-essentials-for-smooth-production-ready-surfaces · https://support.shapr3d.com/hc/en-us/articles/12470629354396-Water-bucket-base-with-Loft-Sweep-and-Shell.

Aplicado al Mando Pro [P]: perfiles (secciones) cada ~10–15 mm en x, con la silueta de `contorno_ref2_puntos.csv` o de la patente como **rieles** de planta, y una curva lateral (perfil en altura) como segundo riel; espejar en x = 75.

### Radios
No encontré tabla fiable de radios mínimos de mandos. Medidos en las referencias [M] (como fracción de W, a W = 168 mm entre paréntesis):
- punta del mango: 0,07–0,11 W (12–18 mm);
- acuerdo cóncavo cintura–mango: ~0,10 W (≈ 17 mm) en ref2; ~0,03 W en la patente (5 mm; es el rasgo duro);
- esquinas superiores del cuerpo: radio chico (~0,06 W ≈ 10 mm) en las dos, **no** el radio grande en domo de v3c (~0,2 W).
Propuestas [P]: arista superior ≥ 6 mm (ya está en INTERFACES), arista inferior ≥ 4 mm, acuerdo cintura ≥ 17 mm, ningún radio exterior < 2 mm (si no, se ven facetas y se pierde al imprimir).

### Línea de partición y unión del panel
- DualSense: 4 tornillos Phillips más clips; dos van ocultos bajo los botones L1/R1 y dos bajo el adorno negro (iFixit, **técnica/foro**, vía resumen) https://www.ifixit.com/Wiki/PlayStation_5_Screwdriver [S].
- Xbox Series (modelo 1914): carcasa trasera con 6 tornillos TR8, uno oculto bajo la etiqueta de garantía y otros tras la tapa de pilas; cubiertas de los mangos con clips; la cubierta del USB-C y los bumpers se sueltan con clips (iFixit, vía resumen) https://www.ifixit.com/Guide/Xbox+Series+X+Shell+Replacement/178949 [S].
- Ref1 (la persona): panel plano atornillado con tornillos a la vista en un aro; el resto es un solo cuerpo [M]. **La línea de partición coincide con el borde del panel**, a ras, con el aro curvándose hacia abajo.
- **Criterio [P]:** cortar la BASE a ras bajo la cara plana del panel (como ya está en INTERFACES: 0,5 de junta), con el aro de 4–8 mm (0,045 W a los lados, 0,04–0,09 D arriba y abajo en ref2) que cae hacia los mangos; tornillos ocultos bajo piezas (bumpers) o a la vista en el aro como en ref1.

### Posición del conector USB-C
- DS4, DualSense, Xbox y Switch Pro: **borde de arriba (hacia atrás), entre los bumpers**. Nintendo lo llama "Rear" en la ficha oficial; la patente de la lámina lo dibuja arriba al centro [D, M].
- Ref1 (la persona): **frente, abajo, casi al centro (x ≈ 0,46 W)** [M]. La decisión vigente del proyecto es pared derecha (D6, abierta).

### Impresión en PLA
- Paredes (boquilla 0,4 mm): 1 perímetro ≈ 0,45; 2 ≈ 0,9; 3 ≈ 1,35; 4 ≈ 1,8 mm (Prusa, **oficial**) https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135 [D]. Recomendado para cajas: **1,2 mm mínimo** (Universidad de Melbourne, Formlabs), 1,2–1,6 mm para piezas funcionales (33d.ch) [D/técnica]. **[P] BASE: 1,6–2,0 mm** en paredes, 2,0 en piso (INTERFACES ya usa 2,0).
- Voladizos: limpio entre **45° y 60°** con boquilla estándar; hasta 75° en impresoras con buen enfriamiento (Prusa MK4S/CORE One) [D]. Foros dicen 55–70° en PLA con ventilador [S]. **Criterio [P]: ≤ 45° sin soporte** para no depender de la impresora.
- Un redondeo grande en la cara que mira a la cama crea un voladizo casi horizontal en las primeras capas: **usar chaflán 45° en esa arista** o aceptar acabado áspero (Prusa) [D].
- Puentes: Prusa no da longitud máxima; "puentes cortos" sí. **[S] sin fuente: ≤ ~40–50 mm** razonable con PLA; el piso de la BASE (interior 122 × 57) supera eso, así que necesita soportes o nervios [P].
- Holguras: 0,2 mm de exactitud; 0,3 mm para piezas móviles (Prusa) [D]; el proyecto ya usa 0,5 de junta [P, vigente].
- Orientación para un cuerpo con mangos curvos [P, razonamiento]: **A) boca abajo, con la cara plana de arriba sobre la cama**: las paredes sólo se achican al subir (voladizo ≤ 16° de la vertical en los costados que abren hacia afuera), no hace falta soporte exterior; el piso queda como "techo" (puentes sobre el hueco) y necesita soportes interiores o nervios. **B) boca arriba**: los mangos cuelgan 23 mm bajo el centro, quedan sin apoyo y piden soportes grandes. La ficha vigente de la BASE ya señala esto. Decidir al exportar.
- Capas: la resistencia es menor entre capas; los tornillos de los postes van paralelos a las capas en A (el eje del tornillo es z) [P].

### Errores que hacen que el cuerpo "parezca una caja"
1. Pared vertical y de alto uniforme (la v3a; la v3c sigue casi igual en el costado).
2. Contorno = el panel más un margen constante (parece una bandeja); en las referencias el aro varía de 0,04 a 0,09 D.
3. Radios iguales en todas las esquinas; en las referencias hay radios chicos arriba y radios de ~17 mm en la cintura.
4. Mangos que no bajan: la referencia baja 0,14 W bajo el cuerpo central (≈ 23 mm) y v3c baja 13 mm.
5. Silueta en barril en vez de trapecio abierto (ver 01 §4).
6. Cintura estrecha en forma de arco: abertura < 0,40 W a y 0,80.
7. Cara de arriba plana hasta el borde: debe ser plana sólo dentro del aro.
8. Redondear después de vaciar con radios que chocan con el grosor de la pared.
