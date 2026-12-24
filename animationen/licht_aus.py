"""In der Stadt leuchten so viele Fenster, dass am Himmel kein einziger Stern zu sehen ist. Da hüpft die Maus von Dach zu Dach, und in einem Haus nach dem anderen geht das Licht aus, und jedes Mal werden es oben mehr Sterne. Als alles dunkel ist, funkelt der ganze Himmel, und die Häuser machen große Augen und lachen hinauf."""
from szene import szene
from _buehne import weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _schwenk import flaeche
from _stell import mischen

NAME = "licht_aus"
TITEL = "Licht aus, Sterne an"
MODELL = "Opus 5.6"

HELL, DUNKEL = (70, 64, 128), (6, 10, 44)               # der Himmel über der hellen und der dunklen Stadt
# Häuser: linke Spalte, Breite, Dachzeile, Farbe
HAEUSER = ((0, 12, 9, (170, 84, 96)), (13, 12, 8, (92, 110, 180)), (26, 12, 10, (150, 110, 70)), (39, 12, 8, (110, 90, 170)), (52, 12, 9, (80, 140, 130)))
ZEITEN = (44, 74, 104, 134, 164)                        # dann geht im n-ten Haus das Licht aus
SPRUNG, ALLE, AUGEN, ENDE = 14, 176, 186, 276
# Sterne: je Haus eine Gruppe, die dazukommt
STERNE = (((5, 1), (22, 4), (49, 1)), ((13, 2), (35, 1), (58, 5)), ((2, 5), (28, 1), (41, 5), (53, 1)), ((9, 5), (18, 0), (34, 5), (61, 1)), ((25, 6), (38, 3), (43, 0), (51, 5), (15, 5)))
GROSS = ((11, 2), (30, 5), (46, 3))


def hinten(bild, f, leer):
    p = sum(weich(f, t, t + 10) for t in ZEITEN) / 5
    flaeche(leer, HELL)
    flaeche(bild, mischen(HELL, DUNKEL, round(p * 10) / 10))


def extra(bild, f, leer):
    n_aus = sum(1 for t in ZEITEN if f >= t)
    for n in range(n_aus):
        for k, (x, y) in enumerate(STERNE[n]):
            if f >= ZEITEN[n] + 3 * k:
                neu = f < ZEITEN[n] + 3 * k + 5
                bild.setze(x, y, (255, 255, 255) if neu or (f // 9 + k + n) % 4 else (150, 160, 220))
    if f >= ALLE:                                       # zuletzt funkeln drei große
        for k, (x, y) in enumerate(GROSS):
            if f >= ALLE + 6 * k:
                c = (255, 240, 170) if (f // 7 + k) % 2 else (255, 214, 60)
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, c)
                bild.setze(x, y, (255, 255, 255))
    for n, (x0, breit, dach, farbe) in enumerate(HAEUSER):
        aus = f >= ZEITEN[n]
        c = mischen(farbe, (26, 28, 78), 0.62) if aus else farbe
        bild.rechteck(x0, dach, breit, 16 - dach, c)
        bild.rechteck(x0, dach, breit, 1, (190, 200, 236) if aus else (240, 244, 255))      # Schnee auf dem Dach
        for k in range(2):                              # zwei Fenster; im Dunkeln sind es zwei staunende Augen
            fx, fy = x0 + 2 + 5 * k, dach + 2
            bild.rechteck(fx, fy, 3, 3, (14, 14, 46) if aus else (255, 220, 90))
            if aus and f >= AUGEN + 6 * n and (f + 13 * n) % 44 > 2:
                bild.rechteck(fx, fy, 3, 3, (255, 255, 255))
                bild.setze(fx + 1, fy + 1, (20, 16, 60))
        if aus and f >= AUGEN + 6 * n + 14:             # und sie lächeln hinauf
            bild.rechteck(x0 + 5, 15, 2, 1, (255, 150, 160))
            bild.setze(x0 + 4, 14 + (dach > 9), (255, 150, 160))
            bild.setze(x0 + 7, 14 + (dach > 9), (255, 150, 160))
        if not aus:
            bild.rechteck(x0 + 5, 15, 2, 1, (90, 50, 60))
    # die Maus springt von Dach zu Dach und stampft auf
    froh = f >= AUGEN + 10
    orte = [(x0 + breit // 2, dach - 1) for x0, breit, dach, _ in HAEUSER]
    x, y = -4, 7
    for n, t in enumerate(ZEITEN):
        von = orte[n - 1] if n else (-5, 8)
        start = t - SPRUNG - 4
        if f >= start:
            p = min(1, (f - start) / SPRUNG)
            x, y = bogen(p, von[0], von[1], orte[n][0], orte[n][1], 0.6)
            if p >= 1 and t - 4 <= f < t + 6 and (f // 2) % 2:
                y -= 1                                  # tapp, tapp
    links = f >= ALLE
    maus(bild, x, max(4, y - (huepft(f, 2, 9) if froh else 0)), f, links=links, schal=(255, 90, 110))
    for n, t in enumerate(ZEITEN):                      # klick: kleine Striche am Dach
        if t <= f < t + 12:
            for s in (-1, 1):
                bild.rechteck(orte[n][0] + 5 * s - (s < 0), orte[n][1] - 1, 2, 1, (255, 240, 150))
                bild.setze(orte[n][0] + 5 * s, orte[n][1] - 3, (255, 240, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
