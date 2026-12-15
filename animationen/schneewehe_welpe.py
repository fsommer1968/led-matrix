"""Der Husky wälzt sich genüsslich im Schnee, und der kleine Welpe schaut ganz genau zu. Dann will er es nachmachen, springt in die hohe Schneewehe und ist verschwunden, bis er prustend wieder herausschaut."""
import baukasten as bk
from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "schneewehe_welpe"
TITEL = "Ab in die Schneewehe"
MODELL = "Opus 5.5"

HX, WX, WAELZT, SPRUNG, DRIN, RAUS = 12, 30, 20, 100, 114, 178
WEHE, KANTE, WEISS = (110, 130, 185), (200, 215, 240), (240, 245, 255)
FORM = (13, 12, 11, 10, 9, 8, 8, 7, 7, 7, 7, 7, 8, 8, 9, 10, 11, 12, 13)


def wehe(b):
    for x, oben in zip(range(42, 42 + len(FORM)), FORM):
        b.rechteck(x, oben, 1, 16 - oben, WEHE)
        b.setze(x, oben, KANTE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        wehe(b)


def gross(zeilen):
    """Figur doppelt so groß: jedes Pixel wird 2×2."""
    return [z for z in ("".join(c * 2 for c in r) for r in zeilen) for _ in (0, 1)]


def husky(bild, f):
    """Der große Husky (doppelte Größe): wälzt sich, steht auf, kommt später zur Wehe."""
    if WAELZT <= f < WAELZT + 56:
        haltung, x = "ruecken", HX + f // 3 % 2
    elif f < DRIN + 20 or f >= DRIN + 40:
        haltung, x = ("steht", HX) if f < DRIN + 20 else ("sitzt", 30)
    else:
        haltung, x = "geht", HX + (30 - HX) * (f - DRIN - 20) // 20
    zeilen, farben = gestalt("husky", haltung, f // 4 % len(bk.FIGUREN["husky"]["haltungen"][haltung]))
    zeilen = gross(zeilen)
    bild.figur(x - len(zeilen[0]) // 2, 14 - len(zeilen), zeilen, farben)


def extra(bild, f, leer):
    husky(bild, f)
    if DRIN <= f < RAUS:
        wehe(bild)
    for t in (DRIN, RAUS):                              # Schnee stiebt auf
        u = f - t
        if 0 <= u < 12:
            for k in range(5):
                bild.setze(46 + 3 * k, 6 - u // 2 - k % 2, WEISS)


bilder = szene("kammer", [
    fig("welpe", P(0, WX, haltung="sitzt", **L), P(SPRUNG - 10, WX, haltung="sitzt", **L), P(SPRUNG, WX, **R),
        P(DRIN, 51, y=19, bogen=7, **R), P(RAUS, 51, y=19, **R), P(RAUS + 8, 51, y=10, **R),
        P(RAUS + 14, 51, y=10, haltung="hechelt", **R), P(240, 51, y=10, haltung="hechelt", **L))],
    [eff("frage", SPRUNG - 20, 16, WX, 0), eff("frage", DRIN + 4, 20, HX + 4, 0),
     eff("ausruf", RAUS + 2, 16, 58, 0), eff("herz", RAUS + 26, 34, 40, 0)],
    ende=240, hinten=hinten, extra=extra)
