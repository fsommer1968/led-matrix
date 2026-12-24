"""Oben auf der Baumspitze sitzt der Stern, da kommt der kleine Engel geflogen und will auch dort sitzen. Er schubst den Stern hinunter, und der Stern schubst ihn hinunter, immer hin und her. Da schüttelt sich der Baum und lässt sich einfach eine zweite Spitze wachsen, und nun haben beide ihren Platz."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft
from _kramkiste import LAMPEN, sternkind
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _zettelkasten import engel

NAME = "baum_mit_zwei_spitzen"
TITEL = "Der Baum mit den zwei Spitzen"
MODELL = "Opus 5.6"

WAND, GRUEN, HELL, DUNKEL, WEISS = (112, 48, 104), (0, 140, 62), (60, 190, 96), (10, 30, 34), (255, 255, 255)
STUFEN = (0, 1, 2, 3, 2, 4, 6, 5, 9)
KOMMT, SCHUB1, SCHUB2, SCHUB3, SCHUETTELT, WAECHST, DA, ENDE = 20, 52, 84, 112, 134, 152, 190, 258
MITTE = 32


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)


def krone(b, x, dx, f):
    """Die Spitze des großen Baums; dx = so weit sind die beiden Spitzen von der Mitte auseinander."""
    for r, h in enumerate(STUFEN):
        for m in {x - dx, x + dx}:
            b.rechteck(m - h, 7 + r, 2 * h + 1, 1, GRUEN)
        if r in (3, 6, 8):
            for m in {x - dx, x + dx}:
                b.setze(m - h, 7 + r, HELL)
                b.setze(m + h, 7 + r, HELL)
    if dx:                                              # unten bleibt er ein einziger Baum
        for r in range(4, 9):
            b.rechteck(x - dx, 7 + r, 2 * dx + 1, 1, GRUEN)


def extra(bild, f, leer):
    ruettelt = SCHUETTELT <= f < WAECHST
    x = MITTE + ((1 if (f // 2) % 2 else -1) if ruettelt else 0)
    dx = round(wegpunkt(f, ((WAECHST, 0), (WAECHST + 24, 9))))
    krone(bild, x, dx, f)
    for k, (a, y) in enumerate(((-4, 13), (-7, 15), (3, 13), (6, 15), (-1, 15))):
        c = LAMPEN[k]
        bild.rechteck(x + a, y, 2, 1, c if (f // 9 + k) % 3 else tuple(v // 2 for v in c))
    if f >= SCHUETTELT - 4:                             # der Baum schaut hinauf
        for s in (-1, 1):
            e = x + (2 if s > 0 else -3)
            bild.rechteck(e, 11, 2, 2, WEISS)
            if f % 44 in (20, 21, 22):
                bild.rechteck(e, 11, 2, 2, GRUEN)
            else:
                bild.setze(e + (0 if s > 0 else 1), 11, DUNKEL)
    # wer sitzt gerade oben?
    froh = f >= DA
    # der Stern
    if f < SCHUB1:
        sx, sy = MITTE, 4
    elif f < SCHUB2 - 6:
        p = min(1, (f - SCHUB1) / 12)
        sx, sy = MITTE - 16 * p, 4 + 7 * p - 3 * 4 * p * (1 - p) * 0.3
    elif f < SCHUB3:
        p = min(1, (f - SCHUB2 + 6) / 10)
        sx, sy = MITTE - 16 * (1 - p), 11 - 7 * p - 4 * p * (1 - p) * 0.5
    elif f < DA - 16:
        p = min(1, (f - SCHUB3) / 12)
        sx, sy = MITTE - 16 * p, 4 + 7 * p - 3 * 4 * p * (1 - p) * 0.3
    else:
        p = min(1, (f - DA + 16) / 14)
        sx, sy = 16 + 7 * p, 11 - 7 * p - 4 * p * (1 - p) * 0.5
    # der Engel
    fliegt = True
    if f < SCHUB1:
        ex = wegpunkt(f, ((KOMMT - 14, 70), (SCHUB1 - 8, 45), (SCHUB1, 39)))
        ey = 8 - (f // 6) % 2
    elif f < SCHUB2:
        p = min(1, (f - SCHUB1) / 8)
        ex, ey, fliegt = 39 - 7 * p, 8 - p, p < 1
    elif f < SCHUB3 - 8:
        p = min(1, (f - SCHUB2) / 12)
        ex, ey = MITTE + 15 * p, 7 + 7 * p
        fliegt = p < 1
    elif f < SCHUETTELT:
        p = min(1, (f - SCHUB3 + 8) / 14)
        ex, ey = 47 - 15 * p, 14 - 7 * p
        fliegt = p < 1
    else:
        p = min(1, max(0, (f - WAECHST) / 24))
        ex, ey, fliegt = MITTE + 9 * p + (x - MITTE), 7, ruettelt or 0 < p < 1
    hop = huepft(f, 1, 10) if froh else 0
    sternkind(bild, sx, sy - hop, f, augen="zu" if froh and (f // 10) % 2 else "auf")
    engel(bild, ex, min(14, ey), f, fliegt=fliegt or froh and (f // 12) % 3 == 0)
    if SCHUB1 + 4 <= f < SCHUB2 - 10:
        ausruf(bild, 17, 1)
    if SCHUB2 + 10 <= f < SCHUB3 - 10:
        ausruf(bild, 47, 0)
    if froh and f > DA + 6:
        herzchen(bild, 32, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
