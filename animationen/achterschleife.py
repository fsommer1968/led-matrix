"""Das große Paket hat keine Schleife und sieht ganz langweilig aus. Da hüpft die große 8 vom Türchen, legt sich quer oben darauf, wird rot und ist die schönste Schleife. Doch auf einmal hebt sich der Deckel, und darunter schaut der Kater heraus und trägt die Schleife auf dem Kopf."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen, zittern
from _gestalten import huepft, maus
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _raritaeten import katzengesicht
from _schatulle import tafel
from _setzkasten import herzchen
from _stell import mischen, zimmer
from _wunderkammer import ACHT
from _zauberkiste import bausch

NAME = "achterschleife"
TITEL = "Die Acht wird eine Schleife"
MODELL = "Opus 5.6"

WAND = (34, 40, 112)
GELB, ROT, GRUEN, GRUEN_D, GRUEN_H = (255, 214, 60), (240, 46, 66), (30, 176, 110), (16, 120, 90), (90, 226, 150)
PX = 46                                                 # Mitte des Pakets
WACKELT, SPRUNG, LANDET, ROTWERDEN, BAND, RUCK, HEBT, WEG, DA, ENDE = 34, 46, 68, 76, 92, 128, 146, 162, 176, 252


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 116, 70), (120, 70, 56))


def paket(b, deckel, dx, band):
    """Karton mit Punkten, 17 breit; deckel = Zeilen, um die der Deckel angehoben ist, dx = nach unten gerutscht; band = so viele Zeilen fällt das Band herab."""
    b.rechteck(PX - 8, 10, 17, 4, GRUEN)
    b.rechteck(PX - 8, 10, 17, 1, GRUEN_D)
    for k, x in enumerate(range(PX - 7, PX + 9, 2)):
        b.setze(x, 11 + 2 * (k % 2), (170, 250, 190))
    if band:
        b.rechteck(PX - 1, 10, 3, min(4, max(0, band - 2)), ROT)
    if deckel is not None:
        y = 8 - deckel
        b.rechteck(PX - 9, y, 19, 2, GRUEN_H)
        if band:
            b.rechteck(PX - 1, y, 3, min(2, band), ROT)


def extra(bild, f, leer):
    tafel(bild, 1, 13, 0, 13)
    ruckt = zittern(f) if RUCK <= f < RUCK + 10 or HEBT - 8 <= f < HEBT else 0
    band = round(7 * weich(f, BAND, BAND + 14))
    auf = 2 if f >= HEBT else 0
    p = weich(f, WEG, WEG + 12)
    froh = f >= DA + 14
    if WEG <= f < WEG + 12:                             # der Deckel rutscht nach hinten hinunter
        bild.rechteck(PX - 9, 6 + round(6 * p), 19, 2, GRUEN_H)
    if f >= HEBT:                                       # im Karton steckt der Kater
        kopf = 10 if f >= DA else 11 - round(weich(f, WEG, DA))
        if f < WEG:
            bild.rechteck(PX - 8, 8, 17, 2, (24, 16, 48))
            offen = f >= HEBT + 5
            for s in (-3, 2):
                if offen:
                    bild.rechteck(PX + s, 8, 2, 2, (130, 255, 130))
                    bild.rechteck(PX + s, 8, 1, 2, (20, 12, 36))
        else:
            katzengesicht(bild, PX + 0.5, kopf + (1 if froh and (f // 9) % 2 else 0), augen="zu" if froh and (f // 14) % 3 == 2 else "auf", maul="auf" if froh else "zu")
    paket(bild, None if f >= WEG else auf + (1 if ruckt else 0), 0, 0 if f >= WEG else band)
    # die Acht
    if f < SPRUNG:
        bild.figur(4 + (zittern(f) if f >= WACKELT else 0), 2, ACHT, {"y": GELB})
    elif f < LANDET:
        q = (f - SPRUNG) / (LANDET - SPRUNG)
        x, y = bogen(q, 7, 6.5, PX, 4, 1.4)
        dreh(bild, round(x), min(9.5, max(4 if q > 0.3 else 4.5, round(y) + 0.5)), ACHT, {"y": GELB}, math.pi / 2 * min(1, q * 2))
    elif f < BAND:                                      # quer auf dem Deckel wird sie rot
        c = mischen(GELB, ROT, round(weich(f, ROTWERDEN, ROTWERDEN + 12) * 4) / 4)
        dreh(bild, PX + 0.5, 4, ACHT, {"y": c}, math.pi / 2)
    elif f < WEG:
        bausch(bild, PX, 7 - auf - (1 if ruckt else 0))
    else:
        kopf = 10 if f >= DA else 11 - round(weich(f, WEG, DA))
        bausch(bild, PX, kopf - 6 + (1 if froh and (f // 9) % 2 else 0))
    # die Maus steht ratlos vor dem Paket, freut sich und erschrickt
    x = wegpunkt(f, ((0, 29), (HEBT, 29), (HEBT + 10, 20), (DA + 12, 20), (DA + 26, 29)))
    hop = 2 if HEBT <= f < HEBT + 6 else huepft(f, 2, 9) if BAND <= f < RUCK - 6 or f >= DA + 28 else 0
    maus(bild, x, 13 - hop, f, schal=(255, 190, 60), links=SPRUNG - 14 <= f < SPRUNG)
    if RUCK <= f < RUCK + 14 or HEBT <= f < HEBT + 18:
        ausruf(bild, 28 if f < HEBT else 20, 1)
    if f >= DA + 30:
        herzchen(bild, 30, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
