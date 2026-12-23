"""Die kleine Rakete landet auf einem glatten roten Planeten, die Maus im Raumanzug steigt aus und steckt ihre Fahne hinein, da gehen hinter dem Horizont zwei große grüne Monde auf, und auf einmal blinzeln sie. Der Blick geht zurück und immer weiter zurück, und der Planet ist nur die rote Christbaumkugel, vor der der Kater sitzt und staunt, und die Maus saust in ihrer Rakete schnell davon."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _form import mal, tannenbaum
from _kabinett import wenig_farben
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _schwenk import flaeche
from _stell import mischen
from _truhe import LAMPEN, SITZT, gross

NAME = "kugelplanet"
TITEL = "Der rote Planet"
MODELL = "Opus 5.6"

ALL, WAND = (8, 8, 44), (56, 44, 128)
ROT, ROT_H, ROT_D = (222, 24, 50), (255, 130, 130), (150, 8, 40)
RAKETE = ["..w..", ".www.", ".wbw.", ".www.", ".www.", "rwwwr", "r.o.r"]
RF = {"w": (240, 244, 255), "b": (60, 150, 255), "r": (255, 90, 60), "o": (255, 170, 40)}
LANDET, STEHT, RAUS, FAHNE, MONDE, BLINZELT, ZURUECK, KUGEL, START, WEG, ENDE = 4, 30, 38, 62, 84, 112, 136, 174, 204, 232, 254
RX, FX = 17, 30                                         # Rakete und Fahne
GROSS, KLEIN = 96, 4.4                                  # Halbmesser des Planeten und der Kugel


def oben(x):
    """Oberkante des Planeten in Spalte x (Nahaufnahme)."""
    return 11 + GROSS - math.sqrt(GROSS ** 2 - (x - 32) ** 2)


def planet(b, x, y, r):
    for py in range(max(0, int(y - r)), min(16, int(y + r + 2))):
        for px in range(max(0, int(x - r)), min(64, int(x + r + 2))):
            d = math.hypot(px - x, py - y)
            if d <= r + 0.2:
                c = ROT
                if d > r - max(0.9, r * 0.012) and px > x and r < 20:
                    c = ROT_D
                b.setze(px, py, c)
    if r < 20:                                          # Glanz
        b.rechteck(round(x - r * 0.55), round(y - r * 0.55), max(1, round(r * 0.35)), max(1, round(r * 0.35)), ROT_H)


def nah(b, f):
    for x, y in ((5, 3), (13, 8), (24, 1), (36, 4), (50, 2), (60, 6)):
        b.setze(x, y, (200, 210, 255))
    # die grünen Monde gehen auf
    if f >= MONDE:
        y = 17 - 12 * weich(f, MONDE, MONDE + 24)
        lid = 4 if f % 34 in range(10, 15) and f >= BLINZELT else 0
        for s in (-1, 1):
            cx = 50 + 7 * s
            if lid:
                b.rechteck(cx - 4, round(y), 9, 1, (60, 170, 80))
                b.rechteck(cx - 2, round(y) + 1, 5, 1, (60, 170, 80))
            else:
                scheibe(b, cx, y, 4, (120, 255, 120))
                p = weich(f, BLINZELT - 6, BLINZELT + 4)
                if p > 0:                               # jetzt sieht man: es sind Augen
                    b.rechteck(cx - 2, round(y - 2 * p), 2, max(1, round(4 * p) + 1), (14, 12, 40))
    for x in range(64):
        y = round(oben(x))
        b.rechteck(x, y, 1, 16 - y, ROT)
        b.setze(x, y, ROT_H)
    b.rechteck(8, 13, 9, 1, ROT_H)
    b.rechteck(12, 14, 7, 1, ROT_H)
    # die Maus im Raumanzug
    if RAUS <= f < ZURUECK - 4:
        x = RX + 2 + (FX - 6 - RX - 2) * weich(f, RAUS + 4, FAHNE - 6)
        hop = abs(math.sin((f - RAUS) * math.pi / 9)) * 2 if f < FAHNE - 6 else 0
        if MONDE + 26 <= f < MONDE + 40:
            hop = 2 * abs(math.sin((f - MONDE - 26) * math.pi / 7))
        if f >= BLINZELT + 10:                          # nichts wie weg
            x = FX - 6 - (FX - 6 - RX) * weich(f, BLINZELT + 10, ZURUECK - 4)
        astronaut(b, x, 10 - round(hop), f)
    # die Rakete
    y = -3 + 13 * weich(f, LANDET, STEHT) if f < STEHT else 10
    mal(b, RX, y, RAKETE, RF)
    if f < STEHT and (f // 2) % 2:
        b.rechteck(RX - 1, round(y) + 1, 2, 2, (255, 200, 60))
    if f >= FAHNE:
        h = round(6 * weich(f, FAHNE, FAHNE + 8))
        b.rechteck(FX, 11 - h, 1, h, (255, 255, 255))
        if h > 3:
            w = (f // 6) % 2
            b.rechteck(FX + 1, 11 - h, 4, 1, (255, 215, 60))
            b.rechteck(FX + 1, 12 - h + 0, 4 - w, 2, (255, 215, 60))
            b.setze(FX + 2, 12 - h, (214, 140, 30))
    if MONDE + 26 <= f < ZURUECK - 6:
        ausruf(b, FX + 6, 0)


def astronaut(b, x, y, f):
    """Maus im Raumanzug mit Glashelm, 7 breit und 7 hoch."""
    x = round(x)
    b.rechteck(x - 2, y - 1, 5, 2, (240, 244, 255))
    b.rechteck(x - 3, y - 6, 7, 5, (120, 160, 230))
    b.setze(x - 3, y - 6, b.hole(x - 4, y - 6))
    b.setze(x + 3, y - 6, b.hole(x + 4, y - 6))
    b.rechteck(x - 1, y - 4, 3, 3, (196, 200, 226))
    b.rechteck(x - 2, y - 5, 2, 1, (255, 130, 170))
    b.setze(x + 1, y - 3, (18, 12, 34))
    b.setze(x + 2, y - 3, (255, 130, 170))
    b.rechteck(x - 4, y - 2, 1, 3, (255, 150, 60))


def fern(b, f, p):
    """Der Blick zurück: p = 0 (ganz nah) bis 1 (die Stube)."""
    b.rechteck(0, 0, 64, 16, mischen(ALL, WAND, round(p * 6) / 6))
    r = GROSS * (KLEIN / GROSS) ** p
    q = (r - KLEIN) / (GROSS - KLEIN)
    kx, ky = 27 + (32 - 27) * q, 9 + (11 + GROSS - 9) * q
    if p > 0.35:                                        # der Christbaum
        w = 1 - weich(p, 0.35, 1)
        tannenbaum(b, round(14 - 40 * w), -4, 13)
        b.rechteck(round(15 - 40 * w), 4, 13 + round(14 * w), 1, (30, 165, 75))
        for k, (x, y) in enumerate(((10, 6), (16, 9), (7, 11), (13, 3))):
            b.setze(x - 40 * w, y, LAMPEN[(k + f // 12) % 5])
    # der Kater: am Anfang riesig hinter dem Horizont
    s = 4.6 * (1 / 4.6) ** p
    cx, cy = 50, 5 + (9 - 5) * p + (3.2 * s if s > 1.05 else 0)
    if p >= 1:
        cy = 9
        mal(b, 50.5, 13, SITZT, KATERF)
        b.setze(54, 13, KATERF["o"])
        b.setze(55, 13 - (f // 9) % 2, KATERF["o"])
    z = list(KATER)
    z[3] = "okgokgo"
    if p >= 1 and f % 40 in (4, 5, 6):
        z[3] = "ooooooo"
    if p >= 1 and f < WEG:
        z[5], z[6] = "wwwkwww", ".oowoo."
    if f >= START + 6:
        z[3] = "okgokgo" if f < WEG - 8 else "ogkogko"
    if p >= 1:
        mal(b, cx + 0.5, cy, z, KATERF)
    else:
        gross(b, cx + 0.5, cy, z, KATERF, s)
        if p > 0.4:
            q2 = weich(p, 0.6, 1)
            if q2 > 0:
                mal(b, 50.5, 13 + round(6 * (1 - q2)), SITZT, KATERF) if s < 1.6 else None
    planet(b, kx, ky, r)
    if p >= 1:
        b.rechteck(27, 4, 1, 1, (255, 220, 110))
        b.rechteck(26, 4, 3, 1, (255, 220, 110))
    # winzige Rakete und Fahne auf der Kugel
    if r > 12:
        dr = r / GROSS
        yy = ky - r
        mal(b, kx + (RX - 32) * dr * 1.0, yy + 1, RAKETE[2:] if dr < 0.6 else RAKETE, RF)
        b.rechteck(round(kx + (FX - 32) * dr), round(yy) - 3, 1, 4, (255, 255, 255))
        b.rechteck(round(kx + (FX - 32) * dr) + 1, round(yy) - 3, 2, 2, (255, 215, 60))
    elif f < START:
        b.rechteck(24, 4, 1, 2, (255, 255, 255))
        b.setze(24, 3, (255, 90, 60))
        b.setze(30, 5, (255, 255, 255))
        b.setze(30, 4, (255, 215, 60))
    else:
        b.setze(30, 5, (255, 255, 255))
        b.setze(30, 4, (255, 215, 60))
        u = f - START
        if u < 40:                                      # sie saust davon, im Bogen über den Kater
            for k in range(7):
                v = u - k
                if v >= 0:
                    w = v / 26
                    x, y = 24 + 10 * w + 34 * w * w, 4 - 9 * w + 7.4 * w * w * (1.05 if w < 1 else 1)
                    b.setze(x, max(0, y), ((255, 255, 255), (255, 255, 255), (255, 220, 80), (255, 160, 40), (255, 110, 40), (170, 60, 60), (110, 50, 90))[k])


def hinten(bild, f, leer):
    flaeche(leer, ALL)
    bild.rechteck(0, 0, 64, 16, ALL)


def extra(bild, f, leer):
    if f < ZURUECK:
        nah(bild, f)
    else:
        fern(bild, f, min(1, weich(f, ZURUECK, KUGEL)))


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208), 24)
