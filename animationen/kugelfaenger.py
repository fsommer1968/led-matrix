"""Die Maus wirft die Christbaumkugeln zum kahlen Bäumchen hinüber, doch der Kater fängt sie ihr alle weg, mit den Ohren, mit dem Schwanz und mit den Pfoten. Zuletzt landet ihm auch noch der Stern auf dem Kopf, er sitzt steif und bunt behängt da, und die Mäuse tanzen, denn nun ist er der Christbaum."""
import math

from szene import szene
from _beiwerk import ausruf, note
from _buehne import huepft, weich
from _figurinen import kugel
from _form import tannenbaum
from _gestalten import maus
from _pfad import pfad
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt

NAME = "kugelfaenger"
TITEL = "Der Kater als Christbaum"
MODELL = "Opus 5.6"

WAND = (52, 46, 124)
ROT, BLAU, GRUEN, PINK, GOLD = (240, 40, 60), (60, 150, 255), (60, 210, 110), (255, 90, 190), (255, 215, 60)
KX = 32
# Wurf ab Bild, Farbe, Weg nach der Pfote der Maus (immer über den Kopf hinweg), Platz am Kater
WUERFE = ((18, ROT, ((0.5, 18, 1), (1, 25, 6)), (-5, 6)),
          (48, BLAU, ((0.4, 24, 1), (0.8, 42, 1), (1, 39, 6)), (5, 6)),
          (78, GRUEN, ((0.35, 22, 1), (0.72, 45, 1), (1, 41, 11)), (7, 11)),
          (108, PINK, ((0.5, 17, 3), (1, 24, 11)), (-6, 11)))
STERN, TANZT, ENDE = 140, 168, 254
FLUG = 16


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (230, 156, 110), (150, 88, 90))


def extra(bild, f, leer):
    tannenbaum(bild, 56, 3, 12)
    # die Kiste mit den Kugeln
    rest = sum(f < t + 4 for t, *_ in WUERFE)
    for k in range(rest):
        kugel(bild, 11 + 3 * (k % 2), 10 if k < 2 else 8, WUERFE[3 - k][1], kappe=False)
    bild.rechteck(9, 11, 7, 3, (255, 160, 70))
    bild.rechteck(9, 11, 7, 1, (255, 210, 130))
    # der Kater wippt beim Fangen mit
    dx = 0
    for n, (t, *_, (ox, _oy)) in enumerate(WUERFE):
        dx += (2 if ox > 0 else -2) * (weich(f, t + 8, t + FLUG) - weich(f, t + FLUG + 2, t + FLUG + 10))
    kx = KX + round(dx)
    augen = "zu" if any(t + FLUG <= f < t + FLUG + 5 for t, *_ in WUERFE) else "weit" if STERN + 10 <= f < TANZT else "links" if f < STERN else "auf"
    katersitzt(bild, kx, 13, f, augen=augen, maul="auf" if STERN + 10 <= f < STERN + 24 else "zu")
    # die Kugeln fliegen und bleiben hängen
    for t, farbe, weg, (ox, oy) in WUERFE:
        u = (f - t - 4) / FLUG
        if u < 0:
            if f >= t:
                kugel(bild, 8, 7, farbe, kappe=False)
        elif u < 1:
            x, y = pfad(u, [(0, 10, 6), *weg])
            kugel(bild, x, y, farbe, kappe=False)
        else:
            baumelt = round(math.sin(f * 0.3 + ox)) if f - t < FLUG + 20 else 0
            kugel(bild, kx + ox + baumelt, oy, farbe, kappe=oy < 9)
    # der Stern
    if f >= STERN - 6:
        u = (f - STERN) / 14
        x, y = (10, 6) if u < 0 else pfad(min(1, u), [(0, 10, 6), (0.45, 22, 1), (1, KX, 1)])
        for ddx, ddy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(round(x) + ddx, round(y) + ddy, GOLD)
        if f > TANZT and (f // 6) % 2:
            for ddx in (-2, 2):
                bild.setze(KX + ddx, 1, (255, 245, 180))
    # die Maus wirft, zuletzt tanzen drei Mäuse
    wirft = any(t + 2 <= f < t + 8 for t, *_ in WUERFE) or STERN - 2 <= f < STERN + 5
    tanzt = f >= TANZT
    x = 4
    maus(bild, x, 13 - (1 if wirft else huepft(f, 2, 7) if tanzt else 0), f, zu_=tanzt and (f // 9) % 2 == 0)
    if tanzt:
        for n, (a, b) in enumerate(((-4, 20), (68, 45))):
            x = a + (b - a) * weich(f, TANZT, TANZT + 18)
            maus(bild, x, 13 - huepft(f + 4 + 3 * n, 2, 7), f, links=n == 1, zu_=(f // 9) % 2 == n, versatz=9 * n)
        note(bild, f, 12, 1, (255, 150, 210))
        note(bild, f + 9, 45, 1, (130, 230, 255))
    if STERN + 12 <= f < TANZT:
        ausruf(bild, 6, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
