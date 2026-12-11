// Prueba en el PC de la forma de los sticks (headers/addons/stickshape.h).
// Se compila con: g++ -I../src/headers/addons test_stickshape.cpp && ./a.out
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include "stickshape.h"

static const uint16_t MID = 0x7FFF;

int main() {
    StickShapeParams p = {MID, MID, false, false, 10, 95, STICK_CURVE_LINEAR};
    uint16_t x, y;

    // En reposo y dentro de la zona muerta: centro exacto
    stickShape(MID, MID, p, MID, x, y); assert(x == MID && y == MID);
    stickShape(MID + 3000, MID, p, MID, x, y); assert(x == MID);   // ~9 %

    // Justo al salir de la zona muerta: cerca de 0, sin salto
    stickShape(MID + 3700, MID, p, MID, x, y); assert(abs((int)x - MID) < 500);

    // Pasado el borde: tope
    stickShape(65535, MID, p, MID, x, y); assert(x == 65535);
    stickShape(0, MID, p, MID, x, y); assert(x == 0);

    // Centro calibrado corrido: esa lectura cuenta como reposo y aun llega a los topes
    p.centerX = 30000;
    stickShape(30000, MID, p, MID, x, y); assert(x == MID);
    stickShape(0, MID, p, MID, x, y); assert(x == 0);
    stickShape(65535, MID, p, MID, x, y); assert(x == 65535);
    p.centerX = MID;

    // Invertir
    p.invertY = true;
    stickShape(MID, 65535, p, MID, x, y); assert(y == 0);
    p.invertY = false;

    // Curvas a mitad de recorrido: suave < lineal < agresiva
    uint16_t lin, soft, agr;
    stickShape(MID + 18000, MID, p, MID, lin, y);
    p.curve = STICK_CURVE_SOFT;       stickShape(MID + 18000, MID, p, MID, soft, y);
    p.curve = STICK_CURVE_AGGRESSIVE; stickShape(MID + 18000, MID, p, MID, agr, y);
    assert(soft < lin && lin < agr);

    // Diagonal a fondo: no se sale del rango
    p.curve = STICK_CURVE_LINEAR;
    stickShape(65535, 65535, p, MID, x, y); assert(x > MID && y > MID);

    puts("stickshape OK");
    return 0;
}
