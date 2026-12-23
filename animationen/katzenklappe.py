"""Der Kater schlüpft durch die Katzenklappe in der Tür aus dem Schnee ins warme Haus, und die Maus huscht hinterher, das will der Bär auch. Er steckt den Kopf hindurch, doch weiter geht es nicht, er drückt und schiebt, bis es kracht, und nun steht er drinnen am Ofen und trägt die ganze Tür um den Hals."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zimmer, zu
from _truhe import Ausschnitt, katersitzt, mausvorn

NAME = "katzenklappe"
TITEL = "Der Bär und die Katzenklappe"
MODELL = "Opus 5.6"

WAND = (112, 60, 132)
TUER, TUER_D, RAHMEN, DUNKEL = (50, 170, 110), (24, 120, 80), (255, 222, 150), (18, 26, 84)
TX = 14                                                 # Mitte der Tür, 15 breit
KATZE, MAUS, PETZ, DRUECKT, KRACH, STEHT, ENDE = 14, 46, 78, 96, 152, 186, 254
KATER_X, MAUS_X, ZIEL = 50, 42, 28


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(236, 160, 100), dunkel=(170, 100, 70))
    # der Ofen
    bild.rechteck(56, 5, 8, 9, (90, 96, 150))
    bild.rechteck(59, 0, 2, 5, (120, 126, 180))
    bild.rechteck(57, 8, 6, 4, (255, 120, 40))
    s = (f // 5) % 3
    bild.rechteck(58 + s, 9 - (s == 2), 2, 3, (255, 220, 90))
    # der Türrahmen und draußen die Winternacht
    bild.rechteck(TX - 9, 0, 19, 14, RAHMEN)
    bild.rechteck(TX - 7, 1, 15, 13, DUNKEL)
    bild.rechteck(TX - 7, 12, 15, 2, (236, 242, 255))
    if f >= KRACH:
        for k in range(6):                              # nun schneit es herein
            u = (f + 9 * k) % 40
            x, y = TX - 7 + (k * 5) % 14 + u * 0.12, 1 + u * 0.32
            if y < 14 and x < TX + 8:
                bild.setze(x, y, (255, 255, 255))


def tuer(b, x, y, loch=True):
    """Die Tür von vorn, unterste Zeile y, mit der offenen Klappe."""
    x, y = round(x), round(y)
    b.rechteck(x - 7, y - 12, 15, 13, TUER)
    b.rechteck(x - 5, y - 11, 5, 3, TUER_D)
    b.rechteck(x + 2, y - 11, 4, 3, TUER_D)
    b.rechteck(x + 6, y - 7, 1, 2, (255, 225, 90))
    b.rechteck(x - 5, y - 7, 11, 1, RAHMEN)
    b.rechteck(x - 5, y - 7, 1, 8, RAHMEN)
    b.rechteck(x + 5, y - 7, 1, 8, RAHMEN)
    if loch:
        b.rechteck(x - 4, y - 6, 9, 7, DUNKEL)


def gesicht(b, x, y, f, zu_=False, rot=0, froh=False):
    """Kopf des Bären von vorn, 10 breit und 7 hoch, unterste Zeile y."""
    z = list(BAER[:6]) + [".bbbbbbbb."]
    if zu_ or zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    if froh:
        z[5] = ".bbbkkbbb."
    fb = dict(BAERF)
    fb["b"] = tuple(round(a + (c - a) * rot) for a, c in zip(BAERF["b"], (240, 60, 60)))
    mal(b, x, y, z, fb)


def extra(bild, f, leer):
    klappe = Ausschnitt(bild, TX - 4, 7, TX + 4, 13)
    if f < KRACH:
        ruck = 1 if DRUECKT <= f and (f - DRUECKT) % 14 < 5 else 0
        tuer(bild, TX + (ruck if (f // 2) % 2 else 0), 13)
        # erst schaut der Kater heraus, dann die Maus
        if KATZE - 12 <= f < KATZE:
            katerkopf(klappe, TX + 0.5, 13 + 7 - round(7 * weich(f, KATZE - 12, KATZE - 5)))
        if MAUS - 12 <= f < MAUS:
            mausvorn(klappe, TX, 13 + 5 - round(5 * weich(f, MAUS - 12, MAUS - 5)), f)
        if f >= PETZ:
            p = weich(f, PETZ, PETZ + 12)
            if f < DRUECKT:
                gesicht(klappe, TX + 0.5, 13 + 7 - round(7 * p), f)
            else:                                       # er steckt fest und schiebt
                rot = min(0.7, (f - DRUECKT) / 70)
                gesicht(bild, TX + 0.5, 13 + (1 if ruck else 0), f, zu_=ruck == 1, rot=rot)
    else:
        x = TX + (ZIEL - TX) * weich(f, KRACH + 8, STEHT)
        geht = KRACH + 8 <= f < STEHT
        y = 13 - (1 if geht and (f // 4) % 2 else 0) - (huepft(f, 1, 9) if f >= STEHT + 14 else 0)
        s = 1 if geht and (f // 4) % 2 else 0
        bild.rechteck(round(x) - 4, 12 + (0 if s else 0), 3, 2, BAERF["b"])      # die Füße schauen unten heraus
        bild.rechteck(round(x) + 2, 12, 3, 2, BAERF["b"])
        tuer(bild, x, y - 2)
        gesicht(bild, x + 0.5, y - 2, f, froh=f >= STEHT, zu_=f >= STEHT and (f // 14) % 2 == 0)
        for sx in (-9, 8):                              # und die Pfoten an den Seiten
            bild.rechteck(round(x) + sx, y - 5, 2, 3, BAERF["b"])
    if KRACH <= f < KRACH + 12:
        u = f - KRACH
        for k in range(10):
            w = k * math.pi / 5 + 0.3
            r = 8 + u * 0.7
            bild.setze(TX + r * 1.1 * math.cos(w), 7 + r * 0.7 * math.sin(w), (255, 236, 150) if k % 2 else (255, 255, 255))
    # Kater und Maus sind schon drinnen
    if f >= KATZE:
        x, y = bogen((f - KATZE) / 18, TX, 13, KATER_X, 13, 2)
        katersitzt(bild, x, y - (huepft(f, 1, 7) if f >= STEHT else 0), f, augen="zu" if f >= STEHT and (f // 8) % 2 else "weit" if KRACH <= f < STEHT else "auf")
    if f >= MAUS:
        x, y = bogen((f - MAUS) / 16, TX, 13, MAUS_X, 13, 3)
        mausvorn(bild, x, y - (huepft(f, 2, 6) if f >= STEHT else 0), f, schreck=KRACH <= f < STEHT, froh=f >= STEHT)
    if DRUECKT + 6 <= f < DRUECKT + 26:
        ausruf(bild, 27, 1, (255, 225, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
