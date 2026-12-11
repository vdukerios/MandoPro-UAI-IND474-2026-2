# Firmware — Mando Pro

Base: [GP2040-CE](https://github.com/OpenStickCommunity/GP2040-CE) (licencia MIT), rama `main`, commit **`f8ad474`** (2026-11-17). La versión publicada v0.7.12 **no** sirve: no trae el soporte del conversor ADS1115.

## Contenido

| Ruta | Qué es |
| :-- | :-- |
| `GP2040-CE_MandoPro.uf2` | **Firmware listo para cargar** (compilado 2026-12-11) |
| `MandoPro/BoardConfig.h` | **Archivo de pines** de la placa (botones, I²C, conversor, atajos) |
| `MandoPro/MandoPro.cmake` | Objetivo de compilación: Pico 2 / RP2350 ARM |
| `cambios_gp2040/mandopro.patch` | Todos los cambios hechos a archivos existentes de GP2040-CE (15 archivos) |
| `cambios_gp2040/archivos_nuevos/` | Archivos creados por el equipo: menú del Mando Pro (`MandoProScreen`) y forma de los sticks (`stickshape.h`) |
| `Dockerfile` | Entorno de compilación reproducible (Ubuntu 24.04 + Pico SDK 2.3.1) |
| `herramientas/` | Scripts de prueba en PC (ver abajo) |
| `pruebas/` | Pruebas automáticas de la lógica de sticks |
| `video/` | Video del producto funcionando |

### Qué cambiamos respecto a GP2040-CE

- **Menú en pantalla** (Select + Start): zona muerta central circular sin salto, zona de borde, curva lineal/suave/agresiva, invertir ejes, calibrar centro, rotar stick, ver sticks en vivo, rebote de botones y frecuencia de lectura de sticks (32/20/12 ms por eje). Al salir pregunta si guardar.
- **Conversor ADS1115:** frecuencia de lectura configurable y aplicación de zonas muertas y curvas por stick.
- **Configurador web:** expone los ajustes nuevos y lecturas crudas de los sticks (`/api/getStickRaw`), para ajustar desde el PC.
- Ajustes nuevos guardados en la memoria del mando (`proto/config.proto`).

## Cómo compilar

Requisitos: Docker y git.

```bash
# 1. Código base en el commit exacto
git clone https://github.com/OpenStickCommunity/GP2040-CE.git src
cd src && git checkout f8ad474 && git submodule update --init --recursive

# 2. Aplicar los cambios del Mando Pro
git apply ../cambios_gp2040/mandopro.patch
cp -r ../cambios_gp2040/archivos_nuevos/* .
mkdir -p configs/MandoPro && cp -r ../MandoPro/* configs/MandoPro/
cd ..

# 3. Compilar (≈ 12 min)
docker build -t mandopro-build .
mkdir -p salida
docker run --rm -v "$PWD/src:/src" -v "$PWD/salida:/salida" \
  -e PICO_SDK_PATH=/pico-sdk -e GP2040_BOARDCONFIG=MandoPro mandopro-build \
  bash -c "cp -r /src /work && cd /work && cmake -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build --parallel 8 && cp build/*.uf2 /salida/"
```

En Windows con Git Bash, anteponer `MSYS_NO_PATHCONV=1` al `docker run` y usar `$(pwd -W)` en lugar de `$PWD`.
Resultado: `salida/GP2040-CE_0.0.0_MandoPro.uf2`.

## Cómo cargar

1. **Modo de carga**, una de estas:
   - Mando funcionando: mantener **Select + X + Y** ~4 s.
   - Configurador web: enchufar manteniendo **Start** → `http://192.168.7.1` → reiniciar en modo carga (API `POST /api/reboot` con `{"bootMode":2}`).
   - Micro fuera de la placa: mantener **BOOT** al enchufar.
2. Aparece la unidad `RP2350`. Copiar `GP2040-CE_MandoPro.uf2`. El mando se reinicia solo.
3. Primera vez: enchufar con **B** apretado para dejarlo en modo Xbox (XInput).

> Los ajustes guardados sobreviven a una recarga de firmware. Un micro usado puede traer configuraciones viejas: revisar el modo de cruceta en el configurador web.

## Uso del menú

| Acción | Botón |
| :-- | :-- |
| Abrir / cerrar | Select + Start |
| Moverse | Stick o cruceta |
| Elegir | R3 o A |
| Volver | Home o B |

Mientras el menú está abierto el mando no envía nada al PC.

## Herramientas de prueba (Python 3, Windows)

| Script | Para qué |
| :-- | :-- |
| `herramientas/probar_vivo.py` | Ventana en vivo con botones y sticks; guarda el resultado al cerrar |
| `herramientas/probar_reposo.py [segundos]` | Detecta entradas que aparecen apretadas sin tocar el mando |
| `herramientas/centrar_stick_derecho.py` | Rota y centra el stick derecho por el configurador web (sin usar la pantalla) |
| `herramientas/ajustar_atajos.py` | Quita los atajos de fábrica en un mando ya usado |
| `pruebas/test_rotacion_stick.py` | Comprueba la tabla de rotación del stick (0/90/180/270°) |
| `pruebas/test_stickshape.cpp` | Comprueba zona muerta y curvas en el PC |

## Video

[`video/MandoPro_funcionando.mp4`](video/MandoPro_funcionando.mp4) (19 s): el mando conectado al PC, Windows lo reconoce como control Xbox y la pantalla muestra el arranque y el menú.
