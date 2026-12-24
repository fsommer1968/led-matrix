"""In der Dunkelheit sind zwei große grüne Kreise, und in jedem steigt eine winzige Rakete auf und platzt, in beiden genau zugleich. Die Maus wundert sich, da blinzeln die Kreise, und es sind die Augen vom riesigen Kater, in denen sich das Feuerwerk spiegelt. Sie dreht sich um, und da steht es wirklich am Himmel."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe, weich
from _figurinen import zittern
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, aufstieg, feuerblume
from _stell import mischen
from _truhe import katersitzt

NAME = "feuerwerk_im_auge"
TITEL = "Zwei runde Feuerwerke"
MODELL = "Opus 5.6"

DUNKEL, GRUEN, PUPILLE = (6, 8, 36), (110, 240, 110), (10, 10, 44)
FELL, STREIF, MAUL, ROSA = (240, 128, 40), (190, 84, 24), (255, 240, 224), (255, 110, 150)
HIMMEL = (14, 20, 76)
AUGEN, AY, R = (17, 46), 6, 6.3
KNALL = (12, 46, 84)                                    # Start der gespiegelten Raketen
FARBEN = ((255, 90, 120), (255, 220, 80), (120, 210, 255))
BLINZELT, HELL, GANZ, DREHT, WECHSEL, WEIT, ENDE = 118, 128, 146, 160, 176, 192, 268
HIMMELSKNALL = ((186, 12, 5, 4, (255, 90, 120)), (200, 30, 4, 4, (255, 220, 80)), (214, 20, 6, 4, (120, 210, 255)), (228, 8, 4, 3, (230, 120, 255)), (238, 32, 6, 4, (120, 240, 140)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, DUNKEL)


def lid(f):
    """Wie weit sind die Augen zu (0 offen, 1 zu)?"""
    for t in (BLINZELT, BLINZELT + 14, DREHT + 2):
        u = f - t
        if 0 <= u < 10:
            return 1 - abs(u - 5) / 5
    return 0


def gesicht(b, f):
    """Das riesige Katergesicht, das alles ausfüllt; am Anfang sind nur die Augen zu sehen."""
    p = round(weich(f, HELL, GANZ) * 6) / 6
    fell = mischen(DUNKEL, FELL, p)
    if p > 0:
        b.rechteck(2, 0, 60, 16, fell)
        for x in (1, 62):
            b.rechteck(x, 2, 1, 12, fell)
        for dx in (-4, 0, 4):                           # Streifen auf der Stirn
            b.rechteck(31 + dx, 0, 2, 4 if dx == 0 else 3, mischen(DUNKEL, STREIF, p))
        for x in (3, 58):
            for y in (4, 8):
                b.rechteck(x, y, 3, 1, mischen(DUNKEL, STREIF, p))
        weiss = mischen(DUNKEL, MAUL, p)
        for y, x0 in ((10, 28), (11, 26), (12, 24), (13, 23), (14, 23), (15, 24)):
            b.rechteck(x0, y, 64 - 2 * x0, 1, weiss)
        for y in (13, 15):                              # lange Schnurrhaare
            b.rechteck(7, y, 14, 1, weiss)
            b.rechteck(43, y, 14, 1, weiss)
        b.rechteck(29, 7, 6, 1, mischen(DUNKEL, ROSA, p))
        b.rechteck(30, 8, 4, 1, mischen(DUNKEL, ROSA, p))
        b.rechteck(31, 9, 2, 1, mischen(DUNKEL, ROSA, p))
    z = lid(f)
    for ax in AUGEN:
        scheibe(b, ax, AY, R, GRUEN)
        scheibe(b, ax, AY, R - 1.6, PUPILLE)
        for n, t in enumerate(KNALL):                   # darin spiegelt sich das Feuerwerk
            aufstieg(b, f - t, ax, 5, 10, 12)
            klein_blume(b, f - t - 12, ax, 5, FARBEN[n])
        b.rechteck(ax - 3, AY - 4, 2, 1, (170, 190, 255))
        if z > 0:                                       # die Lider kommen von oben und unten
            h = round(7 * z)
            for y in range(AY - 7, AY - 7 + h):
                b.rechteck(ax - 7, y, 15, 1, fell if p else DUNKEL)
            for y in range(AY + 8 - h, AY + 8):
                b.rechteck(ax - 7, y, 15, 1, fell if p else DUNKEL)
            if z > 0.8:
                b.rechteck(ax - 5, AY, 11, 1, mischen(fell, (20, 10, 30), 0.8) if p else (60, 130, 90))


def klein_blume(b, u, x, y, farbe):
    if 0 <= u < 20:
        r = min(4, 1 + u // 2)
        for k in range(8):
            sx, sy = round(math.cos(k * math.pi / 4)), round(math.sin(k * math.pi / 4))
            for q in range(1 if u < 10 else u // 5, r + 1):
                d = q if k % 2 == 0 else round(q * 0.72)
                b.setze(x + d * sx, y + d * sy, farbe)
        if u < 9:
            b.setze(x, y, (255, 255, 230))


def nah(b, f):
    gesicht(b, f)
    schreck = BLINZELT + 4 <= f < DREHT
    hop = 2 if BLINZELT + 8 <= f < BLINZELT + 13 else 0
    b.rechteck(27, 15, 9, 1, mischen(DUNKEL, (150, 168, 226), 0.5)) if f < HELL else None
    maus(b, 31.5 + (zittern(f) if GANZ <= f < DREHT - 4 else 0), 14 - hop, f, links=(f // 26) % 2 == 1 if f < BLINZELT else f >= DREHT, schal=(255, 214, 60))
    if 60 <= f < 84:
        frage(b, 31, 2)
    if schreck and f < HELL + 2:
        ausruf(b, 31, 2)


def weit(b, f):
    """Von weiter weg: der Kater sitzt mit Hütchen da, und beide schauen in den Himmel."""
    b.rechteck(0, 0, 64, 14, HIMMEL)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    for t, x, y, r, c in HIMMELSKNALL:
        aufstieg(b, f - t + 12, x, y, 13, 12)
        feuerblume(b, f - t, x, y, c, r, 30)
    hop = huepft(f, 2, 9) if f >= WEIT + 8 else 0
    katersitzt(b, 55, 13, f, augen="zu" if (f // 16) % 4 == 3 else "auf")
    maus(b, 43, 13 - hop, f, links=True, schal=(255, 214, 60))


def extra(bild, f, leer):
    from _fundus import ebene
    if f < WECHSEL:
        nah(bild, f)
    else:
        weit(bild, f)
        q = (f - WECHSEL) / (WEIT - WECHSEL)
        if q < 1:                                       # der Blick geht zurück: das große Gesicht schrumpft auf den Kater zusammen
            alt = ebene()
            nah(alt, f)
            p = 1 - 0.82 * weich(f, WECHSEL, WEIT)
            cx, cy = 31.5 + (55 - 31.5) * weich(f, WECHSEL, WEIT), 7.5 - 1 * weich(f, WECHSEL, WEIT)
            for y in range(16):
                for x in range(64):
                    sx, sy = round(31.5 + (x - cx) / p), round(7.5 + (y - cy) / p)
                    if 0 <= sx < 64 and 0 <= sy < 16 and alt.px[sy][sx] is not None:
                        bild.px[y][x] = alt.px[sy][sx]


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
