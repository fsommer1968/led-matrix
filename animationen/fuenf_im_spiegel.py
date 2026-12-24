"""Eine große 5 schaut in den Spiegel, und heraus schaut eine 2, denn im Spiegel ist alles verkehrt herum. Sie hüpft, und die 2 hüpft auch, sie wackelt, und die 2 wackelt auch. Da steigt die 2 einfach aus dem Spiegel und stellt sich neben sie, und zusammen sind sie die 25, und der Christbaum geht an."""
import math

from szene import szene
from _beiwerk import ausruf
from _figurinen import bogen
from _fundstuecke import malfest
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import mischen, zimmer, zu
from _truhe import Ausschnitt
from _zutaten import lichterbaum

NAME = "fuenf_im_spiegel"
TITEL = "Die Fünf und ihr Spiegelbild"
MODELL = "Opus 5.6"

FUENF = ["yyyyyyy", "yyyyyyy", "yyyyyyy", "yy.....", "yy.....", "yyyyyyy", "yyyyyyy", ".....yy", ".....yy", "yyyyyyy", "yyyyyyy", ".s...s."]
WAND, GOLD, GLAS, GLAS_H = (52, 34, 104), (255, 190, 70), (70, 120, 190), (130, 190, 240)
GELB, ROT, DUNKEL = (255, 214, 60), (255, 90, 110), (24, 14, 50)
KOMMT, STAUNT, HUEPFT, WACKELT, STILL, RAUS, NEBEN, AN, ENDE = 16, 42, 58, 94, 128, 144, 166, 186, 262
G0, G1 = 3, 17                                          # linke und rechte Glasspalte


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 134, 80), (130, 76, 60))


def ziffer(b, x, y, f, spiegel, farbe, schuh, blick=0, froh=False, versatz=0):
    """Die 5 (gespiegelt eine 2) mit zwei Augen im obersten Balken und Schuhen; x = linke Spalte."""
    malfest(b, x, y, FUENF, {"y": farbe, "s": schuh}, links=spiegel)
    lid = zu(f, 50, 14 + versatz) or froh and (f // 9) % 2
    for k in (2, 4):
        b.setze(round(x) + k + blick, round(y) - 10, tuple(v * 3 // 5 for v in farbe) if lid else DUNKEL)


def extra(bild, f, leer):
    froh = f >= AN
    lichterbaum(bild, 54, 3, 12, f, an=froh, hell=False)
    bild.rechteck(53, 13, 3, 1, (150, 90, 60))
    # der Spiegel
    bild.rechteck(G0 - 2, 0, G1 - G0 + 5, 14, GOLD)
    bild.rechteck(G0 - 1, 1, G1 - G0 + 3, 12, (190, 110, 50))
    bild.rechteck(G0, 1, G1 - G0 + 1, 12, GLAS)
    for k in range(5):                                  # Glanz auf dem Glas
        bild.setze(G0 + 1 + k, 6 - k, GLAS_H)
        bild.setze(G0 + 2 + k, 6 - k, GLAS_H)
    # wo die 5 steht: sie kommt vom Christbaum herüber
    x = wegpunkt(f, ((KOMMT, 37), (STAUNT - 6, 25), (RAUS, 25), (NEBEN, 31)))
    y = 13
    if f < STAUNT - 6 and f > KOMMT:
        y -= (f // 4) % 2
    if HUEPFT <= f < WACKELT - 8:
        y -= round(1.4 * abs(math.sin((f - HUEPFT) * math.pi / 14)))
    if WACKELT <= f < STILL:
        x += round(1.6 * math.sin((f - WACKELT) * math.pi / 8))
    if froh:
        y -= (f // 6) % 2
    ziffer(bild, x, y, f, False, GELB, ROT, blick=-1 if f < NEBEN else 0, froh=froh)
    # ihr Spiegelbild, eine 2: gleich weit hinter dem Glas
    blass = tuple(round(v) for v in mischen(GELB, GLAS, 0.25))
    if f < RAUS:
        sx = 7 + (25 - x) * 0.9 if f < STILL else 7
        innen = Ausschnitt(bild, G0, 1, G1, 12)
        ziffer(innen, round(sx), min(13, y) - 1, f, True, blass, mischen(ROT, GLAS, 0.25), blick=1)
    else:                                               # sie steigt heraus und wird richtig gelb
        p = min(1, (f - RAUS) / (NEBEN - RAUS))
        zx, zy = bogen(p, 7, 12, 22, 13, 0.3)
        if froh:
            zy -= (f // 6 + 1) % 2
        ziffer(bild, zx, max(12, zy), f, True, mischen(blass, GELB, round(p * 4) / 4), mischen(mischen(ROT, GLAS, 0.25), ROT, round(p * 4) / 4), blick=1 if p < 1 else 0, froh=froh, versatz=9)
    if STAUNT <= f < STAUNT + 14:
        ausruf(bild, 21, 2)
    if froh and f >= AN + 10:
        herzchen(bild, 42, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
