"""Beim Backen muss ein Kind in die Mehlschüssel niesen. Eine riesige Wolke – und alle sind weiß bis auf die Augen."""
import math

from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "mehlwolke"
TITEL = "Hatschi!"
MODELL = "Opus 5.5"

NIESER = 78
LEUTE = [("kind_rot", 18, False), ("kind_pink", 45, True), ("opa", 56, True), ("welpe", 5, False)]


def weiss(farben):
    return {c: (15, 15, 20) if sum(v) < 130 else (235, 238, 245) if v[0] < 200 or v[1] < 60 else (235, 215, 205) for c, v in farben.items()}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(23, 9, 18, 1, (190, 100, 30))
        b.rechteck(24, 10, 2, 4, (130, 62, 12))
        b.rechteck(38, 10, 2, 4, (130, 62, 12))


def extra(bild, f, leer):
    voll = f < NIESER
    if voll:
        bild.rechteck(28, 5, 8, 1, WEISS)
        bild.rechteck(29, 4, 6, 1, WEISS)
    bild.rechteck(27, 6, 10, 2, (0, 130, 220))
    bild.rechteck(28, 8, 8, 1, (0, 90, 170))
    if f >= NIESER + 10:
        bild.rechteck(23, 8, 18, 1, (235, 238, 245))
        bild.rechteck(27, 6, 10, 2, (0, 130, 220))
        for name, x, links in LEUTE:
            haltung = "steht"
            huepf = 0
            if name == "welpe":
                if f >= 190:
                    continue
            elif f >= 206:
                huepf = round(2 * abs(math.sin((f + x) / 2.7)))
                haltung = "jubelt" if name != "opa" else "steht"
            z, farben = gestalt(name, haltung)
            b = max(map(len, z))
            blinzelt = f < 200 and (f + x) % 30 < 3
            fw = weiss(farben)
            if blinzelt:
                fw = {c: (235, 238, 245) if v == (15, 15, 20) else v for c, v in fw.items()}
            bild.figur(x - b // 2, 14 - len(z) - huepf, z, fw, spiegeln=links)
        if f >= 190:                            # der Welpe schüttelt sich sauber
            z, farben = gestalt("welpe")
            bild.figur(2 + (f // 2 % 2 if f < 214 else 0), 14 - len(z), z, farben)
            if f < 214:
                for k in range(8):
                    u = (f + k * 5) % 12
                    w = k * 0.8
                    bild.setze(5 + math.cos(w) * u, 9 - math.sin(w) * u * 0.7, WEISS)
    u = f - NIESER
    if 0 <= u < 60:                             # die Wolke
        r = zwischen(u, 0, 14, 2, 46)
        for y in range(16):
            for x in range(64):
                d = math.hypot((x - 32), (y - 6) * 1.5) + 2.2 * math.sin(x * 0.9 + u * 0.3) + 1.5 * math.sin(y * 1.3)
                if d < r:
                    # der Staub setzt sich: von oben nach unten wird es wieder klar
                    if u < 22 or y + 1.6 * math.sin(x * 0.5) + math.sin(x * 1.1 + 2) > (u - 24) * 0.7:
                        bild.px[y][x] = (165, 170, 190)


bilder = szene("kammer", [
    *[fig(n, P(0, x, **(L if links else R)), P(NIESER + 12, x)) for n, x, links in LEUTE]],
    [eff("note", 14, 24, 45, 1), eff("ausruf", 56, 20, 18, 1), eff("funken", 30, 24, 32, 3), eff("ausruf", NIESER - 2, 12, 24, 1)], hinten=hinten, extra=extra)
