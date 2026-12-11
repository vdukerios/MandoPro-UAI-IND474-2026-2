#ifndef _MANDOPROSCREEN_H_
#define _MANDOPROSCREEN_H_

#include "GPGFX_UI_widgets.h"

// Mando Pro: pantalla principal (modo y perfil arriba, sticks en vivo, botones apretados)
class MandoProScreen : public GPScreen {
    public:
        MandoProScreen() {}
        MandoProScreen(GPGFX* renderer) { setRenderer(renderer); }
        virtual ~MandoProScreen() {}
        virtual int8_t update() { return -1; }
        virtual void init() { getRenderer()->clearScreen(); }
        virtual void shutdown() { clearElements(); }
    protected:
        virtual void drawScreen();
};

// Un stick: aro del recorrido, aro de la zona muerta y punto con la posicion que recibe el PC
void drawStickGauge(GPGFX* r, uint16_t cx, uint16_t cy, uint16_t radius, uint16_t x, uint16_t y, uint32_t innerPct);

// Nombre del perfil en uso ("Perfil N" si no tiene)
std::string mandoProProfileName(uint32_t profileNumber);

#endif
