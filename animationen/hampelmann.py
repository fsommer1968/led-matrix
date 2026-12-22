"""An der Wand hängt ein großer bunter Hampelmann, die Maus zieht an der Schnur, und er reißt Arme und Beine hoch, sie lacht und zieht immer schneller. Da packt er sie am Schwanz und zieht, und nun hüpft die Maus mit Armen und Beinen in die Luft."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal, strich, tannenbaum
from _figurinen import stern
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "hampelmann"
TITEL = "Der Hampelmann"
MODELL = "Opus 5.6"

WAND = (34, 42, 118)
ROT, GELB, BLAU, GRUEN, HAUT = (240, 45, 60), (255, 205, 50), (70, 160, 255), (60, 205, 95), (250, 210, 170)
SCHNUR = (255, 240, 170)
CX, MX = 27, 41                                         # Hampelmann, Platz der Maus
KOMMT = 22
ZIEHT = (28, 48, 64, 78, 90, 101, 111, 120)             # immer schneller
LACHT, GREIFT, ENDE = 134, 152, 254
RUPFT = (162, 180, 196, 210, 222, 233)                  # jetzt zieht er
STEHT = [".pp.pp.", ".pbbbp.", ".bkbkb.", "..bpb..", ".bbbbb.", "b.bbb.b", "..b.b.."]
HOCH = ["bpp.ppb", ".pbbbp.", ".bkbkb.", "..bpb..", "..bbb..", ".bbbbb.", "b.....b"]
MF = {"p": (255, 130, 170), "b": (196, 198, 220), "k": (16, 12, 30)}


def zug(f, zeiten):
    """0 bis 1: wie weit die Schnur gerade gezogen ist."""
    for t in zeiten:
        u = f - t
        if 0 <= u < 13:
            return min(1, (u + 1) / 4) if u < 7 else max(0, 1 - (u - 6) / 5)
    return 0


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        tannenbaum(b, 6, 3)
        stern(b, 6, 2, gross=False)
        for x, y, c in ((6, 6, ROT), (4, 8, GELB), (8, 8, GELB), (6, 10, BLAU), (2, 11, ROT), (10, 11, ROT)):
            b.setze(x, y, c)


def hampelmann(bild, f, p, hand=None, schaut=0, froh=False):
    """p = 0 (Arme und Beine hängen) bis 1 (hochgerissen); hand = Ziel der rechten Hand."""
    for s in (-1, 1):                                   # Beine, er hängt frei über dem Boden
        w = 0.2 + 1.2 * p
        kx, ky = CX + s * 1.5, 8
        fx, fy = kx + s * 4.5 * math.sin(w), ky + 3 * math.cos(w)
        strich(bild, [(kx - 0.5, ky), (fx - 0.5, fy)], GRUEN, 2)
        bild.rechteck(round(fx - 0.5) + (1 if s > 0 else -1), round(fy), 2, 2, ROT)
    for y in range(5, 10):                              # Leib, halb rot, halb gelb
        bild.rechteck(CX - 2, y, 2, 1, ROT)
        bild.rechteck(CX + 1, y, 2, 1, GELB)
        bild.setze(CX, y, (255, 255, 255) if y % 2 else ROT)
    for s in (-1, 1):                                   # Arme
        w = 0.35 + 2.1 * p
        sx, sy = CX + s * 3, 5
        hx, hy = sx + s * 5 * math.sin(w), sy + 4 * math.cos(w)
        if hand and s > 0:
            hx, hy = hand
        strich(bild, [(sx - (s < 0), sy), (hx - (s < 0), hy)], BLAU, 2)
        bild.rechteck(round(hx - (s < 0)), max(0, round(hy)), 2, 2, HAUT)
        bild.setze(CX + s * 3, 5, (255, 255, 255))      # Gelenke
        bild.setze(CX + s * 2, 9, (255, 255, 255))
    bild.rechteck(CX - 2, 1, 5, 4, HAUT)                # Kopf
    bild.rechteck(CX - 2, 0, 5, 1, ROT)
    bild.setze(CX - 3, 1, ROT)
    bild.setze(CX + 3, 1, ROT)
    k = (24, 14, 34)
    if froh and (f // 9) % 2 or zu(f, 50, 14):
        bild.setze(CX - 1, 2, (200, 130, 110))
        bild.setze(CX + 1, 2, (200, 130, 110))
    else:
        bild.setze(CX - 1 + schaut, 2, k)
        bild.setze(CX + 1 + schaut, 2, k)
    bild.rechteck(CX - 1, 4, 3, 1, (225, 40, 60))
    bild.setze(CX - 2, 3, (255, 130, 130))
    bild.setze(CX + 2, 3, (255, 130, 130))


def extra(bild, f, leer):
    if f < GREIFT:
        p = zug(f, ZIEHT)
        arm = None
        if f >= LACHT + 8:                              # er schielt zur Maus und streckt den Arm aus
            q = weich(f, LACHT + 8, GREIFT)
            arm = (CX + 4 + 5 * q, 9)
        if f < LACHT:                                   # Schnur vom Leib zur Maus
            mx = 72 - (72 - MX) * weich(f, 0, KOMMT) + p
            strich(bild, [(CX, 10), (CX + 5, 13)] if f < KOMMT + 2 else [(CX, 10), (mx - 4, 11 + round(p))], SCHNUR)
        else:
            strich(bild, [(CX, 10), (CX, 13)], SCHNUR)
        hampelmann(bild, f, p, arm, 1 if f >= LACHT + 4 or f < KOMMT else 0)
        if f < LACHT:
            geht = f < KOMMT and (f // 4) % 2
            maus(bild, mx, 13 - geht + 0, f, links=True, schal=(255, 210, 70), zu_=p > 0.6)
        else:                                           # sie dreht sich weg und kichert
            maus(bild, MX + 3, 13 - (f // 5) % 2, f, schal=(255, 210, 70), zu_=(f // 5) % 2 == 1)
            y = 12 - (f // 5) % 2
            strich(bild, [(MX, y), (MX - 2, y), (MX - 3, y - 1)], MF["p"])
    else:
        p = zug(f, RUPFT)
        hand = (CX + 9 - 3 * p, 9 - 3 * p)
        hampelmann(bild, f, 0, hand, 1, froh=True)
        strich(bild, [(CX, 10), (CX, 13)], SCHNUR)
        mx = MX + 4 - 0.6 * p
        hoch = round(3 * p)
        z = list(HOCH if p > 0.3 else STEHT)
        if p > 0.3:
            z[2] = ".wkbkw."
        strich(bild, [(hand[0] + 2, hand[1] + 1), (mx - 4, 11 - hoch), (mx - 2, 11 - hoch)], MF["p"])
        mal(bild, mx, 13 - hoch, z, {**MF, "w": (255, 255, 255)})
        if GREIFT <= f < RUPFT[0] + 6:
            ausruf(bild, MX + 11, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 213)
