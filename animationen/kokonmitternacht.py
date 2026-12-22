"""Der kleinen Raupe ist das Knallen zu laut, sie wickelt sich ein, bis nichts mehr von ihr zu sehen ist. Um Mitternacht platzt die Hülle auf, und heraus kommt ein großer Schmetterling mit Flügeln so bunt wie das Feuerwerk."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _form import oval
from _stell import bluete, platzer, zu

NAME = "kokonmitternacht"
TITEL = "Der Mitternachtsschmetterling"
MODELL = "Opus 5.6"

HIMMEL = (16, 20, 82)
AST = (190, 116, 58)
HELL, DUNKEL, HUELLE, HUELLE_D = (190, 235, 70), (50, 185, 80), (238, 226, 196), (184, 160, 120)
KX = 30                                                 # hier hängt die Hülle
KOMMT, SCHRECK, SPINNT, ZUGEHUELLT, WACKELT, PLATZT, ENTFALTET, FLIEGT, ENDE = 4, 40, 52, 92, 116, 136, 160, 172, 246
FEUER = [(26, 50, 7, (255, 90, 120)), (48, 10, 8, (90, 220, 255)), (70, 52, 8, (255, 220, 80)), (96, 10, 7, (190, 130, 255)), (PLATZT - 4, 52, 7, (255, 90, 120)), (PLATZT + 4, 9, 8, (110, 240, 130))]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 4, 46, 1, AST)
        b.rechteck(0, 5, 14, 1, AST)
        b.rechteck(46, 3, 3, 1, AST)
    for t, x, y, c in FEUER:
        bluete(bild, f, t, x, y, c, HIMMEL, 5)


def raupe(bild, f):
    """Sie kriecht auf dem Ast entlang, Buckel für Buckel."""
    if f >= ZUGEHUELLT:
        return
    p = weich(f, KOMMT, SCHRECK - 6)
    x = -4 + (KX + 8) * p
    zittert = (f // 2) % 2 if SCHRECK <= f < SPINNT else 0
    q = weich(f, SPINNT, SPINNT + 14)                   # dann lässt sie sich kopfunter hängen
    n = 5
    for k in range(n - 1, -1, -1):
        geht = 0 < p < 1
        bx = x - 3.2 * k + zittert
        by = 2 - (round(max(0, 1.2 * math.sin(f * 0.35 + k * 1.3))) if geht and k else 0)
        hx, hy = KX, 6 + 2 * (n - 1 - k) if k else 13.5
        cx, cy = bx + (hx - bx) * q, by + (hy - by) * q
        scheibe(bild, cx, cy, 1.3 if k else 1.5, HELL if k % 2 == 0 else DUNKEL)
        if k == 0:
            s = 1
            for d in (-1, 1):
                bild.setze(round(cx) + d, round(cy) + (-2 if q < 0.5 else 2), (255, 120, 60))
            if zu(f, 40) or SCHRECK + 6 <= f < SPINNT:
                bild.setze(round(cx) + s, round(cy), DUNKEL)
            else:
                bild.setze(round(cx) + s, round(cy), (15, 15, 30))
                bild.setze(round(cx) - 1, round(cy), (15, 15, 30))


def huelle(bild, f):
    """Faden um Faden wächst die Hülle von oben nach unten."""
    if f < SPINNT + 12 or f >= PLATZT:
        return
    p = weich(f, SPINNT + 12, ZUGEHUELLT)
    unten = round(5 + 10 * p)
    dx = 0
    if WACKELT <= f:
        dx = round((1 + (f - WACKELT) / 14) * math.sin(f * 0.8))
    for y in range(5, unten + 1):
        halb = 3.6 * math.sqrt(max(0, 1 - ((y - 10) / 5.8) ** 2))
        halb = max(0.6, halb)
        s = round(dx * (y - 5) / 10)
        bild.rechteck(round(KX - halb) + s, y, 2 * round(halb) + 1, 1, HUELLE if (y + (1 if p < 1 else 0)) % 3 else HUELLE_D)
    if p < 1:                                           # der Faden kreist
        w = f * 0.9
        bild.rechteck(round(KX + 4 * math.cos(w)), unten, 2, 1, (255, 255, 255))


FLUEGEL = [((255, 80, 120), 1.0), ((255, 220, 70), 0.72), ((80, 210, 255), 0.42)]


def falter(bild, f):
    if f < PLATZT:
        return
    gross = weich(f, PLATZT + 2, ENTFALTET)
    if f < FLIEGT:
        x, y, schlag = KX, 9, 1.0
        if f >= ENTFALTET:
            schlag = 0.75 + 0.25 * math.cos((f - ENTFALTET) * 0.5)
    else:
        u = f - FLIEGT
        x = KX + 17 * math.sin(u * 0.075)
        y = 8 + 1.2 * math.sin(u * 0.15)
        schlag = 0.68 + 0.32 * math.cos(u * 0.42)
    for c, r in FLUEGEL:                                # Ringe wie Feuerwerksblüten
        for s in (-1, 1):
            b = max(0.6, 6.0 * r * gross * schlag)
            oval(bild, x + s * (1 + 5.6 * gross * schlag), y - 2.4 * gross, b, 4.0 * r * gross, c)
            oval(bild, x + s * (1 + 4.0 * gross * schlag), y + 3.6 * gross, max(0.5, 4.0 * r * gross * schlag), 2.8 * r * gross, c)
    xr, yr = round(x), round(y)
    bild.rechteck(xr, yr - 3, 1, 8, (60, 34, 80))       # Leib, Kopf, Fühler
    bild.rechteck(xr - 1, yr - 4, 3, 2, (60, 34, 80))
    bild.setze(xr - 1, yr - 4, (255, 255, 255))
    bild.setze(xr + 1, yr - 4, (255, 255, 255))
    for s in (-1, 1):
        bild.setze(xr + s, yr - 5, (240, 200, 120))
        bild.setze(xr + 2 * s, yr - 6, (240, 200, 120))


def extra(bild, f, leer):
    raupe(bild, f)
    huelle(bild, f)
    falter(bild, f)
    platzer(bild, f, PLATZT, KX, 9, HUELLE, 10, 14)
    platzer(bild, f, PLATZT + 2, KX, 9, (255, 255, 255), 7, 10)


bilder = szene("kammer", [], [eff("ausruf", SCHRECK, 12, 38, 8), eff("ausruf", WACKELT + 4, 12, 40, 7), eff("herz", FLIEGT + 24, 28, 58, 5)], ende=ENDE, hinten=hinten, extra=extra)
