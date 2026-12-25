"""Hinter der Maus stehen vier spitze Berge mit weißen Gipfeln. Da wackeln sie, und der Schnee fällt herunter, und auf einmal laufen die Berge davon. Denn es sind die Zacken auf dem Rücken von einem riesigen grünen Dino, und er schaut die Maus freundlich an, und die beiden spazieren zusammen davon."""
from szene import szene
from _form import zeichen
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "vier_berge_ein_dino"
TITEL = "Vier Berge und ein Dino"
MODELL = "Opus 5.6"

HIMMEL = (30, 50, 140)
SCHNEE, WEISS, SCHATTEN, K = (238, 242, 255), (252, 253, 255), (170, 188, 240), (24, 14, 34)
BERG, BERG_D = (178, 150, 246), (136, 104, 214)
GRUEN, GRUEN_D, GRUEN_H = (70, 200, 96), (36, 146, 84), (150, 236, 150)
ZACKEN = (9, 18, 27, 36)
WACKELT, SINKT, FREI, KOPF, FROH, GEHT, ENDE = 74, 92, 128, 140, 166, 214, 258


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((3, 1), (53, 1), (62, 7)):
            e.setze(x, y, (190, 200, 250))
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    ruck = (0, 1, 0, -1)[(f // 2) % 4] if WACKELT <= f < SINKT + 14 else 0
    x0 = ruck + max(0, f - GEHT) * 0.42
    x0 = round(x0)
    # der Leib hinter dem Schnee
    if f >= SINKT:
        for k, dx in enumerate((8, 13, 30, 35)):        # Beine
            v = (f // 5 + k) % 2 if f >= GEHT else 0
            bild.rechteck(x0 + dx + v, 11, 4, 3, GRUEN_D if k % 2 else GRUEN)
        for k, (a, e) in enumerate(((5, 41), (3, 43), (4, 43), (6, 41))):
            bild.rechteck(x0 + a, 8 + k, e - a + 1, 1, GRUEN)
        bild.rechteck(x0 + 10, 11, 26, 1, GRUEN_H)
        for k in range(6):                              # der Schwanz läuft spitz aus
            bild.rechteck(x0 + 3 - k, 9 + k // 3, 1, 3 - k // 2, GRUEN)
        # Hals und Kopf
        p = wegpunkt(f, ((SINKT + 20, 0), (KOPF, 1)))
        if p > 0.2:
            for k in range(5):
                bild.rechteck(x0 + 41 + k, round(9 - 0.8 * k * p), 3, 3, GRUEN)
            ky = round(9 - 5 * p)
            bild.rechteck(x0 + 44, ky, 7, 5, GRUEN)
            bild.rechteck(x0 + 51, ky + 2, 2, 3, GRUEN)
            bild.rechteck(x0 + 45, ky + 4, 8, 1, GRUEN_H)
            bild.setze(x0 + 51, ky + 2, GRUEN_D)
            if zu(f, 52, 16) or f >= FROH and (f // 9) % 2:
                bild.rechteck(x0 + 47, ky + 2, 2, 1, K)
            else:
                bild.rechteck(x0 + 47, ky + 1, 2, 2, WEISS)
                bild.rechteck(x0 + 48, ky + 1, 1, 2, K)
            if f >= KOPF:
                bild.rechteck(x0 + 49, ky + 3, 3, 1, (255, 150, 170))
    # vier spitze Berge
    for m in ZACKEN:
        for k in range(7):
            h = (0, 1, 1, 2, 3, 3, 4)[k]
            spitz = k < 3 and f < SINKT + 2
            bild.rechteck(x0 + m - h, 1 + k, 2 * h + 1, 1, WEISS if spitz else BERG)
            if not spitz:
                bild.setze(x0 + m + h, 1 + k, BERG_D)
    if SINKT <= f < SINKT + 16:                         # die Schneemützen rutschen herunter
        u = f - SINKT
        for m in ZACKEN:
            for s in (-1, 1):
                y = 2 + 0.4 * u + 0.03 * u * u
                if y < 13:
                    bild.rechteck(round(x0 + m + s * (1 + 0.22 * u)), round(y), 2, 1, WEISS)
    # der tiefe Schnee davor sinkt und gibt den Dino frei
    tief = round(6 * (1 - min(1, max(0, (f - SINKT) / (FREI - SINKT)))))
    for x in range(64):
        h = tief + (1 if tief > 1 and (x // 6) % 3 == 1 else 0) - (1 if x > 46 and tief > 3 else 0)
        if h > 0:
            bild.rechteck(x, 14 - h, 1, h, SCHNEE)
            bild.setze(x, 14 - h, WEISS)
    # die Maus
    mx = wegpunkt(f, ((12, -6), (44, 22), (56, 22), (WACKELT + 4, 22), (WACKELT + 24, 59))) if f < GEHT else 59 + (f - GEHT) * 0.42
    geht = 12 <= f < 44 or WACKELT + 4 <= f < WACKELT + 24 or f >= GEHT
    links = WACKELT + 24 <= f < GEHT
    hop = (f // 3) % 2 if geht else huepft(f, 2, 11) if FROH <= f < GEHT else 0
    maus(bild, mx, 13 - hop, f, links=links, schal=(60, 120, 255))
    zeichen(bild, f, "ausruf", WACKELT + 26, 30, 59, 1, (255, 230, 90))
    if FROH <= f < GEHT + 6:
        herzchen(bild, 59, 1 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
