"""Auf der Tafel steht die 10, da springt die 1 herunter, die 0 hüpft über sie und kreist um ihren Bauch wie ein Reifen. Die Maus klatscht, und die 1 wackelt mit den Hüften, schneller und schneller. Als sie wieder auf die Tafel springen, stehen sie verkehrt herum, und es ist eine 01. Die Maus schaut verdutzt, da lachen die beiden, tauschen schnell die Plätze, und das Feuerwerk geht los."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import bogen, zittern
from _gestalten import huepft, maus
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _schatulle import tafel
from _setzkasten import feuerblume, nacht
from _stoeberkiste import EINS, NULL

NAME = "hulazehn"
TITEL = "Die Zehn tanzt Hula"
MODELL = "Opus 5.6"

STERNE = ((3, 2), (31, 1))
EIN, NUL = {"y": (255, 214, 60)}, {"y": (90, 220, 255)}
AX, BX, CX = 42, 52, 20                                 # Plätze auf der Tafel (linke Spalten), Mitte der Tanzfläche
AB1, DA1, AB0, DA0, SCHNELL, HOCH, HEIM1, DA1B, RUNTER, DA, TAUSCH, KNALL, ENDE = 34, 50, 60, 82, 112, 142, 152, 168, 170, 184, 212, 234, 290


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def eins(b, x, y, huefte):
    """Die 1 mit der linken Spalte x; huefte schiebt die mittleren Zeilen zur Seite."""
    for r, z in enumerate(EINS):
        d = round(huefte * math.sin(math.pi * min(1, max(0, (r - 1) / 8)))) if huefte else 0
        b.figur(round(x) + d, round(y) - 9 + r, [z], EIN)


def reifen(b, w, y, hinten_, schraeg, rx=9):
    """Der Reifen um den Bauch: hintere oder vordere Hälfte; ein heller Fleck läuft im Kreis."""
    for k in range(60):
        a = 2 * math.pi * k / 60
        if (math.sin(a) < -0.05) != hinten_:
            continue
        x, yy = CX + rx * math.cos(a), y + 2.6 * math.sin(a) + 0.7 * schraeg * math.cos(a)
        hell = math.cos(a - w) > 0.86
        b.setze(x, yy, (255, 255, 255) if hell else NUL["y"] if not hinten_ else (50, 140, 210))


def extra(bild, f, leer):
    tafel(bild, 40, 60, 0, 13, (206, 36, 62))
    # Hüfte und Reifen
    w = (f - DA0) * 0.24 + max(0, f - SCHNELL) * 0.14
    tanzt = DA0 <= f < HOCH
    huefte = 1.4 * math.cos(w) if tanzt else 0
    # die 0: Tafel, Sprung, wird zum Reifen, zurück auf den linken Platz
    if f < AB0:
        bild.figur(BX + (zittern(f) if f >= AB0 - 8 else 0), 3, NULL, NUL)
    elif f < DA0:
        p = (f - AB0) / (DA0 - AB0)
        if p < 0.6:                                     # im Flug kippt sie um
            q = p / 0.6
            x, y = BX + 3 + (CX - BX - 3) * q, 7.5 - 6.5 * q
            ry = 4.5 - 2.3 * q
            for k in range(48):
                a = 2 * math.pi * k / 48
                bild.rechteck(round(x + (3 + 6 * q) * math.cos(a)), max(0, round(y + ry * math.sin(a))), 1, 1, NUL["y"])
        else:
            q = (p - 0.6) / 0.4
            reifen(bild, 0, 1 + 7.5 * q, True, 0)
    elif tanzt:
        reifen(bild, w, 8.5 + 0.6 * math.sin(w), True, 0.7 * math.sin(w))
    # die 1: Tafel, Tanzfläche, zurück auf den rechten Platz
    if f < AB1:
        eins(bild, AX + (zittern(f) if f >= AB1 - 10 else 0), 12, 0)
    elif f < DA1:
        x, y = bogen((f - AB1) / (DA1 - AB1), AX, 12, CX - 3, 13, 0.6)
        eins(bild, x, max(9, y), 0)
    elif f < HEIM1:
        eins(bild, CX - 3, 13, huefte)
    elif f < DA1B:
        x, y = bogen((f - HEIM1) / (DA1B - HEIM1), CX - 3, 13, BX + 1, 12, 0.6)
        eins(bild, x, max(9, y), 0)
    else:                                               # beim Tauschen rutscht die 1 unten durch
        q = weich(f, TAUSCH, KNALL - 4)
        eins(bild, BX + 1 + (AX - BX - 1) * q + (zittern(f) if TAUSCH - 10 <= f < TAUSCH else 0), 12 + round(1.6 * math.sin(math.pi * q)), 0)
    schneestaub(bild, CX, 13, f - DA1, 4)
    # die vordere Hälfte des Reifens liegt vor der 1
    if AB0 <= f < DA0 and (f - AB0) / (DA0 - AB0) >= 0.6:
        reifen(bild, 0, 1 + 7.5 * ((f - AB0) / (DA0 - AB0) - 0.6) / 0.4, False, 0)
    elif tanzt:
        reifen(bild, w, 8.5 + 0.6 * math.sin(w), False, 0.7 * math.sin(w))
    if HOCH <= f < HOCH + 12:                           # sie wirbelt nach oben davon
        for k in range(48):
            a = 2 * math.pi * k / 48
            bild.setze(CX + 9 * math.cos(a), 8.5 - 1.1 * (f - HOCH) + 2.6 * math.sin(a), NUL["y"])
    elif RUNTER <= f:                                   # und fällt auf den linken Platz
        p = min(1, (f - RUNTER) / 9)
        y = 3 - 14 * (1 - p * p) - (round(1.4 * math.sin(math.pi * (f - RUNTER - 9) / 5)) if RUNTER + 9 <= f < DA else 0)
        q = weich(f, TAUSCH, KNALL - 4)                 # und hüpft beim Tauschen oben herum
        bild.figur(round(AX + (BX - AX) * q) + (zittern(f) if TAUSCH - 10 <= f < TAUSCH else 0), round(y) - round(7 * math.sin(math.pi * q)), NULL, NUL)
    # Feuerwerk
    for k, (t, x, y, c) in enumerate(((0, 7, 5, (255, 90, 170)), (10, 23, 4, (255, 214, 60)), (26, 13, 5, (120, 240, 120)), (36, 24, 5, (90, 220, 255)), (48, 6, 4, (255, 160, 50)))):
        feuerblume(bild, f - KNALL - t, x, y, c, 4, 30)
    # die Maus klatscht im Takt
    froh = f >= KNALL
    if not froh:
        hop = huepft(f, 2, 9) if tanzt else 0
        maus(bild, wegpunkt(f, ((DA1B, 5), (DA + 4, 34))), 13 - hop, f, schal=(255, 110, 170))
        if DA + 8 <= f < TAUSCH:
            frage(bild, 33, 2)
    else:
        maus(bild, 34, 13 - (huepft(f, 1, 9) if froh else 0), f, schal=(255, 110, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
