"""Auf der Silvesterbühne sitzt der große Bär mit einer kleinen Mauspuppe auf dem Knie, er bewegt den Mund, und sie klappt mit, und alle werfen Blumen. Doch zum Schluss springt die Maus ganz allein vom Knie und verbeugt sich, und der Bär sackt schlaff zusammen, denn er ist die Puppe, sie klappt ihn in den Koffer und trägt ihn davon."""
from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import huepft, weich
from _form import mal
from _manege import herzen, note
from _raffen import gerafft
from _schelme import buehne
from _stell import zu
from _truhe import Ausschnitt, mausvorn

NAME = "bauchredner"
TITEL = "Wer ist hier die Puppe?"
MODELL = "Opus 5.6"

WAND = (34, 48, 142)
KISTE, KISTE_H = (90, 110, 210), (150, 170, 250)
KOFFER, KOFFER_H, SCHNALLE = (226, 90, 60), (255, 150, 110), (255, 220, 90)
BX, MX = 30, 40
APPLAUS, SPRINGT, UNTEN, KNICKS, SACKT, KOFFER_DA, REIN, ZU_, TRAEGT, ENDE = 92, 118, 128, 132, 146, 164, 180, 200, 208, 254


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def baer(b, x, y, f, mund=False, schlaff=0.0, zu_=False):
    z = list(BAER)
    if zu(f, 52, 14) or zu_:
        z[2] = "bbnbbbbnbb"
    if mund:
        z[4], z[5] = ".bbnkknbb.", ".bbbkkbbb."
    if schlaff > 0.4:                                   # der Kopf sinkt auf die Brust, die Augen fallen zu
        z = z[:6] + z[8:]
        z[2], z[3] = "bbbbbbbbbb", "bkkbnnbkkb"
    mal(b, x, y, z, BAERF)
    if schlaff < 0.4:                                   # die Fliege
        b.rechteck(round(x) - 2, round(y) - 4, 4, 1, (240, 40, 70))
    else:                                               # die Arme baumeln
        s = (f // 8) % 2
        b.rechteck(round(x) - 7, round(y) - 3, 2, 4 - s, BAERF["b"])
        b.rechteck(round(x) + 5, round(y) - 3, 2, 3 + s, BAERF["b"])


def maus(b, x, y, f, mund=False, froh=False):
    mausvorn(b, x, y, f, schreck=mund, froh=froh)
    b.rechteck(round(x) - 1, round(y), 3, 1, (240, 40, 70))
    b.rechteck(round(x) - 1, round(y) - 5, 3, 1, (255, 205, 60))  # goldenes Hütchen
    b.rechteck(round(x), round(y) - 6, 1, 1, (255, 205, 60))


def koffer(b, x, offen=False, hoch=0):
    x, y = round(x), 12 - hoch
    b.rechteck(x - 8, y - 4, 16, 5, KOFFER)
    b.rechteck(x - 8, y - 4, 16, 1, KOFFER_H)
    b.rechteck(x - 5, y - 2, 2, 1, SCHNALLE)
    b.rechteck(x + 3, y - 2, 2, 1, SCHNALLE)
    if not offen:
        b.rechteck(x - 2, y - 6, 4, 1, KOFFER_H)
        b.setze(x - 2, y - 5, KOFFER_H)
        b.setze(x + 1, y - 5, KOFFER_H)


def extra(bild, f, leer):
    redet = 12 <= f < APPLAUS
    wer = (f // 14) % 2                                 # abwechselnd reden Bär und Maus
    klapp = redet and (f // 4) % 2
    # die Kiste, auf der der Bär sitzt
    if f < REIN + 4:
        bild.rechteck(BX - 6, 11, 12, 2, KISTE)
        bild.rechteck(BX - 6, 11, 12, 1, KISTE_H)
    # der Bär
    if f < SACKT:
        mal_y = 11
        baer(bild, BX, mal_y, f, mund=klapp and wer == 0)
        if f < SPRINGT:                                 # sein Arm hält die Maus
            bild.linie(BX + 5, 7, MX - 2, 9, BAERF["b"])
            bild.rechteck(BX + 5, 10, 8, 1, BAERF["b"])   # das Knie
    elif f < ZU_:
        p = weich(f, SACKT, SACKT + 8)
        sinkt = 13 * weich(f, REIN, ZU_ - 4)
        neig = (1 if (f // 10) % 2 else 0) if f < KOFFER_DA else 0
        ziel = Ausschnitt(bild, 0, 0, 63, 12)
        baer(ziel, BX + neig, 11 + sinkt, f, schlaff=p)
    # der Koffer
    if f >= KOFFER_DA:
        if f < REIN:
            koffer(bild, -10 + (BX + 10) * weich(f, KOFFER_DA, REIN - 4), offen=True)
        elif f < TRAEGT:
            koffer(bild, BX, offen=f < ZU_)
            if f >= ZU_:                                # ein Ohr schaut noch heraus
                bild.rechteck(BX - 7, 7, 2, 1, BAERF["b"])
        else:
            x = BX + 0.62 * (f - TRAEGT)
            h = 1 + (f // 5) % 2
            koffer(bild, x, hoch=h)
            bild.rechteck(round(x) - 7, 7 - h, 2, 1, BAERF["b"])
    # die Maus
    if f < SPRINGT:
        maus(bild, MX, 9, f, mund=klapp and wer == 1)
    elif f < UNTEN:
        p = (f - SPRINGT) / (UNTEN - SPRINGT)
        maus(bild, MX + 8 * p, 9 + 3 * p - 8 * p * (1 - p), f)
    elif f < KOFFER_DA + 6:
        knickst = KNICKS <= f < KNICKS + 10
        maus(bild, MX + 8, 12 + (1 if knickst else 0), f, froh=f < SACKT)
    elif f < TRAEGT:
        maus(bild, MX + 8 - (huepft(f, 1, 6) if REIN < f < ZU_ else 0), 12, f)
    else:
        maus(bild, MX + 8 + 0.62 * (f - TRAEGT), 12 - (f // 5) % 2, f, froh=True)
        bild.linie(BX + 2 + round(0.62 * (f - TRAEGT)), 6, MX + 5 + round(0.62 * (f - TRAEGT)), 9, (196, 200, 226))
    # Töne beim Reden, Blumen als Beifall
    if redet:
        if wer == 0:
            note(bild, 17, 2 + (f // 5) % 2, (150, 230, 255))
        else:
            note(bild, 47, 1 + (f // 5) % 2, (255, 235, 120))
    if APPLAUS <= f < SPRINGT + 4:
        for k in range(5):
            u = f - APPLAUS - 4 * k
            if 0 <= u < 16:
                x = (10, 53, 15, 57, 20)[k]
                y = 14 - 1.7 * u + 0.1 * u * u
                bild.setze(x, y, (255, 230, 90))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, (255, 90, 150))
    if SACKT + 2 <= f < KOFFER_DA:
        ausruf(bild, 13, 1)
    if f > TRAEGT + 4:
        herzen(bild, f, TRAEGT + 4, ((12, 5), (18, 8)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
