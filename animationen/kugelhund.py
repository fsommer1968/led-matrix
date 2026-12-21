"""Das Kind rollt eine immer größere Schneekugel vor sich her und merkt nicht, dass es dabei den kleinen Hund mit einrollt. Da wedelt die Kugel plötzlich mit einem Schwanz, sie wackelt und platzt, und der Hund schüttelt sich heraus."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "kugelhund"
TITEL = "Die Kugel wedelt"
MODELL = "Opus 5.6"

HIMMEL, KANTE, SCHNEE, HELL, SCHATTEN = (110, 160, 220), (250, 252, 255), (190, 205, 235), (250, 252, 255), (150, 170, 215)
FELL, FLECK = (150, 70, 10), (60, 25, 5)
# der Hund: klein und braun mit hellem Bauch, 11 breit, Blick nach rechts
STEHT = ["......ooo..", "s.....obkb.", "s.....obbbn", ".bbbbbbbb..", ".bwwwwbb...", ".b.b.b.b..."]
WEDELT = ["......ooo..", "......obkb.", "ss....obbbn", ".bbbbbbbb..", ".bwwwwbb...", ".b.b.b.b..."]
HF = {"b": FELL, "s": FELL, "o": FLECK, "k": (0, 0, 0), "n": (0, 0, 0), "w": (235, 225, 205)}
STEHT_K, KF = gestalt("knirps_rot", "steht")
JUBELT, _ = gestalt("knirps_rot", "jubelt")
KF = dict(KF, g=(70, 45, 30))
# Weg der Kugel: (Bild, linke Kante unten, Durchmesser)
WEG = [(0, 6, 3), (14, 6, 3), (56, 20, 7), (72, 28, 9), (112, 41, 9), (240, 41, 9)]
HUND_X = 28
VERSCHLUCKT, HAELT, WEDELN, WACKELN, PLATZT, FREI = 79, 112, 126, 152, 170, 174


def kugel(bild, x, d, winkel, dy=0):
    """Schneekugel, links bei x, steht auf Zeile 12; zwei Schatten drehen sich mit."""
    r = d / 2
    cx, cy = x + r - 0.5, 12.5 - r + dy
    for yy in range(16):
        for xx in range(64):
            q = (xx - cx) ** 2 + (yy - cy) ** 2
            if q <= r * r + 0.3 and yy < 13:
                bild.setze(xx, yy, HELL if yy < 12 or d < 5 else SCHATTEN)
    if d > 5:
        for k in range(3):
            w = winkel + k * 2.1
            bild.setze(cx + r * 0.55 * math.cos(w), cy + r * 0.55 * math.sin(w), SCHATTEN)
            bild.setze(cx + r * 0.55 * math.cos(w) + 1, cy + r * 0.55 * math.sin(w), SCHATTEN)
    return cx, cy, r


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, SCHNEE)


def extra(bild, f, leer):
    x, d = pfad(f, WEG)
    x, d = round(x), round(d)
    # der Hund steht im Weg und schaut in die andere Richtung
    if f < VERSCHLUCKT:
        weg = max(0, x + 1 - HUND_X) if f > 60 else 0       # was die Kugel schon überrollt hat, klebt in ihr
        bild.figur(HUND_X, 7, ["." * weg + z[weg:] for z in (WEDELT if (f // 4) % 2 else STEHT)], HF)
    if f < PLATZT:
        wackelt = (f // 2) % 2 if f >= WACKELN else 0
        cx, cy, r = kugel(bild, x + wackelt, d, x * 0.35)
        if VERSCHLUCKT <= f < HAELT:                # beim Rollen schaut mal der Schwanz, mal die Nase heraus
            w = x * 0.35
            for q in (r + 0.6, r + 1.6, r + 2.6):
                yy = cy + q * math.sin(w)
                if round(yy) < 13:
                    bild.setze(cx + q * math.cos(w), yy, FELL)
        elif f >= WEDELN:                           # der Schwanz oben links wedelt
            seite = (f // 3) % 2
            sx, sy = round(cx) + 1, round(cy - r) - 1
            for k in range(3):
                bild.rechteck(sx + (k if seite else 0) , sy - k, 2, 1, FELL)
        if f >= WACKELN - 10:                       # und die Nase guckt vorn heraus
            nx = round(cx + r)
            bild.rechteck(nx, 8, 2, 2, FELL)
            bild.setze(nx + 2, 8, (0, 0, 0))
    else:
        u = f - PLATZT
        hx = 41
        if u < 10:
            bild.figur(hx, 7, STEHT, HF)
        elif u < 34:                                # er schüttelt sich, Schnee fliegt
            bild.figur(hx + (f // 2) % 2, 7, WEDELT if (f // 2) % 2 else STEHT, HF)
            for k in range(6):
                v = (f * 2 + k * 5) % 14
                bild.setze(hx + 5 + (k - 2.5) * (1 + v * 0.22), 6 - v * 0.6 + v * v * 0.05, HELL)
        else:
            hopst = (f // 4) % 2
            bild.figur(hx, 7 - hopst, WEDELT if hopst else STEHT, HF)
        if u < 14:                                  # die Kugel zerplatzt in Brocken
            for k in range(10):
                w = k * math.pi / 5 + 0.3
                bx, by = 45 + (4 + u * 1.2) * math.cos(w), 7 + (4 + u * 0.7) * math.sin(w) + u * u * 0.05
                if by < 11.5:
                    bild.rechteck(round(bx), round(by), 2 if u < 8 else 1, 1 if u > 4 else 2, HELL)
        bild.rechteck(39, 12, 4, 1, HELL)           # ein Rest bleibt liegen
        bild.rechteck(50, 12, 3, 1, HELL)
    # das Kind schiebt von hinten
    kx = x - 8
    if f < 14:
        kx = -2
    if f < HAELT:
        schritt = (f // 4) % 2
        zeilen = list(STEHT_K)
        if schritt:
            zeilen[9] = "..g...g..."
        zeilen[5], zeilen[6] = "...eeeee..", "...eeeeef."
        bild.figur(kx, 3, zeilen, KF)
    elif f < PLATZT:
        zurueck = min(2, (f - HAELT) // 4) if f < WACKELN else 4
        bild.figur(kx - zurueck, 3, STEHT_K, KF)
    elif f < FREI + 20:
        bild.figur(kx - 4, 3, gestalt("knirps_rot", "getroffen")[0] if f < PLATZT + 6 else STEHT_K, KF)
    else:
        bild.figur(kx - 4, 3 - (f // 5) % 2, JUBELT, KF)


bilder = szene("kammer", [],
    [eff("frage", WEDELN + 4, 22, 29, 1), eff("ausruf", PLATZT + 2, 16, 37, 0), eff("herz", FREI + 28, 30, 42, 4)],
    ende=240, hinten=hinten, extra=extra)
