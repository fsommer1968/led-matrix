"""Der große Bär kneift die Augen zusammen, denn dort drüben sieht er nur bunte verschwommene Klötze. Da hüpft die große 8 vom Türchen, kippt um und setzt sich ihm auf die Nase, und auf einmal ist sie eine Brille. Nun ist alles scharf, und drüben steht die Maus mit dem leuchtenden Christbaum und winkt."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import scheibe, weich
from _figurinen import bogen, zittern
from _form import oval
from _gestalten import huepft, maus
from _raritaeten import ring
from _raffen import gerafft
from _schatulle import DUNKEL, GELB, sparblende, tafel, verschwommen
from _setzkasten import herzchen, nacht
from _spielkiste import baeumchen
from _stell import zu

NAME = "achterbrille"
TITEL = "Die Acht auf der Nase"
MODELL = "Opus 5.6"

STERNE = ((18, 1),)
FELL, HELL = (206, 126, 62), (246, 210, 160)
BX = 30                                                 # Mitte des Bärenkopfs
AB, UNTEN, SPRUNG, SITZT, SCHARF, ENDE = 58, 76, 79, 100, 116, 236


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def acht(b, x, y, winkel):
    """Die 8 aus zwei Ringen um die Mitte (x, y); winkel 0 = aufrecht, 90 Grad = liegende Brille."""
    dx, dy = 3 * math.sin(winkel), 3 * math.cos(winkel)
    for s in (-1, 1):
        ring(b, round(x + s * dx), round(y + s * dy), 3, 3, GELB["y"])


def kopf(b, f):
    brille = f >= SITZT
    froh = f >= SCHARF + 14
    for s in (-1, 1):
        scheibe(b, BX + s * 8, 3, 2.7, FELL)
        scheibe(b, BX + s * 8, 3, 1.2, (240, 150, 140))
    oval(b, BX, 8.5, 10, 7, FELL)
    oval(b, BX, 12, 4.6, 2.8, HELL)
    for s in (-1, 1):
        ex = BX + 3 * s
        if brille:                                      # helle Gläser, große Augen schauen nach rechts
            scheibe(b, ex, 6, 2.6, (226, 244, 255) if f >= SITZT + 5 else (228, 190, 150))
            if zu(f, 50, 40) or froh and (f // 14) % 4 == 3:
                b.rechteck(ex - 1, 6, 3, 1, DUNKEL)
            else:
                b.rechteck(ex + (0 if f < SCHARF - 4 else 1) - 1, 5, 2, 3, DUNKEL)
        else:                                           # zusammengekniffen, mit einer Falte darüber
            b.rechteck(ex - 1, 6, 3, 1, DUNKEL)
            b.setze(ex + 2 * s, 5, DUNKEL)
            b.setze(ex - s, 4, (150, 84, 40))
            b.setze(ex, 4, (150, 84, 40))
    b.rechteck(BX - 1, 10, 3, 2, DUNKEL)
    if froh:
        b.rechteck(BX - 2, 13, 5, 1, DUNKEL)
        b.setze(BX - 3, 12, DUNKEL)
        b.setze(BX + 3, 12, DUNKEL)
    else:
        b.rechteck(BX - 1, 13, 3, 1, DUNKEL)


def extra(bild, f, leer):
    froh = f >= SCHARF + 14
    # drüben: erst nur Klötze, dann gestochen scharf
    baeumchen(bild, 57, 13, f if f >= SCHARF else 0, licht=True)
    hop = huepft(f, 2, 9) if froh else 0
    maus(bild, 47, 13 - hop, f if f >= SCHARF else 0, schal=(255, 90, 160), links=True)
    if f < SCHARF + 12:
        verschwommen(bild, 43, 63, 1, 13, 5 if f < SCHARF else 3 if f < SCHARF + 6 else 2)
    tafel(bild, 1, 13, -1, 14)
    kopf(bild, f)
    # die 8: wackelt, springt herunter, kippt um und hüpft als Brille auf die Nase
    if f < AB:
        acht(bild, 7 + (zittern(f) if f >= AB - 14 else 0), 7, 0)
    elif f < SPRUNG:
        p = (f - AB) / (UNTEN - AB)
        x, y = bogen(p, 7, 7, 13, 10, 0.6)
        acht(bild, x, y, min(1, p) * math.pi / 2)
    else:
        p = weich(f, SPRUNG, SITZT)
        x, y = 13 + (BX - 13) * p, 10 - 4 * p - 5 * math.sin(math.pi * p)
        acht(bild, x, max(3, y), math.pi / 2)
    if 12 <= f < AB - 6:
        frage(bild, 43, 0)
    if f >= SCHARF + 24:
        herzchen(bild, 45, 1 + (f // 10) % 2)


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200))
