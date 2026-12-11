"""Opa schaufelt und kratzt das Auto frei. Da steigt die Nachbarin ein und fährt davon – seins steht noch daneben."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "auto_freikratzen"
TITEL = "Das falsche Auto"
MODELL = "Opus 5.5"

AUTO = ["......rrrrrrr......", ".....rffffrfffr....", "....rfffffrffffr...", "..rrrrrrrrrrrrrrrr.", ".rrrrrrrrrrrrrrrrrl", ".rrrrrrrrrrrrrrrrrr", "..rooorrrrrrooorrr.", "...ooo......ooo...."]
SCHNEE = ["....wwwwwwwwwww....", "...wwwwwwwwwwwwww..", "..wwwwwwwwwwwwwwww.", ".wwwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwwwww"]
GLAS = (110, 200, 255)
FERTIG, EIN, FAHRT = 124, 168, 180


def auto(bild, x, farbe, frei, licht=False, y=6):
    """Ein Auto; von links sind ``frei`` Spalten vom Schnee befreit."""
    f = {"r": farbe, "f": GLAS, "o": (70, 70, 90), "l": (255, 245, 170), "w": WEISS}
    bild.figur(x, y, AUTO, f)
    for dy, zeile in enumerate(SCHNEE):
        for dx, c in enumerate(zeile):
            if c == "w" and dx >= frei + dy % 2:
                bild.setze(x + dx, y - 1 + dy + (dy > 2), WEISS if dy < 4 or (dx + dy) % 6 else (190, 203, 238))
                if dy == 2:
                    bild.setze(x + dx, y + 2, WEISS)
    if licht:
        for k in range(8):
            bild.rechteck(x + 19 + k, y + 4 - k // 4, 1, 1 + k // 4 * 2, (110, 100, 60))


def extra(bild, f, leer):
    auto(bild, 41, (0, 110, 230), 0)
    frei = round(zwischen(f, 40, FERTIG - 6, 0, 22))
    x = 8 if f < FAHRT else round(8 + max(0, f - FAHRT) ** 2 * 0.03)
    if x < 64:
        wackelt = f // 3 % 2 if EIN <= f < FAHRT else 0
        auto(bild, x, ROT, frei, f >= EIN + 4, 6 - wackelt)


bilder = szene("schneefeld", [
    fig("opa", P(6, 72, **L), P(34, 8, **L), P(40, 8, bewegung="wackeln", **R), P(FERTIG - 4, 28, **R), P(FERTIG, 33, **R), P(EIN, 33, **L), P(FAHRT, 35, **L), P(FAHRT + 44, 35, bewegung="wackeln", **R), P(250, 35)),
    fig("mama", P(138, -6, **R), P(EIN - 8, 16, **R), P(EIN, 16, bewegung="wackeln", **R), P(EIN + 2, 16))],
    [eff("funken", 46, 70, 18, 4), eff("stern", FERTIG, 20, 18, 2), eff("herz", EIN + 4, 22, 18, 1), eff("frage", EIN + 4, 20, 35, 0), eff("ausruf", FAHRT + 26, 22, 35, 0)], ende=250, extra=extra)
