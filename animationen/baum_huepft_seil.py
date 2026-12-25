"""Bär und Hase schwingen ein langes buntes Band wie ein Springseil, und in der Mitte hüpft das kleine kahle Bäumchen. Einmal geht es gut und zweimal und dreimal, da bleibt es hängen, und das Band wickelt sich rundherum um seine Zweige. Erschrocken schauen alle hin, da ist es der schönste Christbaum von allen."""
import math

from szene import szene
from _form import anteil
from _gestalten import huepft
from _knopfdose import sitzbaer
from _krabbelkiste import einohrhase
from _raffen import gerafft
from _rumpelkammer import spitzenstern, wintertag
from _schublade import baumkind
from _setzkasten import herzchen

NAME = "baum_huepft_seil"
TITEL = "Ein Baum springt Seil"
MODELL = "Opus 5.6"

HIMMEL = (64, 116, 206)
PINK, GELB = (255, 90, 170), (255, 224, 80)
BX, HX, MX = 6, 58, 32
TAKT = 40                                               # Bilder für eine Umdrehung vom Band
LOS, HAENGT, UM, SCHAU, GLANZ, ENDE = 12, 132, 176, 196, 206, 286


def band(b, x0, y0, x1, y1, tief):
    """Das Band hängt in der Mitte um tief Zeilen durch (negativ: es steht nach oben), gestreift in zwei Farben."""
    vorher = None
    for x in range(round(x0), round(x1) + 1):
        u = (x - x0) / (x1 - x0)
        y = round(y0 + (y1 - y0) * u + tief * max(0, math.sin(math.pi * u)) ** 0.8)
        c = PINK if (x // 3) % 2 else GELB
        for q in range(min(y, vorher if vorher is not None else y), max(y, vorher if vorher is not None else y) + 1):
            if q == y or abs(q - y) < abs((vorher or y) - y):
                b.setze(x, q, c)
        vorher = y


def extra(bild, f, leer):
    wintertag(bild, leer, HIMMEL)
    u = f - LOS
    w = 2 * math.pi * u / TAKT - math.pi / 2            # es beginnt oben
    tief = 5.6 * math.sin(w) if u >= 0 else -5.6
    schwingt = f < HAENGT
    if not schwingt:
        tief = -5.6 + 9 * anteil(f, HAENGT, HAENGT + 12)
    tief = min(6, max(-7, tief))
    # hüpfen, sobald das Band unten durchkommt
    hop = 0
    if 0 <= u and schwingt:
        phase = (u / TAKT) % 1
        if 0.28 < phase < 0.74:
            hop = round(3 * math.sin(math.pi * (phase - 0.28) / 0.46))
    if f >= GLANZ:
        hop = huepft(f, 1, 9)
    hinten = schwingt and ((u / TAKT) % 1 < 0.25 or (u / TAKT) % 1 > 0.75) or u < 0
    ziehen = anteil(f, HAENGT + 12, UM)
    if schwingt and hinten:
        band(bild, BX + 7, 8, HX - 6, 8, tief)
    erschrickt = HAENGT + 4 <= f < SCHAU + 4
    baumkind(bild, MX, 13 - hop, 9, f, augen="froh" if f >= GLANZ else "zu" if HAENGT + 4 <= f < UM else "auf")
    if schwingt and not hinten:
        band(bild, BX + 7, 8, HX - 6, 8, tief)
    if not schwingt and ziehen < 1:                     # die beiden Enden werden kürzer und kürzer
        band(bild, BX + 6 + (MX - 8 - BX) * ziehen, 8 + 2 * ziehen, MX - 2, 11 - 4 * ziehen, 1.5 * (1 - ziehen))
        band(bild, MX + 2, 11 - 4 * ziehen, HX - 5 - (HX - MX - 8) * ziehen, 8 + 2 * ziehen, 1.5 * (1 - ziehen))
    if f >= HAENGT + 12:
        halb = (0, 1, 2, 3, 2, 3, 4, 5)
        for k, r in enumerate((7, 5, 2)):               # drei Windungen, von unten nach oben
            q = min(1, max(0, ziehen * 3 - k))
            h = halb[r]
            for d in range(round(q * (2 * h + 1))):
                bild.setze(MX - h + d, 13 - hop - 8 + r - (1 if d > h and k != 1 else 0), PINK if (d // 2) % 2 else GELB)
    if f >= GLANZ:
        spitzenstern(bild, MX, 3 - hop)
    elif f >= SCHAU:                                    # ein Stern fällt vom Himmel genau auf die Spitze
        spitzenstern(bild, MX, round(-5 + 8 * anteil(f, SCHAU, GLANZ)))
    froh = f >= GLANZ
    sitzbaer(bild, BX, 13 - (huepft(f, 1, 9) if froh else 0), f, blick=1, augen="weit" if erschrickt else "auf", mund="froh" if froh else "zu")
    if not froh:                                        # beide strecken eine Pfote zum Band
        bild.rechteck(BX + 5, 8, 2, 2, (190, 114, 54))
        bild.rechteck(HX - 5, 8, 2, 2, (248, 248, 255))
    einohrhase(bild, HX, 13 - (huepft(f + 4, 2, 9) if froh else 0), f, links=True, froh=froh)
    if f >= GLANZ + 10:
        herzchen(bild, 19, 3 + (f // 10) % 2)
        herzchen(bild, 45, 3 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
