"""In der leeren Silvesternacht wartet der Bär ganz allein vor der roten Ampel, und es wird und wird nicht grün. Da schlägt es zwölf, und das rote, das gelbe und das grüne Licht hüpfen heraus und platzen eines nach dem anderen als Feuerwerk, und in die leere Ampel setzen sich drei kleine Vögel."""
import math

from szene import szene
from _beiwerk import baer, herz
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft
from _raffen import gerafft
from _strahlen import strahlen
from _wunderkiste import spritzer

NAME = "ampelfeuerwerk"
TITEL = "Die Ampel feiert Silvester"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, STRASSE = (26, 34, 104), (226, 234, 252), (70, 76, 120)
AX, BX = 27, 11                                         # Ampel, Bär
KASTEN, KASTEN_D = (44, 38, 84), (110, 120, 180)
ROT, GELB, GRUEN = (255, 50, 50), (255, 206, 40), (60, 230, 100)
LICHTER = ((ROT, 2), (GELB, 6), (GRUEN, 10))            # Farbe, Zeile
WACKELT, RAUS, TAKT, VOEGEL, ENDE = 78, 96, 24, 200, 254
ZIELE = ((58, 5), (48, 6), (37, 6))
DUNKEL = (24, 20, 50)
VOGEL = [".vv.", "vvkg", "vvv.", ".v.."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(32, 14, 32, 1, STRASSE)
        b.rechteck(0, 15, 64, 1, (130, 146, 200))
        b.rechteck(32, 15, 32, 1, (44, 48, 90))
        for x in range(34, 64, 6):                      # Zebrastreifen auf der Straße
            b.rechteck(x, 14, 3, 2, (190, 198, 230))
        for x, y in ((3, 2), (19, 1), (38, 2), (52, 1), (61, 4)):
            b.setze(x, y, (140, 150, 210))


def ampel(b, ruck):
    x = AX + ruck
    b.rechteck(x, 13, 1, 1, KASTEN_D)
    b.rechteck(x - 3, 0, 7, 13, KASTEN_D)
    b.rechteck(x - 2, 0, 5, 13, KASTEN)


def licht(b, x, y, c, an=True):
    scheibe(b, x, y, 1.3, c if an else tuple(v // 6 for v in c))
    if an:
        b.setze(x - 1, y - 1, tuple(min(255, v + 120) for v in c))


def extra(bild, f, leer):
    wackelt = WACKELT <= f < RAUS + 2 * TAKT + 4
    ruck = ((f // 2) % 2) if wackelt and f < RAUS else 0
    ampel(bild, ruck)
    for k, (c, y) in enumerate(LICHTER):
        t = RAUS + TAKT * k
        if f < t:
            an = k == 0 and (f < WACKELT or (f // 3) % 2) or WACKELT <= f and (f // 3 + k) % 3 != 0
            licht(bild, AX + ruck, y, c, an)
        else:
            scheibe(bild, AX, y, 1.3, DUNKEL)           # leeres Loch
            u = f - t
            zx, zy = ZIELE[k]
            if u < 14:                                  # hüpft heraus und fliegt davon
                px, py = bogen(u / 14, AX, y, zx, zy, 2 if k < 2 else 1)
                licht(bild, round(px), max(1, round(py)), c)
            strahlen(bild, f, t + 14, zx, zy, ((255, 250, 220), c), r=5 if k < 2 else 4.4, grund=HIMMEL, dauer=44)
    # drei kleine Vögel ziehen ein: ein roter, ein gelber, ein grüner
    for k, (c, y) in enumerate(LICHTER):
        t = VOEGEL + 9 * k
        if f >= t:
            p = weich(f, t, t + 16)
            x, yy = 68 + (AX - 68) * p, y + 1 - 5 * math.sin(math.pi * p) * (1 if k else 0.3)
            z = list(VOGEL)
            if p < 1 and (f // 2) % 2:
                z[0] = "vv.."
            if p >= 1 and (f + 11 * k) % 40 in (5, 6, 7):
                z[1] = "vvvg"
            mal(bild, x + (0.5 if p == 1 else 0), max(3, round(yy) + (0 if p < 1 else 1)), z[:3] if p == 1 else z, {"v": c, "k": (20, 14, 40), "g": (255, 160, 40)}, links=True)
    if f >= VOEGEL + 36:
        herz(bild, 37, 3 + (f // 10) % 2)
    spritzer(bild, BX, 2, f - WACKELT, SCHNEE, 7, 1.6, 12)  # vor Schreck fliegt ihm der Schnee vom Kopf
    # der Bär wartet
    staunt = RAUS <= f < RAUS + 2 * TAKT
    froh = f >= RAUS + 2 * TAKT
    baer(bild, BX, 13 - (huepft(f, 1, 12) if froh else 0), f, froh=froh or staunt)
    if f < WACKELT:
        if f > 14:                                      # langsam schneit er ein
            bild.rechteck(BX - 2, 3, 4, 1, SCHNEE)
        if f > 40:
            bild.rechteck(BX - 2, 2, 4, 1, SCHNEE)
        for k in range(5):
            y = (f * 0.3 + 3.3 * k) % 15
            bild.setze((4 + 13 * k) % 64, y if y < 13 else -1, (226, 234, 252))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
