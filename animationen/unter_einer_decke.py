"""Mitten in der Stube liegt eine blaue Decke mit drei Buckeln, daneben steht der Keksteller, da kommt eine orange Pfote heraus und holt sich einen Keks, dann eine graue und dann eine braune, und die Buckel kauen. Das Kind kommt mit der Lampe, wundert sich und hebt die Decke hoch, da sitzen Kater, Maus und Bär darunter, und schon sind es vier Buckel."""
import math

from szene import szene
from _beiwerk import ausruf, baer, frage
from _buehne import weich
from _figurinen import kind
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import laufweg
from _stell import zimmer
from _truhe import katersitzt, mausvorn

NAME = "unter_einer_decke"
TITEL = "Alle unter einer Decke"
MODELL = "Opus 5.6"

WAND = (92, 60, 110)
BLAU, BLAU_H, KARO = (50, 110, 235), (120, 170, 255), (255, 225, 120)
KATER_X, MAUS_X, BAER_X = 9, 20, 31
BUCKEL = ((KATER_X, 6, 9), (MAUS_X, 5, 6), (BAER_X, 7, 10))
PFOTEN = ((22, (255, 140, 40), 0), (54, (190, 192, 214), 1), (86, (190, 114, 54), 2))
KIND, FRAGT, HEBT, ZEIGT, SENKT, ZU, ENDE = 118, 142, 156, 170, 206, 218, 254
RAND = 38                                               # rechter Rand der Decke
TELLER = 49


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def huelle(x, buckel):
    """Höhe der Decke in Spalte x."""
    h = 1.6
    for bx, breit, hoch in buckel:
        u = abs(x - bx) / breit
        if u < 1:
            h = max(h, hoch * (1 - u ** 3.2))
    return h


def decke(b, f, buckel, links, rechts, hub=0):
    for x in range(links, rechts + 1):
        h = huelle(x, buckel)
        y = 14 - round(h) - hub
        dick = 14 - hub - y if hub == 0 else 2
        for k in range(dick):
            c = KARO if (x + 2) % 6 == 0 and k % 3 == 1 else BLAU
            b.setze(x, y + k, BLAU_H if k == 0 else c)


def keks(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 3, 3, (240, 170, 90))
    b.setze(x, y - 1, (120, 50, 24))


def extra(bild, f, leer):
    hub = weich(f, HEBT, ZEIGT) - weich(f, SENKT, ZU)
    offen = f >= HEBT and f < ZU
    kaut = [any(t + 24 <= f < t + 44 for t, _, k in PFOTEN if k == n) for n in range(3)]
    buckel = [(x, w, h + ((f // 3) % 2 if kaut[n] else 0) * 0.9) for n, (x, w, h) in enumerate(BUCKEL)]
    # der Teller mit den Keksen
    tx = TELLER - 4 * weich(f, SENKT, ZU)               # das Kind nimmt ihn am Ende mit unter die Decke
    bild.rechteck(round(tx) - 4, 13, 9, 1, (235, 240, 255))
    genommen = sum(f >= t + 14 for t, _, _ in PFOTEN)
    for k, (dx, y) in enumerate(((0, 8), (2, 11), (-2, 11))):
        if k >= genommen:
            keks(bild, TELLER + dx, y + 1)
    if offen:                                           # ertappt!
        katersitzt(bild, KATER_X - 1, 13, f, augen="weit" if f < ZEIGT + 16 else "auf")
        mausvorn(bild, MAUS_X, 13, f, schreck=f < ZEIGT + 16)
        baer(bild, BAER_X, 13, f, schreck=f < ZEIGT + 16, froh=f >= ZEIGT + 16)
        for x, y in ((KATER_X + 4, 10), (MAUS_X, 10), (BAER_X, 8)):    # Krümel
            bild.setze(x, y + 2, (255, 200, 120))
    # die Decke
    vier = f >= ZU - 4
    if vier:
        w = weich(f, ZU, ZU + 10)
        buckel = buckel + [(45, 5, 8 * w)]
    if hub == 0:
        decke(bild, f, buckel, 1, RAND if not vier else 38 + round(13 * weich(f, ZU, ZU + 8)))
    else:                                               # sie schwebt nach oben, das Kind hält den Zipfel
        for x in range(1, RAND + 1):
            h = huelle(x, BUCKEL)
            y = round((14 - h) * (1 - hub) + (0.4 + 0.5 * math.sin(x * 0.5)) * hub)
            unten = round(14 * (1 - hub) + 2 * hub)
            for yy in range(max(0, y), max(y + 2, unten)):
                c = KARO if (x + 2) % 6 == 0 and yy % 3 == 1 else BLAU
                bild.setze(x, yy, BLAU_H if yy == y else c)
    # eine Pfote nach der anderen
    for t, farbe, n in PFOTEN:
        u = f - t
        if 0 <= u < 30:
            weit = weich(u, 0, 12) - weich(u, 16, 28)
            ziel = TELLER - 1 + (0, 2, -2)[n] - RAND
            px = RAND + ziel * weit
            y = (10, 11, 11)[n]
            if px > RAND + 1:
                bild.linie(RAND, 12, round(px) - 1, y, farbe)
                bild.linie(RAND, 13, round(px) - 1, y + 1, farbe)
                bild.rechteck(round(px) - 1, y - 1, 2, 3, farbe)
                if u >= 14:
                    keks(bild, px + 2, y)
    # das Kind mit der Lampe
    if KIND <= f < ZU:
        x, geht, _ = laufweg(f, (KIND, 70), (FRAGT, 59), (SENKT, 59), (ZU, 45))
        if f < SENKT + 6:
            kind(bild, x, 13, f, links=True, geht=geht, froh=f >= ZEIGT + 16)
        if f < HEBT:
            bild.rechteck(round(x) - 5, 8, 2, 3, (255, 235, 120))
            bild.setze(round(x) - 5, 7, (200, 200, 230))
        if FRAGT <= f < HEBT:
            frage(bild, 57, 0, (255, 235, 120))
        elif ZEIGT <= f < ZEIGT + 16:
            ausruf(bild, 58, 0, (255, 235, 120))
    if f >= ZU + 8:
        herzen(bild, f, ZU + 8, ((57, 6),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
