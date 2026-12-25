"""Goldene Sterne und ein Mond leuchten am blauen Himmel, und die Maus sitzt darunter und wundert sich, denn der ganze Himmel hebt und senkt sich. Da geht der Blick zurück, immer weiter, und es ist gar nicht der Himmel, sondern die Sternendecke vom großen Bären, der im Bett liegt und schläft. Da schlüpft sie zu ihm darunter."""
import math

from szene import szene
from _beiwerk import frage
from _gestalten import maus
from _krimskrams import wegpunkt
from _naehkaestchen import minimaus
from _raffen import gerafft
from _rappelkiste import stube
from _zettelkasten import schlafz

NAME = "himmel_ist_eine_decke"
TITEL = "Der Himmel atmet"
MODELL = "Opus 5.6"

WAND = (118, 74, 128)
DECKE, FALTE, GOLD, MOND = (24, 44, 140), (60, 92, 206), (255, 214, 60), (255, 240, 186)
FELL, HELL, DUNKEL, OHR = (190, 114, 54), (245, 208, 155), (40, 18, 36), (236, 160, 130)
WUNDERT, ZURUECK, DA, LAUF, HUPF, DRIN, ENDE = 30, 84, 132, 146, 176, 190, 256
STERNE = ((11, 11, 0.72), (15, 9, 0.72), (18, 11, 1.05), (33, 9, 1.05), (32, 12, 0.72), (37, 10, 0.72))
MX, MY = 27, 10                      # der Mond auf der Decke


def oberkante(x, atem):
    """Oberkante der gewölbten Decke in Spalte x."""
    return 13.4 - (3.4 + 4.0 * math.sin(math.pi * min(1, max(0, (x - 6.5) / 37) * 1.02)) ** 0.8) * atem


def farbe(x, y, atem, ruck):
    """Farbe der Schlafstube am Ort (x, y); so lässt sie sich beliebig vergrößern; ruck = so weit hebt der Atem das Muster."""
    # der Kopf vom Bären auf dem Kissen
    kx, ky = x - 47, y - 7.4
    for s in (-1, 1):
        r = math.hypot(kx - 4.0 * s, ky + 3.8)
        if r < 1.0:
            return OHR
        if r < 2.1 and ky < -2.2:
            return FELL
    if (kx / 5.4) ** 2 + (ky / 4.3) ** 2 < 1:
        if abs(kx) < 1.0 and 0.4 <= ky < 1.4:
            return DUNKEL                               # Nase
        if (kx / 2.6) ** 2 + ((ky - 1.6) / 1.9) ** 2 < 1:
            return HELL
        if 1.4 < abs(kx) < 3.5 and -1.2 <= ky < -0.3:
            return (96, 46, 28)                         # geschlossene Augen
        return FELL
    # die Decke wölbt sich über seinem Bauch
    if 6.5 <= x <= 43.5:
        if oberkante(x, atem) <= y < 13.4:
            yy = y + ruck                               # Zeile auf der ruhenden Decke
            if math.hypot(x - MX, yy - MY) < 2.3 and math.hypot(x - MX - 1.3, yy - MY + 0.7) > 1.85:
                return MOND
            for sx, sy, r in STERNE:
                if abs(x - sx) + abs(yy - sy) < r:
                    return GOLD
            return FALTE if x > 41.5 else DECKE
    if 40 <= x <= 56 and 9.2 <= y < 13.4 or 41 <= x <= 55.5 and 6.6 <= y < 9.2:
        return (240, 240, 255) if y < 12 else (196, 204, 240)   # Kissen
    # das Bett aus Holz
    if 57 <= x < 60 and y >= 2.4 or 3.5 <= x < 6.5 and y >= 7.4:
        return (206, 128, 76) if y >= 14 or y < 14 else WAND
    if 3.5 <= x < 60 and 13.4 <= y < 14.6:
        return (160, 92, 62)
    return None


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    atem = 1 + 0.09 * math.sin(f * math.pi / 17)
    z = 2.9 ** (1 - wegpunkt(f, ((ZURUECK, 0), (DA, 1))))   # so stark vergrößert
    fx = wegpunkt(f, ((ZURUECK, 24.5), (DA, 31.5)))
    fy = wegpunkt(f, ((ZURUECK, 10.5), (DA, 7.5)))
    ruck = round((atem - 1) * 8 * z) / z
    for py in range(16):
        for px in range(64):
            c = farbe(fx + (px - 31.5) / z, fy + (py - 7.5) / z, atem, ruck)
            if c:
                bild.px[py][px] = c
            elif z > 1.01 and f < DA:
                wy = fy + (py - 7.5) / z
                bild.px[py][px] = WAND if wy < 14 else (150, 84, 60) if wy < 15 else (96, 52, 48)
    # die Maus sitzt auf der Decke und hebt und senkt sich mit
    hebt = round((atem - 1) * 8 * z)
    froh = f >= DRIN + 10
    if f < HUPF:
        mx = wegpunkt(f, ((ZURUECK, 24), (DA, 17), (LAUF, 17), (HUPF, 37)))
        auf = math.ceil(oberkante(mx, atem)) - 1
        my = 13 - hebt if f < ZURUECK else auf + (13 - hebt - auf) * (1 - wegpunkt(f, ((ZURUECK, 0), (DA, 1))))
        geht = LAUF <= f < HUPF
        maus(bild, mx, round(my) - ((f // 3) % 2 if geht else 0), f, links=not geht and (f // 22) % 2 == 1, schal=(255, 90, 120))
    elif f < DRIN:                                      # sie schlüpft oben unter die Decke
        p = (f - HUPF) / (DRIN - HUPF)
        maus(bild, 37 + 2 * p, round(5 - 3 * math.sin(math.pi * p) + 3 * p), f, schal=(255, 90, 120))
    if f >= DRIN:
        minimaus(bild, 39, 10, f, zu_=froh)
        for y in (11, 12):
            bild.rechteck(36, y, 7, 1, FALTE)
        schlafz(bild, f, 34, 2)
    if WUNDERT <= f < ZURUECK - 4:
        frage(bild, 23, 2 - hebt)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
