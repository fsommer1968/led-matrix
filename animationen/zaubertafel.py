"""Auf der roten Zaubertafel zeichnet sich wie von selbst ein lachender Schneemann, dann daneben eine Sonne, und da schmilzt er zu einer Pfütze. Schnell wird die Tafel kräftig geschüttelt, und alles ist weg, beim zweiten Mal bekommt der Schneemann gleich einen großen Sonnenschirm dazu, und die Sonne ärgert sich."""
import math

from basis import mischen
from szene import szene
from _beiwerk import herz
from _buehne import weich
from _raffen import gerafft

NAME = "zaubertafel"
TITEL = "Die Zaubertafel"
MODELL = "Opus 5.6"

ROT, ROT_D, KNOPF = (225, 30, 50), (150, 14, 40), (250, 250, 255)
GRUND, STRICH = (34, 44, 70), (236, 242, 255)
SONNE, SCHIRM, WASSER, MOEHRE = (255, 205, 50), (255, 70, 110), (120, 200, 255), (255, 130, 30)
MANN1, SONNE1, SCHMILZT, PFUETZE, SCHUETTELT, LEER, MANN2, SCHIRM2, SONNE2, STRAHLT, ENDE = 8, 44, 70, 104, 116, 136, 142, 172, 192, 212, 254
MX, SX = 20, 49                                         # Schneemann, Sonne


def oval(cx, cy, rx, ry, von=0.0, n=64):
    """Punkte auf einer Ellipse, in einem Zug."""
    return [(cx + rx * math.cos(von + 2 * math.pi * k / n), cy + ry * math.sin(von + 2 * math.pi * k / n)) for k in range(n + 1)]


MANN = ["..xxxxx..", ".x.....x.", ".x.x.x.x.", ".x..oooo.", "..xxxxx..", ".x.....x.", "x...x...x", "x.......x", ".xxxxxxx."]


def mannzug():
    """Die Punkte des Strichmännchens in der Reihenfolge, in der man sie malt: Bauch, Kopf, Gesicht, Arme."""
    def ring(cy, r0, r1):
        q = [(x, y) for y in range(r0, r1 + 1) for x, c in enumerate(MANN[y]) if c == "x"]
        aussen = [(x, y) for x, y in q if y in (r0, r1) or x == min(a for a, b in q if b == y) or x == max(a for a, b in q if b == y)]
        return sorted(aussen, key=lambda t: math.atan2(t[1] - cy, t[0] - 4)), [t for t in q if t not in aussen]
    bauch, knoepfe = ring(6.5, 4, 8)
    kopf, augen = ring(2, 0, 4)
    p = [(MX - 4 + x, 4 + y) for x, y in bauch + kopf + augen + knoepfe]
    return p + [(MX - 5, 8), (MX - 6, 7), (MX - 7, 6), (MX + 5, 8), (MX + 6, 7), (MX + 7, 6)]


MANNZUG, NASE = mannzug(), [(MX, 7), (MX + 1, 7), (MX + 2, 7), (MX + 3, 7)]


def zerfliesst(m):
    """Der Schneemann wird mit m von 0 bis 1 zur Pfütze."""
    ry, ky = 2 * (1 - m) + 0.5 * m, 2 * (1 - m)
    by = 12 - ry
    p = oval(MX, by, 4 + 6 * m, ry, math.pi / 2)
    if ky > 0.6:
        hy = by - ry - ky + 0.2
        p += oval(MX, hy, 3 + 2 * m, ky, math.pi / 2) + ([(MX - 1, hy - 0.4), (MX + 1, hy - 0.4)] if m < 0.6 else [])
    return p


def sonne(boese=False, f=0):
    p = oval(SX, 6, 3, 3, -math.pi / 2, 40)
    p += [(SX - 1, 5), (SX + 1, 5)]
    p += [(SX - 1, 8 - 0.4), (SX, 7), (SX + 1, 8 - 0.4)] if boese else [(SX - 1, 7), (SX, 7.6), (SX + 1, 7)]
    for k in range(8):
        w = k * math.pi / 4
        r = 5
        p += [(SX + r * math.cos(w), 6 + r * math.sin(w))]
    return p


STANGE = MX + 9


def schirm():
    """Großer Sonnenschirm über dem Schneemann: Stange, dann das Dach in Streifen."""
    p = [(STANGE, y, KNOPF) for y in range(12, 3, -1)]
    for y, halb in ((3, 10), (2, 8), (1, 4)):
        for x in range(-halb, halb + 1):
            p.append((STANGE - 5 + x, y, SCHIRM if ((x + 20) // 3) % 2 else KNOPF))
    return p


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, GRUND)


def zug(b, punkte, p, farbe, dx=0, weg=0.0, stift=True):
    """Zeichnet den Anteil p des Linienzugs; weg = Anteil, der schon verwischt ist."""
    n = round(len(punkte) * p)
    for k, (x, y, *eigen) in enumerate(punkte[:n]):
        if weg and (k * 37 % 100) / 100 < weg:
            continue
        b.setze(round(x) + dx, y, eigen[0] if eigen else farbe)
    if stift and 0 < n < len(punkte):
        x, y = punkte[n - 1][:2]
        b.setze(round(x) + dx, y, (255, 255, 120))


def extra(bild, f, leer):
    dx = 0
    if SCHUETTELT <= f < LEER:
        dx = round(3 * math.sin((f - SCHUETTELT) * 1.25))
    weg = min(1, max(0, (f - SCHUETTELT) / (LEER - SCHUETTELT - 3)))
    if f < LEER:
        m = weich(f, SCHMILZT, PFUETZE)
        if m < 0.04:
            zug(bild, MANNZUG, min(1, max(0, (f - MANN1) / (SONNE1 - MANN1 - 8))), STRICH)
        else:
            zug(bild, zerfliesst(m), 1, mischen(STRICH, WASSER, round(m * 4) / 4), dx, weg)
        if m < 0.3 and f > SONNE1 - 8 or 0.3 <= m and f < SCHUETTELT + 8:     # die Möhre bleibt am Ende liegen
            zug(bild, NASE if m < 0.04 else [(x, min(11, 7 + 5 * m)) for x, _ in NASE], 1, MOEHRE, dx)
        zug(bild, sonne(f=f), min(1, max(0, (f - SONNE1) / (SCHMILZT - SONNE1 - 6))), SONNE, dx, weg)
        if SCHMILZT <= f < PFUETZE:                     # er schwitzt, und sie strahlt
            for k in range(2):
                u = (f + 7 * k) % 14
                bild.setze(MX - 7 + 14 * k, 4 + u * 0.6, WASSER)
            u = (f // 3) % 5
            for k in (0, 1):
                bild.rechteck(41 - 3 * u, 5 + 3 * k, 2, 1, SONNE)
    else:
        zug(bild, MANNZUG, min(1, max(0, (f - MANN2) / (SCHIRM2 - MANN2 - 5))), STRICH)
        if f > SCHIRM2 - 5:
            zug(bild, NASE, 1, MOEHRE)
        zug(bild, schirm(), min(1, max(0, (f - SCHIRM2) / (SONNE2 - SCHIRM2 - 3))), SCHIRM)
        boese = f >= STRAHLT + 12
        zug(bild, sonne(boese), min(1, max(0, (f - SONNE2) / (STRAHLT - SONNE2 - 4))), SONNE if not boese else (255, 120, 40))
        if f >= STRAHLT:                                # die Strahlen prallen ab
            u = (f // 3) % 4
            for k in (0, 1):
                bild.rechteck(42 - 2 * u, 5 + 3 * k, 2, 1, SONNE)
        if f > STRAHLT + 14:
            herz(bild, 7, 7 + (f // 10) % 2)
    # der rote Rahmen mit den beiden Drehknöpfen
    for x0, br in ((0, 3), (61, 3)):
        bild.rechteck(x0 + dx, 0, br, 16, ROT)
    if dx:
        bild.rechteck(0 if dx > 0 else 64 + dx, 0, abs(dx), 16, (0, 0, 0))
    bild.rechteck(max(0, dx), 0, 64 - abs(dx), 1, ROT)
    bild.rechteck(max(0, dx), 13, 64 - abs(dx), 3, ROT)
    bild.rechteck(max(0, dx), 15, 64 - abs(dx), 1, ROT_D)
    malt = MANN1 <= f < SCHMILZT - 6 or MANN2 <= f < STRAHLT - 4
    for k, x in enumerate((5, 57)):
        bild.rechteck(x + dx - 1, 13, 4, 2, KNOPF)
        w = (f // 3 + k) % 4 if malt else 0
        bild.setze(x + dx + (0, 1, 1, 0)[w], 13 + (0, 0, 1, 1)[w], (120, 124, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
