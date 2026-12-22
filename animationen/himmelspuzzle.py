"""Der ganze Nachthimmel ist ein Puzzle, nur ein Teil in der Mitte fehlt noch, und die Maus findet es unter dem schlafenden Hund. Als sie es einsetzt, wird das Bild lebendig, und das Feuerwerk platzt in allen Farben."""
from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import schlaf
from _gestalten import maus
from _raffen import gerafft
from _stell import stell
from _strahlen import strahlen

NAME = "himmelspuzzle"
TITEL = "Das Himmelspuzzle"
MODELL = "Opus 5.6"

NACHT, HELL, DUNKEL, LOCH = (12, 18, 70), (44, 62, 160), (22, 32, 104), (206, 160, 112)
SCHNEE, SCHATTEN = (228, 236, 252), (130, 148, 210)
BREIT = 13                                              # ein Teil ist 13 breit und 7 hoch
FEHLT = (2, 1)                                          # Spalte und Reihe des fehlenden Teils
SUCHT, FINDET, ZIEHT, HEBT, SITZT, LEBT, ENDE = 6, 74, 82, 116, 142, 154, 254


def gehoert(x, y):
    """Zu welchem Teil (Spalte, Reihe) gehört dieser Punkt? Jedes Teil hat oben und links eine Nase."""
    c, r = x // BREIT, 0 if y < 7 else 1
    yc = 3 if r == 0 else 10
    k = (x + 3) // BREIT                                # Nase nach links ins Nachbarteil
    if k > c and abs(y - yc) <= (0 if x == BREIT * k - 1 else 1):
        return k, r
    d = abs(x - (BREIT * c + 6))                        # Nase nach oben
    if r == 0 and (y == 6 and d == 0 or y in (4, 5) and d <= 1):
        return c, 1
    return c, r


def gemalt(x, y):
    """Der gemalte Himmel: zweifarbige Teile und in der Mitte eine große Feuerwerksblume."""
    c, r = gehoert(x, y)
    dx, dy = x - 32, y - 7
    a, b = abs(dx), abs(dy)
    if a <= 1 and b <= 1:
        return (255, 250, 220)
    if (a <= 0 or b <= 0 or a == b) and max(a, b) <= 6:
        return (255, 100, 130) if max(a, b) > 4 else (255, 200, 70)
    return HELL if (c + r) % 2 else DUNKEL


GEMALT = [[gemalt(x, y) for x in range(64)] for y in range(14)]
LUECKE = [[gehoert(x, y) == FEHLT for x in range(64)] for y in range(14)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    if f < LEBT:
        auf = weich(f, SITZT, LEBT)                     # die Fugen verschwinden, alles wird Nacht
        for y in range(14):
            for x in range(64):
                c = LOCH if f < SITZT and LUECKE[y][x] else GEMALT[y][x]
                bild.px[y][x] = mischen(c, NACHT, round(auf * 4) / 4) if c in (HELL, DUNKEL) else c
        return
    gelb, rosa, blau, gruen = (255, 210, 70), (255, 100, 140), (90, 200, 255), (110, 240, 130)
    for x, y, t, farben, r in ((32, 7, 0, (gelb, rosa), 7), (22, 5, 16, (blau, gelb), 5), (43, 6, 30, (gruen, blau), 6), (28, 6, 46, (rosa, gelb), 6), (41, 5, 58, (gelb, gruen), 5), (31, 7, 72, (gelb, rosa), 7)):
        strahlen(bild, f, LEBT + t, x, y, farben, r, NACHT, 26)


def teil(bild, x, y, hoehe):
    """Das Puzzleteil, linke obere Ecke (x, y); hoehe 10: aufrecht mit Nase oben, 2: es liegt noch flach."""
    for dy in range(hoehe):
        yy = 4 + int((dy + 0.5) * 10 / hoehe) if hoehe > 3 else 9 + dy
        for dx in range(-3, BREIT):
            if LUECKE[yy][26 + dx]:
                bild.setze(x + dx, y + dy, GEMALT[yy][26 + dx])


def extra(bild, f, leer):
    # der schlafende Hund liegt auf dem Teil
    wach = f >= ZIEHT + 26
    hoch = 2 if f < ZIEHT + 20 else 0
    if f < HEBT:
        zug = 24 * weich(f, ZIEHT, HEBT - 4)
        ruck = (f // 3) % 2 if ZIEHT <= f < ZIEHT + 14 else 0
        tx = 48 - zug + ruck
        teil(bild, round(tx), 12, 2)
    if not wach:
        stell(bild, "hund", 55, 13 - hoch, "liegt", 0, True)
        if f < ZIEHT:
            schlaf(bild, f, 48, 4, (255, 255, 255))
    else:
        stell(bild, "hund", 57, 13 - (huepft(f, 2, 8) if f > LEBT + 20 else 0), "sitzt", 0, True)
    # die Maus sucht, findet, zieht
    if f < FINDET:
        weg = ((SUCHT, -5), (24, 14), (34, 14), (50, 36), (60, 36), (FINDET, 42))
        x, laeuft = -5, False
        for (t0, a), (t1, b) in zip(weg, weg[1:]):
            if t0 <= f:
                x = a + (b - a) * min(1, (f - t0) / (t1 - t0))
                laeuft = a != b and f < t1
        maus(bild, x, 13 - ((f // 3) % 2 if laeuft else 0), f, 26 <= f < 34 or 52 <= f < 57)
    elif f < HEBT:
        tx = 48 - 24 * weich(f, ZIEHT, HEBT - 4)
        maus(bild, tx - 5 if f > ZIEHT - 4 else 42, 13 - ((f // 3) % 2 if f > ZIEHT + 14 else 0), f, False)
    elif f < SITZT:                                     # stellt es auf und schiebt es in die Lücke
        p = weich(f, HEBT, HEBT + 10)
        q = weich(f, HEBT + 12, SITZT)
        h = round(2 + 8 * p)
        teil(bild, round(24 + 2 * q), 14 - h, h)
        maus(bild, 17 + 2 * q, 13 - (f // 3) % 2, f)
    else:
        maus(bild, 19 - 7 * weich(f, SITZT, LEBT), 13 - (huepft(f, 2, 7) if f > LEBT else 0), f)


bilder = gerafft(szene("kammer", [], [eff("frage", 26, 14, 17, 4), eff("ausruf", FINDET - 6, 12, 38, 4)], ende=ENDE, hinten=hinten, extra=extra), 224)
