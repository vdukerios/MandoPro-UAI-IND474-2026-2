# CAD — Mando Pro

Unidades: mm. Diseñado en Fusion 360 (documento "MAndo Pro"), alrededor de la PCB terminada.

## Contenido

| Ruta | Qué es |
| :-- | :-- |
| `fusion/MandoPro.f3d` | Modelo completo de Fusion 360 (TAPA, BASE, BOTONES, BUMPERS y referencias de placa, micro, sticks y pantalla). Abrir con Fusion: Archivo → Abrir → Abrir desde mi equipo |
| `fusion/PCB_MANDO_PRO_con_componentes.step` | STEP de la PCB con sus componentes, usado como referencia en Fusion |
| `stl/` | **Un STL por pieza** (32 archivos, ver tabla) |
| `impresion_3mf/` | Placas de impresión para Bambu Studio con orientación, soportes y colores ya puestos; instrucciones en `LEEME.txt` |
| `probeta/` | Probeta de holguras botón–émbolo y su instrucción |
| `FICHA_CMF.md` | Color, material y acabado de cada pieza |
| `render/` | Renders del producto, 1920 × 1080, sacados de Fusion: [tres cuartos](render/01_tres_cuartos.png), [trasera con LB, RB y USB-C](render/02_trasera_bumpers_usb.png) y [superior](render/03_superior.png) |

## Piezas (`stl/`)

| Pieza | Archivos | Cant. | Color |
| :-- | :-- | :-- | :-- |
| TAPA (panel central) | `TAPA.stl` | 1 | Negro |
| BASE superior | `BASE_SUPERIOR.stl` | 1 | Negro |
| BASE inferior | `BASE_INFERIOR.stl` | 1 | Negro |
| Botones A, B, X, Y | `BTN_A/B/X/Y.stl` + símbolo `IDENT_A/B/X/Y.stl` | 4 | Naranja + negro |
| Flechas | `BTN_DU/DL/DR/DD.stl` + `IDENT_DU/DL/DR/DD.stl` | 4 | Rojo + negro |
| Select, Home, Start | `BTN_SEL/HOM/STA.stl` + `IDENT_SEL, IDENT_SEL2, IDENT_HOM, IDENT_STA` | 3 | Negro + naranja / blanco / rojo |
| Bumpers LB, RB | `BUMPER_LB/RB.stl` + `IDENT_LB_1/2`, `IDENT_RB_1/2` | 2 | Rojo / naranja + negro |

Los `IDENT_*` son los símbolos al ras: se imprimen en el mismo trabajo que su botón, en otro filamento (impresora multicolor). Los STL de botones están en el sistema de coordenadas del ensamble; los 3MF ya traen la orientación de impresión.

## Holguras de diseño

| Unión | Holgura |
| :-- | :-- |
| Botón ↔ émbolo del pulsador (Ø3,5 medido) | Enchufe Ø3,8 × 1,5 de hondo, entrada cónica Ø4,3 |
| Ventana de pantalla ↔ vidrio | 0,025 por lado |
| Módulo de pantalla ↔ montura | 0,10 |
| Compensación de pie de elefante recomendada | 0,15 |

## Tornillería

| Unión | Tornillo |
| :-- | :-- |
| TAPA ↔ BASE (ocultos por abajo) | M2,5 × ~28 |
| Stick KY-023 ↔ TAPA (4 por stick) | M3, desde atrás |
| Pantalla ↔ TAPA (4) | M2 × 3 autorroscante |

