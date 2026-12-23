"""Mitten durch das Bild geht eine Grenze, links ist heißer Sommer, und die Maus schwitzt, rechts ist tiefer Winter, und der Pinguin bibbert. Da rücken beide bis an den Strich und fassen sich an, und ihr wird schön kühl und ihm schön warm, und genau dazwischen geht ein Regenbogen auf."""
import math

from szene import szene
from _allerlei import sonne
from _beiwerk import herz
from _buehne import weich
from _figurinen import pinguin, zittern
from _form import mal
from _gestalten import MAUS, MF, huepft
from _raffen import gerafft
from _stell import weg, zu

NAME = "wettergrenze"
TITEL = "Zwischen Sommer und Winter"
MODELL = "Opus 5.6"

SOMMER, WIESE, WIESE_D = (70, 176, 250), (90, 200, 70), (50, 140, 50)
WINTER, SCHNEE, SCHNEE_D = (122, 146, 206), (236, 242, 255), (150, 166, 214)
GEHT, DA, BOGEN, ENDE = 74, 116, 150, 254
RB = ((255, 70, 70), (255, 226, 60), (80, 220, 100), (190, 110, 255))


def welt(b):
    b.rechteck(0, 0, 32, 14, SOMMER)
    b.rechteck(0, 14, 32, 1, WIESE)
    b.rechteck(0, 15, 32, 1, WIESE_D)
    b.rechteck(32, 0, 32, 14, WINTER)
    b.rechteck(32, 14, 32, 1, SCHNEE)
    b.rechteck(32, 15, 32, 1, SCHNEE_D)


def hinten(bild, f, leer):
    welt(bild)
    welt(leer)


def blume(b, x, farbe):
    b.rechteck(x, 12, 1, 2, WIESE_D)
    b.rechteck(x - 1, 11, 3, 1, farbe)
    b.setze(x, 10, farbe)
    b.setze(x, 11, (255, 240, 120))


def extra(bild, f, leer):
    zusammen = f >= DA
    # Regenbogen über der Grenze
    if f >= BOGEN:
        p = weich(f, BOGEN, BOGEN + 34)
        for k, c in enumerate(RB):
            rx, ry = 20.4 - 1.1 * k, 13.7 - k
            for q in range(160):
                w = math.pi * q / 159
                if q / 159 <= p:
                    x, y = 32 - rx * math.cos(w), 14 - ry * math.sin(w)
                    bild.setze(x, y, c)
                    bild.setze(x + (0.6 if x < 32 else -0.6), y, c)
    # links Sommer
    sonne(bild, 5, 4, f, froh=True)
    for x, c in ((2, (255, 90, 120)), (8, (255, 160, 220))):
        blume(bild, x, c)
    # rechts Winter: Flocken, nur dort
    for k in range(9):
        y = (f * 0.34 + 3.7 * k) % 15
        x = 34 + (k * 7) % 30 + round(math.sin((f + 9 * k) / 11))
        if y < 13 and x >= 33 and not (f >= BOGEN and x < 54):
            bild.setze(x, y, (240, 246, 255))
    if f < DA + 4:                                      # gestrichelte Grenze
        for y in range(0, 14, 4):
            bild.rechteck(31, y, 1, 2, (255, 255, 255))
            bild.rechteck(32, y, 1, 2, (255, 255, 255))
    # die Maus schwitzt
    mx, laeuft, _ = weg(f, ((0, 17), (GEHT, 17), (DA, 28), (300, 28)))
    froh = f >= BOGEN + 20
    heiss = f < DA - 4
    rot = 1 - weich(f, DA, DA + 22)                     # vor Hitze ist sie ganz rot im Gesicht
    z = list(MAUS)
    if zu(f, 44):
        z[2] = z[2].replace("k", "b")
    fell = tuple(round(v + (w - v) * round(rot * 4) / 4) for v, w in zip(MF["b"], (250, 142, 134)))
    mal(bild, mx, 13 - (huepft(f, 1, 12) if froh else (f // 3) % 2 if laeuft else 0), z, {**MF, "b": fell})
    if heiss and not laeuft:                            # sie hechelt
        bild.setze(round(mx) + 2, 12, (190, 30, 60))
        bild.setze(round(mx) + 2, 13 if (f // 5) % 2 else 12, (255, 150, 170))
    # der Pinguin bibbert
    px, laeuft, _ = weg(f, ((0, 48), (GEHT, 48), (DA, 36), (300, 36)))
    kalt = f < DA + 8
    pinguin(bild, px + 0.5 + (zittern(f) if kalt and not laeuft and (f // 12) % 3 < 2 else 0), 13, f, links=True, geht=laeuft, froh=froh)
    if kalt and f % 30 < 22:                            # sein Atem
        u = f % 30
        bild.setze(px - 5 - u // 8, 8 - u // 10, (214, 226, 255))
    if DA + 6 <= f < BOGEN:
        herz(bild, 32, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
