# 03 · Conclusiones para la nueva BASE

Marcas: [M] medido en las imágenes · [D] dato oficial o fiable · [S] supuesto o fuente débil · [P] propuesta. Detalle y fuentes en `01_estudio_referencias.md` y `02_criterios_de_diseno.md`. Medidas en mm para un cuerpo de **ancho W = 168** (ver 1.1); en el sistema "mando" (y hacia abajo, y = 0 en el borde de los bumpers).

## 1 · Criterios y medidas objetivo

| # | Criterio | Objetivo | Fuente · fiabilidad |
| -: | :-- | :-- | :-- |
| 1.1 | Ancho total | **168** (rango 160–170) | 141,6 de la TAPA ÷ 0,844 del panel en ref2; panel ≈ 0,80 en ref1 · [M]+[P] |
| 1.2 | Profundidad total | **99–105** (D/W 0,59–0,63) | cuenta con la TAPA (99) y ref2 (0,625 → 105); comerciales 0,62–0,70 [D] · [M]+[P] |
| 1.3 | Silueta en planta | **trapecio abierto**: ancho a y 0,10 D = 0,78 W · 0,20 = 0,85 · 0,40 = 0,92 · 0,70–0,80 = 1,00; lados que abren **~16°** hacia afuera | patente y ref2 coinciden · [M] |
| 1.4 | Cintura (borde de abajo, centro) | y = **0,66–0,78 D** (≈ 68–80); v3c ya está en 77 | patente 0,66 · ref2 0,78 · [M] (elegir: pregunta 1) |
| 1.5 | Largo del mango bajo la cintura | **0,14–0,21 W** (24–35) | ref2 / patente · [M] |
| 1.6 | Abertura entre mangos | **0,40–0,52 W** a y 0,80 (67–87) · 0,57 a y 0,90 · 0,65–0,68 en las puntas (110–114) | patente y ref2 · [M]. v3c: 0,27 / 0,34 / 0,43 |
| 1.7 | Ancho del mango en planta | 0,24–0,30 W en la raíz (40–50) → 0,12–0,13 W en la punta (20–22) | [M] |
| 1.8 | **Diámetro de agarre** | **40–46** (23,3 % del largo de mano 180–193) | Kong y Lowe 2005 [S]; CCOHS 30–50 [D]; cae en el 1.7 |
| 1.9 | Radios | punta 12–18 · acuerdo cintura–mango ≥ 17 · esquina superior ~10 · arista superior ≥ 6 · inferior ≥ 4 · nunca < 2 | [M] en ref2/patente; resto [P] |
| 1.10 | Alto total (sin bumpers ni sticks) | **≈ 55** (0,33–0,34 W; rango 55–60) | patente 0,34 W [M]; DS4 57/161 [D]; comerciales 0,35–0,41 [D] |
| 1.11 | Grosor del cuerpo central | **31–34** (0,20 W); con piso −8,6 y cara en 22 hoy da 30,6 | patente [M]; pila electrónica 27,6 [D del proyecto] |
| 1.12 | **Caída de los mangos** bajo el fondo central | **≈ 23–24** (0,14 W) → fondo de mangos ≈ −32 (v3c: −22, cae 13,4) | patente [M] |
| 1.13 | Aro alrededor del panel | 7,6 a los lados (0,045 W), 4–8 arriba y abajo; **cara plana sólo dentro del aro**, el aro cae hacia los mangos | ref2 [M], ref1 [M, ±25 %] |
| 1.14 | Bumpers | orejas redondeadas en las esquinas de arriba, centros en 0,19 y 0,81 W, ancho 0,17 W, sobresalen 0,03–0,05 W | ref2 [M]; patente [M] |
| 1.15 | Superficie | G1 en todas las uniones visibles, G2 en la cintura y la cara de abajo del mango; rayas de cebra para revisar | Onshape/PTC [D]; foro de Fusion [S] |
| 1.16 | Impresión | paredes 1,6–2,0; voladizo ≤ 45°; chaflán 45° en la arista que mira a la cama; orientación boca abajo (cara plana sobre la cama) con soportes sólo en el piso | Prusa [D]; resto [P] |
| 1.17 | Peso | 200–280 g en total (comerciales 210–287) | [D/S]; BASE+TAPA ≈ 110 g de PLA [cuenta] |

## 2 · Qué es fijo y qué es libre

**Fijo por la electrónica [D del proyecto]:** placa plana 122 × 57 en z 0 a 1,6, componentes hasta z −3,66 y enchufe USB-C [S] hasta −5,6; 18,4 de aire hasta el panel; **TAPA** plana de 141,6 × 60,75 en z 20–22, al ras de la cara superior (y 6,25 a 67,0); posiciones de sticks, cruceta, ABXY, pantalla; émbolos de los bumpers en x = 36 y 114 (ranura 5 × 10, z 2,1–12,1); PLA, cama 225 × 225; 4 tornillos tapa-base [P].

**Libre:** todo lo que queda fuera del panel y bajo la placa: ancho y profundidad del cuerpo, forma de los mangos, altura total, caída de los mangos, grosor de paredes y piso, aro, radios, ubicación del USB y las aberturas.

## 3 · Conflictos y solución propuesta [P]

1. **Placa plana y sticks en el centro, no sobre los mangos como en el DS4.** Ref1/ref2 resuelven lo mismo (panel central con sticks dentro). Seguir ref1/ref2 para la disposición y la patente sólo para silueta y volumen.
2. **Panel plano contra cara superior curva.** Como ref1: plano sólo dentro del aro; el aro (4–8) y los hombros caen con acuerdos largos hacia los mangos.
3. **TAPA de 60,75 de profundidad contra un cuerpo de 99–105.** Sobran ~40 mm de profundidad: se ocupan con la cintura y los mangos, no con un marco ancho.
4. **Mangos que caen 23 mm contra el piso del centro a −8,6.** Sin choque con la placa (el piso del centro no cambia); sube el volumen (>72.000 mm³ de v3c) y obliga a soportes en el piso al imprimir boca abajo.
5. **Cable USB por la pared derecha (D6) contra lados que abren 16°.** Ya no hay pared vertical en y 25–32. Hacer una faceta plana pequeña en esa zona, o mover la salida (pregunta 4).
6. **Bumpers en x 36 y 114 (0,26 y 0,74 W) contra 0,19 y 0,81 W de las referencias.** El émbolo no se mueve: alargar cada bumper hacia la esquina para que se vea como oreja [P].
7. **Pantalla central y alto de 55 mm:** sin conflicto; la ventana ya está arriba.

## 4 · Preguntas abiertas (solo la persona puede contestar)

1. ¿Se quiere ver como la **foto ref1 / boceto ref2** (mangos más cortos y gruesos, cintura baja en 0,78 D) o como el **DS4/PS5** (mangos más largos, cintura 0,66 D)?
2. **Tamaño de mano objetivo:** ¿mujer P50 (180 mm), hombre P50 (193) o mano grande? Define el diámetro de agarre (42 / 45 / 48).
3. ¿Se acepta un cuerpo de **168 × ~100 × 55** (la TAPA mide 141,6 × 60,75)? ¿La **altura de la impresora** en z llega a 55–60?
4. **Salida del cable USB:** costado derecho (hoy), frente al centro (como ref1) o arriba entre los bumpers (como DS4/Xbox).
5. ¿Tornillos **a la vista en el aro** como ref1, o ocultos?
6. ¿Se aceptan **soportes** de impresión en el piso de la BASE?
