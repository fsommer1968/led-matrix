"""Die große Rakete lässt ihre drei Kinder starten, zwei platzen oben als bunte Blumen, doch das kleinste macht nur pft und plumpst in den Schnee. Da nimmt die Mutter es huckepack, und zusammen werden sie die allergrößte Blume mit einem kleinen Herz darin."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _strahlen import strahlen

NAME = "raketenmama"
TITEL = "Die Raketenmama"
MODELL = "Opus 5.6"

NACHT = (14, 20, 82)
WEISS_, DUNKEL = (250, 250, 255), (30, 20, 50)
MAMA = ["....r....", "...rrr...", "..rrrrr..", "..rrrrr..", "..wwwww..", "..wkwkw..", "..wwwww..", "..wmmmw..", "..wwwww..", "..rrrrr..", ".rwwwwwr.", "rr.rrr.rr"]
KLEIN = ["...f...", "..fff..", ".wwwww.", ".wkwkw.", ".wwwww.", ".fffff.", "ff...ff"]
FARBEN = ((255, 90, 90), (90, 200, 255), (255, 215, 60))
MX, PLATZ = 50, (9, 20, 31)
START = (26, 58, 92)
FAELLT, TROST, HOPP, AB, KNALL, ENDE = 108, 126, 142, 164, 184, 254
HERZ = [".xx.xx.", "xxxxxxx", "xxxxxxx", ".xxxxx.", "..xxx..", "...x..."]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=NACHT)
    for b in (bild, leer):
        for x, y in ((3, 4), (26, 1), (39, 5), (60, 2)):
            b.setze(x, y, (150, 160, 225))


def feuer(bild, x, y, f, breit=3):
    """Flamme unter der Rakete, y = erste Zeile darunter."""
    for k in range(4):
        b = max(1, breit - k)
        yy = round(y + k)
        if yy < 14 and (k < 2 or (f + k) % 3):
            bild.rechteck(round(x) - b // 2, yy, b, 1, ((255, 250, 200), (255, 220, 80), (255, 150, 40), (220, 80, 30))[k])


def klein(bild, x, y, f, n, froh=True, zu=False):
    z = list(KLEIN)
    if zu:
        z[3] = ".wwwww."
    if not froh:
        z[4] = ".wwmww."
    mal(bild, x, y, z, {"f": FARBEN[n], "w": WEISS_, "k": DUNKEL, "m": (210, 60, 90)})


def mama(bild, x, y, f, froh=True):
    z = list(MAMA)
    if f % 58 < 3:
        z[5] = "..wwwww.."
    if not froh:
        z[7] = "..wwmww.."
    mal(bild, x, y, z, {"r": (240, 60, 130), "w": WEISS_, "k": DUNKEL, "m": (210, 50, 90)})


def extra(bild, f, leer):
    # die beiden größeren Kinder
    for n in range(2):
        t = START[n]
        x = PLATZ[n]
        if f < t:
            zittert = (f // 2) % 2 if f > t - 10 else 0
            klein(bild, x + zittert, 13 - (huepft(f + 5 * n, 1, 7) if f < t - 10 else 0), f, n, zu=(f + 20 * n) % 55 < 3)
        elif f < t + 14:
            y = 13 - 0.075 * (f - t) ** 2
            klein(bild, x, y, f, n)
            feuer(bild, x, y + 1, f)
        else:
            strahlen(bild, f, t + 14, x + (0 if n else 1), 6, (FARBEN[n], FARBEN[n]), 6, NACHT, 34)
    # das kleinste: pft
    t = START[2]
    x3, y3 = PLATZ[2], 13
    if f < HOPP:
        if f < t:
            klein(bild, x3 + ((f // 2) % 2 if f > t - 10 else 0), 13 - (huepft(f + 10, 1, 7) if f < t - 10 else 0), f, 2, zu=(f + 40) % 55 < 3)
        elif f < FAELLT:
            p = (f - t) / (FAELLT - t)
            y3 = 13 - 5 * 4 * p * (1 - p) * 0.9
            klein(bild, x3, y3, f, 2, froh=p < 0.5)
            if p < 0.5:
                feuer(bild, x3, y3 + 1, f, 1)
            for k in range(3):                          # nur ein bisschen Rauch
                q = ((f + 4 * k) % 12) / 12
                bild.setze(x3 + (k - 1) * (1 + 2 * q), 13 - 2 * q, (150, 155, 190))
        else:                                           # sitzt traurig da
            klein(bild, x3, 13, f, 2, froh=False, zu=(f // 7) % 2 == 0)
            u = (f - FAELLT) % 16
            if u < 12:
                bild.rechteck(x3 + 3, 9 + u // 4, 1, 1, (130, 210, 255))
    # die Mutter
    if f < AB:
        mx = MX - 8 * weich(f, FAELLT + 4, TROST)
        my = 13 - (huepft(f, 1, 9) if any(s + 14 <= f < s + 30 for s in START[:2]) else (f // 4) % 2 if FAELLT + 4 <= f < TROST else 0)
        mx += (f // 2) % 2 if f > AB - 8 else 0
        mama(bild, mx, my, f, froh=not FAELLT - 4 <= f < TROST)
        if f >= HOPP:                                   # hüpft auf ihren Rücken
            x, y = bogen((f - HOPP) / 12, PLATZ[2], 13, mx + 8, 11, 5)
            klein(bild, x, max(5, y), f, 2)
        if f > AB - 8:
            feuer(bild, mx, 14, f)
    elif f < KNALL:
        y = 13 - 0.075 * (f - AB) ** 2
        x = MX - 8 - 9 * ((f - AB) / (KNALL - AB)) ** 2
        mama(bild, x, y, f)
        klein(bild, x + 8, y - 2, f, 2)
        feuer(bild, x, y + 1, f, 5)
        feuer(bild, x + 8, y - 1, f, 1)
    # die allergrößte Blume
    if f >= KNALL:
        cx, cy = 32, 6
        for t, r, farben in ((0, 9, ((255, 215, 60), (240, 60, 130))), (35, 9, ((255, 130, 200), (90, 200, 255)))):
            u = f - KNALL - t
            if 0 <= u < 36:
                for k in range(16):
                    w = k * math.pi / 8 + (0.2 if t else 0)
                    weit = (r + 8 * abs(math.cos(w))) * min(1, (u + 1) / 14)
                    innen = 5.4 if u < 20 else 5.4 + (weit - 5.4) * (u - 20) / 16
                    q = innen
                    while q < weit:
                        bild.setze(cx + q * math.cos(w), cy + q * 0.72 * math.sin(w), farben[0] if q < weit * 0.62 else farben[1])
                        q += 0.8
        p = min(1, (f - KNALL) / 10)
        gross = p >= 1 and (f // 10) % 2
        for dy, z in enumerate(HERZ):
            for dx, c in enumerate(z):
                if c == "x" and math.hypot(dx - 3, dy - 2.5) <= 4.5 * p:
                    bild.setze(cx - 3 + dx, cy - 2 + dy, (255, 130, 160) if gross else (255, 50, 90))
        if p >= 1:
            bild.setze(cx - 2, cy - 1, (255, 225, 235))


bilder = szene("kammer", [], [eff("ausruf", START[1] - 14, 10, 20, 1), eff("frage", FAELLT + 2, 14, 30, 1), eff("herz", HOPP - 12, 18, 35, 1)], ende=ENDE, hinten=hinten, extra=extra)
