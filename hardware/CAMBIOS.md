# CAMBIOS — hardware del Mando Pro

Qué cambió entre el diseño enviado a fabricar y el prototipo que se entrega, por qué y qué evidencia lo respalda. Lo más reciente arriba.

| Fecha | Cambio | Por qué | Afecta a |
| :-- | :-- | :-- | :-- |
| 2026-11-29 | **Micro enchufado en cabezales hembra** (pines a 15 mm de la placa) en vez de soldado | Tras perder un micro (ver 2026-11-27) se quiso poder cambiarlo sin desoldar | BASE_INFERIOR rehecha con fondo plano más hondo (v13) |
| 2026-11-29 | **Pantalla montada sobre la placa con cabezal**, 4,75 mm más baja, atornillada a la TAPA con 4 × M2 | La pantalla quedaba alta frente a la ventana; se fija mejor en la TAPA | TAPA: bajada suave alrededor de la ventana, montura y bolsillo de soldaduras |
| 2026-11-29 | **Salida USB-C movida** a una hembra de panel en la pared superior, bajo LB; cable de 32 cm enrollado bajo la cruceta | La hembra de panel (26 mm de largo) chocaba con la placa en el frente | BASE: hueco de panel y salida vieja tapada |
| 2026-11-27 | **Reemplazo del módulo ADS1115** | Corto entre VDD y GND en el módulo [M]: los sticks no leían | Ninguno (mismo módulo) |
| 2026-11-27 | **Reemplazo del micro RP2350-Plus** por uno reciclado | RUN con fuga a GND: 1,7 Ω, luego ≈ 8 kΩ tras limpiar [M]; el micro quedaba detenido | Ninguno. El micro reciclado traía ajustes guardados (cruceta como stick derecho): se corrigieron por el configurador web |
| 2026-11-24 | **Sticks KY-023 atornillados a la TAPA** (4 postes M3 por stick), no sujetos a la PCB | Medidas reales del módulo [M]; deja el stick centrado en su abertura | TAPA: postes y aberturas Ø25,6 |
| 2026-10-27 | PCB **toda de agujero pasante** (THT), versión `MANDO_PRO v1.0-THT` | El equipo suelda a mano y el pedido es sin ensamblaje | Placa enviada a fabricar (esta carpeta) |
| 2026-10-23 | Micro con cabezales de 40 pines; ADS1115 en módulo enchufable (JA1); resistencias axiales | Reemplaza la versión con piezas de montaje superficial | Huellas y BOM |

## Diferencias que quedan entre la PCB fabricada y el prototipo

- La PCB **no se modificó** después de fabricarla: ningún corte de pista ni puente.
- El micro va en cabezales hembra (BOM: `CAB1`), no soldado como dice el paso 5 del montaje original.
- Hay raspaduras con cobre expuesto cerca de JA1: taparlas con barniz o cinta Kapton.

Historia completa de la placa (auditorías, alternativas descartadas): [`DECISIONES_PCB_completo.md`](DECISIONES_PCB_completo.md).
