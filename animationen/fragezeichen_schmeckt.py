"""Im Schnee steht ein riesiges weißes Fragezeichen, und die Maus weiß nicht, was es bedeutet, und der kleine Bär weiß es auch nicht. Sie klopft daran, da rieselt der Schnee herunter, und darunter ist es rot und weiß geringelt. Es ist eine Zuckerstange, und der Punkt ist eine rote Christbaumkugel, und die beiden schlecken von links und von rechts."""
import math

from szene import szene
from _beiwerk import frage
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import schneestaub, wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _wunderkammer import schaubaer

NAME = "fragezeichen_schmeckt"
TITEL = "Das süße Fragezeichen"
MODELL = "Opus 5.6"

SCHNEE, SCHATTEN, ROT, WEISS = (240, 246, 255), (168, 190, 244), (240, 36, 60), (255, 255, 255)
X = 32
PUNKT = [".ccc.", "cwccc", "ccccc", ".ccc."]
KOMMT1, KOMMT2, KLOPFT, RIESELT, BLANK, SCHLECKT, ENDE = 14, 34, 82, 104, 134, 152, 244
# der Haken: ein Bogen und ein gerader Stiel, danach der Punkt
ECKEN = [(X + 4.4 * math.cos(w), 4.0 + 2.9 * math.sin(w)) for w in [math.radians(-180 + 12 * k) for k in range(20)]] + [(X + 0.4, 7.0), (X, 7.3)]


def _weg():
    """Jeder Bildpunkt des Hakens mit seiner Länge von oben her."""
    punkte, lang = {}, 0.0
    for (x0, y0), (x1, y1) in zip(ECKEN, ECKEN[1:]):
        n = 8
        d = math.hypot(x1 - x0, y1 - y0)
        for k in range(n):
            x, y = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n
            for px in range(round(x) - 2, round(x) + 3):
                for py in range(round(y) - 2, round(y) + 3):
                    e = math.hypot(px - x, py - y)
                    if e <= 1.25 and (px, py) not in punkte:
                        punkte[(px, py)] = lang + d * k / n
        lang += d
    return punkte


HAKEN = _weg()


def hinten(bild, f, leer):
    winternacht(bild, leer, ((6, 4), (21, 1), (45, 2), (60, 5)))


def extra(bild, f, leer):
    weg = 14 * (f - RIESELT) / (BLANK - RIESELT)        # bis zu dieser Zeile ist der Schnee schon herunter
    ruettelt = (1 if (f // 2) % 2 else -1) if RIESELT - 4 <= f < BLANK - 8 else 0
    for (x, y), lang in HAKEN.items():
        if f >= RIESELT and y < weg:
            c = ROT if int(lang / 2.3) % 2 == 0 else WEISS
        else:
            c = SCHATTEN if (x, y + 1) not in HAKEN else SCHNEE
        bild.setze(x + ruettelt, y, c)
    if f >= RIESELT and weg > 11:
        mal(bild, X + 0.5, 13, PUNKT, {"c": ROT, "w": (255, 200, 210)})
        bild.setze(X, 9, (255, 214, 60))                # die goldene Öse der Christbaumkugel
    else:
        mal(bild, X + 0.5, 13, PUNKT, {"c": SCHNEE, "w": SCHNEE})
        bild.rechteck(X - 1, 13, 3, 1, SCHATTEN)
    # der Schnee rieselt in dicken Brocken herunter
    for k, (dx, y0, t) in enumerate(((-5, 3, 0), (5, 4, 4), (-3, 1, 8), (3, 2, 2), (0, 1, 6), (5, 6, 11), (-5, 6, 9), (1, 8, 16), (-1, 9, 19))):
        u = f - RIESELT - t
        if 0 <= u:
            y = y0 + 0.09 * u * u
            if y < 13:
                bild.rechteck(X + dx + (dx > 0) - (dx < 0), round(y), 2, 2, SCHNEE)
    schneestaub(bild, X, 13, f - RIESELT - 14, 5)
    schneestaub(bild, X, 13, f - RIESELT - 24, 6)
    # die Maus klopft und schleckt später
    schleckt = f >= SCHLECKT
    mx = wegpunkt(f, ((KOMMT1, -8), (KOMMT1 + 20, 13), (KLOPFT - 12, 13), (KLOPFT, 24), (RIESELT, 24), (RIESELT + 10, 17), (BLANK, 17), (SCHLECKT, 26)))
    klopft = KLOPFT <= f < RIESELT and (f - KLOPFT) % 10 < 5
    laeuft = f < KOMMT1 + 20 or KLOPFT - 12 <= f < KLOPFT
    stupst = schleckt and (f // 6) % 2
    hop = (f // 3) % 2 if laeuft else huepft(f, 3, 9) if BLANK <= f < SCHLECKT - 6 else 0
    maus(bild, mx + (1 if klopft or stupst else 0), 13 - hop, f, schal=(90, 210, 255), zu_=schleckt and (f // 18) % 2 == 0)
    if klopft:                                          # Striche am Stiel
        for x, y in ((29, 9), (28, 8), (27, 7), (29, 7), (29, 6), (29, 5)):
            bild.setze(x, y, (255, 236, 160))
    # der kleine Bär
    bx = wegpunkt(f, ((KOMMT2, 72), (KOMMT2 + 22, 51), (RIESELT + 4, 51), (RIESELT + 12, 54), (BLANK, 54), (SCHLECKT + 4, 41)))
    laeuft = KOMMT2 <= f < KOMMT2 + 22 or BLANK <= f < SCHLECKT + 4
    schaubaer(bild, bx - (1 if schleckt and (f // 6 + 1) % 2 else 0), 13 - ((f // 3) % 2 if laeuft else 0), f, blick=-1, staunt=RIESELT <= f < BLANK, zu_=schleckt and f > SCHLECKT + 6 and (f // 18) % 2 == 1)
    # keiner weiß, was es ist: kleine Fragezeichen über den Köpfen
    if KOMMT1 + 26 <= f < KLOPFT - 10:
        frage(bild, 13, 2, (255, 214, 0))
    if KOMMT2 + 26 <= f < KLOPFT + 14:
        frage(bild, 50, 1, (255, 214, 0))
    if f > SCHLECKT + 14:
        herzchen(bild, 20, 2 + (f // 10) % 2)
        herzchen(bild, 44, 1 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
