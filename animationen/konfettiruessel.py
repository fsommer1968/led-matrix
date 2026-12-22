"""Der Elefant saugt mit dem Rüssel das ganze Konfetti vom Boden auf, da kitzelt es ihn, und er muss niesen. Heraus kommt ein riesiges buntes Feuerwerk, das als Konfetti wieder herunterrieselt."""
import math

from szene import eff, szene
from basis import mischen

NAME = "konfettiruessel"
TITEL = "Der Konfettirüssel"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (6, 8, 40), (225, 233, 255), (118, 134, 192)
F = {"g": (128, 138, 178), "d": (92, 100, 146), "p": (225, 120, 150), "k": (8, 8, 18), "w": (250, 250, 255), "l": (200, 205, 225)}
ELEFANT = ["...ggggggggg..gggggg..", "..gggggggggggggggggggg.", ".gggggggggggdddddgggggg", "ggggggggggggdpppddggggg", "gggggggggggddpppddggggg", "ggggggggggggdpppddggggg", "d.gggggggggggdpddgggggg",
           "d.ggggggggggggddggggwg.", "..ggggggggggggggggg.ww.", "..ggggggggggggggg......", "..gggg.dddd.gggg.......", "..gggg.dddd.gggg.......", "..llll......llll......."]
EX, EY = 1, 1
BUNT = [(255, 30, 40), (255, 210, 0), (0, 160, 255), (40, 230, 80), (255, 60, 190), (180, 90, 255), (255, 120, 0)]
SAUGT, SATT, KITZELT, HATSCHI, PLATZT, RIESELT, ENDE = 18, 88, 92, 128, 136, 166, 232
# die Rüsselbahn als Stützpunkte ab dem Kopf, dazu die Spitze
HAENGT = [(23, 6), (27, 8), (28, 11), (30, 12)]
KRAUS = [(23, 6), (28, 7), (30, 4), (27, 3)]
HOLT = [(23, 6), (27, 6), (28, 3), (26, 1)]
HOCH = [(23, 5), (28, 5), (32, 3), (35, 2)]
# Konfetti: Platz am Boden, Zeile, Farbe
N = 24
UNTEN = (36, 38, 39, 41, 42, 43, 45, 46, 48, 49, 50, 52, 53, 55, 56, 57, 59, 60)
BODEN = sorted([(x, 13, BUNT[k * 3 % 7]) for k, x in enumerate(UNTEN)] + [(x, 12, BUNT[(k * 2 + 1) % 7]) for k, x in enumerate((39, 42, 46, 50, 53, 57))])


def ruessel(bild, form, dx=0, dick=None):
    pkt = [(x + dx, y) for x, y in form]
    n = 0
    for (x0, y0), (x1, y1) in zip(pkt, pkt[1:]):
        schritte = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(schritte + 1):
            x, y = round(x0 + (x1 - x0) * i / schritte), round(y0 + (y1 - y0) * i / schritte)
            b = 3 if n < 4 else 2
            bild.rechteck(x, y, 2, b, F["g"])
            if dick is not None and dick <= n < dick + 2:   # ein Schnipsel wandert als Beule hinauf
                bild.rechteck(x, y - 1, 2, min(b + 2, 15 - y), F["g"])
            n += 1
    return n


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    for x, y, c in BODEN:
        leer.setze(x, y, c)


def konfetti(bild, f):
    for k, (x, y, c) in enumerate(BODEN):
        los = SAUGT + 4 + k * 2.5
        if f < los:
            bild.setze(x, y, c)
        elif f < los + 9:                               # fliegt in den Rüssel
            p = (f - los) / 9
            bild.setze(x + (32 - x) * p, y + (12 - y) * p - 2.5 * math.sin(p * math.pi), c)
        elif f < HATSCHI:
            continue
        elif f < PLATZT:                                # schießt als bunter Strahl heraus
            p = (f - HATSCHI) / (PLATZT - HATSCHI) - (k % 6) * 0.1
            if p > 0:
                bild.setze(37 + 11 * p, 2 + 5 * p + (k % 3 - 1) * p, c)
        else:
            aussen = k % 3 != 0
            w = k * 2 * math.pi / N + 0.1
            u = f - PLATZT
            r = min(1, 0.2 + u * 0.08)
            rx, ry = (13 * r, 6.2 * r) if aussen else (7 * r, 3.6 * r)
            zx, zy = 50 + rx * math.cos(w), 6.5 + ry * math.sin(w)
            if f < RIESELT:
                if u < 24:                              # Strahlen aus der Mitte
                    bild.linie(round(50 + rx * 0.45 * math.cos(w)), round(7 + ry * 0.45 * math.sin(w)), round(zx), round(zy), mischen(HIMMEL, c, 0.45 if u > 14 else 0.8))
                bild.rechteck(round(zx), round(zy), 2 if aussen else 1, 1, c)
            else:                                       # und rieselt wieder auf seinen Platz
                p = min(1, (f - RIESELT) / (26 + k % 5 * 5))
                sx = math.sin(f * 0.2 + k) * 1.2 * (1 - p)
                bild.setze(zx + (x - zx) * p + sx, zy + (y - zy) * p, c)


def extra(bild, f, leer):
    bebt = KITZELT + 8 <= f < HATSCHI
    dx = (f // 2) % 2 if bebt else -1 if f >= HATSCHI - 6 and f < HATSCHI else 1 if HATSCHI <= f < HATSCHI + 8 else 0
    y = EY - (round(abs(math.sin(f * 0.25))) if f >= RIESELT + 14 else 0)
    konfetti(bild, f)
    if f < SAUGT - 6:
        form = KRAUS
    elif f < SATT:
        form = HAENGT
    elif f < HATSCHI - 14:
        form = KRAUS
    elif f < HATSCHI:
        form = HOLT
    elif f < RIESELT:
        form = HOCH
    else:
        form = KRAUS if (f // 14) % 2 else HOCH
    form = [(a, b + y - EY) for a, b in form]
    dick = None
    if SAUGT + 12 <= f < SATT:
        dick = 14 - (f % 8) * 2
    ruessel(bild, form, dx, dick)
    bild.figur(EX + dx, y, ELEFANT, F)
    ax, ay = EX + dx + 19, y + 3                        # Auge
    if HATSCHI - 14 <= f < HATSCHI + 12 or bebt and (f // 5) % 2 or f >= RIESELT + 14 and f % 40 < 30:
        bild.rechteck(ax, ay + 1, 3, 1, F["k"])
    else:
        bild.rechteck(ax + 1, ay, 2, 2, F["k"])
        bild.setze(ax + 2, ay, F["w"])
    if HATSCHI <= f < PLATZT + 8:                     # der Luftstoß
        bild.rechteck(EX + dx + 19, y + 8, 2, 2, (170, 20, 40))


bilder = szene("kammer", [], [eff("ausruf", KITZELT + 4, 16, 34, 3), eff("note", RIESELT + 22, 34, 45, 4)], ende=ENDE, hinten=hinten, extra=extra)
