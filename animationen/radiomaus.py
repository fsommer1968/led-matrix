"""Kurz vor Mitternacht verstummt das große alte Radio, der Bär dreht und klopft vergeblich, da macht er vorsichtig die Klappe auf, und darin sitzen drei winzige Mäuse mit ihren Instrumenten und haben Hunger. Er schenkt ihnen ein Stück Käse, sie spielen wieder, und der Bär tanzt mit."""
import math

from szene import szene
from _beiwerk import baer, frage, herz
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal, strich
from _raffen import gerafft
from _requisiten import KAESE, KAESEF
from _stell import zimmer
from _truhe import mausvorn

NAME = "radiomaus"
TITEL = "Wer spielt da im Radio?"
MODELL = "Opus 5.6"

WAND = (30, 48, 116)
HOLZ, HOLZ_H, HOLZ_D, STOFF, STOFF_D = (206, 118, 66), (240, 160, 96), (140, 76, 60), (240, 206, 140), (206, 160, 100)
RX, RB = 22, 37                                         # linke Spalte und Breite des Radios
STUMM, DREHT, KLOPFT, OEFFNET, OFFEN, HUNGER, HOLT, GIBT, FRISST, SPIELT, ENDE = 48, 58, 78, 98, 108, 116, 128, 146, 154, 178, 254
MAEUSE = (28, 35, 42)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 100, 80), (100, 56, 60), 14)
    for b in (bild, leer):
        b.rechteck(RX, 2, RB, 11, HOLZ)
        b.rechteck(RX + 1, 1, RB - 2, 1, HOLZ_H)
        b.rechteck(RX, 12, RB, 1, HOLZ_D)
        b.rechteck(RX + 2, 13, 3, 1, HOLZ_D)
        b.rechteck(RX + RB - 5, 13, 3, 1, HOLZ_D)


def an(f):
    return f < STUMM or f >= SPIELT


def note_(b, u, x0, y0, s, c):
    """Eine Note schwebt aus dem Radio nach links oder rechts davon."""
    x, y = round(x0 + s * u * 0.45), round(y0 - u * 0.16 + 1.2 * math.sin(u * 0.3))
    b.rechteck(x + 1, y, 1, 4, c)
    b.setze(x + 2, y, c)
    b.setze(x, y + 3, c)


def extra(bild, f, leer):
    laeuft = an(f)
    # Skala und Knöpfe
    ex = RX + 26
    bild.rechteck(ex, 3, 9, 4, (255, 235, 150) if laeuft else (90, 84, 110))
    zeiger = ex + 2 + (round(2.5 + 2.5 * math.sin(f * 0.35)) if DREHT <= f < KLOPFT else 3)
    bild.rechteck(zeiger, 3, 1, 4, (230, 50, 60))
    for k, x in enumerate((ex + 1, ex + 6)):
        bild.rechteck(x, 9, 2, 2, (255, 245, 220))
        d = (f // 3) % 2 if DREHT <= f < KLOPFT and k == 0 else 0
        bild.setze(x + d, 9, (150, 90, 90))
    # der Lautsprecher: Stoff oder offene Klappe
    if f < OEFFNET:
        for x in range(RX + 2, RX + 24):
            bild.rechteck(x, 3, 1, 9, STOFF if x % 3 else STOFF_D)
    else:
        q = weich(f, OEFFNET, OFFEN)
        bild.rechteck(RX + 2, 3, 22, 9, (255, 196, 110))
        bild.rechteck(RX + 2, 11, 22, 1, (196, 120, 80))
        satt = f >= FRISST + 6
        for k, x in enumerate(MAEUSE):
            spielt = f >= SPIELT
            h = huepft(f + 5 * k, 1, 7) if spielt or FRISST <= f < SPIELT else 0
            mausvorn(bild, x, 8 - h, f, versatz=8 * k, froh=satt, schreck=OFFEN - 6 < f < HUNGER)
            # die Instrumente: Trommel, Geige, Trompete
            if k == 0:
                bild.rechteck(x - 2, 9, 4, 2, (240, 60, 80))
                bild.rechteck(x - 2, 9, 4, 1, (255, 255, 255))
                if spielt and (f // 4) % 2:
                    bild.setze(x - 2, 8, (255, 240, 200))
                    bild.setze(x + 1, 7, (255, 240, 200))
            elif k == 1:
                bild.rechteck(x - 2, 9, 5, 2, (200, 70, 40))
                bild.setze(x, 9, (240, 160, 80))
                s = (f // 4) % 3 - 1 if spielt else 0
                strich(bild, [(x - 2 + s, 11), (x + 2 + s, 9)], (255, 255, 255))
            else:
                if spielt:                              # sie bläst nach rechts
                    bild.rechteck(x, 7 - h, 3, 1, (255, 225, 60))
                    bild.rechteck(x + 3, 6 - h, 1, 3, (255, 225, 60))
                bild.rechteck(x - 1, 9, 3, 2, (120, 170, 255))
        br = round(22 * (1 - q))                        # die Klappe geht zur Seite auf
        if br > 1:
            for x in range(RX + 2, RX + 2 + br):
                bild.rechteck(x, 3, 1, 9, STOFF if x % 3 else STOFF_D)
        # sie haben Hunger: Denkblase mit Käse
        if HUNGER <= f < GIBT + 4:
            bild.rechteck(48, 1, 12, 7, (250, 250, 255))
            bild.rechteck(47, 2, 14, 5, (250, 250, 255))
            bild.setze(46, 8, (250, 250, 255))
            mal(bild, 54, 6, KAESE, KAESEF)
        # der Käse wird kleiner
        if FRISST <= f < SPIELT - 4:
            n = max(0, 5 - (f - FRISST) // 5)
            if n:
                mal(bild, 38, 11, [r[:n + 1] for r in KAESE[5 - n:]], KAESEF)
    # der Bär
    bx, y = 11, 13
    tanzt = f < STUMM - 2 or f >= SPIELT + 2
    if tanzt:
        bx += round(2 * math.sin(f * 0.18))
        y -= huepft(f, 2, 9)
    elif DREHT <= f < OEFFNET + 4:
        bx = 14
    elif HOLT <= f < GIBT:                              # er holt den Käse
        bx = 14 - 26 * weich(f, HOLT, HOLT + 7) + 26 * weich(f, HOLT + 9, GIBT)
    elif f >= OEFFNET:
        bx = 14
    rums = 0
    if KLOPFT <= f < OEFFNET:                           # er klopft aufs Dach
        rums = 1 if (f // 5) % 2 else 0
    baer(bild, bx, y, f, froh=tanzt or FRISST < f < SPIELT, schreck=OFFEN - 4 <= f < HUNGER)
    for k, (br, c) in enumerate(((1, (255, 225, 90)), (3, (255, 80, 130)), (5, (255, 80, 130)))):    # sein Partyhut
        bild.rechteck(round(bx) - br // 2 - 1, y - 12 + k, br, 1, c)
    if DREHT <= f < KLOPFT:
        frage(bild, 2, 0)
    if KLOPFT <= f < OEFFNET:
        bild.rechteck(19, rums, 5, 2, (225, 150, 80))
        bild.rechteck(18, 2 + rums, 2, 4, (190, 114, 54))
        if rums:
            for dx, dy in ((26, 0), (29, 0), (17, 0)):
                bild.setze(dx, dy, (255, 235, 120))
    if HOLT + 9 <= f < FRISST:
        q = weich(f, GIBT, FRISST)
        x, yy = bogen(q, bx + 6, 11, 38, 11, 2)
        mal(bild, x, yy, KAESE, KAESEF)
    # Noten, solange Musik läuft
    if laeuft:
        for k in range(3):
            u = (f + 16 * k) % 48
            if (f < STUMM and f >= u and u < 40) or (f >= SPIELT + u):
                note_(bild, u, 59 if k != 1 else 19, 8, 0, ((255, 235, 120), (120, 230, 255), (255, 140, 200))[k])
    if f > SPIELT + 10:
        herz(bild, 3, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
