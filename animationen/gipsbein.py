"""Der Bär liegt an Silvester mit einem dicken Gipsbein auf dem Sofa und kann das Feuerwerk draußen nicht sehen, da kommen die Mäuse mit Farbtöpfen und malen ihm eines auf den weißen Gips, rot und gelb und blau. Und um Mitternacht fängt es an zu funkeln und sprüht quer durch die ganze Stube."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, herz
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu
from _strahlen import strahlen
from _truhe import Ausschnitt

NAME = "gipsbein"
TITEL = "Ein Feuerwerk auf dem Gipsbein"
MODELL = "Opus 5.6"

WAND, NACHT = (70, 40, 110), (14, 18, 74)
SOFA, SOFA_D, GIPS, GIPS_D = (40, 150, 150), (26, 104, 116), (248, 248, 255), (186, 196, 232)
BX = 17                                                 # der Bär
MALT = ((56, 26, (240, 40, 70)), (90, 33, (255, 170, 0)), (124, 40, (40, 120, 255)))   # Beginn, Ort auf dem Gips, Farbe
KOMMT, MITTERNACHT, FEST, ENDE = 34, 164, 176, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 84, 50), (90, 46, 28))
    for b in (bild, leer):
        b.rechteck(1, 0, 9, 8, (170, 110, 70))          # das Fenster hinter seinem Rücken
        b.rechteck(2, 1, 7, 6, NACHT)
        b.rechteck(8, 5, 4, 9, SOFA)                    # das Sofa: Lehne und Sitz
        b.rechteck(10, 10, 18, 4, SOFA)
        b.rechteck(10, 13, 18, 1, SOFA_D)
        b.rechteck(37, 12, 8, 2, SOFA_D)                # der Hocker unter dem Fuß
    glas = Ausschnitt(bild, 2, 1, 8, 6)
    for n in range(9):
        t = 4 + 26 * n
        strahlen(glas, f, t, 4 + (n * 3) % 4, 3 + n % 2, ((255, 250, 210), ((255, 90, 120), (120, 235, 140), (255, 205, 60), (110, 190, 255))[n % 4]), 3, NACHT, 22)


def gemaltes(b, x, farbe, p):
    """Eine gemalte Feuerwerksblume, 5×5, Mitte auf Zeile 9; p von 0 bis 1."""
    punkte = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, 2), (2, -2), (-2, -2)]
    for dx, dy in punkte[:round(len(punkte) * p)]:
        b.setze(x + dx, 9 + dy, farbe)


def extra(bild, f, leer):
    froh = f >= MITTERNACHT + 6
    munter = f >= MALT[0][0] + 26                       # sobald die erste Blume blüht
    # der Bär sitzt auf dem Sofa, das gesunde Bein hängt herunter
    b = BAERF["b"]
    kopf = list(BAER[:6])
    ky = 7 - (huepft(f, 1, 10) if froh else 0)
    if zu(f, 50, 16) or froh and (f // 9) % 2:
        kopf[2] = "bbnbbbbnbb"
    if froh:
        kopf[5] = ".bbbkkbbb."
    bild.rechteck(BX - 5, 7, 10, 5, b)
    bild.rechteck(BX - 2, 8, 5, 4, BAERF["o"])
    bild.rechteck(BX + 1, 11, 4, 3, b)
    mal(bild, BX, ky, kopf, BAERF)
    if not munter and (f // 26) % 2:                    # er seufzt
        u = f % 26
        if u < 14:
            bild.setze(BX - 5, 4 + u // 3, (130, 210, 255))
    # das dicke Gipsbein liegt auf dem Hocker
    bild.rechteck(BX + 5, 7, 24, 5, GIPS)
    bild.rechteck(BX + 5, 11, 24, 1, GIPS_D)
    bild.rechteck(BX + 26, 4, 4, 8, GIPS)
    bild.rechteck(BX + 26, 11, 4, 1, GIPS_D)
    bild.rechteck(BX + 26, 3, 4, 1, b)                  # die Zehen schauen heraus
    bild.setze(BX + 27, 3, BAERF["o"])
    bild.setze(BX + 29, 3, BAERF["o"])
    # was schon gemalt ist
    for t, x, farbe in MALT:
        if f >= t:
            c = farbe
            if froh and (f // 6 + x) % 3 == 0:
                c = (255, 235, 150)
            gemaltes(bild, x, c, min(1, (f - t) / 22))
    # um Mitternacht sprüht es quer durch die Stube
    for n in range(7):
        t = MITTERNACHT + 4 + 12 * n
        x, y = ((26, 3), (40, 3), (52, 5), (33, 3), (54, 5), (29, 3), (50, 4))[n]
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 80, 110), (90, 170, 255), (255, 205, 60))[n % 3]), 4, WAND, 26)
    # die Mäuse malen nacheinander, jede in ihrer Farbe
    for n, (t, x, farbe) in enumerate(MALT):
        warte = 49 + 6 * n
        an = KOMMT + 5 * n
        if f < an - 14:
            continue
        mx, my, links = 70 - (70 - warte) * weich(f, an - 14, an + 10), 13, True
        malt = t - 6 <= f < t + 24
        if t - 8 <= f < t + 30:                         # sie springt auf das Bein und malt
            q = weich(f, t - 8, t) - weich(f, t + 24, t + 30)
            mx = warte + (x + 5 - warte) * q
            my = 13 - 7 * q - 3 * math.sin(q * math.pi)
        elif froh:
            my = 13 - huepft(f + 4 * n, 2, 9)
        maus(bild, mx, my, f, links=links, versatz=7 * n)
        if malt and t <= f < t + 22:                    # der Pinsel tupft
            s = (f // 3) % 2
            bild.linie(round(mx) - 3, round(my) - 2, x + s, 8 + s, (255, 226, 150))
            bild.rechteck(x - 1 + s, 8 + s, 2, 2, farbe)
        elif not froh and f < t:
            bild.linie(round(mx) - 3, round(my) - 2, round(mx) - 4, round(my) - 5, (255, 226, 150))
            bild.rechteck(round(mx) - 5, round(my) - 6, 2, 2, farbe)
    if froh:
        herz(bild, 61, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
