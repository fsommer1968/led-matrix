"""In die große Tasse plumpsen zwei Marshmallows. Der Lebkuchenmann nimmt Anlauf, springt hinterher und badet im warmen Kakao."""
import math

from basis import ROT, WEISS
from szene import P, R, eff, fig, gestalt, szene, zwischen

NAME = "kakao"
TITEL = "Bad im Kakao"
MODELL = "Opus 5.5"

BAD = 138
KAKAO, SCHAUM = (120, 50, 14), (200, 120, 60)
PLUMPS = [(50, 23), (70, 44)]


def extra(bild, f, leer):
    voll = f >= 20
    # Dampf
    if f > 24:
        for k in range(3):
            for s in range(5):
                y = 5 - (f / 6 + s + k * 2) % 6
                bild.setze(24 + k * 11 + 1.2 * math.sin(y * 1.1 + f / 9 + k), y, (95, 90, 105) if y > 2 else (60, 55, 72))
    schwapp = round(math.sin(f / 6)) if BAD <= f < BAD + 40 else 0
    for n, (t, x) in enumerate(PLUMPS):         # Marshmallows
        u = f - t
        if u >= 0:
            y = -3 + u * 0.9 if u < 9 else 5 + round(0.6 * math.sin(f / 10 + n * 2))
            farbe = WEISS if n % 2 == 0 else (255, 150, 190)
            bild.rechteck(x, round(y), 4, 3, farbe)
    z, farben = gestalt("lebkuchenmann")        # der Lebkuchenmann läuft an, springt und badet
    farben = {**farben, "l": (225, 115, 35)}
    if 90 <= f < BAD:
        u = (f - 124) / (BAD - 124)
        x = zwischen(f, 90, 112, -7, 5) if u < 0 else 5 + 27 * u
        y = 6 - (f // 4 % 2) if u < 0 else 6 - 4 * u - 20 * u * (1 - u)
        bild.figur(round(x), round(y), z, farben)
    elif f >= BAD:
        bild.figur(32, 2 + round(0.8 * math.sin(f / 8)), z[:6], farben)
    # Tasse
    for b in (bild, leer):
        for y in range(7, 16):
            rand = 1 if y == 15 else 0
            b.rechteck(20 + rand, y, 30 - 2 * rand, 1, (220, 10, 30))
        b.rechteck(50, 8, 4, 2, (220, 10, 30))
        b.rechteck(53, 9, 2, 4, (220, 10, 30))
        b.rechteck(50, 12, 4, 2, (220, 10, 30))
        for k in range(5):                      # Sterne auf der Tasse
            x = 24 + k * 5
            b.rechteck(x, 11, 3, 1, WEISS)
            b.rechteck(x + 1, 10, 1, 3, WEISS)
    if voll:
        for x in range(21, 49):
            bild.setze(x, 7, SCHAUM if (x + f // 5) % 6 == 0 else KAKAO)
    for t, x in [(t + 9, x + 2) for t, x in PLUMPS] + [(BAD, 35)]:
        u = f - t
        if 0 <= u < 14:                         # es spritzt
            for k in range(7):
                bild.setze(x + (k - 3) * (1 + u / 4), 7 - (3 + k % 3 * 2) * 4 * (u / 14) * (1 - u / 14), KAKAO if k % 2 else SCHAUM)


bilder = szene("kammer", [
    fig("maeuschen", P(176, 72), P(206, 59), P(246, 59))],
    [eff("ausruf", 112, 14, 8, 1), eff("herz", 160, 26, 44, 1), eff("herz", 176, 26, 26, 1), eff("frage", 208, 24, 60, 4)], ende=246, extra=extra)
