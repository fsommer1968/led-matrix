"""Am Himmel ist kein einziger Stern, da stapft die Maus mit ihren roten Stiefeln durch den Schnee, und jeder Schritt hinterlässt einen kleinen goldenen Stern. Als sie sich umdreht, ist der ganze Schnee voll davon. Da steigen sie einer nach dem anderen hinauf, und der Himmel ist voller Sterne."""
import math

from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _naehkaestchen import funkelstern
from _raffen import gerafft

NAME = "spuren_werden_sterne"
TITEL = "Die Spuren werden Sterne"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, KANTE = (12, 18, 70), (112, 138, 226), (176, 196, 250)
GOLD, KERN, STIEFEL = (255, 206, 50), (255, 250, 200), (240, 40, 60)
LOS, HALT, DREHT, STEIGT, TAKT, ENDE = 6, 118, 130, 146, 11, 296
N = 9
SPUR = [(3 + 6 * k, 14 if k % 2 else 11) for k in range(N)]
OBEN = [(5, 4), (13, 1), (19, 5), (27, 2), (35, 5), (42, 1), (49, 4), (54, 1), (61, 4)]


def laufort(f):
    return -4 + (56 + 4) * min(1, max(0, (f - LOS) / (HALT - LOS)))


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, SCHNEE)
        b.rechteck(0, 0, 64, 8, HIMMEL)
        b.rechteck(0, 8, 64, 1, KANTE)
    x = laufort(f)
    dreht = f >= DREHT
    oben = sum(f >= STEIGT + k * TAKT + 26 for k in range(N))
    for k, (sx, sy) in enumerate(SPUR):
        if x < sx + 5:                                  # so weit ist sie noch nicht gegangen
            continue
        t = STEIGT + k * TAKT
        zx, zy = OBEN[k]
        p = wegpunkt(f, ((t, 0), (t + 26, 1)))
        px, py = sx + (zx - sx) * p + (2 * math.sin(p * 9) * (1 - p)), sy + (zy - sy) * p
        funkelstern(bild, px, py, GOLD, KERN if (f // 8 + k) % 5 else GOLD)
        if p >= 1 and (f + 13 * k) % 60 < 8:            # oben funkelt er
            for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
                bild.setze(zx + dx, zy + dy, (255, 230, 140))
    geht = f < HALT
    hop = (f // 5) % 2 if geht else 2 if DREHT <= f < DREHT + 6 else huepft(f, 2, 11) if oben == N else 0
    y = 12 - hop
    maus(bild, x, y - 1, f, links=dreht, schal=(90, 230, 160))
    fuss = (f // 5) % 2 if geht else 0                  # rote Stiefel
    rx = round(x)
    bild.rechteck(rx - 3 + fuss, y, 2, 1, STIEFEL)
    bild.rechteck(rx + 1 - fuss, y, 2, 1, STIEFEL)
    if DREHT <= f < DREHT + 22:
        ausruf(bild, 57, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
