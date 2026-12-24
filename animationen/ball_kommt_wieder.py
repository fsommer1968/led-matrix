"""Das Kind wirft einen Schneeball nach rechts aus dem Bild, und gleich darauf fliegt er von links wieder herein und trifft es an der Mütze. Verdutzt wirft es ihn nach links, und da kommt er von rechts. Beim dritten Mal ist es schlauer, es wirft und dreht sich schnell um und fängt ihn, und es lacht."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import draussen, scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _setzkasten import herzchen, tanne
from _stell import platzer, zu

NAME = "ball_kommt_wieder"
TITEL = "Der Ball kommt von hinten"
MODELL = "Opus 5.6"

HIMMEL = (54, 116, 214)
# großes Kind mit Bommelmütze, 9 breit und 13 hoch, schaut nach rechts
KIND = ["..ww.....", ".wwww....", "..rrrr...", ".rrrrrr..", ".wwwwwww.", ".hhkhhk..", ".hhhhhhn.", ".hhhmmh..", "..gggg...", ".bbbbbb..", ".bbbbbb..", ".bbbbbb..", ".dd..dd.."]
KF = {"w": (255, 255, 255), "r": (240, 50, 70), "h": (246, 204, 170), "k": (24, 16, 44), "n": (246, 170, 140), "m": (200, 60, 80), "l": (150, 24, 60), "z": (255, 130, 150), "g": (255, 200, 60), "b": (60, 200, 120), "d": (80, 60, 130)}
X, Y = 32, 7                                            # das Kind steht in der Mitte, der Ball fliegt auf Zeile Y
# (Abwurf, nach rechts?, wieder da)
WURF = ((26, True, 62), (98, False, 134), (172, True, 206))
GEFANGEN, ENDE = 206, 270


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x in (6, 57):
            tanne(b, x, 13)


def schneeball(b, x, y, r=1.6):
    scheibe(b, round(x), round(y), r, (190, 210, 250))
    b.rechteck(round(x) - 1, round(y) - 1, 2, 2, (255, 255, 255))


def arm(b, x0, y0, x1, y1):
    """Dicker grüner Ärmel von der Schulter bis zur Hand mit rotem Handschuh."""
    strich(b, [(round(x0), round(y0)), (round(x1), round(y1))], KF["b"], 2)
    b.rechteck(round(x1), round(y1), 2, 2, KF["r"])


def extra(bild, f, leer):
    froh = f >= GEFANGEN + 6
    # in welche Richtung es schaut
    rechts = True
    for t, r, da in WURF:
        if f >= t - 24:
            rechts = r
        if f >= da + 12:                                # nach dem Treffer dreht es sich nach dem Ball um
            rechts = not r
    if f >= WURF[2][0] + 8:                             # beim dritten Mal gleich nach dem Wurf
        rechts = False
    s = 1 if rechts else -1
    getroffen = any(da <= f < da + 24 for t, r, da in WURF[:2])
    z = list(KIND)
    if getroffen and f % 2 >= 0 and any(da <= f < da + 5 for t, r, da in WURF[:2]) or zu(f, 58, 40) or froh and (f // 9) % 2:
        z[5] = ".hhhhhh.."
    if getroffen:
        z[7] = ".hhhkhh.."
    elif froh:
        z[6], z[7] = ".hhlllhn.", ".hhlzlh.."
    hop = 0
    if froh:
        hop = round(1.4 * abs(math.sin(f * math.pi / 9)))
    stoss = sum((1 if r else -1) * (1 if da <= f < da + 8 else 0) for t, r, da in WURF[:2])
    x = X + stoss
    mal(bild, x + 0.5, 13 - hop, z, KF, not rechts)
    # der Arm und der Ball
    haelt = False
    for n, (t, r, da) in enumerate(WURF):
        q = 1 if r else -1
        start = t - 18
        if start <= f < t:                              # es formt den Ball und holt aus
            holt = weich(f, t - 10, t - 2)
            bx, by = X + q * (7 - holt), 10 - 6 * holt
            gross = 1.0 + 0.7 * min(1, (f - start) / 8)
            arm(bild, x + q * 2, 10, bx - 2 * q, by + 1)
            schneeball(bild, bx, by, gross)
            haelt = True
        elif t <= f < t + 6:                            # der Arm schwingt nach vorn
            arm(bild, x + q * 2, 10, x + q * 6, 8)
            haelt = True
        if t <= f < da:                                 # der Ball fliegt hinaus und auf der anderen Seite wieder herein
            strecke = (f - t) / (da - t)
            bx = (X + 7 * q + q * strecke * 56 + 3) % 70 - 3
            schneeball(bild, bx, Y - (1 if n < 2 else 0) - round(1.5 * math.sin(strecke * 2 * math.pi) ** 2))
            for k in (1, 2):                            # Fahrtwind
                px = bx - q * (2 + 2 * k)
                if 0 <= px < 64 and abs(px - X) > 6:
                    bild.setze(px, Y - 1, (200, 224, 255))
    if GEFANGEN <= f:                                   # gefangen, mit beiden Händen
        arm(bild, x - 2, 10 - hop, x - 6, 10 - hop)
        schneeball(bild, x - 6, Y + 1 - hop)
    elif not haelt:
        bild.rechteck(x + s * 3 - (s < 0), 9 - hop, 1, 3, (40, 150, 90))
    for t, r, da in WURF[:2]:
        q = 1 if r else -1
        if da <= f < da + 12:                           # er platzt an der Mütze
            if f < da + 8:
                platzer(bild, f, da, x - q * 5, 5, (255, 255, 255), 5, 12)
            bild.rechteck(x - q * 4 - (q > 0), 3, 2, 3, (255, 255, 255))
        if da + 8 <= f < da + 24:
            frage(bild, x + q * 8 - (q < 0) * 2, 1)
    if froh:
        herzchen(bild, 44, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
