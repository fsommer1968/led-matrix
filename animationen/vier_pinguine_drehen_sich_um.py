"""Vier Pinguine stehen mit dem Rücken zu uns. Der erste dreht sich um, und auf seinem weißen Bauch steht eine 3, beim zweiten steht eine 2 und beim dritten eine 1. Nur der letzte rührt sich nicht, denn er schläft im Stehen. Da kitzelt ihn die Maus, er fährt herum, und da ist die Null, und das Feuerwerk platzt."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _form import mal
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu
from _zettelkasten import schlafz

NAME = "vier_pinguine_drehen_sich_um"
TITEL = "Vier Pinguine drehen sich um"
MODELL = "Opus 5.6"

HIMMEL = (12, 18, 70)
#        großer Pinguin, 10 breit und 13 hoch: von vorn und von hinten
VORN = ["...kkkk...", "..kkkkkk..", "..wwkkww..", "..wewwew..", "..wwooww..", ".kwwwwwwk.", "kkwwwwwwkk", "kkwwwwwwkk", "kkwwwwwwkk", "kkwwwwwwkk", ".kwwwwwwk.", "..wwwwww..", ".ooo..ooo."]
HINTEN = ["...kkkk...", "..kkkkkk..", "..kkkkkk..", "..kkkkkk..", "..kkkkkk..", ".kkkkkkkk.", "kdkkkkkkdk", "kdkkkkkkdk", "kdkkkkkkdk", "kdkkkkkkdk", ".kkkkkkkk.", "..kkkkkk..", "..oo..oo.."]
PF = {"k": (74, 100, 214), "d": (46, 66, 160), "w": (255, 255, 255), "e": (14, 12, 44), "o": (255, 160, 40)}
ZIFFER = {"3": ["###.", "...#", ".##.", "...#", "...#", "###."], "2": ["###.", "...#", "..#.", ".#..", "#...", "####"], "1": [".#..", "##..", ".#..", ".#..", ".#..", "###."], "0": [".##.", "#..#", "#..#", "#..#", "#..#", ".##."]}
FARBE = {"3": (230, 30, 70), "2": (20, 140, 70), "1": (150, 40, 200), "0": (230, 90, 0)}
XE = (6, 17, 28, 39)
T3, T2, T1, KOMMT, KITZELT, T0, KNALL, ENDE = 22, 58, 94, 150, 180, 208, 222, 304
DREHT = 12


def pinguin(b, x, y, f, z, p, froh, schreck=False):
    """p = 0 von hinten bis 1 von vorn; dazwischen wird er schmal."""
    vorn = p > 0.5
    breit = abs(math.cos(math.pi * p))
    muster = list(VORN if vorn else HINTEN)
    if vorn:
        if froh and (f // 9) % 2 or zu(f, 54, x) and not schreck:
            muster[3] = "..wwwwww.."
        if p >= 1:
            for r, zeile in enumerate(ZIFFER[z]):
                muster[5 + r] = muster[5 + r][:3] + "".join("z" if c == "#" else "w" for c in zeile) + muster[5 + r][7:]
    if breit < 0.95:
        bn = max(4, round(10 * breit))
        muster = ["".join(zz[min(9, int((c + 0.5) * 10 / bn))] for c in range(bn)) for zz in muster]
    mal(b, x, y, muster, {**PF, "z": FARBE[z]})


def extra(bild, f, leer):
    winternacht(bild, leer, ((57, 1), (62, 4), (45, 1)), HIMMEL)
    froh = f >= KNALL
    for k, (x, z, t) in enumerate(zip(XE, "3210", (T3, T2, T1, T0))):
        p = min(1, max(0, (f - t) / DREHT))
        hop = 0
        if t <= f < t + DREHT:
            hop = round(2 * math.sin(math.pi * p)) if z == "0" else round(1.4 * math.sin(math.pi * p))
        elif froh:
            hop = huepft(f + 5 * k, 1, 10)
        pinguin(bild, x, 13 - hop, f, z, p, froh, z == "0" and f < KNALL)
    if T1 + 14 <= f < KOMMT + 10:                           # der letzte schläft im Stehen
        schlafz(bild, f, 46, 3)
    # die Maus kitzelt ihn
    if f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, 70), (KITZELT, 49), (T0, 49), (T0 + 16, 60)))
        geht = f < KITZELT
        kitzelt = KITZELT <= f < T0
        hop = (f // 3) % 2 if geht or kitzelt else huepft(f, 2, 11) if froh else 0
        maus(bild, x - (1 if kitzelt and (f // 4) % 2 else 0), 13 - hop, f, links=True, schal=(255, 214, 60))
    if froh:
        himmelsfeuer(bild, f, ((KNALL, 50, 4, 4, (255, 90, 120)), (KNALL + 26, 50, 4, 4, (255, 214, 60)), (KNALL + 52, 50, 4, 4, (110, 220, 255))), HIMMEL)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
