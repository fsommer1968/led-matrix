"""Opa singt Karaoke. Beim hohen Ton zerspringen die Gläser, und dann auch noch der Bildschirm."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "karaoke"
TITEL = "Opa singt Karaoke"
MODELL = "Opus 5.5"

KLIRR = [108, 124, 140]
BRUCH = 176
GLAESER = [30, 35, 40]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(27, 11, 18, 1, (170, 100, 45))  # der Tisch
        b.rechteck(29, 12, 1, 2, (120, 65, 25))
        b.rechteck(42, 12, 1, 2, (120, 65, 25))
        b.rechteck(48, 1, 15, 10, (80, 84, 105))   # der Bildschirm
        b.rechteck(49, 2, 13, 8, (0, 20, 90))
        b.rechteck(55, 11, 2, 3, (80, 84, 105))


def extra(bild, f, leer):
    if f < BRUCH:                               # Textzeilen und hüpfender Ball
        u = f % 48
        for n, (y, breit) in enumerate(((5, 11), (8, 8))):
            for x in range(breit):
                if x % 4 != 3:
                    gesungen = u / 48 * 19 > x + n * 11
                    bild.setze(50 + x, y, GELB if gesungen else (120, 150, 255))
        x = u / 48 * 19
        bild.rechteck(50 + int(x if x < 11 else x - 11), (3 if x < 11 else 6) - f // 4 % 2, 1, 1, WEISS)
    else:                                       # der Bildschirm zerspringt
        u = f - BRUCH
        bild.rechteck(49, 2, 13, 8, (10, 10, 16))
        for a, b, c, d in ((55, 6, 49, 2), (55, 6, 61, 3), (55, 6, 51, 9), (55, 6, 60, 9), (55, 6, 55, 2)):
            bild.linie(a, b, c, d, (190, 200, 220))
        if u < 24:
            for k in range(7):
                bild.setze(55 + (k - 3) * u * 0.25, 5 - u * 0.4 + u * u * 0.04 + k % 3, (150, 190, 255))
    schrill = 92 < f < BRUCH + 4
    for k, x in enumerate(GLAESER):
        t = KLIRR[k]
        if f < t:
            wack = f // 2 % 2 if schrill and f > t - 16 else 0
            bild.rechteck(x + wack, 6, 1, 3, (150, 200, 240))
            bild.rechteck(x + 2 + wack, 6, 1, 3, (150, 200, 240))
            bild.rechteck(x + 1 + wack, 7, 1, 2, (255, 190, 40))
            bild.setze(x + 1 + wack, 9, (150, 200, 240))
            bild.rechteck(x + wack, 10, 3, 1, (150, 200, 240))
        else:
            u = f - t
            if u < 16:
                for j in range(6):
                    w = (j - 2.5) * 0.35
                    bild.setze(x + 1 + w * u, 7 - u * 0.6 + u * u * 0.06, (200, 230, 255) if j % 2 else (255, 190, 40))
            bild.rechteck(x, 10, 3, 1, (150, 200, 240))
            bild.setze(x, 9, (150, 200, 240))
    # das Mikrofon
    bild.rechteck(12, 6, 2, 2, (200, 205, 225))
    bild.rechteck(11, 8, 1, 1, (90, 95, 115))
    if schrill:                                 # der hohe Ton
        for k in range(3):
            r = (f // 2 + k * 5) % 15
            bild.rechteck(15 + r, max(0, 6 - r // 4), 1, 2 + r // 2, ROT if k % 2 else (255, 150, 0))


bilder = szene("kammer", [
    fig("opa", P(0, 9, **R), P(20, 9, bewegung="huepfen", **R), P(92, 9, bewegung="wackeln", **R), P(BRUCH + 4, 9, **R), P(214, 9, bewegung="huepfen", **R), P(250, 9)),
    fig("kater", P(0, 22, y=13, haltung="sitzt", **L), P(92, 22, haltung="sitzt", bewegung="wackeln", **L), P(112, 22, haltung="rennt", **L), P(138, -10, haltung="rennt", **L))],
    [eff("note", 24, 24, 14, 2), eff("note", 46, 24, 17, 2), eff("note", 70, 24, 14, 2), eff("ausruf", 96, 14, 24, 0), eff("ausruf", BRUCH + 4, 18, 56, 0), eff("frage", BRUCH + 12, 20, 9, 0), eff("stern", 216, 22, 18, 2)], ende=250, hinten=hinten, extra=extra)
