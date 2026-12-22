"""Kurz vor Mitternacht klettern die Leuchtstriche der Digitaluhr aus ihren Ziffern und legen sich zu einem Haus, dann zu einem Fisch und zuletzt zu einer Rakete. Die saust davon, zerplatzt, und die Striche rieseln als vier Nullen wieder herunter."""
import math

from basis import mischen
from szene import szene
from _form import bunt

NAME = "uhrstriche"
TITEL = "Die Leuchtstriche"
MODELL = "Opus 5.6"

NACHT, GEHAEUSE = (8, 8, 34), (30, 32, 84)
LED, GOLD = (70, 255, 190), (255, 215, 70)
# Striche einer Ziffer: (x0, y0, x1, y1), acht breit und zwölf hoch
A, F_, B_, G, E_, C, D = (2, 0, 5, 0), (0, 2, 0, 4), (6, 2, 6, 4), (2, 5, 5, 5), (0, 7, 0, 9), (6, 7, 6, 9), (2, 10, 5, 10)
ZIFFERN = {"2": (A, B_, G, E_, D), "3": (A, B_, G, C, D), "5": (A, F_, G, C, D), "9": (A, F_, B_, G, C, D), "0": (A, F_, B_, E_, C, D)}
PLAETZE = (10, 20, 37, 47)
N = 24
HAUS_T, FISCH_T, RAKETE_T, START, KNALL, FALL, STEHT, ENDE = 34, 82, 130, 168, 182, 200, 220, 254


def uhr(text):
    s = [(x + a, 2 + b, x + c, 2 + d) for z, x in zip(text, PLAETZE) for a, b, c, d in ZIFFERN[z]]
    while len(s) < N:                                   # überzählige liegen anfangs doppelt
        s.append(s[(len(s) * 5) % 21])
    return s


def zerlegt(linien, n=N):
    """Teilt Linienzüge in n etwa gleich lange Striche."""
    stuecke = []
    laengen = [sum(math.dist(p, q) for p, q in zip(l, l[1:])) for l in linien]
    gesamt = sum(laengen)
    anzahl = [max(1, round(n * w / gesamt)) for w in laengen]
    while sum(anzahl) != n:
        k = max(range(len(linien)), key=lambda i: (laengen[i] / anzahl[i]) if sum(anzahl) < n else (anzahl[i] / laengen[i] if anzahl[i] > 1 else 0))
        anzahl[k] += 1 if sum(anzahl) < n else -1
    for l, gesamt_l, m in zip(linien, laengen, anzahl):
        def ort(w):
            for p, q in zip(l, l[1:]):
                d = math.dist(p, q)
                if w <= d + 1e-6:
                    return p[0] + (q[0] - p[0]) * w / d, p[1] + (q[1] - p[1]) * w / d
                w -= d
            return l[-1]
        for k in range(m):
            (a, b), (c, d) = ort(gesamt_l * (k + 0.06) / m), ort(gesamt_l * (k + 0.94) / m)
            stuecke.append((a, b, c, d))
    return sorted(stuecke, key=lambda s: s[0] + s[2])


HAUS = zerlegt([[(20, 13), (43, 13)], [(20, 13), (20, 7)], [(43, 7), (43, 13)], [(17, 8), (31.5, 1), (46, 8)], [(29, 13), (29, 9), (34, 9), (34, 13)], [(38, 4), (38, 1), (41, 1), (41, 5)]])
FISCH = zerlegt([[(18, 7), (24, 3), (32, 1), (40, 3), (44, 7), (40, 11), (32, 13), (24, 11), (18, 7)], [(44, 7), (52, 2), (52, 12), (44, 7)], [(24, 6), (25, 6)], [(31, 4), (33, 7), (31, 10)]])
RAKETE = zerlegt([[(28, 11), (28, 4), (31.5, -1), (35, 4), (35, 11), (28, 11)], [(27, 8), (24, 11), (25, 12)], [(36, 8), (39, 11), (38, 12)], [(31, 5), (32, 5)]])
ANFANG = sorted(uhr("2359"), key=lambda s: s[0] + s[2])
SCHLUSS = sorted(uhr("0000"), key=lambda s: s[0] + s[2])


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, 15, 64, 1, GEHAEUSE)


def zwischen(a, b, p, k):
    """Strich wandert von a nach b, jeder ein wenig später, mit kleinem Hüpfer."""
    p = min(1, max(0, p * 1.5 - 0.5 * k / N))
    p = p * p * (3 - 2 * p)
    hub = 2.5 * math.sin(math.pi * p)
    return tuple(x + (y - x) * p - (hub if i % 2 else 0) for i, (x, y) in enumerate(zip(a, b)))


def extra(bild, f, leer):
    for k in range(N):
        farbe = LED
        if f < HAUS_T:
            s = ANFANG[k]
            if f > HAUS_T - 12:                         # die Striche werden unruhig
                w = ((f // 2 + k) % 3) - 1
                s = (s[0], s[1] + w * 0.6, s[2], s[3] + w * 0.6)
        elif f < FISCH_T:
            s = zwischen(ANFANG[k], HAUS[k], (f - HAUS_T) / 24, k)
            farbe = LED if f < HAUS_T + 12 else (255, 170, 70)
        elif f < RAKETE_T:
            s = zwischen(HAUS[k], FISCH[k], (f - FISCH_T) / 24, k)
            farbe = (255, 170, 70) if f < FISCH_T + 12 else (90, 190, 255)
            if f >= FISCH_T + 24:                       # der Fisch schwimmt ein Stück
                dx = round(2.4 * math.sin((f - FISCH_T - 24) * 0.26))
                wippt = 1 if s[0] + s[2] > 92 and (f // 4) % 2 else 0
                s = (s[0] - dx, s[1] + wippt, s[2] - dx, s[3] + wippt)
        elif f < KNALL:
            s = zwischen(FISCH[k], RAKETE[k], (f - RAKETE_T) / 24, k)
            farbe = (90, 190, 255) if f < RAKETE_T + 12 else (255, 80, 110)
            if START - 8 <= f < START:
                s = (s[0] + (f // 2) % 2, s[1], s[2] + (f // 2) % 2, s[3])
            elif f >= START:
                hoch = 0.13 * (f - START) ** 2
                s = (s[0], s[1] - hoch, s[2], s[3] - hoch)
        elif f < FALL:                                  # alle Striche fliegen als Funken auseinander
            u = (f - KNALL) / (FALL - KNALL)
            w = 2 * math.pi * k / N
            r = 4 + 26 * (1 - (1 - u) ** 2) * (1 if k % 2 else 0.55)
            x, y = 31.5 + r * math.cos(w), 6 + 0.32 * r * math.sin(w) + 2 * u * u
            s = (x, y, x + 3 * math.cos(w), y + 1.2 * math.sin(w))
            farbe = bunt(k)
        else:
            w = 2 * math.pi * k / N
            r = 30 * (1 if k % 2 else 0.55)
            x, y = 31.5 + r * math.cos(w), 8 + 0.32 * r * math.sin(w)
            von = sorted([(31.5 + 30 * (1 if j % 2 else 0.55) * math.cos(2 * math.pi * j / N), 8 + 9.6 * (1 if j % 2 else 0.55) * math.sin(2 * math.pi * j / N), j) for j in range(N)])[k]
            p = min(1, (f - FALL) / (STEHT - FALL))
            z = SCHLUSS[k]
            s = zwischen((von[0], von[1], von[0] + 3, von[1]), z, p, k)
            farbe = bunt(von[2]) if f < FALL + 8 else mischen(bunt(von[2]), GOLD, 0.5) if f < FALL + 16 else GOLD
            if f > STEHT and (f // 8) % 2 and f < STEHT + 24:
                farbe = (255, 250, 200)
        strich(bild, s, farbe)
    if f < HAUS_T - 12 or f >= STEHT:                   # der Doppelpunkt
        c = LED if f < HAUS_T else GOLD
        if (f // 10) % 2 == 0 or f >= STEHT:
            bild.rechteck(31, 5, 2, 2, c)
            bild.rechteck(31, 9, 2, 2, c)
    if RAKETE_T + 26 <= f < KNALL:                          # Feuer unter der Rakete
        hoch = 0.13 * max(0, f - START) ** 2
        for k in range(3):
            y = 13 - hoch + k
            if y < 16:
                bild.rechteck(30 + k // 2, round(y), 4 - 2 * (k // 2), 1, (255, 200, 60) if (f + k) % 3 else (255, 120, 40))


def strich(bild, s, farbe):
    x0, y0, x1, y1 = s
    n = max(1, math.ceil(max(abs(x1 - x0), abs(y1 - y0))))
    for k in range(n + 1):
        x, y = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n
        bild.rechteck(round(x), round(y), 2 if abs(x1 - x0) < abs(y1 - y0) + 0.1 else 1, 2 if abs(x1 - x0) >= abs(y1 - y0) + 0.1 else 1, farbe)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
