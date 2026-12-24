"""Die Maus formt einen Schneeball und wirft ihn genau auf uns zu, er wird größer und größer, und platsch, klebt er an der Scheibe, und alles ist weiß. Da wischt sie sich ein Loch hinein, und dahinter schaut ihr riesiges Gesicht heraus, sie erschrickt, dann lacht sie und drückt uns einen Kuss auf die Scheibe, der als rotes Herz kleben bleibt."""
import math

from szene import szene
from _buehne import scheibe, weich
from _form import mal, oval, strich
from _gestalten import maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import NACHT, SCHATTEN, SCHNEE, tanne
from basis import Bild

NAME = "treffer"
TITEL = "Volltreffer auf die Scheibe"
MODELL = "Opus 5.6"

WEISS, KANTE = (244, 248, 255), (196, 210, 246)
STERNE = ((5, 2), (19, 4), (42, 1), (58, 3))
FORMT, WURF, KLATSCH, WISCH, OFFEN, SCHRECK, LACHT, KUSS, ABDRUCK, ENDE = 22, 58, 82, 92, 134, 140, 160, 186, 200, 256
GRAU, ROSA, DUNKEL = (188, 192, 216), (255, 130, 165), (20, 14, 40)


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)


def wiese(b, f):
    """Draußen im Schnee: die kleine Maus formt ihren Ball."""
    for x, y in STERNE:
        b.setze(x, y, (190, 200, 250))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    tanne(b, 5, 13)
    tanne(b, 53, 13)
    formt = FORMT <= f < WURF - 8
    hop = 2 if WURF - 4 <= f < WURF + 4 else 0
    r = 1.2 + 1.3 * round(3 * weich(f, FORMT, WURF - 10)) / 3
    if FORMT <= f < WURF:                               # sie rollt ihn vor sich her und stemmt ihn dann hoch
        hebt = weich(f, WURF - 9, WURF - 2)
        scheibe(b, round(wegpunkt(f, ((FORMT, 24), (WURF - 10, 35))) + 1 - 4 * hebt), round(13 - r - (6 - r * 0.2) * hebt), r, (255, 255, 255))
    maus(b, wegpunkt(f, ((0, 14), (FORMT - 4, 18), (WURF - 10, 29))) + (1 if formt and (f // 3) % 2 else 0), 13 - hop, f, schal=(90, 230, 140))


def gross(b, f):
    """Die Maus ganz nah: das Gesicht füllt das Bild; nach dem Kuss rückt sie ein Stück zur Seite."""
    flaeche(b, NACHT)
    for x, y in STERNE:
        b.setze(x, y, (190, 200, 250))
    kuss = KUSS - 2 <= f < ABDRUCK + 2
    cx = 32 - round(9 * weich(f, ABDRUCK, ABDRUCK + 12))
    y0 = 1 if LACHT <= f < KUSS - 4 and (f // 5) % 2 else 0
    for s in (-1, 1):
        scheibe(b, cx + s * 13, 3 + y0, 5.3, GRAU)
        scheibe(b, cx + s * 13, 3 + y0, 3.3, ROSA)
    oval(b, cx, 9 + y0, 13, 8, GRAU)
    weit, lacht = SCHRECK - 6 <= f < LACHT, f >= LACHT
    for s in (-1, 1):
        ex = cx + s * 6
        if kuss or lacht and (f // 10) % 2:             # zugekniffen vor Lachen
            b.rechteck(ex - 2, 7 + y0, 5, 1, DUNKEL)
            b.setze(ex - 2, 8 + y0, DUNKEL)
            b.setze(ex + 2, 8 + y0, DUNKEL)
        elif weit:
            oval(b, ex, 7 + y0, 3, 3, (255, 255, 255))
            b.rechteck(ex - 1, 6 + y0, 2, 3, DUNKEL)
        else:
            b.rechteck(ex - 1, 5 + y0, 3, 4, DUNKEL)
            b.setze(ex + 1, 5 + y0, (255, 255, 255))
        for k in (0, 1):
            strich(b, [(cx + s * 9, 11 + k + y0), (cx + s * 18, 10 + 2 * k + y0)], (236, 240, 255))
    b.rechteck(cx - 2, 10 + y0, 4, 2, ROSA)
    b.setze(cx - 2, 10 + y0, (255, 200, 215))
    if weit:
        b.rechteck(cx - 1, 13 + y0, 2, 3, (120, 20, 60))
    elif kuss:
        mal(b, cx + 0.5, 15, [".r.r.", "rrrrr", ".rrr."], {"r": (255, 60, 110)})
    elif lacht:
        b.rechteck(cx - 4, 13 + y0, 8, 1, DUNKEL)
        b.rechteck(cx - 3, 14 + y0, 6, 2, (150, 20, 60))
        b.rechteck(cx - 1, 13 + y0, 2, 1, (255, 255, 255))
    else:
        b.rechteck(cx - 3, 13 + y0, 6, 1, DUNKEL)
    if lacht:
        for s in (-1, 1):
            b.rechteck(cx + s * 10 - (s < 0), 10 + y0, 2, 1, (255, 150, 170))


BREMSE = [3, 5, 2, 0, 4, 6, 3, 1, 0, 2, 5, 3, 1, 4, 2, 0]


def klecks(b, f):
    """Der Schnee an der Scheibe: er platzt auf und rutscht am Rand langsam ein wenig herunter."""
    u = f - KLATSCH
    r = 14 + min(30, u * 6)
    for y in range(16):
        for x in range(64):
            zacke = 3 * math.sin(math.atan2(y - 8, x - 34) * 9)
            if math.hypot(x - 34, (y - 8) * 1.3) <= r + zacke:
                b.px[y][x] = WEISS
    if u > 6:
        for k in range(16):                             # hellblaue Schlieren
            y = (BREMSE[k] * 2 + (u - 6) // 9 + k) % 15
            b.rechteck(4 * k + 1, y, 2, 1, KANTE)


# der Wischweg der Pfote: dreimal hin und her
WEG = ((14, 4), (50, 3), (50, 8), (14, 8), (14, 12), (50, 13), (32, 8))


def pfote(p):
    q = p * (len(WEG) - 1)
    k = min(len(WEG) - 2, int(q))
    (a, b), (c, d) = WEG[k], WEG[k + 1]
    return a + (c - a) * (q - k), b + (d - b) * (q - k)


GEWISCHT = [set()]


def gewischt(schritt):
    """Alle Bildpunkte, die nach so vielen Schritten blank gewischt sind."""
    while len(GEWISCHT) <= schritt:
        x, y = pfote(min(1, len(GEWISCHT) / (OFFEN - WISCH)))
        neu = set(GEWISCHT[-1])
        for py in range(16):
            for px in range(64):
                if math.hypot(px - x, (py - y) * 1.2) <= 4.4:
                    neu.add((px, py))
        GEWISCHT.append(neu)
    return GEWISCHT[schritt]


def extra(bild, f, leer):
    if f < KLATSCH + 6:
        wiese(bild, f)
        if WURF <= f < KLATSCH:                         # der Ball kommt auf uns zu
            p = (f - WURF) / (KLATSCH - WURF)
            r = 2.3 + 11 * p ** 2.4
            x, y = 32 + 2 * p, 6.5 - 5 * math.sin(math.pi * min(1, p * 0.9)) * (1 - p) - 0.5 * p
            scheibe(bild, x, y, r, WEISS)
            scheibe(bild, x - r * 0.3, y + r * 0.35, r * 0.4, KANTE)
        if f >= KLATSCH:
            klecks(bild, f)
        return
    nah = Bild(NACHT)
    gross(nah, f)
    if f < OFFEN + 1:
        klecks(bild, f)
        frei = gewischt(max(0, f - WISCH))
        for x, y in frei:
            bild.px[y][x] = nah.px[y][x]
        if f >= WISCH:                                  # die Pfote, die wischt
            x, y = pfote((f - WISCH) / (OFFEN - WISCH))
            oval(bild, x, y, 3, 2.4, GRAU)
            for k in (-1, 1):
                bild.setze(x + 2 * k, y - 1, ROSA)
            bild.rechteck(round(x) - 1, round(y), 3, 2, ROSA)
    else:
        klecks(bild, f)
        frei = gewischt(OFFEN - WISCH)
        for x, y in frei:
            bild.px[y][x] = nah.px[y][x]
    if f >= ABDRUCK:                                    # der Kuss bleibt als Herz an der Scheibe
        weg = weich(f, ABDRUCK, ABDRUCK + 12)
        mal(bild, round(32 + 21 * weg) + 0.5, round(15 - 3 * weg), [".rr.rr.", "rrrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."], {"r": (255, 60, 110)})


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
