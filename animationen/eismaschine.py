"""Der Pinguin fährt mit der Eismaschine das Eis spiegelglatt. Kaum ist er fertig, stürmen die anderen darauf – und rutschen alle aus."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "eismaschine"
TITEL = "Die Eismaschine"
MODELL = "Opus 5.5"

MASCHINE = ["...........ss...", "...........s....", "bbbbbbbb...s....", "bbbbbbbbb..sss..", "bwwwwwwbbbbbbbb.", "bbbbbbbbbbbbbbby", "kkbbbbbbbbbbbbb.", "k..oo.....oo....", "...oo.....oo...."]
FARBEN = {"b": (0, 90, 220), "w": WEISS, "s": (150, 155, 180), "y": GELB, "k": (70, 70, 90), "o": (95, 95, 110)}
KRATZER = [(3, 14), (9, 15), (14, 13), (20, 14), (27, 15), (31, 13), (38, 14), (44, 15), (50, 13), (55, 14), (60, 15)]


def wo(f):
    return zwischen(f, 18, 118, -18, 68)


def hinten(bild, f, leer):
    glatt = wo(f) - 1
    for b in (bild, leer):
        b.rechteck(0, 13, 64, 3, (60, 115, 175))
        b.rechteck(0, 13, 64, 1, (130, 190, 235))
    for n, (x, y) in enumerate(KRATZER):
        neu = f >= 190 + n * 2
        if x > glatt and f < 130 or neu:
            bild.rechteck(x, y, 4, 1, (215, 235, 250))
            bild.setze(x + 1 + n % 2, y, (90, 150, 205))
    if 130 <= f < 190:                          # es blitzt vor Sauberkeit
        g = (f - 130) * 2 % 80
        for y in range(13, 16):
            bild.rechteck(g - y, y, 2, 1, WEISS)


def extra(bild, f, leer):
    if 18 <= f < 120:
        x = round(wo(f))
        z, farben = gestalt("pinguin")
        bild.figur(x + 5, 1, z[:7], farben)
        bild.figur(x, 5, MASCHINE, FARBEN)
    for k, (name, x) in enumerate((("kind_rot", 8), ("kind_gelb", 23), ("kind_pink", 38))):
        if 184 + k * 5 <= f < 232:
            z, farben = gestalt(name, liegend=True)
            bild.figur(x + 8, 14 - len(z), z, farben)


def laeufer(name, k, x):
    t = 146 + k * 8
    ab = 184 + k * 5
    return fig(name, P(t, -8, y=12, **R), P(ab - 10, x, y=12, **R), P(ab, x + 9, y=12, haltung="jubelt", bewegung="wackeln", **R))


bilder = szene("schneefeld", [
    laeufer("kind_pink", 0, 38), laeufer("kind_gelb", 1, 23), laeufer("kind_rot", 2, 8),
    fig("pinguin", P(200, 72, y=12, **L), P(222, 57, y=12, **L), P(254, 57, y=12))],
    [eff("stern", 122, 22, 14, 4), eff("stern", 130, 22, 46, 4), eff("ausruf", 182, 14, 46, 1), eff("ausruf", 188, 14, 30, 1), eff("ausruf", 194, 14, 16, 1), eff("frage", 224, 22, 57, 0)], hinten=hinten, extra=extra)
