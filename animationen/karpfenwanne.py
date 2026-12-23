"""Der Karpfen schwimmt in der Badewanne, und der Kater leckt sich schon das Maul, da spritzt ihn der Karpfen nass, und das Kind füttert den Karpfen mit Brotkrumen. Am Heiligen Abend rollen sie die Wanne hinaus zum Teich und lassen ihn frei, und er springt vor Freude in hohem Bogen und wirft dem Kater einen Kuss zu."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen, kind
from _form import mal
from _kabinett import wisch
from _manege import herzen
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import platzer, zu
from _truhe import kater
from basis import Bild

NAME = "karpfenwanne"
TITEL = "Der Karpfen in der Badewanne"
MODELL = "Opus 5.6"

WAND, FLIESE, BODEN = (60, 130, 140), (90, 166, 172), (176, 190, 214)
NACHT, SCHNEE, SCHATTEN = (18, 28, 100), (225, 232, 250), (120, 136, 192)
WANNE, WANNE_D, WASSER, WASSER_H = (255, 255, 255), (184, 196, 226), (40, 120, 230), (130, 205, 255)
FISCH = [".s..ooo...", "ss.ooooko.", ".soyoyooo.", "ss.oooooom", ".s..ooo..."]
FF = {"o": (255, 170, 40), "s": (240, 90, 40), "y": (255, 225, 110), "k": (24, 14, 40), "m": (255, 110, 120)}
LECKT, SPRITZT, NASS, FUETTERT, SATT, DRAUSSEN, DORT, SPRINGT, DRIN, KUSS, ENDE = 14, 42, 52, 70, 108, 122, 146, 156, 172, 196, 254
WX, WB = 22, 24                                         # Wanne: linke Kante und Breite


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, NACHT)                  # Anfang und Ende blenden über die Nacht
    bild.rechteck(0, 0, 64, 16, NACHT)


def karpfen(b, x, y, f, links=False, froh=False):
    z = list(FISCH)
    if zu(f, 40, 12) or froh and (f // 8) % 2:
        z[1] = "ss.ooooyo."
    if (f // 5) % 2:                                    # die Schwanzflosse wedelt
        z[0], z[2], z[4] = "s...ooo...", "s.oyoyooo.", "s...ooo..."
    mal(b, x, y, z, FF, links)


def wanne(b, x, f, raeder=False, leer=False, hoch=0):
    x, y = round(x), -hoch
    b.rechteck(x, 6 + y, WB, 7, WANNE)
    b.rechteck(x + 1, 12 + y, WB - 2, 1, WANNE_D)
    b.rechteck(x - 1, 6 + y, WB + 2, 1, WANNE)
    b.rechteck(x + 2, 7 + y, WB - 4, 4, WASSER)
    b.rechteck(x + 2, 7 + y, WB - 4, 1, WASSER_H)
    for k in (3, WB - 5):
        b.rechteck(x + k, 13 + y, 2, 1, (70, 60, 110) if raeder else (255, 205, 80))
        if raeder:
            b.setze(x + k + (f // 3) % 2, 13 + y, (240, 90, 90))


def baden(b, f):
    """Das Badezimmer."""
    b.rechteck(0, 0, 64, 14, WAND)
    for x in (0, 16, 32, 48):
        b.rechteck(x, 0, 1, 14, FLIESE)
    b.rechteck(0, 5, 64, 1, FLIESE)
    b.rechteck(0, 14, 64, 1, (230, 236, 250))
    b.rechteck(0, 15, 64, 1, BODEN)
    wanne(b, WX, f)
    # der Karpfen zieht seine Runden
    if f < SPRITZT - 6 or f >= SATT:
        w = f * 0.09
        x = WX + 12 + 4 * math.sin(w)
        links = math.cos(w) < 0
    elif f < FUETTERT:
        x, links = WX + 9, True
    else:
        x, links = WX + 15, False
    spuckt = SPRITZT <= f < NASS
    y = 11 - (3 if spuckt else 0) - (huepft(f, 2, 6) if FUETTERT + 6 <= f < SATT else 0)
    karpfen(b, x, y, f, links, froh=f >= FUETTERT)
    b.rechteck(WX + 1, 11, WB - 2, 1, WANNE)
    if f >= SPRITZT and f < NASS + 6:                   # der Wasserstrahl
        for k in range(10):
            u = (f - SPRITZT) - k * 0.7
            if 0 <= u < 9:
                wx, wy = bogen(u / 9, WX + 2, 8, 13, 6, 3)
                b.rechteck(round(wx), round(wy), 2, 2, WASSER_H)
    # der Kater
    nass = NASS <= f < SATT - 14
    leckt = LECKT <= f < SPRITZT
    kater(b, 10, 13 + 0, f, augen="zu" if nass and f < NASS + 14 else "auf", maul="zunge" if leckt and (f // 6) % 2 else "zu")
    if nass:
        for k in range(5):
            u = (f + 3 * k) % 12
            b.setze(6 + 3 * k, 6 + u * 0.6, (190, 235, 255))
        if f < NASS + 14:
            ausruf(b, 18, 0)
    # das Kind mit dem Brot
    if f >= NASS + 6:
        kx = 72 - 18 * weich(f, NASS + 6, FUETTERT)
        kind(b, kx, 13, f, links=True, geht=f < FUETTERT, froh=f > FUETTERT)
        if FUETTERT <= f < SATT:
            for k in range(2):
                u = (f - FUETTERT + 9 * k) % 18
                if u < 12:
                    px, py = bogen(u / 12, 50, 9, WX + 18, 7, 4)
                    b.rechteck(round(px), round(py), 2, 1, (255, 224, 160))
        herzen(b, f, FUETTERT + 12, ((40, 1),))


def teich(b, f):
    """Draußen am Teich."""
    b.rechteck(0, 0, 64, 16, NACHT)
    for x, y in ((8, 2), (24, 4), (41, 1), (58, 3)):
        b.setze(x, y, (200, 205, 240))
    b.rechteck(0, 14, 40, 1, SCHNEE)
    b.rechteck(0, 15, 40, 1, SCHATTEN)
    b.rechteck(40, 12, 24, 4, WASSER)
    b.rechteck(40, 12, 24, 1, WASSER_H)
    if (f // 10) % 2:
        b.rechteck(44, 13, 4, 1, WASSER_H)
        b.rechteck(55, 14, 4, 1, WASSER_H)
    else:
        b.rechteck(46, 14, 4, 1, WASSER_H)
        b.rechteck(58, 13, 4, 1, WASSER_H)
    b.rechteck(39, 12, 2, 4, SCHNEE)
    # die Wanne rollt herein
    x = -30 + 42 * weich(f, DRAUSSEN - 4, DORT)
    rollt = f < DORT
    if f < SPRINGT:
        wanne(b, x, f, True)
        karpfen(b, x + 13, 11, f, froh=True)
        b.rechteck(round(x) + 1, 11, WB - 2, 1, WANNE)
        kind(b, x - 5, 13, f, geht=rollt, froh=not rollt)
    else:
        if f >= DRIN + 4:                               # nun sitzt der Kater in der Wanne und schaut ihm nach
            katerkopf(b, 24, 14 - 8 * weich(f, DRIN + 4, DRIN + 14), blick=1, zu_=f > KUSS + 20 and (f // 10) % 2 == 1)
        wanne(b, 12, f, True)
        kind(b, 7, 13 - (huepft(f, 2, 9) if f > DRIN + 14 else 0), f, froh=True)
    # der Karpfen
    if SPRINGT <= f < DRIN:
        px, py = bogen((f - SPRINGT) / (DRIN - SPRINGT), 25, 11, 48, 13, 5)
        karpfen(b, px, py, f, froh=True)
    elif f >= DRIN:
        platzer(b, f, DRIN, 48, 12, WASSER_H, 6, 12)
        u = (f - DRIN - 10) % 36
        t = (f - DRIN - 10) // 36
        if f >= DRIN + 10:
            if u < 22:                                  # er springt hin und her
                a, c = (47, 58) if t % 2 == 0 else (58, 47)
                px, py = bogen(u / 22, a, 16, c, 16, 11)
                alt = [list(z) for z in b.px[12:]]
                karpfen(b, px, py, f, links=c < a, froh=True)
                for k, z in enumerate(alt):             # unter Wasser sieht man ihn nicht
                    b.px[12 + k] = z
            for tt in (0, 22):
                if 0 <= u - tt < 6:
                    bx = (47, 58)[(t + (tt > 0)) % 2]
                    for s in (-2, 0, 2):
                        b.setze(bx + s + s * (u - tt) * 0.3, 11 - (u - tt) * 0.5, WASSER_H)
    if f >= KUSS:                                       # der Kuss fliegt zum Kater
        u = (f - KUSS) % 30
        if u < 20:
            hx, hy = bogen(u / 20, 47, 5, 28, 3, 2)
            for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
                b.setze(round(hx) + dx, round(hy) + dy, (255, 80, 130))


def extra(bild, f, leer):
    if f < DRAUSSEN + 8:
        baden(bild, f)
    if f >= DRAUSSEN:
        neu = Bild()
        teich(neu, f)
        wisch(bild, neu, weich(f, DRAUSSEN, DRAUSSEN + 8) if f < DRAUSSEN + 8 else 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
