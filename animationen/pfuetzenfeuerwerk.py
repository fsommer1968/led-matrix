"""An Silvester regnet es, und kein Feuerwerk ist zu sehen, da hüpft die Maus in eine Pfütze, und es spritzt ein kleines buntes Feuerwerk hoch. Das Kind springt in die nächste, und es wird größer, zuletzt nimmt der dicke Bär Anlauf, und es sprüht über das ganze Bild."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import huepft, weich
from _figurinen import kind
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "pfuetzenfeuerwerk"
TITEL = "Das Pfützenfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D, PFUETZE, PFUETZE_H = (20, 26, 84), (70, 84, 150), (46, 56, 112), (70, 160, 250), (180, 225, 255)
WOLKE, REGEN = (92, 104, 170), (120, 160, 230)
ROT, BLAU, GRUEN, ROSA, GOLD = ((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (90, 140, 255)), ((190, 255, 140), (80, 220, 120)), ((255, 190, 240), (255, 90, 200)), ((255, 250, 190), (255, 180, 50))
PFUETZEN = ((9, 4), (27, 6), (50, 9))                   # Mitte und halbe Breite
MAUS_T, KIND_T, BAER_T, FROH, ENDE = 46, 98, 152, 184, 254
# Sprung in die Pfütze: (Spalte, [(Blüte x, y, Größe, Farben), …])
KLEIN = (9, [(3, 5, 2, ROT), (16, 5, 2, BLAU)])
MITTEL = (27, [(18, 5, 3, GRUEN), (36, 5, 3, ROT)])
RIESIG = ((0, (50, [(40, 5, 5, ROSA), (60, 5, 5, GOLD)])), (12, (27, [(29, 3, 3, BLAU), (18, 5, 4, GRUEN)])), (24, (9, [(4, 5, 4, ROT)])))
RUNDUM = ((FROH + 14, KLEIN), (FROH + 22, (27, [(26, 3, 3, GRUEN)])), (FROH + 28, (50, [(40, 5, 4, BLAU), (59, 5, 4, ROSA)])))


def hinten(bild, f, leer):
    auf = weich(f, BAER_T, BAER_T + 16)                 # beim Sprung des Bären reißen die Wolken auf
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, WIESE)
        b.rechteck(0, 14, 64, 2, WIESE_D)
        for n, (x, w) in enumerate(((-2, 17), (17, 14), (33, 18), (52, 14))):
            weg = round(auf * 36) * (-1 if n < 2 else 1) if b is bild else 0
            b.rechteck(x + weg, 0, w, 1, WOLKE)
            b.rechteck(x + 2 + weg, 1, w - 5, 1, WOLKE)
        for x, h in PFUETZEN:
            b.rechteck(x - h, 14, 2 * h + 1, 1, PFUETZE)
            b.rechteck(x - h + 1, 15, 2 * h - 1, 1, PFUETZE)
    regnet = f < BAER_T
    if auf >= 1:
        for x, y in ((11, 2), (35, 1)):
            bild.setze(x, y, (150, 155, 215))
    if regnet:
        for k in range(7):                              # Regen
            y = (f + k * 7) % 13
            if y >= 2:
                bild.rechteck((k * 19 + 3) % 64, y, 1, 2, REGEN)
        for x, h in PFUETZEN:                           # Kringel auf den Pfützen
            u = (f + x) % 20
            if u < 10:
                bild.setze(x - 1 - u // 5, 14, PFUETZE_H)
                bild.setze(x + 1 + u // 5, 14, PFUETZE_H)


def spritzer(bild, f, t, sprung, takt=3):
    """Aus der Pfütze schießen Wasserbögen, an jeder Spitze geht eine Feuerwerksblume auf."""
    x, blumen = sprung
    for n, (zx, zy, r, farben) in enumerate(blumen):
        u = f - t - takt * n
        if 0 <= u < 14:
            p, q0 = min(1, (u + 1) / 8), max(0, (u - 7) / 7)
            punkte = []
            for s in range(9):
                q = q0 + (p - q0) * s / 8
                punkte.append((x + (zx - x) * q, 13 - (13 - zy) * math.sin(q * math.pi / 2)))
            strich(bild, punkte, farben[1])
        strahlen(bild, f, t + takt * n + 8, zx, zy, farben, r, HIMMEL, 30)


def extra(bild, f, leer):
    # die Maus: schaut traurig in den Regen, dann springt sie
    if f < MAUS_T - 10:
        mx, my = -5 + 7 * weich(f, 0, 14), 13 - ((f // 4) % 2 if f < 14 else 0)
    elif f < MAUS_T:
        p = (f - MAUS_T + 10) / 10
        mx, my = 2 + 7 * p, 13 - 5 * math.sin(math.pi * p)
    else:
        mx, my = 9, 14 - (huepft(f - MAUS_T, 2, 10) if f > MAUS_T + 8 else 0)
    # das Kind im gelben Regenzeug
    if f < KIND_T - 12:
        kx, ky = 70 - 32 * weich(f, 66, 84), 13 - ((f // 4) % 2 if f < 84 else 0)
    elif f < KIND_T:
        p = (f - KIND_T + 12) / 12
        kx, ky = 38 - 11 * p, 13 - 6 * math.sin(math.pi * p)
    else:
        kx, ky = 27, 14 - (huepft(f - KIND_T, 2, 10) if f > KIND_T + 8 else 0)
    # der Bär nimmt Anlauf
    if f < BAER_T - 14:
        bx, by = 70 - 9 * weich(f, 116, 128), 13
        if BAER_T - 24 <= f:                            # scharrt mit den Füßen
            by -= (f // 3) % 2
        elif f < 128:
            by -= (f // 4) % 2
    elif f < BAER_T:
        p = (f - BAER_T + 14) / 14
        bx, by = 61 - 11 * p, 13 - 3 * math.sin(math.pi * p)
    else:
        bx, by = 50, 14 - (huepft(f - BAER_T, 1, 10) if f > BAER_T + 10 else 0)
    spritzer(bild, f, MAUS_T, KLEIN)
    spritzer(bild, f, KIND_T, MITTEL)
    for t, sprung in RIESIG:                            # eine Pfütze nach der anderen schwappt mit
        spritzer(bild, f, BAER_T + t, sprung)
    for t, sprung in RUNDUM:                            # jetzt hüpfen alle
        spritzer(bild, f, t, sprung)
    froh = f > FROH
    maus(bild, mx, round(my), f, schal=(255, 80, 110), zu_=froh and (f // 9) % 2 == 1)
    if f < MAUS_T - 12 and f > 16 and (f // 5) % 3:     # eine Träne
        bild.setze(6, 11 + (f // 5) % 3 - 1, (170, 225, 255))
    if f > 64:
        kind(bild, kx, round(ky), f, links=f < KIND_T, froh=froh, farben={"b": (255, 205, 60), "r": (255, 205, 60), "d": (240, 60, 70)})
    if f > 114:
        baer(bild, bx, round(by), f, froh=f > BAER_T)
    for x, h in PFUETZEN:                               # die Füße stehen im Wasser
        bild.rechteck(x - h, 14, 2 * h + 1, 1, PFUETZE)
        bild.rechteck(x - h + 1, 15, 2 * h - 1, 1, PFUETZE)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 228)
