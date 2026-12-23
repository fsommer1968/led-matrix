"""Der Weihnachtsmann will zum Fest besonders schön sein und trägt lauter blaue Lockenwickler im Bart. Zwei Mäuse ziehen einen nach dem anderen heraus, und jede Strähne springt als Locke in die Höhe, bis der ganze Bart so dick und kraus ist wie ein Schaf, da klettert die eine Maus hinein und schläft darin wie in einem Nest."""
import math

from szene import szene
from _beiwerk import zzz
from _buehne import weich
from _figurinen import bogen
from _fundgrube import locke
from _gesichter import muetze, santa
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "lockenwickler"
TITEL = "Lockenwickler im Bart"
MODELL = "Opus 5.6"

WAND = (36, 82, 112)
CX = 32
# Wickler: Ort im Bart, welche Maus zieht (links -1, rechts 1), wann
WICKLER = ((26, 9, -1, 24), (38, 9, 1, 46), (28, 12, -1, 68), (36, 12, 1, 90), (32, 10, -1, 112))
LOCKEN = ((23, 9), (41, 9), (26, 12), (38, 12), (32, 12))
MEHR = (((17, 12), 132), ((47, 12), 138), ((21, 7), 146), ((43, 7), 152))
SPRINGT, SCHLAEFT, ENDE = 172, 184, 256


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (226, 160, 110), (150, 92, 80))


def wickler(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 2, (70, 214, 250))
    b.rechteck(x - 2, y, 1, 2, (20, 120, 200))
    b.rechteck(x + 2, y, 1, 2, (20, 120, 200))
    b.setze(x, y, (210, 246, 255))


def federn(f, t):
    """Nachschwingen einer Locke, die bei Bild t aufspringt."""
    u = f - t
    return -3.2 * math.exp(-u / 7) * math.cos(u * 0.75) if u >= 0 else 0


def extra(bild, f, leer):
    voll = f >= MEHR[2][1]
    zuckt = any(t - 8 <= f < t + 3 for *_, t in WICKLER)
    santa(bild, CX, 3, f, augen="froh" if voll and (f // 14) % 3 else "zu" if zuckt or f % 58 in (30, 31, 32) else "weit", farben=dict(k=(120, 70, 80)) if zuckt or f % 58 in (30, 31, 32) else None)
    # der lange Bart unter dem Gesicht
    for y, w in ((11, 7), (12, 7), (13, 6)):
        bild.rechteck(CX - w, y, 2 * w + 1, 1, (250, 250, 255))
    # jede befreite Strähne springt als Locke auf
    for (lx, ly), (*_, t) in zip(LOCKEN, WICKLER):
        if f >= t:
            locke(bild, lx, min(10.4, ly + federn(f, t)) if ly > 10 else ly + federn(f, t), links=lx > CX)
    for (lx, ly), t in MEHR:
        if f >= t:
            locke(bild, lx, min(10.4, ly + federn(f, t)) if ly > 10 else ly + federn(f, t), links=lx > CX)
    muetze(bild, CX, 4, 13, 5, (235, 40, 60))
    # Wickler im Bart, an der Pfote und auf dem Haufen
    for k, (wx, wy, s, t) in enumerate(WICKLER):
        haufen = (CX + s * 28, 12 - 2 * sum(1 for w in WICKLER[:k] if w[2] == s))
        if f < t:
            wickler(bild, wx + (s if t - 6 <= f and f % 2 else 0), wy)
        elif f < t + 9:
            wickler(bild, *bogen((f - t) / 9, wx, wy, *haufen, 1.2))
        else:
            wickler(bild, *haufen)
    # die beiden Mäuse
    for s in (-1, 1):
        x, y = CX + s * 16, 13
        for wx, wy, seite, t in WICKLER:
            if seite == s:
                x -= s * 3 * (weich(f, t - 12, t - 5) - weich(f, t, t + 6))
        zieht = any(seite == s and t - 6 <= f < t for *_, seite, t in WICKLER)
        schlaeft = False
        if f >= 128:                                    # Platz machen für die dicken Locken
            x += s * 6 * weich(f, 126, 134)
        if s < 0 and f >= SPRINGT:
            x, y = bogen((f - SPRINGT) / 10, CX - 22, 13, CX - 16, 8, 2)
            schlaeft = f >= SCHLAEFT
        maus(bild, x, y, f, links=s > 0, zu_=zieht or schlaeft, versatz=7 * s)
        if zieht:
            bild.setze(round(x) - s * 4, 11, (185, 188, 210))
    if f >= SCHLAEFT + 8:
        zzz(bild, f, 8, 3)
        bild.rechteck(CX - 19, 8, 7, 1, (250, 250, 255))    # eine Strähne als Decke


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
