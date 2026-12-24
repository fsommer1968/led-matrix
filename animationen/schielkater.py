"""Eine einzige kleine Schneeflocke tanzt vom Himmel, und der große Kater schaut ihr nach, nach links und nach rechts und nach links. Da setzt sie sich mitten auf seine Nase, und er schielt und schielt, und dann muss er niesen. Die Flocke fliegt hoch in die Luft, und langsam kommt sie wieder herunter, genau auf seine Nase."""
import math

from szene import szene
from _buehne import weich
from _form import oval, strich
from _raffen import gerafft
from _schwenk import flaeche
from _spielkiste import vieleck

NAME = "schielkater"
TITEL = "Eine Flocke auf der Nase"
MODELL = "Opus 5.6"

NACHT = (16, 28, 104)
FELL, STREIF, WEISS, GRUEN, DUNKEL, ROSA = (255, 140, 40), (206, 84, 20), (255, 246, 232), (130, 240, 120), (24, 12, 40), (255, 96, 136)
STERNE = ((4, 3), (9, 11), (57, 2), (61, 9))
CX = 32
SITZT, KRIBBELT, HOLT, NIEST, WIEDER, ENDE = 92, 134, 146, 158, 224, 270


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)
    for b in (bild, leer):
        for x, y in STERNE:
            b.setze(x, y, (170, 184, 246))


def flocke_ort(f):
    """Weg der Flocke: sie tanzt um die Ohren herum, sitzt auf der Nase, fliegt hoch und kommt wieder."""
    if f < SITZT - 24:
        p = f / (SITZT - 24)
        s = math.sin(p * 3 * math.pi)
        return CX - 26 * s, -2 + 3 * min(1, p * 4) + 7 * abs(s) ** 2.2
    if f < SITZT:
        p = (f - SITZT + 24) / 24
        return CX + math.sin(p * 2 * math.pi), 1 + 10 * p
    if f < NIEST + 4:
        return CX, 11
    if f < NIEST + 16:
        return CX, 11 - 1.4 * (f - NIEST - 4)
    if f < NIEST + 30:
        return CX, -8
    p = min(1, (f - NIEST - 30) / (WIEDER - NIEST - 30))
    return CX + 1.4 * math.sin(p * 2 * math.pi), -3 + 14 * p


def flocke(b, x, y):
    x, y = round(x), round(y)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + dy, (255, 255, 255))
    for dx, dy in ((2, 0), (-2, 0), (0, -2), (0, 2), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        b.setze(x + dx, y + dy, (180, 220, 255))


def gesicht(b, f, fx, fy):
    holt = weich(f, HOLT, NIEST - 2) - weich(f, NIEST, NIEST + 3)
    ruck = weich(f, NIEST, NIEST + 3) - weich(f, NIEST + 10, NIEST + 18)
    lacht = f >= WIEDER + 14
    y0 = 1 - lacht + round(-1 * holt + 1 * ruck)
    zittert = 1 if KRIBBELT <= f < NIEST and (f // 3) % 2 else 0
    # Ohren, Kopf, Streifen, Schnauze
    for s in (-1, 1):
        vieleck(b, [(CX + s * 15.5, 8 + y0), (CX + s * 12.5, -2 + y0), (CX + s * 5, 5 + y0)], FELL)
        vieleck(b, [(CX + s * 13, 5 + y0), (CX + s * 12, 0.8 + y0), (CX + s * 8.6, 4 + y0)], (255, 170, 160))
    oval(b, CX, 10 + y0, 15.6, 7, FELL)
    for dx in (-3, 0, 3):
        b.rechteck(CX + dx, 3 + y0, 1, 2 + (dx == 0), STREIF)
    for s in (-1, 1):
        for k in (0, 1):
            b.rechteck(CX + s * 15 - (s > 0), 9 + 2 * k + y0, 2, 1, STREIF)
    oval(b, CX, 14 + y0, 7, 3.4, WEISS)
    # Augen: folgen der Flocke
    niest = NIEST - 6 <= f < NIEST + 16
    for s in (-1, 1):
        ex, ey = CX + s * 8, 7 + y0
        if niest:
            strich(b, [(ex - 2 * s - (s > 0), ey - 1), (ex + s, ey)], DUNKEL)
            strich(b, [(ex + s, ey), (ex - 2 * s - (s > 0), ey + 1)], DUNKEL)
            continue
        oval(b, ex, ey, 3, 2.6, GRUEN)
        wx, wy = fx - ex, fy - ey
        d = max(1, math.hypot(wx, wy))
        px, py = round(ex - 0.5 + 1.5 * wx / d), min(ey, round(ey - 1 + 1.2 * wy / d))
        lid = KRIBBELT <= f < NIEST and (f // 5) % 2
        b.rechteck(px, py + lid, 2, 3 - lid, DUNKEL)
        if f % 70 in (40, 41, 42) and not SITZT - 10 <= f < NIEST:
            oval(b, ex, ey, 3, 2.6, FELL)
            b.rechteck(ex - 2, ey, 5, 1, DUNKEL)
    # Nase, Mund und Schnurrhaare
    b.rechteck(CX - 2, 11 + y0, 5, 1, ROSA)
    b.rechteck(CX - 1, 12 + y0, 3, 1, ROSA)
    if NIEST <= f < NIEST + 12:
        b.rechteck(CX - 2, 15, 5, 1, (150, 20, 60))
    elif holt > 0.2:
        b.rechteck(CX - 1, 14 + y0, 3, 3, (150, 20, 60))
    elif lacht:                                         # am Ende lacht er
        b.rechteck(CX - 4, 14, 9, 1, DUNKEL)
        b.setze(CX - 5, 13, DUNKEL)
        b.setze(CX + 5, 13, DUNKEL)
        b.rechteck(CX - 2, 15, 5, 1, (255, 110, 140))
    else:
        b.setze(CX, 13 + y0, DUNKEL)
        b.rechteck(CX - 2, 14 + y0, 5, 1, DUNKEL)
    for s in (-1, 1):
        for k in (0, 1):
            strich(b, [(CX + s * 8, 13 + k * 2 + y0 - zittert), (CX + s * 15, 12 + k * 3 + y0 + zittert)], WEISS)


def extra(bild, f, leer):
    fx, fy = flocke_ort(f)
    # nach dem Niesen sucht er sie oben
    if f >= WIEDER + 14:
        fy -= 1
    gesicht(bild, f, fx, fy)
    flocke(bild, fx, fy)
    if NIEST <= f < NIEST + 14:
        u = f - NIEST
        for s in (-1, 1):
            for k in range(4):
                r = 4 + u * (1.4 + 0.25 * k)
                bild.setze(CX + s * r, 12 + (k - 1.5) * (0.6 + u * 0.12), (200, 236, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
