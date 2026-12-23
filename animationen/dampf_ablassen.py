"""Der Stier ist fürchterlich wütend, und bei jedem Schnauben zischt ihm der Dampf aus der Nase, da hält ihm die Maus einen schlaffen Luftballon davor, und er bläst ihn auf, einen roten, einen blauen und einen gelben. Mit jedem Ballon wird er friedlicher, und als sie alle über dem Fest schweben, trägt er ein Partyhütchen."""
import math

from szene import szene
from _buehne import draussen, huepft, scheibe, weich
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import mischen
from _wunderkiste import stier

NAME = "dampf_ablassen"
TITEL = "Dampf ablassen"
MODELL = "Opus 5.6"

HIMMEL = (34, 40, 120)
BALLONS = (((255, 50, 70), 56), ((70, 170, 255), 46), ((255, 215, 50), 36))
START, TAKT, FEST, ENDE = 58, 42, 188, 254
NX, NY = 21, 9                                          # die Nase


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def ballon(b, x, y, r, farbe, schnur=None):
    if schnur:
        for k in range(schnur):
            b.setze(x + (1 if (k // 2) % 2 else 0), y + r + 1.4 + k, (230, 230, 250))
    scheibe(b, round(x), round(y), r, farbe)
    if r > 1.5:
        b.setze(round(x - r * 0.4), round(y - r * 0.5), (255, 255, 255))
        b.setze(round(x), round(y + r + 1), farbe)


def extra(bild, f, leer):
    wut = 1 - sum(weich(f, START + TAKT * k + 14, START + TAKT * k + 28) for k in range(3)) / 3
    wut = round(wut * 6) / 6
    schnaubt = f < START and f % 26 < 14 or any(8 <= f - START - TAKT * k < 26 for k in range(3))
    froh = f >= FEST
    fell = mischen((186, 104, 80), (255, 40, 40), wut)
    dx = (f // 2) % 2 if wut > 0.6 and schnaubt else 0
    y = 13 - (huepft(f, 1, 8) if froh else 0)
    stier(bild, 13 + dx, y, f, scharrt=f < START and not schnaubt, zu_=froh and (f // 10) % 2 == 0, farben={"s": fell, "d": mischen(fell, (40, 20, 60), 0.5)})
    if wut > 0.4:                                       # böse Brauen
        bild.setze(17 + dx, 6, (60, 10, 30))
        bild.setze(18 + dx, 6, (60, 10, 30))
        bild.setze(19 + dx, 7, (60, 10, 30))
    if froh:                                            # das Partyhütchen
        for k, (b, c) in enumerate(((1, (255, 235, 90)), (1, (255, 80, 170)), (3, (90, 230, 255)))):
            bild.rechteck(18 - b // 2, y - 11 + k, b, 1, c)
    # Dampf aus der Nase, solange kein Ballon davor ist
    if f < START and f % 26 < 20:
        u = f % 26
        for k in range(3):
            v = u - 4 * k
            if 0 <= v < 16:
                scheibe(bild, NX + 2 + v * 0.9, NY + (k - 1) - v * 0.12 * (k + 1), 0.6 + v / 11, (236, 240, 255))
    # Ballon um Ballon
    for k, (c, zx) in enumerate(BALLONS):
        t = START + TAKT * k
        u = f - t
        if u < -8:
            continue
        if u < 8:                                       # noch schlaff
            hx = 28 - 5 * weich(u, -8, 6)
            bild.rechteck(round(hx), NY, 5, 2, c)
            bild.setze(round(hx) - 1, NY, c)
        elif u < 28:
            r = 0.8 + 3 * weich(u, 8, 26)
            bild.setze(NX + 1, NY, c)
            scheibe(bild, round(NX + 2 + r), round(NY - r * 0.5), r, c)
            bild.setze(round(NX + 1 + r), round(NY - r), (255, 255, 255))
        else:                                           # er steigt auf und schwebt über dem Fest
            q = weich(u, 31, 47)
            x = 27 + (zx - 27) * q
            by = 7.5 - 3.5 * weich(u, 28, 34) + (-round(0.5 + 0.5 * math.sin(f * 0.13 + 2 * k)) if q >= 1 else 0)
            ballon(bild, x, by, 3.6, c, 4)
    # die Mäuse
    huepf = huepft(f, 1, 7) if froh else 0
    mx = 60 - 23 * weich(f, START - 26, START - 10) + 3 * weich(f, FEST - 6, FEST + 4)
    if f >= START - 26:
        maus(bild, mx, 13 - huepf, f, links=True, zu_=froh and (f // 9) % 2 == 0)
    if f >= FEST - 6:
        for k, x in enumerate((50, 60)):
            maus(bild, x + 20 * (1 - weich(f, FEST - 6, FEST + 8)), 13 - huepft(f + 4 + 3 * k, 1, 7), f, links=True, versatz=7 * k)
    if f >= FEST + 10:
        herzen(bild, f, FEST + 10, ((26, 4),), farbe=(255, 110, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
