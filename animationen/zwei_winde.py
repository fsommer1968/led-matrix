"""Links pustet eine dicke Wolke, und die Maus mit dem langen Schal fliegt nach rechts, da pustet dort die andere, und sie fliegt zurück, immer hin und her. Dann blasen beide zugleich mit vollen Backen, und die Maus saust hoch hinauf bis zum Mond. Erschrocken hören sie auf, und sie landet weich im Schnee, und die drei lachen."""
import math

from szene import szene
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import mond
from _schwenk import Blick, flaeche
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _wunderkammer import pustewolke

NAME = "zwei_winde"
TITEL = "Zwei Wolken pusten"
MODELL = "Opus 5.6"

HIMMEL = (36, 84, 190)
LX, RX, WY = 8, 55, 6                                   # die beiden Wolken
ROT = (255, 60, 80)
# (Beginn, von links?, Ende)
PUSTEN = ((22, True, 50), (56, False, 84), (90, True, 112), (118, False, 134))
BEIDE, STEIGT, OBEN, SCHRECK, FAELLT, UNTEN, LACHT, ENDE = 142, 152, 178, 186, 192, 218, 226, 276
HOEHE = 22


def hinten(bild, f, leer):
    flaeche(leer, HIMMEL)
    flaeche(bild, HIMMEL)
    for b, dy in ((leer, 0), (bild, kamera(f))):
        Blick(b, 0, -dy).rechteck(0, 14, 64, 1, SCHNEE)
        Blick(b, 0, -dy).rechteck(0, 15, 64, 9, SCHATTEN)


def kamera(f):
    """Um so viele Zeilen rutscht die Bühne nach unten."""
    return round(wegpunkt(f, ((STEIGT, 0), (OBEN, HOEHE), (FAELLT, HOEHE), (UNTEN, 0))))


def wind(b, x0, x1, y, f, s):
    """Drei Windstriche, die in Richtung s laufen."""
    for k in range(5):
        q = (f / 11 + k / 5) % 1
        x = x0 + (x1 - x0) * q
        b.rechteck(round(x), y + (-2, 1, -1, 2, 0)[k], 4, 1, (200, 228, 255))


def extra(bild, f, leer):
    b = Blick(bild, 0, -kamera(f))
    links = any(t <= f < e and r for t, r, e in PUSTEN) or BEIDE <= f < SCHRECK
    rechts = any(t <= f < e and not r for t, r, e in PUSTEN) or BEIDE <= f < SCHRECK
    if links and f < STEIGT + 8:
        wind(b, 17, 28 if f >= BEIDE else 42, 8, f, 1)
    if rechts and f < STEIGT + 8:
        wind(b, 43, 32 if f >= BEIDE else 18, 8, f, -1)
    froh = f >= LACHT
    weit = SCHRECK <= f < UNTEN
    hop = huepft(f, 1, 9) if froh else 0
    pustewolke(b, LX, WY - hop, f, pustet=links, augen="zu" if links and (f // 9) % 3 == 0 else "weit" if weit else "auf", rechts=True, froh=froh)
    pustewolke(b, RX, WY - hop, f, pustet=rechts, augen="zu" if rechts and (f // 9) % 3 == 1 else "weit" if weit else "auf", rechts=False, froh=froh, versatz=17)
    # der Mond weit oben
    mond(b, 46, 7 - HOEHE, 5, f, blick=-1, mund="o" if STEIGT + 14 <= f < FAELLT + 6 else "froh")
    for x, y in ((8, -19), (20, -10), (57, -9), (29, -21)):
        b.setze(x, y, (230, 236, 255))
    # die Maus im Wind, ihr Schal weht hinterher
    x = wegpunkt(f, ((22, 26), (48, 38), (58, 38), (82, 24), (92, 24), (110, 38), (120, 38), (136, 31)))
    y = 13
    fliegt = PUSTEN[0][0] + 2 <= f < UNTEN
    if fliegt and f < STEIGT:
        y = 11 + round(math.sin(f * 0.35))
    elif f >= STEIGT:
        y = wegpunkt(f, ((STEIGT, 11), (OBEN, 9 - HOEHE), (FAELLT, 9 - HOEHE), (UNTEN, 13)))
    if froh:
        y -= huepft(f, 2, 9)
    richtung = -1 if links and not rechts else 1 if rechts and not links else 0
    schaut_links = links and not rechts                 # sie schaut dem Wind entgegen, der Schal weht hinter ihr
    maus(b, x, y, f, links=schaut_links, schal=ROT)
    # der lange Schal: weht vom Wind weg nach vorn, beim Steigen hängt er nach unten, beim Fallen steht er nach oben
    x, y = round(x), round(y)
    for k in range(7):
        welle = round(1.2 * math.sin(f * 0.6 + k * 0.9))
        if richtung:
            px, py = x - richtung * (3 + k), y - 1 + welle * (k > 1)
        elif STEIGT <= f < OBEN + 4:
            px, py = x - 3 + (welle if k > 1 else 0) // 1, y + k - 1
        elif FAELLT <= f < UNTEN:
            px, py = x - 4 + (welle if k > 1 else 0), y - 1 - k
        else:
            px, py = x - 3 - min(k, 3), y - 1 + min(2, max(0, k - 2))
            py = min(13, py) if f >= UNTEN or f < STEIGT else py
        b.setze(px, py, ROT if k % 3 else (255, 210, 220))
    if froh:
        herzchen(b, 21, 1 + (f // 10) % 2)
        herzchen(b, 42, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
