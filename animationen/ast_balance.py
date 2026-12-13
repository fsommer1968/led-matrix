"""Die Katze balanciert vorsichtig über einen langen, verschneiten Ast. Bei jedem Schritt rieselt ein Häufchen Schnee herunter – genau auf den Hund, der unten wartet."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "ast_balance"
TITEL = "Balance auf dem Ast"
MODELL = "Opus 5.5"

AST = 7
WEISS, HOLZ = (240, 245, 255), (100, 60, 30)


def kx(f):
    return min(50, -4 + f * 0.3)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(0, AST, 58, 1, HOLZ)
        b.rechteck(58, 0, 4, 13, HOLZ)
    for x in range(0, 58, 2):                           # Schnee auf dem Ast
        if x > kx(f) + 2:
            bild.rechteck(x, AST - 1, 2, 1, WEISS)


def extra(bild, f, leer):
    for t in range(0, f, 12):
        u = f - t
        x = round(kx(t)) + 3
        if 0 <= u < 12 and x > 2:
            bild.setze(x, AST + 1 + u // 2, WEISS)


bilder = szene("kammer", [
    fig("kater", P(0, -6, y=AST - 1, **R), P(180, 50, y=AST - 1, **R), P(190, 50, y=AST - 1, haltung="sitzt", **R), P(240, 50, y=AST - 1, haltung="sitzt", **R)),
    fig("hund", P(0, -10, **R), P(180, 44, **R), P(185, 44, haltung="sitzt", **R), P(240, 44, haltung="sitzt", **R))],
    [eff("frage", 90, 25, 30, 0), eff("herz", 200, 30, 50, 0)], ende=240, hinten=hinten, extra=extra)
