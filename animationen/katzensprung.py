"""Der Weg zum Kater führt über drei Berge, und die Maus stapft mit ihrem Kuchen bergauf und bergab und schnauft. Da entdeckt sie der Kater von drüben, macht einen einzigen großen Satz über alle Berge hinweg und landet genau neben ihr, denn für ihn ist es nur ein Katzensprung."""
import math

from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _schwenk import Blick
from _truhe import katersitzt

NAME = "katzensprung"
TITEL = "Nur ein Katzensprung"
MODELL = "Opus 5.6"

HIMMEL, BERG, KANTE = (66, 138, 224), (150, 172, 224), (255, 255, 255)
GIPFEL = ((29, 7), (80, 8), (112, 7))                   # Ort und Höhe der drei Berge
MAUSZIEL, KATER, LANDUNG = 51, 142, 63
SCHWENK, DRUEBEN, SIEHT, DUCKT, SPRINGT, LANDET, ENDE = 100, 134, 144, 158, 166, 204, 254
SPRUNG = ["o.o.........oo", "ooo........oo.", "gkooooooooooo.", "wwoooooooooo..", ".wo.......ooo.", "oo..........oo"]
FELL = {"o": (255, 140, 40), "g": (150, 255, 150), "k": (24, 12, 36), "w": (255, 245, 230)}
KUCHEN = [".r.", "www", "ppp", "ppp"]
KF = {"r": (255, 50, 80), "w": (255, 255, 255), "p": (255, 150, 190)}


def boden(x):
    """Zeile der Schneekante in der Landschaft."""
    y = 14.0
    for m, h in GIPFEL:
        d = abs(x - m) / 15
        if d < 1:
            y = min(y, 14 - h * (0.5 + 0.5 * math.cos(math.pi * d)))
    return round(y)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def kamera(f):
    if f < SPRINGT:
        return 24 * weich(f, 40, 84) + (KATER - 32 - 24) * weich(f, SCHWENK, DRUEBEN)
    return min(KATER - 32, max(24, katze(f)[0] - 32))


def katze(f):
    p = min(1, max(0, (f - SPRINGT) / (LANDET - SPRINGT)))
    return KATER + (LANDUNG - KATER) * p, 13 - 7 * min(1, 4 * p * (1 - p) * 1.5)


def extra(bild, f, leer):
    b = Blick(bild, kamera(f), 0)
    for x in range(b.dx, b.dx + 64):
        y = boden(x)
        b.rechteck(x, y, 1, 16 - y, BERG)
        b.setze(x, y, KANTE)
    for x in (8, 78, 112):                              # Wölkchen
        b.rechteck(x, 2, 7, 1, (176, 210, 250))
        b.rechteck(x + 2, 1, 3, 1, (176, 210, 250))
    # die Maus schleppt ihren Kuchen
    mx = 8 + (MAUSZIEL - 8) * min(1, max(0, (f - 6) / 82))
    geht = 6 <= f < 88
    freut = f >= LANDET + 14
    my = boden(mx) - 1 - (1 if geht and (f // 4) % 2 else 0) - (huepft(f, 2, 8) if freut else 0)
    sitzt = 88 <= f < LANDET
    maus(b, mx, my, f, zu_=geht and (f // 6) % 3 == 0 or freut and (f // 8) % 2)
    if f < LANDET + 26:
        kx = mx + 5
        mal(b, kx + 0.5, min(boden(kx), boden(mx)) - 1, KUCHEN, KF)
    elif f < LANDET + 40:                               # beide beißen ab
        b.rechteck(MAUSZIEL + 5, 11, 1, 3, (255, 150, 190))
        b.setze(MAUSZIEL + 5, 11, (255, 255, 255))
    if geht or sitzt and f < SCHWENK + 10:              # sie schwitzt
        tropfen(b, f, round(mx) - 4, boden(mx) - 7, weit=-1, farbe=(230, 246, 255))
    # der Kater drüben
    if f < SPRINGT:
        if f >= DUCKT:
            mal(b, KATER + 1, 13, SPRUNG[:4] + [".ooo.....ooo.."], FELL)
        else:
            katersitzt(b, KATER, 13, f, augen="weit" if f >= SIEHT else "auf")
        if SIEHT <= f < DUCKT:
            ausruf(b, KATER - 8, 1)
    elif f < LANDET:
        cx, cy = katze(f)
        mal(b, cx, cy, SPRUNG, FELL)
        for k in range(3):                              # Fahrtwind
            b.rechteck(round(cx) + 9 + 2 * k, round(cy) - 4 + 2 * k, 4, 1, (200, 226, 255))
    else:
        katersitzt(b, LANDUNG, 13, f, augen="zu" if freut and (f // 12) % 2 else "links", maul="zunge" if LANDET + 20 <= f < LANDET + 34 else "zu")
        if f < LANDET + 8:
            for s in (-1, 1):
                b.rechteck(LANDUNG + s * (5 + (f - LANDET) // 2), 12 - (f - LANDET) // 4, 2, 1, KANTE)
    if f >= LANDET + 12:
        herz(b, 56, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
