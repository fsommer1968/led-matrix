"""Der Hase hat schon sein weißes Winterfell, doch es liegt noch kein Schnee, und auf der grünen Wiese leuchtet er weithin. Der Fuchs kommt, da hüpft der Hase schnell zwischen die weißen Schafe und macht sich kugelrund, der Fuchs sucht und sucht, und dann fällt endlich der Schnee."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _fundgrube import schaf
from _gestalten import huepft
from _manege import FUCHS, FUCHSF
from _raffen import gerafft
from _spielkiste import HAF, haeschen
from _stell import zu

NAME = "fruehes_winterfell"
TITEL = "Zu früh im Winterfell"
MODELL = "Opus 5.6"

HIMMEL, GRAU = (110, 184, 250), (90, 120, 190)
WIESE, WIESE_D, SCHNEE, SCHATTEN = (80, 190, 70), (40, 120, 50), (240, 245, 255), (160, 178, 226)
SCHAFE = (6, 18, 40)
LUECKE = 29
KOMMT, SPRINGT, RUND, SUCHT, SCHNEIT, WEISS, GEHT, ENDE = 34, 58, 76, 84, 146, 184, 190, 254


def hinten(bild, f, leer):
    p = round(weich(f, SCHNEIT - 14, SCHNEIT + 20) * 8) / 8
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(HIMMEL, GRAU, q))
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)
    if f >= SCHNEIT:                                    # der Schnee deckt die Wiese fleckenweise zu
        for x in range(64):
            if ((x * 37) % 64) / 64 < weich(f, SCHNEIT + 8, WEISS):
                bild.setze(x, 14, SCHNEE)
                if f >= WEISS - 10:
                    bild.setze(x, 15, SCHATTEN)


def fuchs(b, x, y, f, links, geht, zu_=False):
    z = list(FUCHS)
    if zu_ or zu(f, 50, 30):
        z[3] = z[3].replace("k", "f", 1)
    if geht and (f // 4) % 2:
        z[-1] = "....ff..f......"
    mal(b, x, y, z, FUCHSF, links)


def kugelhase(b, x, y, f, ohr):
    """Der Hase macht sich rund wie ein Schaf: Wollkugel ohne Ohren, ein Auge blinzelt vorsichtig."""
    b.rechteck(x - 3, y - 5, 7, 5, (250, 250, 255))
    b.rechteck(x - 4, y - 4, 9, 3, (250, 250, 255))
    b.rechteck(x - 2, y - 6, 5, 1, (250, 250, 255))
    b.setze(x - 2, y, (250, 250, 255))
    b.setze(x + 2, y, (250, 250, 255))
    b.setze(x, y - 2, HAF["p"])
    if (f // 12) % 3:
        b.setze(x - 2, y - 3, HAF["k"])
        b.setze(x + 2, y - 3, HAF["k"])
    else:
        b.rechteck(x - 2, y - 3, 1, 1, HAF["p"])
        b.rechteck(x + 2, y - 3, 1, 1, HAF["p"])
    if ohr:                                             # ein Ohr rutscht ihm wieder hoch
        b.rechteck(x + 2, y - 8, 1, 2, HAF["w"])
        b.setze(x + 2, y - 7, HAF["p"])


def extra(bild, f, leer):
    if SPRINGT <= f < RUND:                             # hinter dem Schaf vorbei in die Lücke
        p = (f - SPRINGT) / (RUND - SPRINGT)
        haeschen(bild, 52 + (LUECKE - 52) * p, 13 - 5 * math.sin(math.pi * p) ** 0.8, f)
    for k, x in enumerate(SCHAFE):
        schaf(bild, x, 13, f + 17 * k, links=k != 2, froh=f >= WEISS + 10)
    # der Hase
    if f < SPRINGT:
        hx = 52
        bang = f >= KOMMT + 8
        haeschen(bild, hx + (zittern(f) if bang else 0), 13 - (huepft(f, 2, 10) if not bang else 0), f)
        if bang:
            ausruf(bild, 47, 1)
    elif f < RUND:
        pass                                            # schon gezeichnet
    elif f < WEISS + 8:
        ohr = SUCHT + 18 <= f < SUCHT + 34
        kugelhase(bild, LUECKE, 13, f, ohr)
    else:
        haeschen(bild, LUECKE, 13 - huepft(f, 3, 12), f, froh=True)
    # der Fuchs schleicht von rechts herein, sucht, schüttelt den Kopf, geht
    if f >= KOMMT + 12:
        if f < SUCHT:
            fx, geht, links = 74 - 19 * weich(f, KOMMT + 12, SUCHT), True, True
        elif f < GEHT:
            fx, geht, links = 55, False, not (SUCHT + 40 <= f < SUCHT + 52)
        else:
            fx, geht, links = 55 + 22 * weich(f, GEHT, GEHT + 34), True, False
        fuchs(bild, fx, 13, f, links, geht)
    if SUCHT + 4 <= f < SCHNEIT + 6:
        frage(bild, 53, 0 + (f // 12) % 2)
    # Schnee
    if f >= SCHNEIT - 6:
        n = round(11 * weich(f, SCHNEIT - 6, SCHNEIT + 24))
        for k in range(n):
            y = ((f - SCHNEIT) * 0.42 + 5.7 * k) % 14
            bild.setze((k * 13 + 4) % 64 + round(math.sin(f / 12 + k)), y, (255, 255, 255))
    if f >= WEISS + 22:
        herz(bild, 34, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
