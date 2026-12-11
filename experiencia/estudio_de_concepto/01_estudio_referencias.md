# 01 · Estudio de las referencias (forma de la BASE del Mando Pro)

Fecha 2026-11-17 · autor: subagente 1 de 2 (solo estudio; no se tocó Fusion). Marcas: **[M]** medido por mí sobre las imágenes · **[D]** dato oficial o fuente fiable · **[S]** supuesto o fuente poco fiable · **[P]** propuesta.

Cómo medí: copié las imágenes a una carpeta mía, saqué la silueta de cada una (píxeles oscuros, cierre de los puntos del dibujo y relleno desde afuera) y de la silueta saqué ancho, profundidad y anchos por fila. Los scripts están en `forma/medicion/`. Precisión: ±1,5 px sobre ~286 px de ancho, o sea ±0,5 % del ancho. Todas las fracciones son "sobre el ancho total" (W) o "sobre la profundidad total" (D); el origen es la esquina arriba-izquierda de la silueta, y **D se mide en la vista de arriba, de los bumpers hacia los mangos**.

Archivos de auditoría: `contorno_patente_digitalizado.png` (puntos sobre el dibujo), `contorno_patente_puntos.csv`, `contorno_ref2_digitalizado.png`, `contorno_ref2_puntos.csv`, `comparacion_siluetas_normalizadas.png` (las cuatro siluetas una sobre otra).

---

## 1. Ref3 · lámina de patente (DS4 y "New Application", tipo PS5)

**La lámina no trae cotas.** Sólo sirve para proporciones. La relación profundidad/ancho del dibujo coincide con las medidas oficiales del DS4 (0,59 medido contra 100/161 = 0,62 [D]), así que el dibujo es fiel en planta.

### 1.1 Silueta en planta, vista "New Application" (cuadro de arriba a la izquierda)

| Rasgo | Valor [M] |
| :-- | :-- |
| Ancho × profundidad en el dibujo | 286 × 175 px → **D/W = 0,61** |
| Altura de la cintura (borde de abajo entre los mangos, en el centro) | y = **0,66 D**; en los hombros de los mangos 0,69 D |
| Largo de cada mango (de la cintura a la punta) | **0,31 D = 0,19 W** medido desde los hombros del mango (y 0,69); **0,34 D = 0,21 W** desde el centro de la cintura (y 0,66) |
| Abertura entre mangos ("cintura"), medida a distintas alturas | 0,45 W en la cintura (y 0,70) · 0,52 W (y 0,80) · 0,59 W (y 0,90) · 0,65 W (y 0,97). **Se abre hacia las puntas** |
| Ancho de cada mango en planta | 0,27 W (y 0,70) · 0,24 W (y 0,80) · 0,19 W (y 0,90) · 0,13 W (y 0,97): **más ancho en la raíz y más delgado en la punta** (gota) |
| Pared exterior | parte de x = 0,12 W (y = 0,05 D) y baja en diagonal casi recta hasta x = 0,00 (y = 0,70 D): **abre hacia afuera unos 16° respecto de la vertical** (Δx = 0,118 W sobre 0,65 D = 0,40 W) |
| Ancho a distintas alturas | 0,78 W (y 0,10) · 0,85 (0,20) · 0,89 (0,30) · 0,92 (0,40) · 0,95 (0,50) · 0,97 (0,60) · 1,00 (0,70 a 0,80) |
| Punta del mango | casi plana abajo (de x 0,06 a 0,17 W) con esquinas redondeadas; radio equivalente **≈ 0,07–0,09 W** |
| Borde interior del mango (de la cintura a la punta) | baja y se abre a ~33° de la vertical (de x 0,28 a 0,17 W en 0,29 D); la esquina cintura–mango es casi viva (radio ~0,03 W): **es el rasgo más "duro" del dibujo** |
| Borde de arriba | recto entre los bumpers (y 0,01 D); los bumpers sobresalen como dos "orejas" (x 0,14–0,26 y 0,74–0,83 W) |
| Posición de piezas (centros) | stick izquierdo (0,35 W; 0,52 D) · stick derecho (0,67; 0,52) · separación entre sticks **0,32 W** · cruceta (0,20; 0,30) · ABXY (0,80; 0,30) · panel táctil x 0,33–0,67 W, y 0,03–0,36 D (ancho 0,34 W) |
| Separación entre sticks y entre cruceta y ABXY | 0,32 W y 0,60 W |

Diferencias DS4 contra "New Application" [M]: el DS4 es un poco menos profundo (0,59 contra 0,61), con la cintura más arriba (0,64 D contra 0,66 D) y la abertura más ancha en la raíz (0,49 W contra 0,45 W); en la vista trasera sus mangos son lóbulos casi circulares (diámetro 0,27 W). El nuevo diseño tiene mangos algo más largos y más abiertos.

### 1.2 Tabla de 40 puntos del contorno ("New Application", vista de arriba)

Coordenadas normalizadas (x/W, y/D), origen arriba-izquierda, recorrido en el sentido del reloj. Método: silueta por relleno + reducción de polilínea (tolerancia 2 px). Revisada visualmente sobre `contorno_patente_digitalizado.png`. Valores como −0,003 son ruido de píxel. Los puntos 9–11 son el escalón del bumper derecho.

| n | x/W | y/D | n | x/W | y/D | n | x/W | y/D | n | x/W | y/D |
| -: | -: | -: | -: | -: | -: | -: | -: | -: | -: | -: | -: |
| 1 | 0,118 | 0,052 | 11 | 0,740 | 0,000 | 21 | 0,937 | 1,003 | 31 | 0,284 | 0,687 |
| 2 | 0,144 | 0,009 | 12 | 0,832 | 0,000 | 22 | 0,860 | 1,003 | 32 | 0,258 | 0,730 |
| 3 | 0,168 | 0,000 | 13 | 0,867 | 0,020 | 23 | 0,828 | 0,974 | 33 | 0,226 | 0,851 |
| 4 | 0,260 | 0,003 | 14 | 0,911 | 0,144 | 24 | 0,774 | 0,856 | 34 | 0,168 | 0,974 |
| 5 | 0,277 | 0,055 | 15 | 0,932 | 0,276 | 25 | 0,763 | 0,787 | 35 | 0,140 | 1,003 |
| 6 | 0,323 | 0,055 | 16 | 0,946 | 0,299 | 26 | 0,712 | 0,687 | 36 | 0,063 | 1,003 |
| 7 | 0,347 | 0,014 | 17 | 1,002 | 0,707 | 27 | 0,639 | 0,687 | 37 | 0,042 | 0,986 |
| 8 | 0,646 | 0,014 | 18 | 0,995 | 0,891 | 28 | 0,596 | 0,658 | 38 | 0,000 | 0,856 |
| 9 | 0,709 | 0,032 | 19 | 0,970 | 0,966 | 29 | 0,404 | 0,658 | 39 | 0,000 | 0,701 |
| 10 | 0,737 | 0,026 | 20 | 0,940 | 0,980 | 30 | 0,361 | 0,687 | 40 | 0,054 | 0,293 |

### 1.3 Perfil en altura (vistas de abajo del dibujo, "New Application"; mismas proporciones, en W)

Vista desde el borde delantero (la que muestra los gatillos): ancho 288 px, de gatillos a punta de mango 116 px.

| Rasgo | Valor [M] |
| :-- | :-- |
| Altura total sin gatillos (de la cara de arriba a la punta del mango) | **0,34 W** (99 px de 288). Contraste: DS4 oficial 57/161 = 0,35 [D] ✓ |
| Los gatillos / bumpers sobresalen por encima del cuerpo | 0,055 W |
| **Grosor del cuerpo central** (de la cara de arriba al borde de abajo entre los mangos) | **0,20 W** |
| **Cuánto bajan los mangos bajo el cuerpo central** | **0,14 W** |
| Mango visto de frente | lóbulo ancho 0,27–0,30 W y alto 0,34 W; la cara de abajo del mango es una curva continua que baja desde el centro hasta la punta (no hay escalón) |
| Vista trasera (arriba a la derecha de la lámina) | los mangos son una "U" redondeada: punta casi semicircular de ancho 0,22 W (radio ~0,11 W), pared exterior que bombea hacia afuera 0,01–0,02 W |

Lectura: en este tipo de control el cuerpo central es **grueso** (0,20 W) y los mangos **cuelgan otro 0,14 W**: el volumen se reparte en tres grandes masas redondeadas (centro y dos mangos), y las superficies se acuerdan con curvas largas.

---

## 2. Ref2 · boceto neón (planta de la idea de la persona)

Es una figura generada (no un plano), pero fija bien la intención: panel central dentro de un cuerpo con mangos largos y abiertos.

| Rasgo | Valor [M] |
| :-- | :-- |
| Ancho × profundidad | 821 × 513 px → **D/W = 0,625** |
| Altura de la cintura (en el centro) | **0,78 D** (más baja que en la patente: 0,66) |
| Largo de cada mango (de la cintura a la punta) | 0,22 D = **0,14 W** |
| Abertura entre mangos | 0,40 W (y 0,80) · 0,57 W (y 0,90) · 0,68 W (y 0,97) |
| Ancho de cada mango | 0,30 W (y 0,80) · 0,20 W (y 0,90) · 0,12 W (y 0,97) |
| Ancho a distintas alturas | 0,78 W (y 0,10) · 0,84 (0,20) · 0,89 (0,30) · 0,93 (0,40) · 0,95 (0,50) · 0,98 (0,60) · 1,00 (0,70 a 0,80) → misma "trapecio abierto" de la patente |
| Pared exterior | abre ~16° hacia afuera (de x 0,10 W en y 0,15 D a 0,00 en y 0,72 D) |
| **Unión mango–cuerpo** | **curva en S larga y cóncava**: la cintura baja en recta suave desde el centro (y 0,78 D, de x 0,32 a 0,65 W) y luego cae con un acuerdo de radio grande (~0,10 W) hasta la punta; sin esquinas vivas |
| Punta del mango | redondeada, ancho 0,12 W a y 0,97; radio ~0,07 W |
| Panel (contorno interior) | x 0,077–0,921 W (**ancho 0,84 W**) · y 0,076–0,692 D (**profundidad 0,62 D**); aro de cuerpo alrededor: 0,045 W a cada lado, 0,04 D arriba, 0,09 D abajo (hasta la cintura) |
| Piezas (centros) | stick izq (0,19 W; 0,32 D) · stick der (0,69; 0,53) · cruceta (0,28; 0,56) · ABXY (0,81; 0,33) · pantalla x 0,36–0,64 W, y 0,14–0,42 D · 3 botones de sistema (0,45–0,57 W; 0,56 D) |
| Bumpers | dos orejas redondeadas en las esquinas de arriba, **centros en x 0,19 W y 0,81 W**, ancho 0,17 W cada una, sobresalen 0,03 D por encima del borde recto |
| Borde de arriba | recto en el centro (y 0,03 D), con los bumpers por encima |

Tabla de 36 puntos de su contorno: `contorno_ref2_puntos.csv`.

**Escalado a la TAPA ya modelada (141,6 × 60,75) [P, cuenta]:** si el panel de ref2 (0,84 W × 0,62 D) es la TAPA, el cuerpo debería medir **W = 141,6 / 0,844 = 168 mm** y **D = 60,75 / 0,616 = 99 mm** (D/W = 0,59; la ref2 dibuja 0,625, o sea ~6 mm más de profundidad; la TAPA es algo más achatada que el panel del boceto). Comprobación: la cara superior del panel en el sistema mando está en y = 6,25, y ref2 da 0,076 × 99 = 7,5: coincide.

---

## 3. Ref1 · foto del mando impreso (3/4 desde arriba)

Es una foto con perspectiva (se ve más grande el lado izquierdo, y el derecho gira hacia atrás), así que las cifras son **[M] de baja fiabilidad, ±25 %**; sirven para el carácter, no para cotas.

- **El panel es una placa plana y atornillada (tornillos en el aro), de 0,80 W de ancho aprox. [M]** (0,84 en ref2: coinciden). El cuerpo sigue por fuera del panel: aro de 0,07–0,14 W a los lados, que se **curva hacia abajo** y se funde con los mangos. La cara de arriba **no es plana hasta el borde**: es plana sólo dentro del panel.
- **Frente del cuerpo (el borde que da al jugador):** pared visible de ≈ 0,10 W bajo el borde del panel (≈ 0,12 W corregida por la inclinación). Esa pared **no es recta**: tiene una "silla" suave (cóncava) justo donde empiezan los mangos, a ~0,3 W de cada extremo.
- **Mangos:** voluminosos y bajos, del lado visible miden ≈ 0,20 W de alto (≈ 0,24 W corregido) desde el lomo hasta abajo; cuelgan ≈ 0,06–0,10 W por debajo del borde de abajo del frente. Los mangos son **gruesos y redondos en todos los sentidos**; no hay aristas, y el borde de abajo se ve como una curva suave, continua con la del frente.
- **Bumpers L1 / R1:** dos piezas largas, curvas, sobre el borde de atrás en las esquinas; sobresalen por encima del cuerpo ≈ 0,03–0,04 W.
- **Conector USB-C:** en el **borde del frente, casi al centro** (x ≈ 0,46 W), bajo el panel, hacia abajo. **No** está en el borde de arriba como en un DS4/Xbox; ojo, porque la persona dijo que el cable sale por un costado.
- **Impresión visible:** capas finas horizontales con la superficie pulida; se ve que los mangos se imprimieron con las capas paralelas al piso (marcas horizontales en toda la curva).
- **Lo que hace que "se vea" así:** (1) panel de 0,8 W con aro, (2) cuerpo grueso, (3) mangos que son parte de la misma masa, sin corte, (4) acuerdos largos en la unión mango–cuerpo, (5) bumpers como orejas en las esquinas, (6) borde de arriba recto.

---

## 4. Diagnóstico: por qué la BASE rechazada no se parece a las referencias

Datos de la v3c (la última, `base/planta_forma_v3c.png` y la ficha): 161,5 × 107,8 × 44,2 mm [D, de la ficha del proyecto]; medí 163,6 × 108,9 sobre su imagen (error 1,3 %, valida mi escala). Para la v3a sólo tengo la captura: un bloque con pared vertical recta, un pequeño hueco en el frente y mangos casi del mismo alto que el centro [M, cualitativo].

| Rasgo | Referencias [M] | v3c rechazada [M] | Qué pasa |
| :-- | :-- | :-- | :-- |
| Profundidad/ancho | 0,59–0,63 | 0,67 | algo más profunda; **no es lo principal** |
| Ancho a y 0,10 D | 0,78 W | 0,92 W | **hombros redondos tipo barril**, en las referencias son esquinas cortadas en diagonal |
| Ancho a y 0,40 D | 0,92–0,93 W | 1,00 W | el máximo está arriba (y 0,40) en v3c y abajo (y 0,70–0,80) en las referencias |
| Ancho a y 0,70 D | 0,99–1,00 W | 0,91 W | **los mangos se cierran hacia adentro**, las referencias abren 16° hacia afuera |
| Borde exterior de la punta (y 0,97) | 0,04–0,06 W | 0,14 W | **puntas metidas** hacia el centro |
| Abertura entre mangos a y 0,80 / 0,90 / 0,97 | 0,40–0,52 / 0,57–0,59 / 0,65–0,68 W | **0,27 / 0,34 / 0,43 W** | **cintura 35–45 % más cerrada**: el hueco es un arco angosto, no una "V" abierta |
| Borde de arriba | recto (0,01–0,03 D) con bumpers como orejas | domo redondo, esquinas muy redondas (radio ~0,2 W) | **parece huevo / jabonera**, no mando |
| Altura total (sin bumpers) | **0,34 W** (patente) · 0,35–0,41 W comerciales (ver 02) | **0,27 W** (44,2 mm) | **más bajo: faltan ≈ 11 mm** para llegar a 0,34 W (55 mm) |
| Caída de los mangos bajo el centro | **0,14 W** (≈ 23 mm en W 161) | **0,083 W** (13,4 mm: −22,0 contra −8,6) | **mangos que casi no bajan** |
| Grosor del cuerpo central | 0,20 W | 0,19 W (30,6 mm) | **bien** |
| Largo de mangos (de la cintura a la punta) | 0,14 W (ref2) a 0,19–0,21 W (patente) | 0,17 W | **bien**; "mangos más grandes" ya se cumplió en largo |
| Unión mango–cuerpo | curva S larga (ref2) o esquina que se abre 33° (patente) | arco de radio 18 mm con lóbulos circulares | no hay "silla" ni transición larga |

**Conclusión del diagnóstico [M]:** no falla el tamaño del mango en planta, falla **la forma de la silueta** (barril en vez de trapecio abierto; puntas que se cierran en vez de abrirse; hueco entre mangos angosto; borde de arriba en domo) y **el volumen en altura** (44 mm de alto y mangos que caen sólo 13 mm; las referencias necesitan ~55 mm y ~23 mm). La captura v3a ya mostraba lo mismo desde el costado: pared vertical recta de alto uniforme = "caja con esquinas redondeadas".

Rasgos que **sí** hacen que se vea como la referencia (de más a menos importante): 1) lados que abren hacia afuera ~16° y mangos más anchos abajo que arriba; 2) cintura abierta (0,40–0,52 W a y 0,80); 3) cuerpo central grueso y mangos que cuelgan otro 0,14 W; 4) aro del panel que se curva hacia abajo (panel plano sólo dentro del aro); 5) bumpers como orejas redondeadas en las esquinas (centros 0,19 y 0,81 W); 6) borde de arriba recto.
