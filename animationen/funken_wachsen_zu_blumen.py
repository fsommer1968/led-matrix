"""Hoch oben platzt eine rote Rakete, und wo ihre Funken in den Schnee fallen, wachsen rote Blumen. Die nächste bringt gelbe und die nächste blaue. Da kommt der Bär mit der Schlafmütze aus seiner Höhle, denn er glaubt, es sei schon Frühling, und schnuppert vergnügt an den Blumen."""

from szene import szene
from _brotdose import himmelsfeuer
from _gestalten import huepft
from _knopfdose import sitzbaer
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import hut
from _buehne import scheibe

NAME = "funken_wachsen_zu_blumen"
TITEL = "Der Bär glaubt an den Frühling"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (14, 24, 90), (236, 240, 255), (156, 176, 236)
FELS, HOEHLE = (110, 100, 170), (26, 14, 44)
ROT, GELB, BLAU = (255, 60, 90), (255, 214, 50), (100, 200, 255)
RAKETEN = ((26, 7, ROT, (4, 10)), (72, 19, GELB, (16, 22)), (118, 31, BLAU, (28, 34)))
FAELLT, WAECHST = 12, 20
WACH, KOMMT, DA, RIECHT, FROH, ENDE = 160, 184, 214, 222, 246, 312
HX = 55


def blume(b, x, p, farbe, wiegt=0):
    """Blume mit Stiel, wächst mit p von 0 bis 1 auf 6 Zeilen."""
    h = round(6 * p)
    if h <= 0:
        return
    for k in range(min(h, 4)):
        b.setze(x, 13 - k, (70, 210, 90))
    if h >= 3:
        b.setze(x + 1, 12, (70, 210, 90))
        b.setze(x - 1, 11, (70, 210, 90))
    if h >= 5:
        x += wiegt
        y = 9
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)):
            if h >= 6 or dx * dy == 0:
                b.setze(x + dx, y + dy, farbe)
        b.setze(x, y, (255, 250, 200) if farbe != GELB else (230, 110, 30))


def hoehle(b):
    scheibe(b, HX + 1, 13, 12.5, FELS)
    scheibe(b, HX - 1, 12, 12.0, FELS)
    b.rechteck(HX - 7, 1, 14, 1, SCHNEE)
    b.rechteck(HX - 9, 2, 19, 1, SCHNEE)
    scheibe(b, HX, 12, 7.2, HOEHLE)
    b.rechteck(HX - 7, 11, 15, 3, HOEHLE)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((1, 3), (13, 1), (25, 1), (40, 3)):
            b.setze(x, y, (190, 200, 250))
        hoehle(b)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    for t, x, c, orte in RAKETEN:
        if t - 14 <= f < t:                             # aufsteigen
            h = round(13 - 10 * (f - t + 14) / 14)
            b.setze(x, h, (255, 255, 255))
            b.setze(x, h + 1, (255, 206, 70))
        himmelsfeuer(b, f, ((t, x, 4, 4, c),), HIMMEL)
        for k, zx in enumerate(orte):
            u = f - t - FAELLT
            if 0 <= u < WAECHST:                        # der Funke fällt in den Schnee
                p = u / WAECHST
                sx = x + (-3 if k == 0 else 3)
                b.rechteck(round(sx + (zx - sx) * p), round(5 + 8 * p * p), 1, 2, c)
            elif u >= WAECHST:
                p = min(1, (u - WAECHST) / 16)
                blume(b, zx, p, c, 0)
    # der Bär wacht auf und kommt heraus
    froh = f >= FROH
    if f < KOMMT:
        if f >= WACH and f % 20 > 3:                    # zwei Augen im Dunkeln
            for s in (-2, 2):
                b.rechteck(HX + s, 9, 1, 2, (255, 240, 170))
    else:
        x = wegpunkt(f, ((KOMMT, HX), (DA, 44)))
        geht = f < DA
        neigt = 1 if RIECHT <= f < FROH and (f // 8) % 2 else 0
        y = 13 - (huepft(f, 1, 10) if froh else (f // 4) % 2 if geht else 0)
        sitzbaer(b, x - neigt, y, f, blick=-1, augen="zu" if RIECHT <= f < FROH else "froh" if froh else "auf", mund="froh" if froh else "zu")
        hut(b, round(x) - neigt, y - 10, "schlaf")


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
