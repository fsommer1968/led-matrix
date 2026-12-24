"""Der kleine Bär ist müde und setzt sich in den Schnee, doch der ist viel zu kalt, und er springt gleich wieder auf. Da zieht die Maus die große 4 vom Türchen, sie purzelt herunter, steht auf dem Kopf und ist ein Stuhl, und der Bär sitzt endlich im Trockenen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen, zittern
from _gestalten import huepft, maus
from _krimskrams import GELB, baersitzt, dreh, schneestaub
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import herzchen, nacht, tuerchen
from _stell import mischen

NAME = "vierstuhl"
TITEL = "Die Vier zum Sitzen"
MODELL = "Opus 5.6"

VIER = ["yy.....yy."] * 5 + ["yyyyyyyyyy"] * 2 + [".......yy."] * 4
STERNE = ((34, 1), (45, 4), (57, 1), (62, 6))
VX, VY = 12.5, 7                                        # hier hängt die Vier auf dem Türchen
SX, SY = 38.5, 8                                        # hier steht sie auf dem Kopf
DA, SITZT, KALT, HOCH, IDEE, LAUF, HAENGT, LOS, STEHT, KOMMT, SPRUNG, OBEN, ENDE = 20, 28, 40, 60, 74, 80, 98, 116, 138, 152, 170, 182, 254


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    tuerchen(bild, 3, 22)
    if f >= LOS:                                        # leerer Abdruck auf der Tür
        dreh(bild, VX, VY, [z.replace("y", "d") for z in VIER], GELB, 0)
    if f < LOS:
        dreh(bild, VX, VY + (zittern(f) if f >= HAENGT + 4 else 0), VIER, GELB, 0)
    else:                                               # im Bogen herunter und dabei halb herum
        p = min(1, max(0, (f - LOS - 5) / (STEHT - LOS - 5)))
        x, y = bogen(p, VX, VY, SX, SY, 1.2)
        w = round(p * 12) / 12 * math.pi
        dreh(bild, x if p < 1 else SX, y if p < 1 else SY, VIER, GELB, w)
        schneestaub(bild, SX, 13, f - STEHT, 5, dauer=8)
    # der kleine Bär
    froh = f >= OBEN + 6
    if f < DA:
        baerchen(bild, 72 - 19 * weich(f, 0, DA), 13, f, geht=True)
    elif f < SITZT:
        baerchen(bild, 53, 13, f)
    elif f < HOCH:                                      # der Schnee ist kalt: er bibbert und wird blau
        kalt = f >= KALT
        blau = round(min(1, max(0, (f - KALT) / 10)) * 4) / 4
        baersitzt(bild, 53 + (zittern(f) if kalt else 0), 13, f, bang=kalt, farben={"b": mischen((190, 114, 54), (120, 130, 210), blau), "o": mischen((235, 180, 115), (190, 210, 255), blau)})
        if kalt:
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(53 + s * (6 + (k + f // 3) % 2), 8 + k, (150, 220, 255))
    elif f < SPRUNG:
        x = 53 - 2 * weich(f, KOMMT, SPRUNG - 6)
        y = 13 - (round(4 * math.sin((f - HOCH) / 10 * math.pi)) if f < HOCH + 10 else 0)
        baerchen(bild, x, y, f, staunt=f < HOCH + 10 or LOS <= f < STEHT + 8, geht=KOMMT < f < SPRUNG - 6)
    elif f < OBEN:
        x, y = bogen((f - SPRUNG) / (OBEN - SPRUNG), 51, 13, 40, 7, 2)
        baerchen(bild, x, max(7, y), f)
    else:
        baersitzt(bild, 40, 6, f, froh=froh, fuss=1)
    # die Maus zieht an der Vier
    mfroh = f >= OBEN + 6
    if f < LAUF:
        maus(bild, 30, 13, f, schal=(90, 200, 255))
    elif f < LAUF + 10:
        maus(bild, 30 - 7 * weich(f, LAUF, LAUF + 10), 13, f, links=True, schal=(90, 200, 255))
    elif f < HAENGT:
        x, y = bogen((f - LAUF - 10) / (HAENGT - LAUF - 10), 23, 13, 20, 7, 1)
        maus(bild, x, y, f, links=True, schal=(90, 200, 255))
    elif f < LOS:                                       # sie steht auf dem Querstrich und zerrt am rechten Balken
        maus(bild, 20 + zittern(f), 7, f, links=True, schal=(90, 200, 255))
    elif f < LOS + 8:                                   # sie plumpst unter der Vier herunter
        maus(bild, 20 - 4 * (f - LOS) / 8, 7 + 6 * ((f - LOS) / 8) ** 2, f, schal=(90, 200, 255))
    else:
        x = 16 + 11 * weich(f, STEHT + 4, KOMMT + 6)
        maus(bild, x, 13 - (huepft(f, 2, 10) if mfroh else 0), f, zu_=mfroh and (f // 10) % 2 == 0, schal=(90, 200, 255))
    if HOCH <= f < HOCH + 12:
        ausruf(bild, 60, 2)
    if IDEE <= f < LAUF:
        ausruf(bild, 30, 3)
    if f >= OBEN + 12:
        herzchen(bild, 51, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
