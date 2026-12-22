"""Die Maus stapft durch den weißen Schnee, streckt die Zunge heraus und wundert sich, denn die Flocken schmecken süß, sie buddelt, und unter dem Weiß ist es braun und weich. Da geht der Blick hinauf, und über allem schwebt ein riesiges Sieb, und sie sitzt mitten auf einem großen Kuchen."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu
from _truhe import MVF

NAME = "puderzuckerberg"
TITEL = "Der süße Schnee"
MODELL = "Opus 5.6"

HIMMEL = (70, 128, 214)
ZUCKER, ZUCKER_D, KUCHEN, KUCHEN_D, CREME = (250, 250, 255), (206, 214, 244), (196, 112, 50), (140, 74, 36), (255, 150, 190)
LAUFT, SCHLECKT, BUDDELT, SCHAUT, HOCH, SIEBT, ZURUECK, WEIT, ENDE = 8, 40, 66, 100, 112, 132, 160, 184, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def flocken(b, f, y0, y1, n=12):
    for k in range(n):
        x = (k * 17 + 5) % 62 + round(math.sin(f * 0.1 + k))
        y = y0 + (k * 7 + f * 0.4) % (y1 - y0)
        b.setze(x, y, ZUCKER)


def nah(b, f):
    """Die Maus im vermeintlichen Schnee; Boden ab Zeile 12."""
    flocken(b, f, -12, 12, 14)
    b.rechteck(0, 11, 64, 3, ZUCKER)
    b.rechteck(0, 13, 64, 1, ZUCKER_D)
    b.rechteck(0, 14, 64, 2, KUCHEN)
    for x in range(0, 64, 8):                           # sanfte Hügel
        b.rechteck(x, 10, 5, 1, ZUCKER)
    x = -5 + 33 * weich(f, 0, SCHLECKT - 4)
    geht = LAUFT < f < SCHLECKT - 6
    y = 10 - ((f // 4) % 2 if geht else 0)
    buddelt = BUDDELT <= f < SCHAUT
    if f >= BUDDELT:                                    # ein Loch, darunter ist es braun
        t = min(1, (f - BUDDELT) / 20)
        b.rechteck(33, 10, 8, 1 + round(3 * t), HIMMEL)
        b.rechteck(33, 11, 8, 3, (90, 46, 30) if t < 0.5 else KUCHEN_D)
        b.rechteck(33, 10, 8, 1 + round(2 * t), HIMMEL)
        b.rechteck(42, 9, 4, 2, ZUCKER)
        if buddelt and f < SCHAUT - 8:
            for k in range(4):
                u = (f + 3 * k) % 12
                b.rechteck(round(36 + k + u * 0.8), round(9 - u + u * u * 0.09), 1, 1, ZUCKER if f < BUDDELT + 12 else (230, 150, 80))
    maus(b, x + (1 if buddelt and (f // 3) % 2 and f < SCHAUT - 8 else 0), y, f, zu_=SCHLECKT + 8 <= f < BUDDELT - 4 and (f // 6) % 2 == 0)
    if SCHLECKT <= f < BUDDELT - 4:                     # sie schleckt die Flocken
        b.rechteck(round(x) + 3, y - 1, 2, 1, (255, 70, 110))
        if (f // 6) % 2:
            b.setze(round(x) + 5, y - 3, ZUCKER)
        frage(b, round(x) - 7, 2) if f > SCHLECKT + 8 else None
    if SCHAUT - 8 <= f < HOCH + 6:
        ausruf(b, round(x) - 6, 2)


def sieb(b, x, y, f, breit=20):
    """Großes Küchensieb mit Stiel, y = Oberkante."""
    x = round(x)
    s, d = (210, 218, 245), (130, 142, 196)
    b.rechteck(x - breit // 2 - 1, y, breit + 3, 1, s)
    b.rechteck(x + breit // 2 + 2, y, 14, 1, (240, 90, 100))
    b.rechteck(x + breit // 2 + 2, y + 1, 14, 1, (180, 50, 80))
    for k in range(4):
        h = round(math.sqrt(max(0, 1 - (k / 4) ** 2)) * breit / 2)
        for dx in range(-h, h + 1):
            b.setze(x + dx, y + 1 + k, d if (dx + k) % 2 else (236, 240, 255))


def fern(b, f):
    """Der ganze Kuchen auf dem Teller, obendrauf die winzige Maus, darüber das Sieb."""
    flocken(b, f, -4, 8, 7)
    b.rechteck(6, 14, 52, 1, (255, 255, 255))
    b.rechteck(10, 15, 44, 1, (170, 190, 235))
    b.rechteck(12, 8, 40, 6, KUCHEN)
    b.rechteck(12, 11, 40, 1, CREME)
    b.rechteck(12, 13, 40, 1, KUCHEN_D)
    b.rechteck(12, 7, 40, 1, ZUCKER)
    for k, h in enumerate((2, 1, 2, 1, 3, 1, 2, 1, 1, 2)):
        b.rechteck(12 + 4 * k, 8, 3, h, ZUCKER)
    for x in (16, 47):                                  # Kirschen
        b.rechteck(x - 1, 5, 3, 2, (230, 30, 60))
        b.setze(x, 4, (90, 200, 90))
        b.setze(x - 1, 5, (255, 170, 180))
    hoch = huepft(f, 1, 7) if f > WEIT + 14 else 0
    z = [".a.a.", ".bbb.", "bkbkb", ".bab."]
    if zu(f, 36, 8) or f > WEIT + 14 and (f // 9) % 2:
        z[2] = "bbbbb"
    mal(b, 32.5, 6 - hoch, z, {**MVF, "a": (255, 110, 150)})


def extra(bild, f, leer):
    if f < ZURUECK:
        hoch = 15 * weich(f, HOCH, SIEBT)
        b = Blick(bild, 0, -hoch)
        nah(b, f)
        if hoch > 1:
            sieb(b, 30 + (2 * math.sin(f * 0.5)), -13, f, 30)
        return
    if f < WEIT - 12:                                   # kurz verdeckt eine Zuckerwolke das Bild
        u = f - ZURUECK
        for x in range(64):
            h = round(18 * weich(u, 0, 10) + 2 * math.sin(x * 0.7))
            bild.rechteck(x, 0, 1, max(0, min(16, h)), ZUCKER)
        return
    fern(bild, f)
    u = f - WEIT + 12
    if u < 12:
        for x in range(64):
            h = round(18 * (1 - weich(u, 0, 12)) + 2 * math.sin(x * 0.7))
            bild.rechteck(x, 0, 1, max(0, min(16, h)), ZUCKER)
        return
    if f > WEIT + 14:
        herz(bild, 24, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
