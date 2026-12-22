"""Der Korken will nicht aus der großen Flasche, Hase und Bär ziehen vergeblich daran. Da dreht das Glücksschwein seinen Ringelschwanz hinein wie einen Korkenzieher und läuft los, es macht plopp, und eine bunte Fontäne sprüht über alle."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import hase
from _form import bunt, mal
from _gestalten import baer
from _stell import platzer

NAME = "ringelkorken"
TITEL = "Der Ringelkorken"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 98)
GLAS, GLAS_H, ETIKETT, FOLIE = (20, 140, 90), (110, 225, 160), (255, 235, 170), (255, 200, 60)
KORK, KORK_D = (232, 178, 112), (180, 122, 70)
SCHWEIN = ["..rr.........", ".rppppppppp..", "ppppppppppppp", "ppkpppppppppp", "rrppppppppppp", "rrppppppppppp", ".ppppppppppp.", ".pp.pp.pp.pp.", ".rr.rr.rr.rr."]
SF = {"p": (255, 165, 190), "r": (235, 105, 145), "k": (30, 15, 40)}
KX, KY = 36, 9                                          # Mitte des Korkens
HASE_T, HASE_W, BAER_T, BAER_W, SAU, DREHT, ZIEHT, PLOPP, ENDE = 8, 38, 46, 80, 90, 114, 134, 146, 220


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 2), (22, 1), (45, 2)):
            b.setze(x, y, (180, 190, 240))


def flasche(bild, f):
    """Liegende Flasche, der Hals zeigt nach links."""
    dx = (f // 2) % 2 if ZIEHT <= f < PLOPP else 0
    x = 38 + dx
    bild.rechteck(x, 7, 6, 5, GLAS)                     # Hals
    bild.rechteck(x, 7, 2, 5, FOLIE)
    for k, (a, h) in enumerate(((44, 6), (45, 7), (46, 8))):
        bild.rechteck(a + dx, 14 - h - (0 if k else 0), 1, h, GLAS)
    bild.rechteck(47 + dx, 5, 15, 9, GLAS)
    bild.rechteck(62 + dx, 6, 1, 7, GLAS)
    bild.rechteck(47 + dx, 6, 14, 1, GLAS_H)
    bild.rechteck(51 + dx, 5, 7, 9, ETIKETT)            # Etikett mit Kleeblatt
    for px, py in ((53, 7), (55, 7), (53, 9), (55, 9)):
        bild.rechteck(px + dx, py, 1, 1, (40, 170, 70))
    bild.rechteck(54 + dx, 8, 1, 4, (40, 170, 70))
    bild.rechteck(53 + dx, 8, 3, 1, (40, 170, 70))
    if f < PLOPP:
        kork(bild, KX + dx - (1 if f > ZIEHT + 6 else 0), KY)


def kork(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, KORK)
    bild.rechteck(x - 2, y - 2, 2, 5, KORK)
    bild.setze(x, y + 1, KORK_D)
    bild.setze(x - 1, y - 1, KORK_D)


def ringel(bild, x, y, phase, lang):
    """Ringelschwanz von (x, y) nach rechts, gewunden wie eine Spirale."""
    for k in range(lang):
        yy = y + round(1.2 * math.sin(phase + k * 1.6))
        bild.setze(x + k, yy, SF["r"] if k % 2 else SF["p"])
        bild.setze(x + k, y + round(1.2 * math.sin(phase + k * 1.6 + 0.8)), SF["r"])


def extra(bild, f, leer):
    flasche(bild, f)
    froh = f > PLOPP + 12
    platzer(bild, f, PLOPP, 36, 9, (255, 255, 255), 6, 9)
    # die Fontäne in weiten Bögen
    if f >= PLOPP + 2:
        kraft = 1 - 0.6 * weich(f, ENDE - 18, ENDE)
        for k in range(40):
            u = ((f - PLOPP + k * 7) % 30) / 30
            if f - PLOPP < 30 * u:
                continue
            weite = (k * 7) % 41 - 11
            x = 36 - weite * u * kraft - 2 * u
            y = 7 - 4 * (7 + k % 3) * u * (1 - u) * kraft + 6 * u * u
            if 0 <= y < 13.5:
                bild.setze(x, y, bunt(k))
    # der Hase zieht
    zurueck = PLOPP + 8                                 # danach kommen beide wieder angerannt
    if f < HASE_W + 10 or f >= zurueck + 6:
        if f < HASE_T + 10:
            hx = -5 + 35 * weich(f, 0, HASE_T + 10)
        elif f < HASE_W - 6:
            hx = 30 - (f // 3) % 2
        elif f < HASE_W + 10:
            hx = 30 - 36 * (f - HASE_W + 6) / 16
        else:
            hx = -5 + 7.5 * weich(f, zurueck + 6, zurueck + 18)
        hy = 13 - (huepft(f, 2, 6) if f < HASE_T + 8 or f > HASE_W - 6 else 0)
        hase(bild, hx, hy, f, froh=froh)
        if HASE_T + 10 <= f < HASE_W - 6:               # Pfoten am Korken, Schweißtropfen
            bild.rechteck(33, 9, 2, 1, (246, 246, 255))
            if (f // 5) % 2:
                bild.setze(25, 5, (150, 220, 255))
                bild.setze(27, 3, (150, 220, 255))
    # der Bär zieht
    if BAER_T <= f < BAER_W + 10 or f >= zurueck:
        if f < BAER_T + 12:
            bx = -9 + 35 * weich(f, BAER_T, BAER_T + 12)
        elif f < BAER_W - 6:
            bx = 26 - 2 * ((f // 4) % 2)
        elif f < BAER_W + 10:
            bx = 26 - 34 * (f - BAER_W + 6) / 16
        else:
            bx = -9 + 21 * weich(f, zurueck, zurueck + 16)
        by = 13 - (huepft(f, 1, 7) if froh else 0)
        baer(bild, bx, by, f, froh=froh, schreck=BAER_T + 14 < f < BAER_W - 6 and (f // 8) % 2 == 0)
        if BAER_T + 12 <= f < BAER_W - 6:
            bild.rechteck(round(bx) + 6, 8, 34 - round(bx) - 5, 2, (178, 104, 48))
            if (f // 5) % 2:
                bild.setze(18, 2, (150, 220, 255))
                bild.setze(35, 4, (150, 220, 255))
    # das Schwein
    if f >= SAU:
        if f < DREHT:                                   # kommt von links, dreht sich vor der Flasche um
            sx = -8 + 34 * weich(f, SAU, SAU + 16) - 2 * weich(f, SAU + 18, DREHT)
            links = f < SAU + 18                        # Sprite schaut nach links
            sy = 13 - (f // 3) % 2 if f < SAU + 16 else 13
            mal(bild, sx, sy, SCHWEIN, SF, links)
            if not links:
                ringel(bild, round(sx) + 6, 8, 0, 3)
            else:
                ringel(bild, round(sx) - 9, 8, 0, 3)
        else:
            sx = 24
            if f >= ZIEHT:
                sx = 24 - 2 * weich(f, ZIEHT, ZIEHT + 6) + (f // 2) % 2
            if f >= PLOPP:
                sx = 22 + 4 * weich(f, PLOPP + 4, PLOPP + 12)
            sy = 13 - (huepft(f, 2, 8) if froh else 0)
            wack = (f // 3) % 2 if DREHT <= f < ZIEHT else 0
            mal(bild, sx, sy - wack, SCHWEIN, SF)
            tx = round(sx) + 6
            ty = round(sy - wack) - 5
            if f < PLOPP:                               # der Schwanz schraubt sich hinein
                ringel(bild, tx, 9, -f * 0.8 if f < ZIEHT else 0, max(2, 35 - tx + round(2 * weich(f, DREHT, ZIEHT))))
            else:                                       # der Korken steckt noch daran
                ringel(bild, tx, ty, 0, 3)
                kork(bild, tx + 4, ty)

bilder = szene("kammer", [], [eff("ausruf", PLOPP - 2, 14, 45, 1), eff("herz", PLOPP + 36, 26, 45, 3)], ende=ENDE, hinten=hinten, extra=extra)
