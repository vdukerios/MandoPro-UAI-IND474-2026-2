# Hardware — PCB del Mando Pro

| Ruta | Qué es |
| :-- | :-- |
| `kicad/MANDO_PRO_THT.kicad_pro` | Proyecto KiCad 10 (esquemático y PCB). Abrir con este archivo; las librerías propias están al lado |
| `fabricacion/MANDO_PRO_THT_gerbers.zip` | Paquete de producción que se subió a JLCPCB (Gerbers + taladros) |
| `fabricacion/prueba_1a1_*.pdf` | Plantillas 1:1 para comprobar piezas antes de pedir |
| `verificacion/` | ERC (0 errores), DRC (0 errores, 0 sin conectar), vistas 3D y de cobre |
| `BOM.csv` | Lista de materiales con fabricante y MPN (incluye piezas fuera de la PCB) |
| `CAMBIOS.md` | Qué cambió entre lo fabricado y el prototipo, y por qué |
| `bringup/BRINGUP.md` | Montaje, procedimiento de puesta en marcha, mediciones y fotos de la placa |
| `ESPECIFICACION_PCB.md` | Especificación de la placa |
| `DECISIONES_PCB_completo.md` | Historial completo de decisiones de la placa |

Pedido JLCPCB: 2 capas, FR-4, 1,6 mm, HASL sin plomo, verde/blanco, 5 unidades, sin ensamblaje.
Nota sobre MPN: las piezas genéricas (pulsadores, resistencias, módulos) no tienen fabricante único; se anota el chip o la norma que las define y hay que completar el código del vendedor donde dice "completar".
