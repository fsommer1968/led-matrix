"""Die große Kerze schaut auf die kleine herunter und lacht sie aus. Da wird die große angezündet, und sie brennt herunter, Stück für Stück, bis sie genauso klein ist wie die andere. Nun schaut sie ganz verlegen, doch die kleine rückt zu ihr und lehnt sich an sie, und sie leuchten zusammen."""
import math

from szene import szene
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _schublade import stehkerze
from _setzkasten import herzchen

NAME = "zwei_kerzen_gleich_gross"
TITEL = "Zwei Kerzen, gleich groß"
MODELL = "Opus 5.6"

WAND, SCHEIN, SCHEIN_H = (52, 42, 112), (92, 60, 128), (140, 84, 130)
GROSS, KLEIN = (110, 196, 255), (255, 150, 176)
GX, KX, NAH = 26, 43, 33                                # die große, die kleine und ihr Platz daneben
BRENNT, UNTEN, VERLEGEN, RUECKT, BEI, HELL, ENDE = 58, 146, 150, 176, 198, 208, 268


def schein(b, lichter):
    """Warmer Lichtschein an der Wand in zwei Stufen; lichter = (x, y, Halbmesser) je Flamme."""
    for anteil, c in ((1, SCHEIN), (0.62, SCHEIN_H)):
        for py in range(0, 14):
            for px in range(64):
                if any(math.hypot(px - x, (py - y) * 1.25) <= r * anteil for x, y, r in lichter):
                    b.setze(px, py, c)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    hoch = 11 if f < BRENNT + 8 else 11 - math.floor(4 * (f - BRENNT - 8) / (UNTEN - BRENNT - 8) + 0.01) if f < UNTEN else 7
    hoch = max(7, hoch)
    an, beide = f >= BRENNT, f >= HELL
    kx = wegpunkt(f, ((RUECKT, KX), (BEI, NAH)))
    if an:
        r = min(14, (f - BRENNT) * 1.6) + (4 if beide else 0)
        schein(bild, [(GX, 11 - hoch, r)] + [(NAH, 5, r)] * beide)
    # das Wachs läuft herunter und bleibt als Pfütze liegen
    n = 11 - hoch
    if n:
        w = 3 + min(4, n)
        bild.rechteck(GX - w, 13, 2 * w + 1 if kx > GX + 11 else w + 4, 1, GROSS)
    # die große Kerze
    if f < BRENNT:
        lacht = f > 16
        stehkerze(bild, GX, 13, 11, f, GROSS, augen="rechts", mund="lacht" if lacht and (f // 5) % 3 else "froh")
    elif f < BRENNT + 26:
        stehkerze(bild, GX, 13, hoch, f, GROSS, augen="auf", mund="froh", an=True)
    elif f < VERLEGEN:
        stehkerze(bild, GX, 13, hoch, f, GROSS, augen="rechts" if f > UNTEN - 34 else "auf", mund="klein", an=True)
    elif f < BEI:
        stehkerze(bild, GX, 13, 7, f, GROSS, augen="unten" if f < BEI - 10 else "rechts", mund="traurig" if f < BEI - 10 else "klein", an=True)
    else:
        stehkerze(bild, GX, 13, 7, f, GROSS, augen="zu" if (f // 12) % 2 else "auf", mund="froh", an=True)
    for k in (0, 1):                                    # helle Tropfen rinnen an ihr hinunter
        u = (f + 11 * k) % 22
        if BRENNT + 8 < f < UNTEN and u < 18:
            y = round(13 - hoch + 1 + u * (hoch - 2) / 18)
            bild.rechteck(GX + (-3 if k else 3), y, 1, 2, (214, 240, 255))
    if VERLEGEN <= f < BEI:                             # sie wird ganz rot
        for d in (-3, 3):
            bild.setze(GX + d, 11, (255, 130, 170))
    # die kleine
    if f < BRENNT + 26:
        stehkerze(bild, KX, 13, 7, f, KLEIN, augen="unten" if f > 16 else "auf", mund="traurig" if f > 16 else "froh", versatz=9)
    elif f < RUECKT:
        stehkerze(bild, KX, 13, 7, f, KLEIN, augen="links", mund="klein", versatz=9)
    elif f < BEI:
        stehkerze(bild, kx, 13 - (f // 4) % 2, 7, f, KLEIN, augen="links", mund="froh", versatz=9)
    else:
        stehkerze(bild, kx, 13, 7, f, KLEIN, augen="zu" if (f // 12 + 1) % 2 else "auf", mund="froh", an=beide, versatz=9)
    if beide and f > HELL + 10:
        herzchen(bild, 50, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
