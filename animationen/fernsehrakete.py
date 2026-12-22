"""Kater und Maus sehen im Fernseher eine Rakete steigen, sie fliegt oben aus dem Bildschirm heraus, saust durch die Stube und platzt über dem Sofa. Der Kater schaut neugierig hinten in den Fernseher, und schon winkt er der Maus selbst vom Bildschirm zu."""
import math

from szene import eff, szene
from _buehne import weich
from _pfad import pfad
from _stell import bluete, stell, zimmer, zu

NAME = "fernsehrakete"
TITEL = "Die Fernsehrakete"
MODELL = "Opus 5.6"

WAND = (112, 44, 60)
RAHMEN, RAHMEN_H, BILD_N, SCHNEE, FUSS = (44, 40, 60), (110, 104, 140), (14, 22, 96), (225, 232, 250), (150, 90, 50)
SOFA, SOFA_H = (30, 130, 130), (70, 190, 180)
FELL, OHR, HELL = (255, 105, 0), (255, 190, 170), (255, 235, 205)
TX, TB, TH = 3, 25, 11                                  # Fernseher: links, breit, hoch
STEIGT, RAUS, PLATZT, STAUNT, GEHT, HINTEN, DRIN, WINKT, ENDE = 34, 50, 92, 100, 122, 148, 160, 168, 232
BAHN = [(0, 15, 1), (8, 26, 0), (14, 33, 5), (20, 31, 11), (26, 34, 6), (34, 48, 1), (42, 50, 2)]   # quer durch die Stube


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 120, 60), (120, 70, 30))
    for b in (bild, leer):
        fernseher(b)
        sofa(b)


def fernseher(b):
    b.rechteck(TX, 1, TB, TH, RAHMEN)
    b.rechteck(TX, 1, TB, 1, RAHMEN_H)
    b.rechteck(TX + 1, 2, TB - 2, TH - 2, BILD_N)
    b.rechteck(TX + 5, 12, 3, 2, FUSS)
    b.rechteck(TX + TB - 8, 12, 3, 2, FUSS)


def sofa(b):
    b.rechteck(60, 5, 4, 7, SOFA)
    b.rechteck(38, 9, 23, 3, SOFA)
    b.rechteck(38, 9, 23, 1, SOFA_H)
    b.rechteck(36, 7, 3, 5, SOFA)
    b.rechteck(36, 7, 3, 1, SOFA_H)
    b.rechteck(38, 12, 2, 2, FUSS)
    b.rechteck(60, 12, 2, 2, FUSS)


def rakete(bild, x, y, dx, dy):
    """Kopf bei (x, y), Schweif gegen die Flugrichtung."""
    d = math.hypot(dx, dy) or 1
    for k, c in enumerate(((255, 60, 70), (255, 255, 255), (255, 255, 255), (255, 200, 60), (255, 130, 30))):
        px, py = x - dx / d * k, y - dy / d * k
        bild.setze(px, py, c)
        if k in (1, 2):
            bild.setze(px + abs(dy) / d, py + abs(dx) / d, c)


def bildschirm(bild, f):
    x0, y0 = TX + 1, 2
    if f < DRIN:                                        # Winternacht im Fernsehen
        bild.rechteck(x0, y0 + TH - 4, TB - 2, 2, SCHNEE)
        bild.rechteck(x0 + 3, y0 + 5, 5, 2, (200, 60, 50))
        bild.rechteck(x0 + 2, y0 + 4, 7, 1, SCHNEE)
        bild.setze(x0 + 5, y0 + 6, (255, 215, 80))
        for sx, sy in ((3, 1), (19, 2), (9, 2)):
            bild.setze(x0 + sx, y0 + sy, (200, 210, 255))
        if f < STEIGT:
            for k, c in enumerate(((255, 60, 70), (255, 255, 255), (255, 255, 255))):
                bild.rechteck(x0 + 13, y0 + 4 + k, 2, 1, c)
            if f > STEIGT - 14 and (f // 2) % 2:        # die Zündschnur glimmt
                bild.setze(x0 + 14, y0 + 7, (255, 170, 40))
        elif f < RAUS:
            y = y0 + 4 - 8 * weich(f, STEIGT, RAUS + 3)
            for k, c in enumerate(((255, 60, 70), (255, 255, 255), (255, 255, 255), (255, 200, 60), (255, 130, 30))):
                bild.rechteck(x0 + 13, round(y) + k, 2, 1, c) if round(y) + k < y0 + TH - 4 else None
    else:                                               # der Kater ganz groß auf dem Schirm
        for k in range(3):                              # erst flimmert es
            if f < DRIN + 8 and (f + k) % 2:
                bild.rechteck(x0, y0 + 2 + 3 * k, TB - 2, 1, (160, 170, 210))
        if f >= DRIN + 5:
            cx = x0 + 11
            bild.rechteck(cx - 6, y0 + 2, 12, 7, FELL)
            for s in (-6, 3):
                bild.rechteck(cx + s, y0, 3, 2, FELL)
                bild.setze(cx + s + 1, y0 + 1, OHR)
            if f >= WINKT and (f // 12) % 3 == 0 or zu(f, 46):
                bild.rechteck(cx - 4, y0 + 4, 3, 1, (20, 10, 10))
                bild.rechteck(cx + 1, y0 + 4, 3, 1, (20, 10, 10))
            else:
                bild.rechteck(cx - 4, y0 + 3, 3, 2, (190, 250, 110))
                bild.rechteck(cx + 1, y0 + 3, 3, 2, (190, 250, 110))
                bild.rechteck(cx - 3, y0 + 3, 1, 2, (10, 10, 10))
                bild.rechteck(cx + 2, y0 + 3, 1, 2, (10, 10, 10))
            bild.rechteck(cx - 2, y0 + 6, 4, 2, HELL)
            bild.rechteck(cx - 1, y0 + 6, 2, 1, (255, 90, 120))
            if f >= WINKT:                              # winke, winke
                w = (f // 5) % 2
                bild.rechteck(cx + 8 + w, y0 + 2, 3, 3, FELL)
                bild.rechteck(cx + 8, y0 + 5, 2, 4, FELL)


def kater(bild, f):
    sitz = 44
    if f < GEHT:
        h = "sitzt"
        y = 8
        if RAUS - 4 <= f < STAUNT + 6 and (f // 4) % 2:
            y = 7
        stell(bild, "kater", sitz, y, h, 0, True)
    elif f < HINTEN + 8:
        p = (f - GEHT) / (HINTEN + 8 - GEHT)
        x = sitz - (sitz - 8) * p
        if x > 35:
            stell(bild, "kater", x, 8, "geht", f // 4, True)
        else:                                           # hinter den Fernseher: nur daneben und darunter zu sehen
            q = min(1, (35 - x) / 4)
            stell(bild, "kater", x, 8 + 5 * q, "geht", f // 4, True)


def maus(bild, f):
    y = 8
    links = True
    h = "steht"
    if STAUNT <= f < STAUNT + 10 or DRIN + 4 <= f < DRIN + 14:
        h = "schreck"
    if RAUS <= f < PLATZT and (f // 5) % 2 or f >= WINKT + 14 and (f // 6) % 2:
        y -= 1
    stell(bild, "maeuschen", 55, y, h, 0, links)
    if f >= WINKT + 14 and h == "steht":                # sie winkt zurück
        bild.rechteck(50, 3 + (f // 5) % 2, 1, 3, (150, 150, 165))


def extra(bild, f, leer):
    for t, x, y, c in ((PLATZT, 50, 3, (255, 215, 70)), (PLATZT + 5, 40, 3, (255, 100, 190)), (PLATZT + 9, 59, 3, (110, 230, 255))):
        bluete(bild, f, t, x, y, c, WAND, 5)
    if PLATZT <= f < PLATZT + 28:
        sofa(bild)                                      # das Feuerwerk platzt hinter dem Sofa
    if f >= GEHT:
        kater(bild, f)
        if f < HINTEN + 8:                              # der Fernseher steht davor
            fernseher(bild)
    bildschirm(bild, f)
    if f < GEHT:
        kater(bild, f)
    maus(bild, f)
    if RAUS <= f < PLATZT:                              # einmal quer durch die Stube
        x, y = pfad(f - RAUS, BAHN)
        x2, y2 = pfad(f - RAUS + 1, BAHN)
        rakete(bild, x, y, x2 - x, y2 - y)


bilder = szene("kammer", [], [eff("frage", GEHT - 14, 14, 34, 1), eff("ausruf", DRIN + 4, 12, 46, 1), eff("herz", WINKT + 20, 28, 43, 3)], ende=ENDE, hinten=hinten, extra=extra)
