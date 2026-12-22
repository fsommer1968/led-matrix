"""Der große Zeiger der Uhr muss noch einmal ganz herum und läuft dem kleinen hinterher, der oben sehnsüchtig wartet. Um Mitternacht treffen sie sich endlich ganz oben, ein Herz steigt auf, und rundherum platzt das Feuerwerk."""
import math

from szene import blume, szene
from _pfad import pfad

NAME = "zeigerkuss"
TITEL = "Der Zeigerkuss"
MODELL = "Opus 5.6"

HIMMEL, BLATT, RAND, SCHNEE, MARKE = (4, 5, 32), (172, 164, 136), (190, 100, 0), (240, 245, 255), (40, 26, 60)
GROSS, KLEIN, HAAR, AUGE, WANGE, MUND = (30, 130, 255), (255, 85, 135), (255, 165, 0), (8, 6, 20), (255, 40, 70), (110, 0, 30)
MX, MY, R = 31.5, 18, 17
LANG, KURZ = 11.5, 9                               # der kleine Zeiger ist kürzer und streckt sich erst zum Kuss
KUSS, ENDE = 160, 240
# Winkel in Grad, 0 = zwölf Uhr, im Uhrzeigersinn
GW = [(0, 36, 0), (20, 36, 0), (66, 106, 0), (100, 252, 0), (150, 328, 0), (KUSS, 345.5, 0)]
KW = [(0, -40, 0), (20, -40, 0), (146, 10, 0), (KUSS, 14.5, 0)]
RAKETEN = ((168, 7, 5, (255, 200, 0)), (176, 56, 5, (255, 60, 40)), (190, 9, 10, (0, 200, 255)), (198, 55, 10, (60, 255, 90)), (208, 6, 5, (255, 0, 160)), (214, 57, 5, (190, 90, 255)))


def ort(winkel, lang=LANG):
    w = math.radians(winkel)
    return MX + lang * math.sin(w), MY - lang * math.cos(w)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for y in range(16):
            for x in range(12, 52):
                d = math.dist((x, y), (MX, MY))
                if d <= R - 1:
                    b.setze(x, y, BLATT)
                elif d <= R + 0.4:
                    b.setze(x, y, SCHNEE if y < 3 else RAND)
        for g in (-60, -30, 30, 60):
            x, y = ort(g, 14.8)
            b.rechteck(round(x - 0.5), round(y - 0.5), 2, 1, MARKE)
        b.rechteck(31, 2, 2, 2, MARKE)                  # die Zwölf, die Neun und die Drei sind dicker
        b.rechteck(16, 14, 2, 2, MARKE)
        b.rechteck(46, 14, 2, 2, MARKE)


def zeiger(bild, winkel, lang, farbe, blick, art, haar=False):
    """Ein Zeiger mit Gesicht: der Arm aus der Mitte, oben der runde Kopf 6×6."""
    x, y = ort(winkel, lang)
    if y > 19:
        return
    for dx in (0, 1):
        bild.linie(31 + dx, MY, round(x - 0.5) + dx, round(y), farbe)
    x0, y0 = round(x - 2.5), round(y - 3)
    bild.rechteck(x0 + 1, y0, 4, 6, farbe)
    bild.rechteck(x0, y0 + 1, 6, 4, farbe)
    if haar:                                            # der kleine Zeiger trägt ein Krönchen
        bild.rechteck(x0 + 1, y0 - 1, 1, 2, HAAR)
        bild.rechteck(x0 + 4, y0 - 1, 1, 2, HAAR)
        bild.rechteck(x0 + 2, y0, 2, 1, HAAR)
    if art == "kuss":
        bild.rechteck(x0 + 1, y0 + 2, 1, 1, AUGE)
        bild.rechteck(x0 + 4, y0 + 2, 1, 1, AUGE)
        bild.setze(x0 + (0 if blick < 0 else 5), y0 + 4, MUND)
        bild.setze(x0 + (3 if blick > 0 else 2), y0 + 4, WANGE)
        return
    for ax in (1, 3):
        bild.rechteck(x0 + ax + (1 if blick > 0 else 0), y0 + 2, 1, 2, AUGE)
    bild.setze(x0 + 2 + (1 if blick > 0 else 0), y0 + 4, MUND)


def extra(bild, f, leer):
    gw, kw = pfad(f, GW)[0], pfad(f, KW)[0]
    kuss = f >= KUSS
    if kuss:
        for t, x, y, farbe in RAKETEN:
            blume(bild, f, t, x, y, farbe, 5)
    if f < 64:
        kb = 1
    elif f < 84:
        kb = 1 if (f // 10) % 2 else -1
    else:
        kb = -1
    lang = pfad(f, [(148, KURZ, 0), (KUSS, LANG, 0)])[0]
    zeiger(bild, kw, lang, KLEIN, -1 if kuss else kb, "kuss" if kuss else "", haar=True)
    zeiger(bild, gw, LANG, GROSS, 1 if kuss or f >= 100 else -1, "kuss" if kuss else "")
    bild.rechteck(30, 15, 4, 1, RAND)                   # die Achse
    x, y = ort(gw)
    if 122 <= f < KUSS - 6 and (f // 4) % 3:            # er schwitzt vor Eile
        bild.setze(x - 5, y - 2 + (f // 4) % 3, (0, 140, 255))
        bild.setze(x - 4, y + 2 - (f // 4) % 3, (0, 140, 255))
    if kuss:
        u = f - KUSS
        gross = u > 10 and (f // 8) % 2
        herz = [".xx.xx.", "xxxxxxx", ".xxxxx.", "..xxx..", "...x..."] if gross else [".x.x.", "xxxxx", ".xxx.", "..x.."]
        bild.figur(32 - len(herz[0]) // 2, 0 if gross else 1 - min(1, u // 6), herz, {"x": (255, 20, 60)})


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
