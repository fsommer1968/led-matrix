"""Dem Christbaum fehlt der Stern, die Maus nimmt Anlauf mit einer langen Zuckerstange und will hinaufspringen, doch mitten in der Luft bleibt der Stab stehen, und sie rutscht daran wieder hinunter. Beim zweiten Mal fliegt sie hoch über die Spitze, steckt den Stern darauf und landet weich auf dem schlafenden Kater."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _form import glanz
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer
from _truhe import baumlicht
from _zutaten import schlafkater, zett

NAME = "stabsprung"
TITEL = "Stabhochsprung mit der Zuckerstange"
MODELL = "Opus 5.6"

WAND = (66, 36, 112)
BAUM, FUSS, KATER = 42, 30, 56                          # Christbaum, Einstich des Stabs, Schlafplatz
LANG, GRIFF = 12, 9
LAUF1, STICH1, STEHT1, RUTSCHT, UNTEN, ZURUECK, LAUF2, STICH2, LOS, LANDET, ENDE = 12, 36, 50, 62, 80, 92, 114, 134, 146, 168, 250


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(4, 1, 11, 7, (120, 84, 60))
        b.rechteck(5, 2, 9, 5, (10, 20, 78))
        b.rechteck(9, 2, 1, 5, (120, 84, 60))
        b.setze(7, 3, (200, 206, 245))
        b.setze(12, 5, (200, 206, 245))


def stab(b, fx, fy, w):
    """Zuckerstange vom Fußpunkt (fx, fy) mit dem Winkel w (0 = waagrecht nach links, 90° = senkrecht)."""
    for k in range(LANG + 1):
        b.setze(fx - k * math.cos(w), fy - k * math.sin(w), (255, 60, 80) if (k // 2) % 2 else (255, 255, 255))


def sternchen(b, x, y, f=0):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(round(x) + dx, round(y) + dy, (255, 225, 70))
    b.setze(round(x), round(y), (255, 255, 220))


def extra(bild, f, leer):
    fertig = f >= LOS + 9
    baumlicht(bild, BAUM, 4, 12, f, an=fertig, voll=fertig)
    wach = f >= LANDET
    druck = 1 if LANDET <= f < LANDET + 6 else 0
    schlafkater(bild, KATER, 13 + druck, f, farben={"k": (60, 240, 110)} if wach else None)
    if not wach:
        zett(bild, f, 57, 3)
    if fertig:
        sternchen(bild, BAUM, 3)
        glanz(bild, f, BAUM - 6, 4)
        glanz(bild, f + 9, BAUM + 6, 6)
    x, y, links, winkel, fx, fy = 5, 13, False, None, FUSS, 13
    if f < STICH1 or ZURUECK <= f < STICH2:             # tragen: der Stab ragt schräg nach vorn
        if f < STICH1:
            x = 5 + 16 * weich(f, LAUF1, STICH1) ** 1.2
        elif f < LAUF2:
            x, links = 26 - 21 * weich(f, ZURUECK, LAUF2 - 8), f < LAUF2 - 8
        else:
            x = 5 + 16 * ((f - LAUF2) / (STICH2 - LAUF2)) ** 1.3
        if links:
            fx, fy, winkel = x - 6, 9, math.pi
            for k in range(LANG + 1):
                bild.setze(round(x) - 6 + k, 11, (255, 60, 80) if (k // 2) % 2 else (255, 255, 255))
            winkel = None
        else:
            fx, fy, winkel = x + 9, 11, 0
    elif f < STEHT1:
        winkel = math.radians(18 + 72 * weich(f, STICH1, STEHT1))
    elif f < UNTEN:
        winkel = math.radians(90 + (3 * math.sin(f * 0.9) if f < RUTSCHT else 0))
    elif f < ZURUECK:
        winkel = math.radians(90 - 90 * weich(f, UNTEN, ZURUECK))
        fx, fy = FUSS + 4 * weich(f, UNTEN, ZURUECK), 13 - 2 * weich(f, UNTEN, ZURUECK)
    elif f < LOS + 14:
        winkel = math.radians(18 + 80 * weich(f, STICH2, LOS) - 98 * weich(f, LOS + 2, LOS + 14))
    else:
        winkel = 0
    if winkel is not None:
        stab(bild, fx, fy, winkel)
    if STICH1 <= f < RUTSCHT or STICH2 <= f < LOS:      # sie hängt am Stab
        x, y = fx - GRIFF * math.cos(winkel) - 1, 13 - GRIFF * math.sin(winkel) + 2
    elif RUTSCHT <= f < UNTEN:
        x, y = FUSS - 1, 6 + 7 * weich(f, RUTSCHT, UNTEN)
    elif UNTEN <= f < ZURUECK:
        x = FUSS - 1 - 3 * weich(f, UNTEN, ZURUECK)
    elif LOS <= f < LANDET:
        p = (f - LOS) / (LANDET - LOS)
        x = FUSS + 1 + (KATER - FUSS - 1) * p
        y = 5 if p < 0.5 else 5 + 4 * ((p - 0.5) / 0.5) ** 2
    elif f >= LANDET:
        x, y = KATER, 8 + druck - (round(3 * math.sin((f - LANDET - 6) / 10 * math.pi)) if LANDET + 6 <= f < LANDET + 16 else 0)
        if f > LANDET + 30:
            y -= huepft(f, 1, 9)
        links = True
    maus(bild, x, round(y), f, links)
    if not fertig:                                      # den Stern trägt sie auf dem Kopf
        sternchen(bild, x + (1 if not links else -1), max(1, round(y) - 6))
    if STEHT1 <= f < RUTSCHT:
        ausruf(bild, 20, 1)
    if LANDET + 6 <= f < LANDET + 22:
        ausruf(bild, 48, 1)
    if f > LANDET + 34:
        herz(bild, 49, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
