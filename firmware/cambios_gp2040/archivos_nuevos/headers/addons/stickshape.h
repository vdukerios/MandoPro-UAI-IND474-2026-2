#ifndef _STICKSHAPE_H_
#define _STICKSHAPE_H_

// Mando Pro: forma de un stick (centro calibrado, zona muerta circular sin salto,
// borde, curva). Sin dependencias para poder probarla en el PC (firmware/pruebas).

#include <cmath>
#include <cstdint>

enum StickCurve : uint32_t { STICK_CURVE_LINEAR = 0, STICK_CURVE_SOFT = 1, STICK_CURVE_AGGRESSIVE = 2 };

struct StickShapeParams {
    uint16_t centerX, centerY;  // lectura en reposo (0..65535)
    bool invertX, invertY;
    uint32_t innerPct;          // zona muerta del centro, % del recorrido
    uint32_t outerPct;          // desde este % ya cuenta como tope
    uint32_t curve;             // StickCurve
};

// Lleva una lectura cruda a -1..1 usando el centro calibrado (cada lado se estira por separado).
static inline float stickNormalize(uint16_t raw, uint16_t center) {
    float d = (float)raw - (float)center;
    float span = d >= 0 ? 65535.0f - center : (float)center;
    return span > 0 ? d / span : 0.0f;
}

static inline uint16_t stickToOutput(float n, uint16_t mid) {
    if (n > 1.0f) n = 1.0f;
    if (n < -1.0f) n = -1.0f;
    float v = n >= 0 ? mid + n * (65535.0f - mid) : mid + n * mid;
    return (uint16_t)lroundf(v);
}

static inline void stickShape(uint16_t rawX, uint16_t rawY, const StickShapeParams& p, uint16_t mid,
                              uint16_t& outX, uint16_t& outY) {
    float x = stickNormalize(rawX, p.centerX);
    float y = stickNormalize(rawY, p.centerY);
    if (p.invertX) x = -x;
    if (p.invertY) y = -y;

    float inner = p.innerPct / 100.0f;
    float outer = p.outerPct / 100.0f;
    if (outer <= inner) outer = inner + 0.01f;

    float m = sqrtf(x * x + y * y);
    if (m <= inner) { outX = mid; outY = mid; return; }

    // El recorrido útil empieza en 0 justo al salir de la zona muerta (sin salto).
    float t = (m - inner) / (outer - inner);
    if (t > 1.0f) t = 1.0f;
    if (p.curve == STICK_CURVE_SOFT) t = t * t;               // más fino cerca del centro
    else if (p.curve == STICK_CURVE_AGGRESSIVE) t = sqrtf(t); // responde antes

    float k = t / m;
    outX = stickToOutput(x * k, mid);
    outY = stickToOutput(y * k, mid);
}

#endif
