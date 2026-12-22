"""Im winzigen Schneckenhaus geht ein Türchen auf, und die Schnecke winkt die Maus herein, drinnen steht sie in einem riesigen Festsaal mit Kronleuchter und bunter Tanzfläche, auf der alle Tiere tanzen. Als sie wieder herauskommt, steht da nur die kleine Schnecke im Schnee, und ihr Haus wackelt im Takt."""
import math

from basis import mischen
from szene import szene
from _beiwerk import baer, ausruf
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import hase, pinguin
from _gestalten import maus
from _manege import herzen, note
from _raffen import gerafft
from _truhe import katersitzt

NAME = "schneckensaal"
TITEL = "Innen viel größer als außen"
MODELL = "Opus 5.6"

NACHT = (20, 28, 100)
HAUS, HAUS_D, HAUS_H, LEIB, LEIB_D, AUGE = (240, 110, 150), (176, 60, 116), (255, 190, 210), (255, 205, 120), (220, 150, 80), (24, 16, 44)
LICHT, SAAL, SAAL_D, GOLD, GOLD_H = (255, 236, 150), (120, 34, 90), (92, 24, 76), (240, 180, 60), (255, 240, 170)
SX = 27                                                 # Mitte des Schneckenhauses
TUER_AUF, HIN, REIN, DRIN, RAUS, DRAUSSEN, ENDE = 34, 46, 70, 80, 186, 196, 254
FELDER = ((230, 60, 90), (60, 120, 240), (250, 190, 50), (70, 200, 120))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((6, 2), (45, 1), (59, 4)):
            b.setze(x, y, (200, 208, 250))


def schnecke(b, f, x, y, offen, winkt, takt=False, froh=False):
    """Schnecke mit Türchen im Haus, schaut nach links."""
    s = (1 if (f // 6) % 2 else -1) if takt else 0
    b.rechteck(x - 13, y - 1, 24, 2, LEIB)
    b.rechteck(x - 12, y + 0, 22, 1, LEIB_D)
    b.rechteck(x - 14, y - 6, 4, 6, LEIB)               # der Kopf
    w = (f // 6) % 2 if winkt else 0
    for dx, d in ((-14, w), (-11, 1 - w if winkt else 0)):    # die Fühler
        b.rechteck(x + dx, y - 9 + d, 1, 3, LEIB)
        b.setze(x + dx, y - 9 + d, (255, 255, 255))
    if not (f % 48 in (10, 11, 12) or froh and (f // 9) % 2):
        b.setze(x - 13, y - 4, AUGE)
    b.setze(x - 14, y - 2, (190, 60, 80))
    hx = x + 1 + s
    scheibe(b, hx, y - 6, 5.6, HAUS_D)
    scheibe(b, hx, y - 6, 4.7, HAUS)
    for dx, dy in ((-2, -10), (-1, -10), (0, -10), (1, -10), (2, -9), (3, -8), (3, -7), (-3, -9)):
        b.setze(hx + dx, y + dy, HAUS_H)
    # das Türchen
    if offen > 0.1:
        b.rechteck(hx - 1, y - 6, 4, 5, LICHT)
        b.rechteck(hx + 3, y - 6, 1, 5, HAUS_D)
    else:
        b.rechteck(hx - 1, y - 6, 4, 5, HAUS_D)
        b.setze(hx + 1, y - 4, LICHT)
    return hx


def saal(b, f):
    """Der große Festsaal."""
    b.rechteck(0, 0, 64, 13, SAAL)
    for x in (3, 18, 44, 59):                           # goldene Säulen
        b.rechteck(x, 0, 2, 13, GOLD)
        b.rechteck(x, 0, 1, 13, GOLD_H)
    for x in range(64):                                 # die Tanzfläche leuchtet im Wechsel
        c = FELDER[(x // 6 + f // 12) % 4]
        b.rechteck(x, 13, 1, 3, c)
    b.rechteck(31, 0, 2, 1, GOLD)                       # der Kronleuchter
    b.rechteck(26, 1, 12, 1, GOLD)
    for k, x in enumerate((26, 29, 34, 37)):
        b.rechteck(x, 2, 1, 1, GOLD_H if (f // 6 + k) % 3 else (255, 200, 90))
    b.rechteck(30, 2, 4, 1, GOLD)


def extra(bild, f, leer):
    if f < DRIN or f >= RAUS:                           # draußen
        nachher = f >= RAUS
        offen = weich(f, TUER_AUF, TUER_AUF + 6) if f < DRIN else 1 - weich(f, DRAUSSEN + 12, DRAUSSEN + 16)
        winkt = TUER_AUF <= f < HIN + 6
        hx = schnecke(bild, f, SX, 13, offen, winkt, takt=f > DRAUSSEN + 18, froh=nachher)
        if f < HIN:
            maus(bild, 54, 13 - (huepft(f, 2, 7) if TUER_AUF + 4 < f else 0), f, links=True)
            if TUER_AUF <= f < TUER_AUF + 14:
                ausruf(bild, 54, 2)
        elif f < REIN:
            p = weich(f, HIN, REIN)
            maus(bild, 54 - (54 - hx - 1) * p, 13 - round(1 * p) - (f // 4) % 2, f, links=True)
        elif nachher:
            p = weich(f, RAUS + 2, DRAUSSEN + 8)
            maus(bild, hx + 1 + (52 - hx) * p, 12 + round(p) - (huepft(f, 2, 7) if f > DRAUSSEN + 18 else 0), f, links=f > DRAUSSEN + 8)
            if f > DRAUSSEN + 18:
                for k in range(2):
                    u = (f + 16 * k) % 32
                    if u < 26:
                        note(bild, 36 + 5 * k + (u // 6) % 2, 5 - u // 6, ((255, 235, 120), (130, 230, 255))[k])
                herzen(bild, f, DRAUSSEN + 24, ((58, 5),))
        if REIN <= f < DRIN:                            # der Blick taucht ins Türchen ein
            r = 40 * weich(f, REIN, DRIN)
            for y in range(16):
                for x in range(64):
                    if math.hypot(x - hx - 1, (y - 10) * 1.6) < r:
                        bild.setze(x, y, LICHT)
    else:
        saal(bild, f)
        baer(bild, 11 + round(1.5 * math.sin(f * 0.15)), 12 - huepft(f, 2, 9), f, froh=True)
        katersitzt(bild, 52 + round(1.5 * math.sin(f * 0.15 + 2)), 12 - (huepft(f + 4, 1, 9)), f, augen="zu" if (f // 9) % 2 else "auf")
        hase(bild, 24 + round(math.sin(f * 0.12)), 12 - huepft(f + 3, 2, 8), f, froh=True)
        pinguin(bild, 41.5 - round(math.sin(f * 0.12)), 12 - huepft(f + 7, 2, 8), f, links=True, froh=True)
        # die Maus kommt herein, staunt und tanzt mitten unter ihnen
        staunt = f < DRIN + 26
        maus(bild, 33, 12 - (0 if staunt else huepft(f, 3, 7)), f, links=not staunt and (f // 16) % 2 == 1)
        if staunt and f > DRIN + 6:
            ausruf(bild, 33, 3)
        if f < DRIN + 8:                                # aus dem Licht heraus
            p = (f - DRIN) / 8
            bild.px = [[mischen(LICHT, c, p) for c in z] for z in bild.px]
        if f >= RAUS - 8:
            p = (RAUS - f) / 8
            bild.px = [[mischen(LICHT, c, p) for c in z] for z in bild.px]


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
