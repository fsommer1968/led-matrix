"""Drei große runde Lebkuchen stehen auf dem Tisch, und die Maus knabbert aus dem ersten eine Mondsichel und aus dem zweiten einen Stern. Am dritten nagt sie ganz vorsichtig, bis ein Herz übrig bleibt, und das schenkt sie der anderen Maus."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _form import glanz
from _gestalten import maus
from _stell import zimmer

NAME = "knabberherz"
TITEL = "Das Knabberherz"
MODELL = "Opus 5.6"

WAND = (34, 26, 92)
TEIG, TEIG_D, KRUME = (206, 124, 56), (160, 88, 38), (235, 165, 90)
KX, KY, R = (12, 32, 52), 8, 5                          # Mitten der drei Lebkuchen
STERN = [".....x.....", ".....x.....", "....xxx....", "....xxx....", "xxxxxxxxxxx", ".xxxxxxxxx.", "..xxxxxxx..", "..xxxxxxx..", ".xxxx.xxxx.", ".xxx...xxx.", ".x.......x."]
HERZ = [".xxx...xxx.", "xxxxx.xxxxx", "xxxxxxxxxxx", "xxxxxxxxxxx", "xxxxxxxxxxx", ".xxxxxxxxx.", "..xxxxxxx..", "...xxxxx...", "....xxx....", ".....x....."]
GUSS = ((255, 225, 90), (255, 190, 50), (255, 60, 90))
# (Bild von, bis, Lebkuchen, Seite: -1 von links, 1 von rechts)
BISSE = ((20, 48, 0, 1), (56, 76, 1, -1), (90, 110, 1, 1), (118, 140, 2, -1), (154, 176, 2, 1))
SCHENKT, ENDE = 186, 246


def bleibt(n, dx, dy):
    """Gehört das Feld zur fertigen Form?"""
    if n == 0:
        return math.hypot(dx - 3.2, dy + 0.3) > 4.6
    z = STERN if n == 1 else HERZ
    r, c = dy + (5 if n == 1 else 4), dx + 5
    return 0 <= r < len(z) and 0 <= c < 11 and z[r][c] == "x"


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def kuchen(bild, f, n):
    fertig = max(b for a, b, k, s in BISSE if k == n)
    x0 = KX[n] - (round(3 * weich(f, SCHENKT, SCHENKT + 10)) if n == 2 else 0)
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            if math.hypot(dx, dy) > 5.4:
                continue
            if not bleibt(n, dx, dy):
                weg = False
                for a, b, k, s in BISSE:
                    if k != n or n and (dx > 0) != (s > 0) and dx:
                        continue
                    if n and dx == 0 and s < 0:
                        continue
                    # von außen nach innen, zackig wie kleine Bisse
                    lage = (5 - s * dx) + 1.4 * math.sin(dy * 1.9)
                    if f >= a + (b - a) * min(1, max(0.04, lage / (9 if n == 0 else 6))):
                        weg = True
                if weg:
                    continue
            c = TEIG if f < fertig else GUSS[n]
            if f >= fertig and not all(bleibt(n, dx + p, dy + q) and math.hypot(dx + p, dy + q) <= 5.4 for p, q in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                c = TEIG
            elif f < fertig and (dx, dy) in ((-2, -2), (2, -1), (0, 2), (-2, 2), (1, -3)):
                c = TEIG_D
            bild.setze(x0 + dx, KY + dy, c)
    if f >= fertig:
        for dx, dy in ((-3, -2), (2, 0)):
            if bleibt(n, dx, dy):
                glanz(bild, f, x0 + dx, KY + dy)


def extra(bild, f, leer):
    for n in range(3):
        kuchen(bild, f, n)
    # die Maus läuft von Lücke zu Lücke
    orte = ((0, 70), (4, 70), (18, 22), (76, 22), (90, 42), (140, 42), (154, 61), (999, 61))
    x = 70
    laeuft = False
    for (t0, a), (t1, b) in zip(orte, orte[1:]):
        if t0 <= f < t1:
            x = a + (b - a) * (f - t0) / (t1 - t0)
            laeuft = a != b
    links = f < 50 or 86 <= f < 114 or f >= 152
    knabbert = next(((a, b, n, s) for a, b, n, s in BISSE if a <= f < b), None)
    y = 13
    if laeuft:                                          # im Bogen über den Kuchen hinweg
        for t0, t1, h in ((76, 90, 9), (140, 154, 9)):
            if t0 <= f < t1:
                p = (f - t0) / (t1 - t0)
                y = 13 - 4 * h * p * (1 - p)
        if f < 18:
            y -= (f // 3) % 2
    if knabbert:
        a, b, n, s = knabbert
        x -= s * ((f // 3) % 2)
        for k in range(3):                              # Krümel
            p = ((f + 5 * k) % 13) / 13
            bild.setze(KX[n] + s * (6 + 3 * p), 9 + k - 3 * p + 7 * p * p, KRUME)
    if f >= SCHENKT + 10:
        y -= huepft(f, 2)
    maus(bild, x, max(4, y), f, links)
    if f >= 150:                                        # die andere kommt von links dazu
        u = weich(f, 158, 182)
        zx = -4 + 27 * u
        zy = 13
        if 182 <= f:
            p = min(1, (f - 182) / 12)
            zx, zy = 23 + 18 * p, 13 - 36 * p * (1 - p)
        if f >= SCHENKT + 12:
            zx, zy = 41, 13 - huepft(f + 6, 2)
        elif f < 182:
            zy -= (f // 3) % 2
            if zx < 19:
                zx, zy = zx, zy
        maus(bild, zx, max(4, zy), f, False, schal=(255, 110, 190), versatz=16)


bilder = szene("kammer", [], [eff("stern", 48, 14, 24, 3), eff("stern", 110, 8, 42, 3), eff("herz", SCHENKT + 14, 22, 42, 4), eff("herz", SCHENKT + 26, 22, 61, 4)], ende=ENDE, hinten=hinten, extra=extra)
