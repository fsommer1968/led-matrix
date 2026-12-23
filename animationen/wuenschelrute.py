"""Die Maus sucht mit einer Wünschelrute nach den versteckten Geschenken, die Rute zuckt und zeigt auf den Teppich, doch darunter liegt nur eine alte Socke. Dann zerrt sie die Maus quer durch die Stube zum schlafenden Kater und zittert wie verrückt, der Kater rollt sich zur Seite, und da liegen sie alle, denn er hat die ganze Zeit auf den Geschenken geschlafen."""
import math

from szene import szene
from _allerlei import scheibe
from _beiwerk import ausruf
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt
from _zutaten import schlafkater, zett

NAME = "wuenschelrute"
TITEL = "Die Wünschelrute"
MODELL = "Opus 5.6"

WAND = (40, 88, 128)
TEPPICH, TEPPICH_H = (226, 60, 110), (255, 196, 120)
RUTE, SPITZE = (255, 206, 110), (255, 250, 190)
SOCKE = [".www.", ".sss.", ".rrr.", ".sss.", "rrrr.", "srsr."]
SOF = {"w": (255, 255, 255), "s": (110, 200, 250), "r": (250, 240, 120)}
KOMMT, ZEIGT1, HEBT, SOCK, ZURUECK, ZERRT, DORT, WACHT, ROLLT, FREI, ENDE = 6, 38, 52, 60, 84, 96, 122, 146, 158, 176, 254
TX, KX = 24, 47                                         # der Teppich und der Kater
PAKETE = ((41, 5, 4, (240, 50, 70), (255, 230, 100)), (47, 6, 5, (90, 210, 110), (255, 90, 130)), (53, 5, 4, (90, 150, 255), (255, 240, 200)))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 160, 110), (140, 96, 90))
    for b in (bild, leer):                              # Fenster mit Nacht und Stern
        b.rechteck(3, 1, 11, 8, (240, 240, 255))
        b.rechteck(4, 2, 4, 6, (20, 24, 90))
        b.rechteck(9, 2, 4, 6, (20, 24, 90))
        b.setze(6, 4, (255, 240, 160))
        b.setze(11, 3, (255, 240, 160))


def teppich(b, hebt):
    b.rechteck(TX - 7, 13, 15, 1, TEPPICH)
    for x in range(TX - 6, TX + 8, 3):
        b.setze(x, 13, TEPPICH_H)
    if hebt > 0:                                        # die Ecke ist umgeschlagen
        b.rechteck(TX - 7, 13, 7, 1, (110, 60, 90))
        h = round(4 * hebt)
        b.linie(TX, 13, TX - 3, 13 - h, TEPPICH)
        b.linie(TX + 1, 13, TX - 2, 13 - h, TEPPICH_H)


def rute(b, x, y, zx, zy, f, zittert):
    """Gegabelte Rute von den Pfoten (x, y) zur Spitze (x + zx, y + zy)."""
    if zittert and (f // 2) % 2:
        zy += 1
    mx, my = x + zx * 0.5, y + zy * 0.5
    b.linie(round(x), round(y - 1), round(mx), round(my), RUTE)
    b.linie(round(x), round(y + 1), round(mx), round(my), RUTE)
    b.linie(round(mx), round(my), round(x + zx), round(y + zy), RUTE)
    b.setze(x + zx, y + zy, SPITZE)


def paeckchen(b, x, breit, hoch, farbe, band):
    x0 = x - breit // 2
    b.rechteck(x0, 14 - hoch, breit, hoch, farbe)
    m = x0 + (breit - 1) // 2
    b.rechteck(m, 14 - hoch, 1 if breit % 2 else 2, hoch, band)
    b.setze(m - 1, 13 - hoch, band)
    b.setze(m + (1 if breit % 2 else 2), 13 - hoch, band)


def extra(bild, f, leer):
    # der Teppich und die alte Socke
    teppich(bild, weich(f, HEBT, SOCK) - weich(f, ZURUECK, ZERRT))
    if SOCK - 4 <= f < ZURUECK + 6:
        h = 5 * weich(f, SOCK - 4, SOCK + 6) * (1 - weich(f, ZURUECK - 4, ZURUECK + 6))
        if h > 0.5:
            mal(bild, TX - 5, 14 - h, SOCKE[:max(1, round(h) + 1)], SOF)
            for k in range(3):                          # sie müffelt
                u = (f + 6 * k) % 18
                if u < 14 and h > 4:
                    bild.setze(TX - 8 + 3 * k + (u // 4) % 2, 6 - u // 5, (180, 230, 110))
    # der Kater und was er bewacht
    if f >= FREI - 10:
        p = weich(f, FREI - 10, FREI)
        for x, b, h, c, band in PAKETE:
            hh = max(1, round(h * p))
            paeckchen(bild, x, b, hh, c, band)
        funkeln(bild, f, KX, 6, weit=7) if f < FREI + 26 else None
    if f < WACHT:
        schlafkater(bild, KX, 13, f)
        zett(bild, f, KX - 1 + 6, 4)
    elif f < ROLLT:
        schlafkater(bild, KX, 13, 0, farben={"k": (120, 255, 120)})
        ausruf(bild, KX + 7, 2)
    elif f < FREI:                                      # er rollt sich zur Seite
        p = weich(f, ROLLT, FREI)
        w = p * 2 * math.pi
        x = KX + 12 * p
        scheibe(bild, x, 9.5, 4, (255, 140, 40))
        for a, c in ((0, (255, 245, 230)), (2.1, (255, 200, 120)), (4.2, (20, 12, 36))):
            bild.rechteck(round(x + 2.4 * math.cos(w + a)), round(9.5 + 2.4 * math.sin(w + a)), 2, 1, c)
    else:
        katersitzt(bild, KX + 12, 13, f, augen="links" if f < FREI + 30 else "zu" if (f // 16) % 3 == 0 else "links")
    # die Maus mit der Rute
    if f < ZERRT:
        x = -6 + (TX - 11 + 6) * weich(f, KOMMT, ZEIGT1)
        maus(bild, x, 13, f)
        if f < ZEIGT1:
            rute(bild, x + 3, 10, 5, -2 + (1 if (f // 7) % 2 else 0), f, False)
        elif f < HEBT:
            rute(bild, x + 3, 10, 5, 2, f, True)
        elif f >= ZURUECK + 2:
            rute(bild, x + 3, 10, 6, -1, f, True)
    elif f < DORT:                                      # die Rute zieht, die Maus fliegt hinterher
        p = weich(f, ZERRT, DORT)
        x = TX - 11 + (KX - 14 - TX + 11) * p
        h = 3 * math.sin(p * math.pi)
        maus(bild, x, 13 - h, f)
        rute(bild, x + 3, 10 - h, 6, 0, f, True)
        for k in range(3):
            bild.rechteck(round(x) - 6 - 2 * k - (f // 2) % 3, round(9 - h) + 2 * k, 2, 1, (170, 210, 240))
    else:
        x = KX - 14
        jubelt = f >= FREI + 6
        h = huepft(f, 3, 9) if jubelt and f < 246 else 0
        maus(bild, x, 13 - h, f)
        if f < ROLLT + 4:
            rute(bild, x + 3, 10, 5, 1, f, True)
            for k in range(3):                          # sie knistert
                if (f // 3 + k) % 3 == 0:
                    bild.setze(x + 8 + k, 6 + 2 * k, SPITZE)
        else:
            rute(bild, x + 3, 10 - h, 3, -5, f, False)
    if f >= FREI + 14:
        herzen(bild, f, FREI + 14, ((25, 4), (44, 3)), farbe=(255, 110, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
