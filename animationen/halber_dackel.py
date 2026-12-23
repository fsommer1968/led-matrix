"""Die Zaubermaus steckt den langen Dackel in ihre Kiste, vorn schaut der Kopf heraus und hinten der Schwanz, sie schwingt den Zauberstab, und die Kiste teilt sich in zwei Hälften. Die vordere läuft nach rechts davon und die hintere nach links, da schwingt sie ihn noch einmal, puff, und aus dem einen langen Dackel sind zwei kurze geworden, die um die Wette wedeln."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import hut
from _schelme import buehne
from _stell import zu
from _zutaten import puff

NAME = "halber_dackel"
TITEL = "Der halbe Dackel"
MODELL = "Opus 5.6"

WAND = (40, 46, 120)
KISTE, KISTE_H, STERNE = (220, 50, 90), (255, 120, 150), (255, 225, 90)
DF = {"d": (204, 118, 60), "o": (140, 66, 34), "h": (250, 206, 140), "k": (24, 14, 30), "n": (40, 24, 40), "z": (255, 100, 130)}
KOPF = ["..ooddd..", ".oodkddd.", ".oodddddn", ".oohhhhh.", "dddd....."]          # schaut nach rechts
VORN = ["......ooddd..", ".....oodkddd.", ".....oodddddn", "ddddddoohhhh.", "ddddddddd....", "ddddhhhdd....", "......dd.dd.."]
HINTEN = ["d.........", ".d........", ".ddddddddd", "..dddddddd", "..ddddhhhh", "..dd.dd..."]
KURZ = [".........ooddd..", "d.......oodkddd.", ".d......oodddddn", ".ddddddddohhhh..", ".dddddddddd.....", "..ddhhhhddd.....", "..dd.....dd....."]
WINKT1, TEILT, LAEUFT, STEHT, WINKT2, PUFF, KOMMT, DA, ENDE = 34, 50, 66, 104, 126, 140, 158, 184, 254
CX = 32


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def kiste(b, x, y, breit):
    """Eine Hälfte der Zauberkiste ab Spalte x, 6 hoch."""
    x = round(x)
    b.rechteck(x, y - 5, breit, 6, KISTE)
    b.rechteck(x, y - 5, breit, 1, KISTE_H)
    b.rechteck(x, y, breit, 1, (150, 24, 60))
    for k in range(2, breit - 1, 4):
        b.setze(x + k, y - 3 + (k // 4) % 2, STERNE)


def zauberer(b, x, y, f, winkt, links=False):
    maus(b, x, y, f, links=links)
    x, y = round(x), round(y)
    hut(b, x, y - 4, "zylinder")
    s = -1 if links else 1
    w = -0.5 if not winkt else -0.5 + 0.9 * math.sin(f * 0.7)
    x0, y0 = x + 3 * s, y - 1
    for q in range(1, 5):
        b.setze(x0 + s * q * math.cos(w), y0 + q * math.sin(w), (255, 255, 255) if q > 3 else (150, 170, 240))
    if winkt:
        ex, ey = x0 + s * 5 * math.cos(w), y0 + 5 * math.sin(w)
        for k in range(3):
            b.setze(ex + s * ((f + 2 * k) % 5), ey + (k - 1) * 2, STERNE)


def extra(bild, f, leer):
    y = 12
    # Kiste und Dackel
    if f < LAEUFT:
        d = 5 * weich(f, TEILT, TEILT + 10)
        ruckelt = (f // 2) % 2 if WINKT1 + 6 <= f < TEILT else 0
        wedelt = (f // 4) % 2
        # hinten der Schwanz (links), vorn der Kopf (rechts)
        zz = ["d..", ".d.", ".dd"] if wedelt else [".d.", ".d.", ".dd"]
        mal(bild, CX - 13 - d, y - 1, zz, DF)
        z = list(KOPF)
        if zu(f, 40, 10):
            z[1] = ".oododdd."
        mal(bild, CX + 14.5 + d, y + 0, z, DF)
        kiste(bild, CX - 11 - d + ruckelt, y, 11)
        kiste(bild, CX + d + ruckelt, y, 11)
    elif f < PUFF:                                      # die Hälften laufen davon
        p = weich(f, LAEUFT, STEHT)
        lauf = f < STEHT
        z = list(VORN)
        h = list(HINTEN)
        if lauf and (f // 4) % 2:
            z[-1] = ".....dd...dd."
            h[-1] = "...ddd...."
        if zu(f, 40, 10):
            z[1] = ".....oododdd."
        if (f // 4) % 2:
            h[0], h[1] = ".d........", "d........."
        mal(bild, CX + 15 + 4 * p, y, z, DF)
        mal(bild, CX - 15 - 5 * p, y, h, DF)
        for k in range(2):                              # hier fehlt etwas: es funkelt an der Schnittstelle
            if (f // 4 + k) % 2:
                bild.setze(CX + 7 + 4 * p, y - 3 + k, STERNE)
                bild.setze(CX - 9 - 5 * p, y - 2 + k, STERNE)
        if STEHT + 2 <= f < WINKT2 + 6:
            frage(bild, 52, 0, (255, 225, 90))
            frage(bild, 9, 1, (255, 225, 90))
    else:                                               # zwei kurze Dackel
        p = weich(f, KOMMT, DA)
        geht = KOMMT <= f < DA
        z = list(KURZ)
        if geht and (f // 4) % 2:
            z[-1] = "...dd...dd......"
        if (f // 3) % 2:
            z[1], z[2] = ".d......oodkddd.", "d.......oodddddn"
        if zu(f, 40, 10) or f >= DA + 20 and (f // 12) % 2:
            z[1] = z[1].replace("k", "o")
        nick = huepft(f, 1, 7) if f >= DA else 0
        mal(bild, 14 + 4 * p, y - nick, z, DF)
        mal(bild, 50 - 4 * p, y - nick, z, {**DF, "d": (236, 160, 84), "o": (170, 90, 40)}, links=True)
    for s in (16, 48):
        puff(bild, s, y - 3, f - PUFF, dauer=12, farbe=(255, 236, 170), r=9)
    # die Zaubermaus
    winkt = WINKT1 <= f < TEILT or WINKT2 <= f < PUFF
    if f < LAEUFT - 6:
        zauberer(bild, CX - 1, y - 6, f, winkt)
    elif f < LAEUFT + 4:
        q = (f - LAEUFT + 6) / 10
        zauberer(bild, *bogen(q, CX - 1, y - 6, CX - 1, y, 1), f, False)
    elif f < KOMMT:
        zauberer(bild, CX - 1, y, f, winkt)
    else:                                               # sie verbeugt sich
        maus(bild, CX - 1, y, f, zu_=(f // 14) % 2 == 0)
        hut(bild, CX - 1, y - 4 + (1 if (f // 14) % 2 == 0 else 0), "zylinder")
    if f >= DA:
        herzen(bild, f, DA, ((5, 6), (56, 6)), farbe=(255, 70, 120))

bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
