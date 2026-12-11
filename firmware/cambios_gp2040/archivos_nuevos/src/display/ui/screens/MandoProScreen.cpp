#include "MandoProScreen.h"
#include "storagemanager.h"

void drawStickGauge(GPGFX* r, uint16_t cx, uint16_t cy, uint16_t radius, uint16_t x, uint16_t y, uint32_t innerPct) {
    r->drawEllipse(cx, cy, radius, radius, 1, 0);
    uint16_t ri = radius * innerPct / 100;
    if (ri > 0) r->drawEllipse(cx, cy, ri, ri, 1, 0);
    int32_t px = cx + ((int32_t)x - GAMEPAD_JOYSTICK_MID) * radius / 32768;
    int32_t py = cy + ((int32_t)y - GAMEPAD_JOYSTICK_MID) * radius / 32768;
    r->drawEllipse(px, py, 2, 2, 1, 1);
}

std::string mandoProProfileName(uint32_t profileNumber) {
    Storage& s = Storage::getInstance();
    const char* label = "";
    if (profileNumber <= 1) label = s.getGpioMappings().profileLabel;
    else if (profileNumber - 2 < s.getProfileOptions().gpioMappingsSets_count)
        label = s.getProfileOptions().gpioMappingsSets[profileNumber - 2].profileLabel;
    return label[0] ? std::string(label) : "Perfil " + std::to_string(profileNumber);
}

// Dibujo del mando a pantalla completa, calcado del render del Mando Pro (escala ~0,106 px por px del render).
// Contorno: mitad izquierda, de arriba al centro inferior; la derecha es su espejo (x -> 128 - x).
static const uint8_t kOutline[][2] = {
    {64, 2}, {31, 2}, {26, 4}, {22, 8}, {20, 16}, {18, 27}, {17, 38}, {17, 48}, {17, 55},
    {20, 60}, {26, 62}, {33, 61}, {38, 58}, {41, 52}, {45, 46}, {49, 44}, {55, 43}, {64, 43},
};

void MandoProScreen::drawScreen() {
    GPGFX* r = getRenderer();
    const GamepadState& s = getProcessedGamepad()->state;

    const int n = sizeof(kOutline) / sizeof(kOutline[0]);
    for (int i = 0; i + 1 < n; i++) {
        r->drawLine(kOutline[i][0], kOutline[i][1], kOutline[i + 1][0], kOutline[i + 1][1], 1, 0);
        r->drawLine(128 - kOutline[i][0], kOutline[i][1], 128 - kOutline[i + 1][0], kOutline[i + 1][1], 1, 0);
    }
    r->drawRectangle(56, 12, 69, 21, 1, 0); // pantalla

    auto press = [&](uint16_t x, uint16_t y, bool on) { r->drawEllipse(x, y, 2, 2, 1, on ? 1 : 0); };
    auto stick = [&](uint16_t cx, uint16_t cy, uint16_t x, uint16_t y, bool click) {
        r->drawEllipse(cx, cy, 7, 7, 1, 0);
        int32_t px = cx + ((int32_t)x - GAMEPAD_JOYSTICK_MID) * 5 / 32768;
        int32_t py = cy + ((int32_t)y - GAMEPAD_JOYSTICK_MID) * 5 / 32768;
        r->drawEllipse(px, py, click ? 3 : 1, click ? 3 : 1, 1, 1);
    };
    // La cruceta se lee del boton fisico: en lo que va al PC puede venir convertida en stick
    auto arrow = [&](uint8_t mask) { return (s.dpadOriginal & mask) != 0; };

    r->drawPill(29, 0, 42, 3, 1, (s.buttons & GAMEPAD_MASK_L1) ? 1 : 0); // LB
    r->drawPill(86, 0, 99, 3, 1, (s.buttons & GAMEPAD_MASK_R1) ? 1 : 0); // RB
    stick(39, 18, s.lx, s.ly, s.buttons & GAMEPAD_MASK_L3);
    stick(79, 29, s.rx, s.ry, s.buttons & GAMEPAD_MASK_R3);
    press(45, 26, arrow(GAMEPAD_MASK_UP));   press(45, 36, arrow(GAMEPAD_MASK_DOWN));
    press(40, 31, arrow(GAMEPAD_MASK_LEFT)); press(50, 31, arrow(GAMEPAD_MASK_RIGHT));
    press(89, 13, s.buttons & GAMEPAD_MASK_B4); press(89, 23, s.buttons & GAMEPAD_MASK_B1); // Y, A
    press(84, 18, s.buttons & GAMEPAD_MASK_B3); press(94, 18, s.buttons & GAMEPAD_MASK_B2); // X, B
    press(57, 30, s.buttons & GAMEPAD_MASK_S1); press(63, 30, s.buttons & GAMEPAD_MASK_A1); // Select, Home
    press(69, 30, s.buttons & GAMEPAD_MASK_S2);                                             // Start

    // Como abrir el menu: lineas desde Select y Start hasta el texto, entre las empunaduras
    r->drawLine(57, 33, 61, 44, 1, 0);
    r->drawLine(69, 33, 65, 44, 1, 0);
    r->drawTextAt(49, 46, "SE+ST");
    r->drawTextAt(52, 55, "MENU");
}
