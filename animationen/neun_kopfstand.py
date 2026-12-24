"""Auf dem Türchen vergehen die Tage, 6, 7, 8, 9, und die Maus hat den Nikolaus verschlafen, und ihr Stiefel ist leer. Da stellt sie die 9 einfach auf den Kopf, und nun ist es wieder die 6, und der Nikolaus kommt verdutzt zurück und füllt den Stiefel. Kaum ist er fort, dreht sie die Zahl schnell wieder um."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import dreh, wegpunkt
from _naehkaestchen import grosses_z
from _raffen import gerafft
from _schatulle import SIEBEN, tafel
from _setzkasten import herzchen, nacht
from _spielkiste import niko
from _wunderkammer import ACHT, NEUN, SECHS

NAME = "neun_kopfstand"
TITEL = "Die Neun macht Kopfstand"
MODELL = "Opus 5.6"

STERNE = ((40, 1), (61, 3))
FB = {"y": (255, 214, 60)}
STIEFEL = ["wwww..", "wkkw..", "rrrr..", "rrrr..", "rrrrrr", "rrrrrr"]
VOLL = ["g..p..", "go.pp.", "wwww..", "wwww..", "rrrr..", "rrrr..", "rrrrrr", "rrrrrr"]
SF = {"w": (255, 255, 255), "k": (50, 14, 50), "r": (240, 44, 66), "g": (90, 226, 110), "o": (255, 170, 50), "p": (255, 120, 210)}
SX = 35                                                 # der Stiefel
GABEN = ((255, 120, 210), (90, 226, 110), (255, 200, 60))
WACH, SCHAUT, IDEE, HIN, KIPPT, SECHSE, NIKO, DA, GIBT, SATT, GEHT, WEG, ZURUECK, NEUNE, ENDE = 56, 66, 96, 104, 114, 128, 134, 160, 172, 202, 212, 236, 242, 256, 282


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def gabe(b, x, y, c):
    """Päckchen, 3×3, mit weißem Band um (x, y)."""
    b.rechteck(round(x) - 1, round(y) - 1, 3, 3, c)
    b.rechteck(round(x), round(y) - 1, 1, 3, (255, 255, 255))


def extra(bild, f, leer):
    tafel(bild, 1, 15, 0, 13)
    w = 0
    if KIPPT <= f < SECHSE:
        w = math.pi * (f - KIPPT) / (SECHSE - KIPPT)
    elif ZURUECK <= f < NEUNE:
        w = math.pi + math.pi * (f - ZURUECK) / (NEUNE - ZURUECK)
    if w:
        dreh(bild, 8, 7.5, NEUN, FB, w)
    else:
        z = SECHS if f < 14 or SECHSE <= f < ZURUECK else SIEBEN if f < 26 else ACHT if f < 38 else NEUN
        bild.figur(5, 3, z, FB)
    # der Stiefel: leer, dann voll
    voll = f >= SATT
    mal(bild, SX + 0.0, 13, VOLL if voll else STIEFEL, SF)
    # der Nikolaus kommt noch einmal, wundert sich und wirft drei Gaben hinein
    if NIKO <= f < WEG:
        x = wegpunkt(f, ((NIKO, 70), (DA, 48), (GEHT, 48), (WEG, 72)))
        s = 1 if f < GEHT else -1                       # hinter sich zieht er einen Schlitten mit drei Päckchen
        bild.rechteck(min(round(x + s * 4), round(x + s * 11)), 13, 8, 1, (230, 150, 80))
        for k, (dx, y) in enumerate(((7.5, 7), (6, 10), (9, 10))):
            if f < GIBT + 8 * k:
                gabe(bild, x + s * dx, y + 1, GABEN[k])
        niko(bild, x, 13, f, links=f < GEHT, geht=f < DA or f >= GEHT)
        if DA + 2 <= f < GIBT - 2:
            frage(bild, 47, 0)
    for k, c in enumerate(GABEN):
        p = (f - GIBT - 8 * k) / 15
        if 0 <= p < 1:                                  # vom Schlitten hoch über seinen Kopf
            x, y = bogen(p, 55, 8, SX - 1, 6, 4.8)
            gabe(bild, x, y, c)
    # die Maus schläft, erschrickt, schaut in den Stiefel und hat einen Einfall
    x = wegpunkt(f, ((SCHAUT, 25), (SCHAUT + 6, 28), (HIN - 2, 28), (KIPPT - 2, 20), (SECHSE, 20), (SECHSE + 10, 26), (WEG - 2, 26), (ZURUECK, 20), (NEUNE, 20), (NEUNE + 8, 26)))
    links = HIN - 6 <= f < SECHSE + 4 or WEG - 2 <= f < NEUNE + 2
    froh = SATT <= f < WEG - 6 or f >= NEUNE + 8
    hop = 2 if WACH <= f < WACH + 6 or KIPPT <= f < KIPPT + 7 or ZURUECK <= f < ZURUECK + 7 else huepft(f, 2, 9) if froh else 0
    maus(bild, x, 13 - hop, f, links=links, schal=(90, 210, 255), zu_=f < WACH)
    if f < WACH - 4:
        grosses_z(bild, 27 + (f % 36) // 12, 5 - (f % 36) // 12, (190, 200, 255), 1)
    if WACH <= f < SCHAUT:
        ausruf(bild, 25, 1)
    if SCHAUT + 8 <= f < IDEE - 4:                      # eine Träne
        u = (f - SCHAUT - 8) % 12
        bild.rechteck(31, min(12, 10 + u // 3), 1, 2, (120, 210, 255))
    if IDEE <= f < HIN + 2:
        ausruf(bild, 26, 1)
    if f >= SATT + 4 and f < WEG - 8 or f >= NEUNE + 8:
        herzchen(bild, 26, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
