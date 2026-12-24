"""Die Maus sitzt an Silvester ganz allein im Schnee und ist traurig. Am Himmel rücken zwei Sterne zusammen, und darunter schiebt sich die Mondsichel, und das sieht aus wie ein trauriges Gesicht, genau wie ihres. Da dreht sich die Sichel um, und der ganze Himmel lächelt sie an und zwinkert, und nun lacht sie auch."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import mal
from _gestalten import huepft
from _krabbelkiste import lider
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _stoeberkiste import mausgross
from _strahlen import strahlen

NAME = "himmel_laechelt"
TITEL = "Der Himmel lächelt zurück"
MODELL = "Opus 5.6"

GELB, MOND = (255, 220, 80), (255, 236, 164)
CX = 42                                                 # Mitte des Himmelsgesichts
RUECKT, DA, SIEHT, DREHT, LACHT, FROH, ZWINKERT, ENDE = 34, 84, 92, 122, 146, 156, 176, 250
STERN = ["..s..", "..s..", "sssss", ".sss.", ".s.s."]
KNALL = ((22, 5, 158, (255, 90, 110)), (60, 6, 174, (90, 200, 255)), (23, 6, 196, (120, 230, 130)), (60, 5, 212, (255, 130, 220)))


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def sichel(b, x, y, winkel, r=6.6, dick=3.2):
    """Mondsichel um (x, y): der Bauch zeigt in Richtung winkel (Grad, 0 = rechts, 90 = unten)."""
    w = math.radians(winkel)
    ax, ay = x - dick * math.cos(w), y - dick * math.sin(w)
    for py in range(math.floor(y - r) - 1, math.ceil(y + r) + 2):
        for px in range(math.floor(x - r) - 1, math.ceil(x + r) + 2):
            if math.hypot(px - x, py - y) <= r and math.hypot(px - ax, py - ay) > r + 0.2 and 0 <= py < 14:
                b.setze(px, py, MOND)


def extra(bild, f, leer):
    froh = f >= FROH
    for x, y, t, c in KNALL:
        strahlen(bild, f, t, x, y, ((255, 250, 210), c), 4, (14, 22, 84), 30)
    # die beiden Sterne und die Sichel wandern zu einem Gesicht zusammen
    ax = wegpunkt(f, ((RUECKT + 30, 23), (DA, CX - 7)))
    bx = wegpunkt(f, ((RUECKT + 30, 35), (DA, CX + 7)))
    ay = wegpunkt(f, ((RUECKT + 30, 5), (DA, 4)))
    zwinkert = ZWINKERT <= f and (f - ZWINKERT) % 36 < 14
    mal(bild, round(ax) + 0.5, round(ay) + 1, STERN, {"s": GELB})
    if zwinkert:
        bild.rechteck(round(bx) - 2, round(ay), 5, 1, GELB)
        bild.setze(round(bx) - 3, round(ay) + 1, GELB)
        bild.setze(round(bx) + 3, round(ay) + 1, GELB)
    else:
        mal(bild, round(bx) + 0.5, round(ay) + 1, STERN, {"s": GELB})
    # erst steht die Sichel rechts am Himmel, dann liegt sie als trauriger Mund, dann dreht sie sich zum Lächeln
    winkel = wegpunkt(f, ((RUECKT, 0), (DA - 14, -90), (DREHT, -90), (LACHT, -270)))
    mx = wegpunkt(f, ((RUECKT, 54), (DA - 14, CX)))
    my = wegpunkt(f, ((RUECKT, 7), (DA - 14, 14.2), (DREHT, 14.2), (LACHT, 6.0)))
    sichel(bild, mx, my, winkel)
    # die Maus: traurig wie der Himmel, dann lacht sie mit
    schaut = SIEHT <= f
    seufzt = f < SIEHT and (f // 30) % 2 == 0
    mausx = 11
    hop = huepft(f, 2, 9) if froh else 0
    if froh or LACHT - 6 <= f:
        mausgross(bild, mausx, 13 - hop, f, mund="froh")
    else:                                               # Mundwinkel nach unten
        mausgross(bild, mausx, 13, f, zu_=seufzt)
        if seufzt:
            lider(bild, mausx, 13)
        bild.rechteck(mausx - 1, 11, 3, 1, (90, 60, 110))
        bild.setze(mausx - 2, 12, (90, 60, 110))
        bild.setze(mausx + 2, 12, (90, 60, 110))
    if SIEHT + 4 <= f < DREHT:
        ausruf(bild, 12, 0)
    if froh and f > FROH + 10:
        herzchen(bild, 3, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
