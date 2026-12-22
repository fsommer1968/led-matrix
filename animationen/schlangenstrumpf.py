"""Die Schlange friert, die Mäuse schenken ihr eine Mütze, die passt, doch Handschuhe und Stiefel fallen einfach ab. Da stricken sie ihr den längsten Ringelstrumpf der Welt, und nur Kopf und Schwanzspitze schauen noch heraus."""
import math

from szene import eff, szene
from _form import anteil
from _stell import stell, zimmer, zu

NAME = "schlangenstrumpf"
TITEL = "Der Schlangenstrumpf"
MODELL = "Opus 5.6"

WAND = (30, 40, 104)
GRUEN, GRUEN_D, GRUEN_H = (70, 215, 90), (20, 140, 60), (190, 250, 130)
ROT, WEISS, BLAU, GELB = (255, 45, 70), (255, 255, 255), (70, 150, 255), (255, 210, 50)
RINGEL = (ROT, ROT, WEISS, GELB, GELB, WEISS)
XT, XH = 14, 48                                         # Schwanz und Hals
MUETZE, HAND, STIEFEL, DENKT, STRICKT, FERTIG, FREUT, ENDE = 18, 46, 72, 98, 116, 196, 206, 248


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def welle(x, f, froh):
    return round((1.1 if froh else 0.5) * math.sin(x * 0.42 + (f * 0.22 if froh else 0)))


def schlange(bild, f):
    kalt = f < STRICKT and not MUETZE + 14 <= f < HAND
    froh = f >= FREUT
    dx = (f // 2) % 2 if kalt else 0                    # sie zittert
    naht = XT + 3 + (XH - XT) * anteil(f, STRICKT, FERTIG) if f >= STRICKT else 0
    for k, x in enumerate((XT - 5, XT - 4, XT - 3, XT - 2, XT - 1)):
        hoch = (f // 6) % 2 if froh else 0              # die Schwanzspitze wedelt
        d = 1 if k < 3 else 2
        bild.rechteck(x + dx, 13 - d + 1 - (hoch if k < 3 else 0) - (1 if k == 0 else 0), 1, d, GRUEN)
    for x in range(XT, XH):
        y = 11 + welle(x, f, froh)
        y = min(11, y)
        if x < naht:
            bild.rechteck(x + dx, y - 1, 1, 14 - y + 1 if y < 11 else 4, RINGEL[(x - XT) // 2 % 6])
        else:
            bild.rechteck(x + dx, y, 1, 3, GRUEN)
            if (x // 2) % 3 == 0:
                bild.setze(x + dx, y + 1, GRUEN_D)
    # Hals und Kopf
    hals = naht > XH
    for k in range(6):
        bild.rechteck(XH + dx + k // 3, 11 - k, 4, 3 if k == 0 else 1, RINGEL[(k // 2 + 1) % 6] if hals and k < 4 else GRUEN)
    nick = (f // 7) % 2 if froh else 0
    kx, ky = XH + 1 + dx, 3 + nick
    bild.rechteck(kx, ky, 7, 4, GRUEN)
    bild.rechteck(kx + 7, ky + 1, 1, 2, GRUEN)
    bild.rechteck(kx + 2, ky + 3, 6, 1, GRUEN_H)
    if zu(f, 45) or kalt and (f // 14) % 2:
        bild.rechteck(kx + 4, ky + 1, 2, 1, GRUEN_D)
    else:
        bild.rechteck(kx + 4, ky, 2, 2, WEISS)
        bild.setze(kx + 5, ky + 1, (10, 20, 10))
    if froh:
        bild.setze(kx + 6, ky + 2, (255, 120, 140))
    elif (f // 5) % 7 == 0:                             # sie züngelt
        bild.rechteck(kx + 8, ky + 2, 2, 1, ROT)
    if f >= MUETZE + 12:
        bild.rechteck(kx, ky - 1, 6, 1, WEISS)
        bild.rechteck(kx + 1, ky - 2, 4, 1, ROT)
        bild.rechteck(kx + 2, ky - 3, 2, 1, WEISS)


def flug(f, t, dauer, x0, y0, x1, y1, bogen=6):
    p = (f - t) / dauer
    return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - bogen * 4 * p * (1 - p) / 2


def gaben(bild, f):
    if MUETZE <= f < MUETZE + 12:                       # die Mütze fliegt auf den Kopf
        x, y = flug(f, MUETZE, 12, 10, 8, XH + 1, 2, 5)
        bild.rechteck(round(x), round(y), 6, 1, WEISS)
        bild.rechteck(round(x) + 1, round(y) - 1, 4, 1, ROT)
        bild.rechteck(round(x) + 2, round(y) - 2, 2, 1, WEISS)
    for t, farbe, orte in ((HAND, BLAU, (24, 34)), (STIEFEL, (255, 150, 40), (28, 38))):
        for k, zx in enumerate(orte):
            u = f - t - 4 * k
            if u < 0 or f >= STRICKT:
                continue
            if u < 10:                                  # wirft
                x, y = flug(u, 0, 10, 8, 8, zx, 8, 5)
            elif u < 18:                                # sitzt kurz auf dem Rücken
                x, y = zx, 8 + (u // 2) % 2 * 0.6
            else:                                       # und rutscht hinunter
                y = min(13, 8 + (u - 18) * 0.7)
                x = zx
                if f >= t + 44 or t == HAND and f >= STIEFEL + 6:
                    continue
            x, y = round(x), round(y)
            if t == HAND:
                bild.rechteck(x, y - 2, 3, 3, farbe)
                bild.setze(x + 3, y - 1, farbe)
                bild.rechteck(x, y, 3, 1, WEISS)
            else:
                bild.rechteck(x, y - 3, 2, 4, farbe)
                bild.rechteck(x, y - 1, 4, 2, farbe)
                bild.rechteck(x, y - 3, 2, 1, WEISS)


def maeuse(bild, f):
    if f < STRICKT:                                     # sie werfen von links
        for n, x in enumerate((4,)):
            hoch = 1 if any(0 <= f - t < 6 for t in (MUETZE, HAND, HAND + 4, STIEFEL, STIEFEL + 4)) else 0
            stell(bild, "maeuschen", x, 13 - 2 * hoch, "steht", 0)
        return
    p = anteil(f, STRICKT, FERTIG)
    if f < FERTIG + 8:                                  # sie strickt auf dem Rücken entlang
        x = XT - 1 + (XH - XT - 3) * p
        y = 9 if f > STRICKT + 4 else 13 - (f - STRICKT)
        stell(bild, "maeuschen", x, y, "geht" if f < FERTIG else "steht", f // 4)
        a = (f // 3) % 2                                # die Stricknadeln klappern
        for k in range(4):
            bild.setze(x + 4 + k, y - 4 + (k if a else 3 - k), (255, 240, 200))
    else:                                               # und schaukelt auf dem warmen Strumpf
        y = 9 + min(0, welle(26, f, f >= FREUT))
        stell(bild, "maeuschen", 27, y - (f // 7) % 2, "steht", 0, False)


def extra(bild, f, leer):
    schlange(bild, f)
    gaben(bild, f)
    maeuse(bild, f)


bilder = szene("kammer", [], [eff("herz", MUETZE + 14, 14, 42, 3), eff("frage", DENKT, 16, 14, 3), eff("herz", FREUT + 4, 30, 42, 4)], ende=ENDE, hinten=hinten, extra=extra)
