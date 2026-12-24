"""Ein blauer und ein gelber Klecks haben sich lieb, sie laufen aufeinander zu und drücken sich ganz fest, und auf einmal sind sie ein großer grüner. Der wächst und bekommt Spitzen und ist ein Christbaum, und der rote Klecks steht traurig daneben. Da hüpft er in die Höhe und zerspringt in lauter Kugeln, und der Baum ist fertig."""
import math

from szene import szene
from _beiwerk import ausruf
from _figurinen import bogen, kugel, stern
from _form import oval, tannenbaum
from _fundstuecke import klecks
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import mischen, zimmer

NAME = "farbkuss"
TITEL = "Blau und Gelb werden Grün"
MODELL = "Opus 5.6"

WAND = (52, 34, 84)
BLAU, GELB, GRUEN, ROT = (60, 120, 255), (255, 220, 50), (0, 150, 66), (250, 50, 70)
SEHEN, LAUF, KUSS, EINS, WAECHST, BAUM, TRAURIG, SPRUNG, PLATZ, HAENGT, ENDE = 20, 44, 66, 84, 98, 128, 132, 168, 180, 198, 256
MX, OBEN = 24, 2
KUGELN = ((21, 6), (27, 6), (18, 11), (30, 11))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def augen(b, x, y, f, froh=False):
    """Zwei Augen und ein Mund, die Mitte bei (x, y)."""
    if froh and (f // 9) % 2 or f % 50 in (10, 11, 12):
        for s in (-2, 2):
            b.rechteck(x + s - (s > 0), y, 2, 1, (10, 30, 30))
    else:
        for s in (-2, 2):
            b.rechteck(x + s, y - 1, 1, 2, (10, 20, 30))
    if froh:
        b.rechteck(x - 1, y + 2, 3, 1, (255, 150, 170))


def extra(bild, f, leer):
    if f < EINS:
        h = abs(math.sin(f * math.pi / 8)) * 2
        xa = wegpunkt(f, ((0, 6), (SEHEN - 4, 9), (LAUF, 9), (KUSS, 20)))
        xb = wegpunkt(f, ((0, 42), (SEHEN - 4, 39), (LAUF, 39), (KUSS, 28)))
        laeuft = f < SEHEN - 6 or LAUF <= f < KUSS
        p = min(1, max(0, (f - KUSS) / (EINS - KUSS)))
        ya = 13 - (round(h) if laeuft else 0)
        if f < KUSS:
            klecks(bild, xa, ya, f, BLAU, mund="froh")
            klecks(bild, xb, ya, f, GELB, mund="froh", versatz=20)
        else:                                           # sie drücken sich, und wo sie sich berühren, wird es grün
            d = 4 - 3 * p
            oval(bild, MX - d - 0.5, 9.5, 4 + p, 3.5, mischen(BLAU, GRUEN, round(p * 4) / 4))
            oval(bild, MX + d - 0.5, 9.5, 4 + p, 3.5, mischen(GELB, GRUEN, round(p * 4) / 4))
            oval(bild, MX - 0.5, 9.5, 0.5 + 2.5 * p, 3.5, GRUEN)
            for s in (-1, 1):
                bild.rechteck(round(MX + s * (d + 0.5)) - 1 - (s > 0), 9, 2, 1, (24, 14, 50))
        if SEHEN <= f < LAUF + 4 or KUSS <= f < EINS + 6:
            herzchen(bild, MX, 1 + (f // 8) % 2)
    elif f < WAECHST:
        platt = 1 if (f // 4) % 2 else 0
        oval(bild, MX, 9.5, 5 + platt * 0.4, 3.5, GRUEN)
        augen(bild, MX, 9, f)
    else:
        n = round(wegpunkt(f, ((WAECHST, 6), (BAUM, OBEN))))
        tannenbaum(bild, MX, n, 12, GRUEN, (60, 210, 100))
        fertig = f >= HAENGT
        if f >= PLATZ:                                  # der rote Klecks wird zu Kugeln
            for k, (kx, ky) in enumerate(KUGELN):
                p = min(1, max(0, f - PLATZ - k) / (HAENGT - PLATZ - 4))
                x, y = bogen(p, 36 + (-3, 1, -2, 3)[k], 5 + (-1, -3, 2, 1)[k], kx, ky, 0.6)
                kugel(bild, x, y, ROT, kappe=False)
                bild.setze(round(x) + 1, round(y) + 1, (170, 20, 50))
        if fertig:
            y = wegpunkt(f, ((HAENGT, -4), (HAENGT + 12, 2)))
            stern(bild, MX, y)
        augen(bild, MX, 9, f, froh=fertig)
    # der rote Klecks schaut allein zu
    if f < SPRUNG:
        x = wegpunkt(f, ((0, 60), (18, 57), (TRAURIG, 57), (TRAURIG + 14, 53)))
        klecks(bild, x, 13, f, ROT, mund="traurig" if TRAURIG - 40 <= f else "froh" if f < LAUF else "", versatz=33)
        if TRAURIG + 8 <= f < SPRUNG - 14:
            bild.rechteck(48, 9 + (f // 3) % 4, 1, 2, (150, 220, 255))
        if SPRUNG - 12 <= f:
            ausruf(bild, 52, 0)
    elif f < PLATZ:
        x, y = bogen((f - SPRUNG) / (PLATZ - SPRUNG), 52, 13, 36, 7, 1)
        klecks(bild, x, y, f, ROT, mund="froh", versatz=33)
    if f >= HAENGT + 14:
        for x in (8, 42):
            herzchen(bild, x, 5 + ((f + x) // 10) % 2, ROT)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
