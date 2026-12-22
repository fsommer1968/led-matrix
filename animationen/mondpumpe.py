"""Am Silvesterhimmel hängt nur eine schmale Mondsichel, da pumpt die Maus sie mit der Luftpumpe auf, halb, voll, kugelrund. Doch dann pumpt sie einmal zu viel, der Mond saust pfeifend kreuz und quer über den Himmel und hängt am Ende wieder schmal da."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "mondpumpe"
TITEL = "Der aufgepumpte Mond"
MODELL = "Opus 5.6"

NACHT = (16, 22, 92)
MOND, AUGE, MUND, WANGE = (255, 224, 110), (70, 40, 60), (200, 70, 70), (255, 160, 110)
PUMPE, PUMPE_H, SCHLAUCH = (240, 60, 70), (255, 170, 170), (120, 200, 160)
MX, MY = 47, 6
STOESSE = (34, 52, 70, 88, 104, 118, 130)               # Bilder, in denen gepumpt wird
ZUVIEL, SAUST, SCHLAFF, ENDE = 138, 150, 204, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((3, 2), (30, 3), (61, 11)):
            b.setze(x, y, (165, 175, 235))


def luft(f):
    """Wie voll der Mond ist: 0 = Sichel, 1 = Vollmond, darüber zu dick."""
    v = 0.0
    for n, t in enumerate(STOESSE):
        v += (0.19 if n < 5 else 0.14) * weich(f, t, t + 9)
    return v


def mond(bild, x, y, r, fuell, f, gesicht):
    """Mond mit Halbmesser r; fuell 0 bis 1 schiebt den Schatten nach links hinaus."""
    for py in range(int(y - r - 1), int(y + r + 2)):
        for px in range(int(x - r - 1), int(x + r + 2)):
            d = math.hypot(px - x, py - y)
            if d <= r + 0.2:
                rand = math.sqrt(max(0, (r + 0.2) ** 2 - (py - y) ** 2))
                grenze = rand * (0.52 - 1.52 * fuell)   # Rand des Schattens: wandert nach links
                if fuell >= 0.98 or px - x >= grenze:
                    bild.setze(px, py, MOND)
    if not gesicht:
        return
    x, y = round(x), round(y)
    if gesicht == "froh":
        for s in (-3, 1):
            bild.rechteck(x + s, y - 1, 2, 1, AUGE)
        bild.rechteck(x - 1, y + 2, 3, 1, MUND)
    elif gesicht == "voll":                             # dicke Backen, große Augen
        for s in (-3, 2):
            bild.rechteck(x + s, y - 2, 2, 3, (255, 255, 255))
            bild.rechteck(x + s, y - 1, 1, 2, AUGE)
        bild.rechteck(x - 5, y + 1, 2, 2, WANGE)
        bild.rechteck(x + 4, y + 1, 2, 2, WANGE)
        bild.rechteck(x, y + 2, 1, 2, MUND)
    else:
        for s in (-2, 1):
            bild.rechteck(x + s, y - 2, 1, 2, AUGE)
        bild.rechteck(x - 1, y + 2, 3, 1, MUND)


def extra(bild, f, leer):
    v = luft(f)
    # Schlauch von der Pumpe zum Mond
    if f < SAUST:
        zittert = (f // 2) % 2 if f >= ZUVIEL else 0
        r = 5.2 + (0.4 * min(1, v) + 2.2 * max(0, v - 0.95) / 0.28)
        x, y = MX + zittert, max(MY, r + 0.4)
        ansatz = (x + r * 0.35, y + r * 0.85)
        strich(bild, [(21, 13), (30, 13), (38, 12.4), ansatz], SCHLAUCH)
        gesicht = "voll" if v > 1.02 else "auf" if v > 0.55 else None
        mond(bild, x, y, r, min(1, v), f, gesicht)
        if any(t <= f < t + 9 for t in STOESSE):        # ein Luftstoß läuft durch den Schlauch
            t = max(t for t in STOESSE if t <= f)
            q = (f - t) / 9
            sx = 21 + (ansatz[0] - 21) * q
            sy = 13 if q < 0.55 else 13 + (ansatz[1] - 13) * (q - 0.55) / 0.45
            bild.rechteck(round(sx) - 1, round(sy) - 1, 2, 2, (225, 255, 235))
    elif f < SCHLAFF:                                   # pfffft! kreuz und quer
        u = (f - SAUST) / (SCHLAFF - SAUST)
        r = 6.4 - 1.2 * u
        x = 43 + 14 * math.cos(u * 11.5 + 0.9) * (1 - 0.2 * u)
        y = 6.6 + 2.4 * math.sin(u * 17)
        q = weich(f, SCHLAFF - 10, SCHLAFF)
        x, y = x + (MX - x) * q, y + (MY - y) * q
        mond(bild, x, max(r - 0.6, y), r, 1 - max(0, (u - 0.72) / 0.28), f, "voll" if u < 0.55 else None)
        dx = 24 * math.sin(u * 11.5 + 0.9)              # Flugrichtung: dagegen pufft die Luft hinaus
        s = 1 if dx > 0 else -1
        for k in range(4):
            bild.rechteck(round(x + s * (r + 2 + 2.4 * k)), round(y + (f + k) % 3 - 1), 2 if k < 2 else 1, 1, (225, 235, 255))
        strich(bild, [(21, 13), (30, 13), (38, 13), (43, 13)], SCHLAUCH)
    else:
        q = 1.2 * math.sin((f - SCHLAFF) * 0.3) * max(0, 1 - (f - SCHLAFF) / 26)
        mond(bild, MX + q, MY, 5.2, 0.0, f, None)
        strich(bild, [(21, 13), (30, 13), (38, 13), (43, 13)], SCHLAUCH)
    # die Pumpe: Der Griff geht auf und ab
    tief = 0
    for t in STOESSE:
        if t - 6 <= f < t + 6:
            tief = round(4 * (weich(f, t - 1, t + 4) if f >= t - 1 else 0))
    bild.rechteck(17, 9, 4, 5, PUMPE)
    bild.rechteck(18, 9, 1, 4, PUMPE_H)
    griff = 4 + tief
    bild.rechteck(18, griff, 2, 9 - griff, (215, 225, 250))
    bild.rechteck(15, griff, 8, 1, (255, 225, 90))
    # die Maus hängt am Griff und drückt
    kommt = weich(f, 2, 18)
    if f < SAUST - 6:
        steht = f < STOESSE[0] - 12
        if steht:
            maus(bild, -5 + 16 * kommt, 13 - (huepft(f, 1, 4) if f < 18 else 0), f)
        else:
            p = weich(f, STOESSE[0] - 12, STOESSE[0] - 5)
            maus(bild, 11 + 8 * p, 13 + (griff - 1 - 13) * p - 2 * math.sin(math.pi * p) * (p < 1), f)
    else:
        p = weich(f, SAUST - 6, SAUST + 2)
        maus(bild, 19 - 9 * p, 3 + 10 * p, f, links=False)
        if f > SCHLAFF + 14:                            # schaut verlegen
            bild.rechteck(9, 12, 1, 1, WANGE)
    for t, x, y, c in ((0, 31, 4, 0), (14, 60, 5, 1), (26, 36, 5, 2)):
        strahlen(bild, f, SCHLAFF + 6 + t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((255, 130, 220), (255, 240, 200)))[c], 4, NACHT, 24)


bilder = gerafft(szene("kammer", [], [eff("ausruf", ZUVIEL, 14, 30, 1), eff("frage", SCHLAFF + 4, 16, 10, 2)], ende=ENDE, hinten=hinten, extra=extra), 226)
