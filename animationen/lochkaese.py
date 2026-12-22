"""Die Maus hat kein Konfetti, da hüpft sie auf den großen Locher, und mit jedem Sprung schnippt ein Pünktchen aus dem gelben Papier. Sie wirft alle hoch in die Luft, und übrig bleibt ein gelbes Blatt voller Löcher, das die anderen Mäuse für einen Käse halten."""
import math

from basis import BUNT
from szene import szene
from _buehne import huepft, weich
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "lochkaese"
TITEL = "Der Lochkäse"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (30, 40, 120), (190, 112, 60), (112, 62, 34)
PAPIER, PAPIER_D, RAND = (255, 220, 60), (225, 170, 30), (255, 244, 170)
LOCHER, LOCHER_H, LOCHER_D = (235, 70, 90), (255, 150, 160), (150, 34, 56)
PX, PY, PB, PH = 36, 2, 18, 11                          # das große Blatt steht aufrecht
# (dx, dy, Größe) der Löcher in der Reihenfolge, in der sie entstehen
LOECHER = ((2, 2, 2), (2, 7, 3), (7, 4, 3), (7, 9, 2), (12, 2, 2), (12, 6, 3), (15, 10, 1), (15, 4, 2))
T0, TAKT = 30, 13
FERTIG = T0 + len(LOECHER) * TAKT
WIRFT, KOMMEN, BEISST, MERKT, ENDE = FERTIG + 14, FERTIG + 44, FERTIG + 60, FERTIG + 84, 254
LX = 24                                                 # Locher: Mitte


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=BODEN, dunkel=BODEN_D)


def blatt_x(f):
    """Das Blatt wandert durch den Locher: Beim Sprung liegt die Stelle des neuen Lochs genau unter dem Stempel."""
    weg = [(4, 66)] + [(T0 + k * TAKT, LX + 7 - LOECHER[k][0]) for k in range(len(LOECHER))]
    for k, ((t0, a), (t1, b)) in enumerate(zip(weg, weg[1:])):
        if f < t1:
            return a + (b - a) * weich(f, t0 + (4 if k else 0), t1 - 2)
    return weg[-1][1] + (PX - weg[-1][1]) * weich(f, FERTIG - 8, FERTIG + 4)


def punkt(bild, x, y, k):
    bild.rechteck(round(x), round(y), 2, 2, BUNT[(k * 2) % len(BUNT)])


def extra(bild, f, leer):
    n = sum(f >= T0 + k * TAKT for k in range(len(LOECHER)))
    # das Blatt
    wackelt = (f // 2) % 2 if BEISST <= f < BEISST + 18 else 0
    px = blatt_x(f) + wackelt
    bild.rechteck(round(px), PY, PB, PH + 1, PAPIER)
    bild.rechteck(round(px), PY, PB, 1, RAND)
    bild.rechteck(round(px) + PB - 1, PY, 1, PH + 1, PAPIER_D)
    for dx, dy, g in LOECHER[:n]:
        bild.rechteck(round(px) + dx, PY + dy, g, g if dy + g <= PH + 1 else 1, WAND)
    # der Locher: Fuß, Säule und Hebel; der Hebel kippt beim Sprung
    druck = any(0 <= f - (T0 + k * TAKT) < 4 for k in range(len(LOECHER)))
    da = f < KOMMEN
    lx = LX - 40 * weich(f, FERTIG + 30, KOMMEN)
    if da:
        bild.rechteck(round(lx) - 10, 12, 22, 2, LOCHER_D)
        bild.rechteck(round(lx) + 6, 7, 4, 5, LOCHER)
        h0 = 9 if druck else 7                          # linkes Ende des Hebels
        for k in range(18):
            y = h0 + (6 - h0) * k / 17
            bild.rechteck(round(lx) - 9 + k, round(y), 1, 2, LOCHER_H if k < 6 else LOCHER)
        bild.rechteck(round(lx) - 3, 10, 2, 2, (200, 206, 235))      # die Feder
    # Pünktchen springen aus dem Papier auf einen Haufen links
    for k in range(len(LOECHER)):
        t = T0 + k * TAKT
        zx, zy = 1 + (k * 3) % 8, 12 - 2 * (k // 4)
        if f >= t:
            if f < WIRFT:
                p = min(1, (f - t) / 14)
                x, y = bogen(p, LX + 4, 6, zx, zy, 1.4)
                punkt(bild, x, max(0, y), k)
            else:                                       # hoch in die Luft damit!
                for r in range(2):
                    u = f - WIRFT - 2 * r - k % 3
                    if u < 0:
                        continue
                    q = k + 8 * r
                    ziel = 1 + (q * 11) % 34            # so weit fliegt es auseinander
                    oben = 1 + (q * 5) % 7
                    if u < 14:
                        x, y = 6 + (ziel - 6) * u / 14, 11 + (oben - 11) * math.sin(u / 14 * math.pi / 2)
                    else:
                        x, y = ziel + math.sin(u * 0.2 + q), oben + (u - 14) * (0.16 + 0.03 * (q % 4))
                    if y < 13:
                        punkt(bild, x, y, q)
                    else:
                        bild.rechteck(round(ziel), 13, 2, 1, BUNT[(q * 2) % len(BUNT)])
    # die Maus hüpft auf dem Hebel
    if f < 22:
        x, y, links = -5 + 19 * weich(f, 2, 20), 13, False
        y -= (f // 4) % 2
        if f >= 12:
            y = 13 - 6 * weich(f, 12, 22)
    elif f < FERTIG:
        u = (f - T0) % TAKT if f >= T0 - TAKT else 0
        fl = u / TAKT
        x, links = LX - 7, False
        boden = 8 if u < 4 and f >= T0 else 6
        y = boden - (4 * 3.2 * fl * (1 - fl) if f >= T0 - TAKT else 0)
    else:
        p = weich(f, FERTIG, FERTIG + 10)
        x, links = LX - 7 - 5 * p, False
        y = 6 + 7 * p - 3 * math.sin(math.pi * p)
        if f > WIRFT:
            y = 13 - huepft(f, 3, 9)
        if f > KOMMEN:
            x += 4 * weich(f, KOMMEN, KOMMEN + 10)
    maus(bild, x, max(5, y), f, links=links, schal=(110, 230, 140))
    # zwei andere Mäuse wittern Käse und beißen hinein
    if f >= KOMMEN:
        p = weich(f, KOMMEN, BEISST)
        merkt = f >= MERKT
        kaut = BEISST <= f < MERKT and (f // 4) % 2
        maus(bild, 70 - 12 * p + (2 if merkt else 0), 13, f, links=True, schal=(255, 120, 190), zu_=kaut, versatz=8)
        x2 = -6 + 38 * p - (3 if merkt else 0)
        if p < 1:
            x2 = min(x2, 32)
        maus(bild, x2, 13 - ((f // 3) % 2 if p < 1 else 0), f, schal=(255, 160, 60), zu_=kaut, versatz=3)
        if BEISST + 4 <= f:                             # Bissspuren
            bild.rechteck(PX, 9, 1, 3, WAND)
            bild.rechteck(PX + PB - 2, 9, 2, 3, WAND)
        if kaut:
            bild.setze(PX - 1, 8, PAPIER)
            bild.setze(PX + PB + 1, 8, PAPIER)
        if merkt and f < MERKT + 24:                    # Papier! Fragezeichen über beiden
            for bx in (x2 - 1, 59):
                for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
                    bild.setze(bx + dx, 1 + dy, (255, 120, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
