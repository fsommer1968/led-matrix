"""Bunte Balken hüpfen im Takt der Musik auf und ab, und die Maus hopst von einem zum anderen. Da wird es ganz leise, und dann steigen die Balken in der Mitte einer nach dem anderen und werden grün, und auf einmal ist es ein Christbaum, und der Stern setzt sich obenauf."""
import math

from szene import szene
from _beiwerk import note
from _buehne import weich
from _figurinen import stern
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _manege import funkeln
from _raffen import gerafft
from _schwenk import flaeche

NAME = "tonbalken"
TITEL = "Die Musik wird ein Christbaum"
MODELL = "Opus 5.6"

NACHT = (18, 16, 66)
N = 21                                                  # Balken, je zwei breit und einer Luft
LEISE, WAECHST, STEHT, GLANZ, ENDE = 112, 126, 168, 186, 246
MITTE = 10
BAUM = {0: 10, 1: 8, 2: 5, 3: 3}                        # Höhe je Abstand zur Mitte
FARBEN = ((60, 220, 110), (250, 220, 60), (255, 80, 90))
LICHT = ((255, 80, 90), (255, 220, 70), (100, 190, 255), (255, 130, 220))


def hinten(bild, f, leer):
    flaeche(bild, NACHT)
    flaeche(leer, NACHT)


def hoehe(k, f):
    """So hoch steht Balken k: erst im Takt, dann still, dann als Baum."""
    schlag = abs(math.sin(f * math.pi / 14))            # jeder Schlag federt nach
    welle = 0.5 + 0.5 * math.sin(k * 1.9 + (f // 14) * 2.3)
    laut = 1 - weich(f, LEISE - 14, LEISE)
    h = 1 + laut * (1.5 + 6 * schlag * welle)
    d = abs(k - MITTE)
    if f >= WAECHST and d in BAUM:
        h += (BAUM[d] - 1) * weich(f, WAECHST + 9 * (3 - d), WAECHST + 9 * (3 - d) + 14)
    if f >= WAECHST and d not in BAUM:
        h *= 1 - weich(f, WAECHST, WAECHST + 20)
    return round(h)


def extra(bild, f, leer):
    gruen = f >= WAECHST
    hoch = [hoehe(k, f) for k in range(N)]
    bild.rechteck(0, 14, 64, 2, (74, 58, 150))
    for k, h in enumerate(hoch):
        x = 1 + 3 * k
        for y in range(h):
            if gruen and abs(k - MITTE) in BAUM:
                c = (30, 175, 80)
            else:
                c = FARBEN[0] if y < 4 else FARBEN[1] if y < 7 else FARBEN[2]
            breit = 3 if f >= STEHT and k < MITTE + 3 and abs(k - MITTE) in BAUM and y < min(h, hoch[k + 1]) else 2
            if f < STEHT or y:                          # unten bleibt Platz für den Stamm
                bild.rechteck(x, 13 - y, breit, 1, c)
    if f >= STEHT:
        bild.rechteck(31, 13, 3, 1, (170, 100, 60))
    if f >= GLANZ:                                      # die Lichter gehen an
        for n, (x, y) in enumerate(((26, 11), (32, 10), (38, 11), (29, 8), (35, 8), (32, 6), (23, 12), (41, 12))):
            c = LICHT[n % 4]
            bild.rechteck(x, y, 1, 1, c if (f // 8 + n) % 3 else (255, 255, 255))
    if f >= STEHT - 4:                                  # der Stern schwebt herab
        y = wegpunkt(f, ((STEHT - 4, -4), (GLANZ, 2)))
        stern(bild, 32, y, (255, 222, 70), (255, 222, 70))
        if f >= GLANZ + 4:
            funkeln(bild, f, 32, 2, (255, 240, 150), 5)
    # die Maus hopst mit
    if f < LEISE:
        n = min(5, f // 18)
        orte = (3, 7, 10, 13, 9, 5, 5)
        p = min(1, max(0, (f % 18 - 8) / 10)) if f // 18 < 6 else 0
        a, b = orte[n], orte[n + 1]
        x = 2 + 3 * (a + (b - a) * p)
        k = (x - 2) / 3
        steht = max(hoch[max(0, min(N - 1, int(k) + d))] for d in (-1, 0, 1))
        y = 13 - steht - 2 * math.sin(math.pi * p)
        maus(bild, x, max(5, y), f, links=b < a, schal=(90, 200, 255))
    else:
        y = 13 - max(hoch[4:7]) if f < STEHT else 13
        froh = f >= GLANZ
        maus(bild, 17, y - (huepft(f, 2, 9) if froh else 0), f, schal=(90, 200, 255), zu_=froh and (f // 9) % 2 == 0)
    if f < LEISE - 10 or f >= GLANZ + 6:
        for n, (x, y) in enumerate(((53, 2), (60, 1)) if f < LEISE else ((49, 5), (57, 3))):
            if (f + 11 * n) % 44 < 30:
                note(bild, f + 7 * n, x, y, (255, 255, 255) if n else (255, 170, 230))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
