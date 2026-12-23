"""Der Pinguin steht auf Wasserskiern, und vorn zieht ihn der Wal am Seil durch die Wellen. Der Wal taucht ab und springt in hohem Bogen wieder heraus, der Pinguin fliegt hinterher und landet weich auf seinem Rücken."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import pinguin
from _fundus import faden
from _raffen import gerafft
from _raritaeten import WAL, WALF
from _werkbank import gedreht
from _wunderkiste import spritzer

NAME = "wasserski"
TITEL = "Pinguin auf Wasserskiern"
MODELL = "Opus 5.6"

HIMMEL, MEER, MEER_D, GISCHT = (120, 196, 250), (20, 96, 200), (14, 70, 164), (232, 246, 255)
TAUCHT, WEG_, SPRUNG, PLATSCH, SITZT, ENDE = 80, 100, 118, 164, 190, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 4, MEER)


def welle(f, x):
    return 11.5 + 0.9 * math.sin((x + f * 0.9) * 0.36)


def extra(bild, f, leer):
    # Eisberge ziehen vorbei
    for k in range(3):
        x = round((70 + 40 * k - f * 0.45) % 120) - 24
        for q in range(-5, 6):
            h = 4 - abs(q) * 3 // 4
            if h > 0:
                bild.rechteck(x + q, 11 - h, 1, h + 1, (214, 236, 255) if q < 1 else (176, 210, 250))
    # der Wal
    wx, wy, w = 48, 9.5, 0.0
    if f < TAUCHT:
        wy = 10.5 + 0.7 * math.sin(f / 7)
    elif f < WEG_:
        p = (f - TAUCHT) / (WEG_ - TAUCHT)
        wy, w = 10.5 + 11 * p * p, 0.5 * p
    elif f < SPRUNG:
        wy = 26
    elif f < PLATSCH:
        p = (f - SPRUNG) / (PLATSCH - SPRUNG)
        wy, w = 20 - 8.6 * p - 4 * 9.6 * p * (1 - p), -0.85 + 1.35 * p
    else:
        p = weich(f, PLATSCH, SITZT)
        wy, w = 11.4 + 0.7 * math.sin(f / 7) * p, 0.5 * (1 - p)
    gedreht(bild, wx, wy, WAL, WALF, w)
    s, c = math.sin(w), math.cos(w)
    schwanz = (wx - 10 * c, wy - 10 * s)
    # Schwanzflosse
    for dx, dy in ((0, 0), (0, 1), (-1, 0), (-1, -1), (-2, -1), (-2, -2), (-3, -2), (-2, 0), (-3, 1)):
        bild.setze(schwanz[0] + dx * c - dy * s, schwanz[1] + dx * s + dy * c, WALF["w"])
    # der Pinguin am Seil
    px, py = 12, round(welle(f, 12))
    fliegt = False
    if f >= PLATSCH - 22:
        p = min(1, (f - PLATSCH + 22) / (SITZT - PLATSCH + 22))
        px = 12 + (wx - 2 - 12) * p
        py = max(7, 11 - 3.4 * p - 4 * 1.2 * p * (1 - p))
        fliegt = p < 1
        if p >= 1:
            py = round(wy - 4)
    if f < SITZT - 8 and not (WEG_ - 4 <= f < SPRUNG + 2):
        faden(bild, px + 3, py - 3, schwanz[0] - 2, min(13, schwanz[1]), (255, 236, 150))
    elif f < SPRUNG + 4:
        faden(bild, px + 3, py - 3, 36, 12, (255, 236, 150))
    # Meer davor
    for x in range(64):
        y = round(welle(f, x))
        bild.rechteck(x, max(y + 1, 12), 1, 16, MEER)
        bild.setze(x, y + 1, GISCHT if (x + f) % 9 < 2 else (70, 150, 236))
        bild.rechteck(x, 15, 1, 1, MEER_D)
    pinguin(bild, px, py, f, froh=f >= SITZT + 6)
    if f < SITZT:                                       # Skier
        for k in range(11):
            bild.setze(px - 5 + k, py + 1 - (k == 10), (255, 80, 90))
        if not fliegt:
            for k in range(4):
                bild.setze(px - 7 - k, py + 1 - (f // 2 + k) % 3, GISCHT)
    elif f < SITZT + 50:                                # die Skier bleiben zurück und treiben davon
        bild.rechteck(round(40 - 1.1 * (f - SITZT)), 11, 11, 1, (255, 80, 90))
    if f >= SITZT:                                      # Fontäne vor Freude
        u = f % 30
        if u < 20:
            oben = round(wy - 2)                        # sie steigt genau aus seinem Kopf
            hoch = min(4, 1 + u // 2)
            bild.rechteck(55, oben - hoch, 1, hoch, GISCHT)
            if hoch == 4:
                for dx, dy in ((-1, -5), (1, -5), (-2, -4), (2, -4), (-2, -3), (2, -3)):
                    bild.setze(55 + dx, oben + dy, GISCHT)
    spritzer(bild, 48, 12, f - WEG_ + 6, GISCHT, 9)
    spritzer(bild, 44, 12, f - SPRUNG - 6, GISCHT, 9)
    spritzer(bild, 50, 12, f - PLATSCH + 2, GISCHT, 11, 3)
    if WEG_ <= f < SPRUNG + 6:
        ausruf(bild, 20, 0, (255, 90, 90))
    if f >= SITZT + 8:
        herz(bild, 34, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
