"""Auf das kleine Bäumchen setzt sich ein riesiger Stern, und es wird ganz plattgedrückt und kneift die Augen zu. Der nächste ist kleiner, doch auch der drückt es zusammen. Da kommt ein winziger Stern geflogen und setzt sich ganz leicht oben hin, und das Bäumchen steht kerzengerade und strahlt."""
import math

from szene import szene
from _beiwerk import tropfen
from _form import anteil, mal
from _gestalten import huepft, maus
from _krabbelkiste import ruck
from _kramkiste import winternacht
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _schublade import baumkind
from _setzkasten import grosser_stern, herzchen

NAME = "stern_ist_zu_schwer"
TITEL = "Welcher Stern passt?"
MODELL = "Opus 5.6"

GOLD = (255, 214, 60)
RIESIG = [".....s.....", "....sss....", "....sss....", "sssssssssss", ".sssssssss.", "..sssssss..", "..sssssss..", ".ssss.ssss.", ".sss...sss.", "ss.......ss"]
WINZIG = ["..s..", "sssss", ".sss.", ".s.s."]
GRUEN, GRUEN_H, STAMM, LID = (0, 150, 70), (60, 206, 110), (190, 116, 76), (24, 14, 40)
PLATT = {4: (4, 6, 7), 5: (2, 5, 6, 7), 6: (1, 3, 5, 5, 6), 7: (1, 2, 3, 4, 5, 6)}      # halbe Breite je Zeile, wenn es gedrückt wird
X = 32
A1, D1, R1, L1, A2, D2, R2, L2, A3, D3, FROH, ENDE = 14, 44, 82, 104, 112, 136, 168, 186, 196, 226, 238, 292


def platt(b, x, hoehe):
    """Das Bäumchen, breit gedrückt, mit zugekniffenen Augen; liefert die oberste Zeile."""
    reihen = PLATT[hoehe]
    oben = 13 - len(reihen)
    for k, h in enumerate(reihen):
        b.rechteck(x - h, oben + k, 2 * h + 1, 1, GRUEN)
    b.setze(x - reihen[-1], 12, GRUEN_H)
    b.setze(x + reihen[-1], 12, GRUEN_H)
    b.rechteck(x - 2, 13, 5, 1, STAMM)
    for s in (-1, 1):                                   # zugekniffen
        b.rechteck(x + 2 * s - (s < 0), 11, 2, 1, LID)
    return oben


def extra(bild, f, leer):
    winternacht(bild, leer, ((3, 2), (46, 9), (61, 3)))
    h = wegpunkt(f, ((D1 - 4, 8), (D1 + 6, 4), (R1 + 4, 4), (R1 + 12, 8), (D2 - 2, 8), (D2 + 8, 6), (R2 + 2, 6), (R2 + 10, 8), (D3, 8), (FROH, 9)))
    if R1 + 12 <= f < R1 + 28 or R2 + 10 <= f < R2 + 26:  # es federt nach
        h += 0.9 * ruck(f - (R1 + 12 if f < R2 else R2 + 10), takt=4, dauer=16)
    drueckt = D1 + 6 <= f < R1 + 4 or D2 + 8 <= f < R2 + 2
    wackelt = (f // 2) % 2 if drueckt else 0
    froh = f >= FROH
    hop = huepft(f, 1, 10) if froh and f > FROH + 10 else 0
    hoehe = max(4, min(9, round(h)))
    if hoehe < 8:
        oben = platt(bild, X + wackelt, hoehe)
    else:
        oben = baumkind(bild, X, 13 - hop, hoehe, f, licht=froh)
    if drueckt:
        for s in (-1, 1):
            tropfen(bild, f + 4 * (s > 0), X + s * 9, 8, weit=s)
    # der riesige Stern
    if f >= A1:
        if f < R1:
            x = wegpunkt(f, ((A1, -7), (D1, X))) + wackelt
            y = 9
        else:                                           # er rutscht herunter und plumpst in den Schnee
            p = anteil(f, R1, L1)
            x, y = X - 20 * p, 9 + 4 * p * p
        mal(bild, round(x) + 0.5, round(y), RIESIG, {"s": GOLD})
        schneestaub(bild, x, 13, f - L1, 5)
    # der mittlere
    if f >= A2:
        if f < R2:
            x, y = wegpunkt(f, ((A2, 68), (D2, X))) + wackelt, 4 if f >= D2 else 3 + (f // 8) % 2
            y = min(y, oben - 3) if f >= D2 else 3
        else:
            p = anteil(f, R2, L2)
            x, y = X + 15 * p, 4 + 6 * p * p
        grosser_stern(bild, x, y)
        schneestaub(bild, x, 13, f - L2, 3)
    # der winzige schwebt ganz leicht herab
    if f >= A3:
        p = anteil(f, A3, D3)
        x, y = (X + 12 * (1 - p) * math.cos(p * 7), 2 + (oben - 1 - 2) * p) if p < 1 else (X, oben - 1)
        mal(bild, round(x) + 0.5, round(y), WINZIG, {"s": (255, 236, 130)})
    if f >= FROH + 8:
        herzchen(bild, 41, 1 + (f // 10) % 2)
    maus(bild, 58, 13 - (huepft(f, 2, 9) if froh else 0), f, links=True, schal=(90, 200, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 215)
