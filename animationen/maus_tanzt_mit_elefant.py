"""Beim Silvesterball tanzen alle zu zweit, zwei Hasen und zwei Pinguine, nur die winzige Maus steht allein da. Ganz am anderen Ende steht noch einer allein, und das ist der Elefant, denn er ist allen zu groß. Er hält ihr den Rüssel hin, sie springt darauf, er hebt sie hoch in die Luft, und die beiden tanzen am schönsten."""
import math

from szene import szene
from _beiwerk import ausruf
from _fundus import elefant
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _kramkiste import lichterreihe
from _raffen import gerafft
from _setzkasten import pingu
from _spielkiste import haeschen
from _stell import zimmer

NAME = "maus_tanzt_mit_elefant"
TITEL = "Die Kleinste tanzt mit dem Größten"
MODELL = "Opus 5.6"

SCHAUT, SIEHT, REICHT, SPRINGT, SITZT, HEBT, OBEN, ENDE = 40, 70, 92, 124, 138, 144, 166, 256
EX, MX = 55, 38


def hinten(bild, f, leer):
    zimmer(bild, leer, (70, 36, 110), (190, 130, 90), (120, 80, 70))
    lichterreihe(bild, 0, takt=1000)
    lichterreihe(leer, 0, takt=1000)


def extra(bild, f, leer):
    # zwei Paare tanzen links: sie wiegen sich gemeinsam und hüpfen abwechselnd
    wiegt = round(1.2 * math.sin(f * math.pi / 39))
    for n, x in enumerate((4, 11)):
        haeschen(bild, x + wiegt, 13 - huepft(f + 13 * n, 1, 26), f, versatz=20 * n, froh=True)
    for n, x in enumerate((21, 29)):
        pingu(bild, x + wiegt, 13 - huepft(f + 13 * n, 1, 26), f, links=n == 1, froh=True, versatz=20 * n, schal=(255, 90, 120) if n else (120, 230, 120))
    # der Elefant und sein Rüssel (Punkte ab der Rüsselwurzel, nach vorn positiv)
    froh = f >= SPRINGT
    sx = round(1.4 * math.sin((f - OBEN) * math.pi / 26)) if f >= OBEN else 0
    haengt = ((0, 0), (2, 2), (2, 4), (3, 5))
    flach = ((0, 0), (2, 3), (4, 5), (7, 5))
    hoch = ((0, 0), (3, 1), (5, 1), (8, -1))
    p = wegpunkt(f, ((REICHT, 0), (REICHT + 16, 1)))
    q = wegpunkt(f, ((HEBT, 0), (OBEN, 1)))
    if f >= OBEN:
        q = 1 - 0.35 * abs(math.sin((f - OBEN) * math.pi / 26))
    a = haengt if q <= 0 else flach
    b = flach if q <= 0 else hoch
    k = p if q <= 0 else q
    ruessel = [(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k) for (x0, y0), (x1, y1) in zip(a, b)]
    wx, wy = elefant(bild, EX + sx, 13, f, ruessel, links=True, zu_=SCHAUT < f < SIEHT - 10, froh=froh and f >= HEBT)
    if all(bild.hole(EX + sx + d, 6) != (15, 15, 40) for d in range(-8, 1)):  # geschlossenes Auge als Strich
        bild.rechteck(wx + 3, 6, 2, 1, (60, 66, 120))
    tx, ty = wx - ruessel[-1][0], wy + ruessel[-1][1]  # die Rüsselspitze
    # die Maus
    if f < SPRINGT:
        links = f < SIEHT and (f // 26) % 2 == 0
        hop = huepft(f, 2, 9) if REICHT + 18 <= f else 0
        maus(bild, MX, 13 - hop, f, links=links, schal=(255, 214, 60))
    elif f < SITZT:
        x, y = wurf((f - SPRINGT) / (SITZT - SPRINGT), MX, 13, tx + 1, ty - 1, 4)
        maus(bild, x, y, f, schal=(255, 214, 60))
    else:
        maus(bild, tx + 1, round(ty) - 1, f, links=f >= OBEN and (f - OBEN) // 26 % 2 == 1, schal=(255, 214, 60))
    if SIEHT <= f < REICHT + 6:
        ausruf(bild, MX + 1, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 166)
