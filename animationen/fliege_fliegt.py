"""Der Pinguin macht sich für Silvester fein und bindet sich eine bunte Fliege um, da schlägt sie mit den Flügeln und flattert davon wie ein Schmetterling. Er hüpft ihr nach, bis sie der Robbe am Hals sitzt, die stolz in den Himmel schaut."""
import math

from szene import blume, eff, szene
from _buehne import draussen, weich
from _pfad import pfad

NAME = "fliege_fliegt"
TITEL = "Die Fliege fliegt"
MODELL = "Opus 5.6"

PF = {"s": (58, 84, 190), "w": (250, 252, 255), "k": (8, 8, 20), "o": (255, 140, 0)}
# der Pinguin von vorn, 11 breit und 13 hoch
PINGUIN = ["...sssss...", "..sssssss..", "..swwswws..", "..swkswks..", "..swwowws..", "..ssooosss.", "..swwwwws..", ".sswwwwwss.", "sswwwwwwwss", "s.wwwwwww.s", "..wwwwwww..", "..swwwwws..", "..ooo.ooo.."]
HOCH = PINGUIN[:6] + ["s.swwwwws.s", "sswwwwwwwss", ".swwwwwwws.", "..wwwwwww..", "..wwwwwww..", "..swwwwws..", "..ooo.ooo.."]
RF = {"a": (150, 160, 190), "d": (100, 110, 142), "k": (8, 8, 14), "w": (255, 255, 255), "h": (205, 212, 232), "r": (200, 40, 60)}
# die Robbe von vorn, aufgerichtet
ROBBE = ["....aaaaaa....", "...aaaaaaaa...", "...akkaakka...", "...akwaakwa...", "...hhhkkhhh...", "...hhhhhhhh...", "....aaaaaa....", "...aaaaaaaa...", "..aaahhhhaaa..", ".aaaahhhhaaaa.", "daaaahhhhaaaad", "ddaaaaaaaaaadd"]
A, B, PUNKT = (255, 50, 150), (255, 210, 0), (60, 200, 255)
PX, RX = 9, 44                                          # linke Kanten
HOLT, SITZT, ZUCKT, LOS, LANDET, SCHAUT, FROH, ENDE = 14, 30, 46, 62, 148, 160, 176, 242
WEG = [(LOS, PX + 5, 8), (LOS + 12, 20, 2), (LOS + 26, 32, 7), (LOS + 40, 24, 3), (LOS + 56, 38, 2), (LOS + 70, 34, 8), (LANDET, RX + 6.5, 9)]
SPRUENGE = (LOS + 16, LOS + 34, LOS + 52, LOS + 68)


def hinten(bild, f, leer):
    draussen(bild, leer)
    for t, x, y, farbe, r in ((SCHAUT, 33, 5, (255, 60, 80), 5), (SCHAUT + 18, 34, 4, (90, 230, 255), 4), (SCHAUT + 34, 33, 5, (255, 210, 0), 5), (SCHAUT + 52, 34, 4, (110, 250, 120), 4)):
        blume(bild, f, t, x, y, farbe, r)


def fliege(bild, x, y, schlag=0):
    """Die Schleife, 9 breit und 5 hoch; schlag 0 = ruhig, 1 = Flügel hoch, 2 = Flügel runter."""
    x, y = round(x), round(y)
    formen = {0: ((4, -2, 5), (3, -2, 5), (2, -1, 3), (1, 0, 1)), 1: ((4, -4, 4), (3, -4, 4), (2, -2, 3), (1, -1, 2)), 2: ((4, 1, 4), (3, 1, 4), (2, 0, 3), (1, 0, 2))}
    for dx, dy, h in formen[schlag]:
        for s in (-1, 1):
            bild.rechteck(x + s * dx, y + dy, 1, h, A)
    for s in (-1, 1):
        dy = {0: 0, 1: -3, 2: 3}[schlag]
        bild.setze(x + 3 * s, y + dy, B)
    bild.rechteck(x, y - 1, 1, 3, PUNKT)


def ort(f):
    x, y = pfad(f, WEG)
    return x + 0.8 * math.sin(f * 0.4), y + 1.1 * math.sin(f * 0.55)


def pinguin(bild, f):
    x, y = PX, 1
    z = PINGUIN
    if LOS + 6 <= f < LANDET + 6:                       # er hüpft ihr nach
        x = PX + 15 * weich(f, LOS + 14, LOS + 80)
        for t in SPRUENGE:
            if t <= f < t + 12:
                y -= round(2 * math.sin(math.pi * (f - t) / 12)) if y > 0 else 0
                z = HOCH
    elif f >= LANDET + 6:
        x = PX + 15
    if HOLT <= f < SITZT + 4:
        z = HOCH
    froh = f >= FROH
    if froh:
        z = HOCH if (f // 6) % 2 else PINGUIN
        y = 1 - ((f // 6) % 2)
    if f >= LANDET + 6:
        x -= 11 * weich(f, SCHAUT, FROH)                # und macht ihr Platz
    x = round(x)
    bild.figur(x, y, z, PF)
    # die Augen folgen der Fliege
    if LOS <= f < LANDET + 10:
        fx, fy = ort(f) if f < LANDET else (RX + 6, 7)
        rechts = fx > x + 5
        for ax in (x + 3, x + 6):
            bild.rechteck(ax, y + 2, 2, 2, PF["w"])
            bild.setze(ax + (1 if rechts else 0), y + (2 if fy < 5 else 3), PF["k"])
    elif froh:
        for ax in (x + 3, x + 6):
            bild.rechteck(ax, y + 2, 2, 3, PF["s"])
            bild.rechteck(ax, y + 3, 2, 1, PF["k"])
    return x, y


def robbe(bild, f):
    y = 2 - (1 if f >= FROH and (f // 7) % 2 else 0)
    bild.figur(RX, y, ROBBE, RF)
    hoch = f >= SCHAUT
    for ax in (RX + 4, RX + 8):
        bild.rechteck(ax, y + 2, 2, 2, RF["k"])
        bild.setze(ax + (0 if hoch else 1), y + (2 if hoch or f < LANDET else 3), RF["w"])
    if f % 59 < 3:
        for ax in (RX + 4, RX + 8):
            bild.rechteck(ax, y + 2, 2, 1, RF["a"])
    if hoch:
        bild.rechteck(RX + 6, y + 5, 2, 1, RF["r"])
    return y


def extra(bild, f, leer):
    ry = robbe(bild, f)
    px, py = pinguin(bild, f)
    if f < SITZT:                                       # er holt sie hervor und bindet sie um
        p = weich(f, HOLT, SITZT)
        fliege(bild, PX + 5 + 11 * (1 - p), 11 - 3 * p)
    elif f < LOS:
        zuckt = 0 if f < ZUCKT else (1, 0, 2, 0)[(f // 3) % 4]
        fliege(bild, PX + 5, 8, zuckt)
    elif f < LANDET:                                    # sie flattert los
        x, y = ort(f)
        fliege(bild, x, max(4, min(9, y)), 1 if (f // 3) % 2 else 2)
    else:
        klappt = 1 if f < LANDET + 9 and (f // 3) % 2 else 0
        fliege(bild, RX + 7, ry + 7, klappt)


bilder = szene("kammer", [], [eff("ausruf", ZUCKT + 2, 12, 24, 1), eff("herz", FROH + 6, 26, 60, 4)], ende=ENDE, hinten=hinten, extra=extra)
