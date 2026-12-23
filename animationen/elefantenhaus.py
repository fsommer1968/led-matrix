"""Die Maus feiert in ihrem kleinen Haus und winkt den Elefanten herein, er zwängt sich durch die Tür, und das Haus ächzt und wackelt. Da kommen unten vier dicke Füße heraus und vorn der Rüssel, und das ganze Haus spaziert mit der Maus am Fenster durch den Schnee dem Feuerwerk entgegen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _flohmarkt import strecke, tanne
from _form import strich
from _fundus import elefant
from _raffen import gerafft
from _stell import bluete
from _tiere import ELEFANTF
from _truhe import Ausschnitt, mausvorn

NAME = "elefantenhaus"
TITEL = "Der Elefant im kleinen Haus"
MODELL = "Opus 5.6"

HIMMEL = (26, 30, 104)
WAND, WAND_D, DACH, DACH_H, LICHT = (250, 190, 130), (206, 130, 100), (220, 50, 80), (255, 246, 250), (255, 226, 120)
KOMMT, TUER, DRIN, STEHT, RUESSEL, GEHT, ENDE = 14, 40, 104, 118, 124, 138, 254
HX = 30                                                 # Mitte des Hauses
BUNT = ((255, 90, 110), (255, 220, 80), (110, 230, 255), (255, 130, 220), (130, 240, 140))


def fahrt(f):
    return 0.42 * max(0, f - GEHT)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for k, x in enumerate((5, 55, 5, 57, 5)):
        bluete(bild, f, GEHT + 14 + 20 * k, x, 4, BUNT[k], HIMMEL, 4)
    strecke(bild, fahrt(f), [(o, lambda b, x: tanne(b, x, 13, (40, 130, 130))) for o in (5, 58, 80, 101)])


def haus(b, y, dx, dick, f):
    """Kleines Haus, Fußboden auf Zeile y; dick = wie weit es sich bläht."""
    x0, x1 = HX - 11 - dick + dx, HX + 11 + dick + dx
    b.rechteck(x0, y - 6, x1 - x0 + 1, 7, WAND)
    b.rechteck(x0, y, x1 - x0 + 1, 1, WAND_D)
    if f < DRIN:                                        # rechts steht die Tür offen, Licht fällt heraus
        b.rechteck(x1 - 1, y - 6, 2, 6, LICHT)
    for k in range(4):                                  # das Dach mit Schnee
        b.rechteck(x0 - 1 + 3 * k, y - 7 - k, x1 - x0 + 3 - 6 * k, 1, DACH if k < 3 else DACH_H)
        b.setze(x0 - 1 + 3 * k, y - 7 - k, DACH_H)
        b.setze(x1 + 1 - 3 * k, y - 7 - k, DACH_H)
    # das Fenster mit der Maus
    b.rechteck(HX - 4 + dx, y - 6, 9, 6, WAND_D)
    b.rechteck(HX - 3 + dx, y - 6, 7, 6, LICHT)


def extra(bild, f, leer):
    drin = weich(f, TUER, DRIN)
    drueckt = TUER + 6 <= f < DRIN
    dick = 0 if f < TUER + 20 else 1
    dx = (1 if (f // 3) % 2 else 0) if drueckt else 0
    hoch = 3 * weich(f, STEHT, STEHT + 12)
    geht = f >= GEHT
    y = 13 - round(hoch) + ((1 if (f // 6) % 2 else 0) if geht else 0)
    # der Elefant kommt von rechts und verschwindet hinter der Tür
    if f < DRIN + 2:
        ex = 78 - (78 - HX - 21) * weich(f, KOMMT, TUER) - 19 * drin
        rand = HX + 12 + dick + dx
        klein = [(0, 0), (2, 1), (3, 4)] if f < TUER else [(0, 0), (3, 1), (6, 2)]
        elefant(Ausschnitt(bild, rand, 0, 63, 15), ex, 13, f, klein, links=True, geht=f < DRIN)
    # die Beine unter dem Haus und der Rüssel aus der Wand
    if hoch > 0.5:
        for k, bx in enumerate((HX - 8, HX - 4, HX + 4, HX + 8)):
            hebt = geht and (f // 6 + k) % 2 == 0
            bild.rechteck(bx - 1, y + 1, 3, 13 - y - (1 if hebt else 0), ELEFANTF["b"])
            if not hebt:
                bild.rechteck(bx - 1, 13, 3, 1, ELEFANTF["d"])
    if f >= RUESSEL:
        p = weich(f, RUESSEL, RUESSEL + 10)
        hebt = 2.4 * math.sin(f * 0.22) if geht else 0
        ax = HX - 12 - dick
        strich(bild, [(ax, y - 3), (ax - 3 * p, y - 2), (ax - 6 * p, y - 3 - (1.5 + hebt) * p)], ELEFANTF["b"], 2)
        bild.setze(HX + 13 + dick, y - 3, ELEFANTF["b"])    # hinten wedelt das Schwänzchen
        bild.setze(HX + 14 + dick, y - 3 + (f // 5) % 2, ELEFANTF["d"])
    haus(bild, y, dx, dick, f)
    # die Maus im Fenster
    schreck = drueckt and f > TUER + 16 or STEHT <= f < GEHT
    mausvorn(bild, HX + dx, y - 1 - ((f // 8) % 2 if f < KOMMT + 20 or geht and (f // 8) % 2 else 0), f, froh=geht, schreck=schreck)
    if TUER + 22 <= f < TUER + 44:
        ausruf(bild, 6, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
