"""Tief unten im Meer sieht das Seepferdchen nichts vom Feuerwerk und lässt den Kopf hängen. Da steigen die Quallen eine nach der anderen vom Grund auf, spannen ihre Schirme auf und leuchten wie bunte Raketen."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import weich
from _form import mal
from _stell import zu

NAME = "quallenfeuerwerk"
TITEL = "Das Quallenfeuerwerk"
MODELL = "Opus 5.6"

MEER, GRUND, GRUND_H = (8, 20, 74), (60, 58, 112), (104, 100, 160)
PFERD = ["..oooo..", ".oookooo", "yoooooo.", ".yooo...", "..oooo..", ".yolloo.", "..olloo.", ".yooo...", "..oo....", "..oo.o..", "...ooo.."]
TRAURIG = ["........", "..oooo..", ".oooooo.", "yoooekoo", ".yooo.oo", "..ooo..o", ".yolloo.", "..olloo.", ".yooo...", "..oo.o..", "...ooo.."]
PF = {"o": (255, 170, 60), "y": (255, 225, 110), "l": (255, 235, 180), "k": (30, 16, 40), "e": (180, 90, 30)}
# Quallen: (Start, x, Höhe, Farbe, Halbmesser)
QUALLEN = ((74, 34, 7, (255, 90, 150), 5), (102, 58, 7, (90, 220, 255), 5), (126, 22, 4, (255, 215, 80), 5), (148, 46, 4, (140, 250, 130), 5))
STEIGT = 22
FROH, ENDE = 104, 236


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, MEER)
        b.rechteck(0, 14, 64, 1, GRUND_H)
        b.rechteck(0, 15, 64, 1, GRUND)
        for x, h in ((17, 4), (29, 3), (47, 5), (61, 3)):   # Seegras
            b.rechteck(x, 14 - h, 1, h, (20, 100, 90))
    # ganz oben schimmert nur schwach, was über dem Wasser geschieht
    n = (f // 26) % 4
    u = f % 26
    if f < 78 and u < 16:
        c = mischen(MEER, ((255, 90, 120), (255, 210, 80), (90, 210, 255), (140, 250, 130))[n], 0.6 if u < 9 else 0.3)
        x = (40, 22, 52, 32)[n]
        bild.rechteck(x - 4, 0, 9, 1, c)
        bild.rechteck(x - 2, 1, 5, 1, mischen(MEER, c, 0.5))


def qualle(bild, f, t, x, y, farbe, r):
    u = f - t
    if u < 0:
        return
    if u < STEIGT:                                      # klein und schmal steigt sie wie eine Rakete
        p = u / STEIGT
        yy = round(14 - (14 - y) * p)
        dunkel = mischen(MEER, farbe, 0.75)
        bild.rechteck(x - 1, yy - 1, 3, 1, dunkel)
        bild.rechteck(x - 2, yy, 5, 2, dunkel)
        for k in range(2, 6):
            if yy + k < 14:
                bild.setze(x - 1 + (k + f // 3) % 2, yy + k, mischen(MEER, farbe, 0.5))
                bild.setze(x + 1 + (k + f // 3) % 2, yy + k, mischen(MEER, farbe, 0.5))
        return
    # der Schirm geht auf: sie leuchtet und pulsiert
    q = weich(u, STEIGT, STEIGT + 10)
    puls = 0.5 + 0.5 * math.sin(u * 0.16)
    halb = 2 + (r - 2) * q
    halb = round(halb - (1 if puls < 0.25 and q >= 1 else 0))
    y0 = y + round(0.8 * math.sin(u * 0.08))
    hell = mischen(farbe, (255, 255, 255), 0.55)
    for k, ein in enumerate((3, 1, 0)):                 # Kuppel
        h = max(1, halb - ein)
        bild.rechteck(x - h, y0 - 2 + k, 2 * h + 1, 1, farbe)
    bild.rechteck(x - max(1, halb - 3), y0 - 1, 2 * max(1, halb - 3) + 1, 1, hell)
    for k in range(-halb, halb + 1, 3):                 # Fransen fallen wie Funken
        lang = 3 + (k * k + 1) % 3 + round(2 * q)
        for j in range(1, lang + 1):
            yy = y0 + j
            if yy < 14:
                sx = x + k + round(0.8 * math.sin(f * 0.14 + j * 0.8 + k))
                bild.setze(sx, yy, mischen(MEER, hell if (j + k - f // 4) % 5 == 0 else farbe, 1 if j < 4 else 0.6))
    if q < 1 or u < STEIGT + 26:                        # Funkenkranz beim Aufgehen
        w = weich(u, STEIGT, STEIGT + 16)
        kraft = 1 - weich(u, STEIGT + 12, STEIGT + 26)
        if kraft > 0.05:
            for k in range(10):
                a = k * math.pi / 5
                bild.setze(x + (r + 4) * w * math.cos(a), y0 + (r + 1) * w * math.sin(a), mischen(MEER, hell, 1 if kraft > 0.6 else 0.5))


def extra(bild, f, leer):
    for t, x, y, c, r in QUALLEN:
        qualle(bild, f, t, x, y, c, r)
    froh = f >= FROH
    z = list(PFERD if froh or f < 22 else TRAURIG)
    if zu(f, 46, 12) or f > 190 and (f // 11) % 3 == 0:
        z = [r.replace("k", "e") for r in z]
    y = 12 + round(math.sin(f * 0.13))
    x = 7
    if froh:
        y = 12 + round(1.4 * math.sin((f - FROH) * 0.2))
    mal(bild, x, min(13, y), z, PF)
    if froh and (f // 6) % 2 or not froh and (f // 9) % 2:  # die Rückenflosse
        bild.setze(x - 4, min(13, y) - 5, PF["y"])
    for k in range(2):                                  # Bläschen
        u = (f + 30 * k) % 60
        if u < 26:
            bild.setze(13 + round(math.sin(u * 0.4)), 7 - u // 4, (150, 200, 250))


bilder = szene("kammer", [], [eff("frage", 26, 20, 15, 2), eff("ausruf", 92, 14, 14, 1), eff("herz", 190, 24, 14, 5)], ende=ENDE, hinten=hinten, extra=extra)
