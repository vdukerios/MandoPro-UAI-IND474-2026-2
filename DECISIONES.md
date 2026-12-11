# Decisiones — Mando Pro

Cada decisión se liga al requisito que la pide (ver tabla de requisitos en `README.md` §2) y a la evidencia que la respalda.
Origen de la evidencia: **[M]** medido o probado con la pieza real · **[D]** hoja de datos o documento oficial · **[S]** supuesto, sin medir.

El historial completo, con fechas y alternativas descartadas, está en [`hardware/DECISIONES_PCB_completo.md`](hardware/DECISIONES_PCB_completo.md).

## Electrónica

| # | Decisión | Requisito | Evidencia |
| :-- | :-- | :-- | :-- |
| E1 | Microcontrolador **RP2350-Plus** con firmware **GP2040-CE** | R3, R5 | GP2040-CE trae XInput, pantalla I²C y sticks listos, y separa entradas (núcleo 0) de pantalla (núcleo 1) [D]. Probado en el mando armado: Windows lo reconoce como mando Xbox [M] |
| E2 | Sticks leídos por un **conversor ADS1115 externo** (I²C), no por el ADC del micro | R2 | La RP2350-Plus solo saca 3 entradas analógicas (GP29 mide la batería de la propia placa) y 2 sticks necesitan 4; el ADS1115 da 4 canales de 16 bits [D]. Sticks funcionando en el mando [M] |
| E3 | **Todos los componentes de agujero pasante**, PCB de 2 capas sin ensamblaje | R8 | El equipo suelda a mano; pedido JLCPCB sin ensamblaje. ERC 0 errores, DRC 0 errores / 0 sin conectar (`hardware/verificacion/`) [M] |
| E4 | Micro en la **cara inferior, horizontal**, ahora **enchufado en cabezales hembra** (no soldado) | R8 | Es el único hueco de 51 × 21 mm libre bajo la placa [D]. El primer micro se dañó y hubo que cambiarlo: enchufado se reemplaza sin desoldar (ver `hardware/CAMBIOS.md`) [M] |
| E5 | **Sin conector USB en la PCB**: salida por extensor USB-C a una hembra de panel en la carcasa | R3 | La RP2350-Plus no saca D+/D− a sus pines, solo a puntos de prueba diminutos [D]. Extensor medido: enchufe 10,3 × 19 mm, cable Ø3,5 × 32 cm [M] |
| E6 | Dos buses I²C separados: **I2C0 pantalla (GP20/21)**, **I2C1 conversor (GP6/7)** | R4, R5 | Evita que el refresco de la pantalla retrase la lectura de sticks. Pull-ups 4,7 kΩ en ambos [D] |
| E7 | GP9 reservado a la señal "dato listo" del ADS1115 | R6 | Permite en el futuro leer los sticks apenas hay dato, sin cambiar la placa [D] |
| E8 | Pulsadores 6×6 conectados **en diagonal** | R1, R8 | Funciona con cualquier fabricante del pulsador genérico [D]. 15/15 botones probados [M] |

## Firmware

| # | Decisión | Requisito | Evidencia |
| :-- | :-- | :-- | :-- |
| F1 | Compilar GP2040-CE desde **`main`** (commit `f8ad474`), no la versión publicada | R2 | El soporte del ADS1115 no existe en v0.7.12 [D]. Compilado y cargado: `firmware/GP2040-CE_MandoPro.uf2` [M] |
| F2 | **Menú propio en la pantalla**: zona muerta circular, curva lineal/suave/agresiva, invertir, calibrar centro, rotar stick, velocidad de lectura | R4 | Etapa 1 cargada y confirmada en el mando (2026-11-29) [M]. Prueba de la forma de los sticks en PC: `firmware/pruebas/test_stickshape.cpp` |
| F3 | Lectura de sticks configurable **32 / 20 / 12 ms por eje** (antes fija en 32) | R6 | El chip lee hasta 860 muestras/s [D]; no bajar de ~2,5 ms por canal (el código no espera el dato) [S] |
| F4 | Abrir el menú con **Select + Start** (no con Home) y quitar los atajos Select+Start+flecha | R4 | Home seguiría enviando "Guía" a Windows; los atajos de fábrica cambiaban el modo de cruceta sin querer [M] |
| F5 | Ajustes de sticks también expuestos por el **configurador web** | R4 | Permite centrar y rotar los sticks desde el PC aunque la pantalla falle o esté desconectada; se usó durante una falla temporal de la pantalla (`firmware/herramientas/centrar_stick_derecho.py`) [M] |
| F6 | Mientras el menú está abierto, **no se envía nada al PC** | R5 | Evita movimientos involuntarios en el juego al navegar [M] |

## Forma y carcasa

| # | Decisión | Requisito | Evidencia |
| :-- | :-- | :-- | :-- |
| C1 | **TAPA = panel central plano** (sticks, botones, pantalla) + **BASE = cuerpo de mano redondeado** | R7 | Elegido a partir de 2 referencias de gamepads; la "losa plana" del plano original fue rechazada por incómoda. Forma ajustada a la silueta de referencia (coincidencia del 93 % vista desde arriba) [M] |
| C2 | **Mangos a 35°** con pendiente suave (máx. 40°) y fondo plano para el micro enchufado | R7 | Versiones v3 a v13 comparadas en planta, perfil y secciones contra la referencia; las de mangos cortos o tipo barril se rechazaron. Vigente: v13 [M] |
| C3 | BASE partida en **BASE_SUPERIOR + BASE_INFERIOR** con unión lengüeta/ranura | R8 | El cuerpo entero no cabe en la cama de 225 mm ni se imprime sin soportes inaccesibles [M] |
| C4 | **Tornillos ocultos por abajo** (M2,5) | R7 | Tornillos visibles arriba rechazados por estética y tacto [M] |
| C5 | **PLA** en 4 colores, símbolos al ras multicolor (sin pintura ni pegatinas) | R7, R8 | Disponible en la impresora del equipo con AMS; trazos ≥ 0,88 mm para boquilla 0,4 [D] |
| C6 | Botones con **enchufe Ø3,8 sobre el émbolo** del pulsador y llave anti-giro | R1 | Émbolo medido Ø3,5, recorrido 0,2 mm [M]; diámetro del hueco elegido con la probeta (`cad/probeta/`) |
| C7 | Sticks KY-023 **atornillados a la TAPA** (4 postes M3), no a la PCB | R2, R7 | Medidas reales del módulo: 33,7 × 27 mm, cubo 16,2 mm [M]; abertura Ø25,6 limitada por los potenciómetros [M] |
| C8 | Pantalla **bajada 4,75 mm** y montada con 4 tornillos M2 en la TAPA | R4 | Agujeros medidos a 21,0 × 21,75 mm entre centros [M]; deja la pantalla al ras de la bajada del panel |
| C9 | Bumpers LB/RB como **balancín horizontal** que empuja un pulsador de ángulo recto | R1, R7 | El pulsador de hombro empuja en horizontal [M]; sobresale 2 mm en reposo |

## Abiertas o asumidas sin medir

- LB/RB apretados 1–3 % del tiempo en reposo en una prueba: sin causa encontrada.
- Ajuste fino de holguras de botones: depende de la impresora; repetir la probeta si se cambia de equipo.
