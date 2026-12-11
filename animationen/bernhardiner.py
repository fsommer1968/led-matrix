"""Ein Wanderer ist im Schnee stecken geblieben. Der Bernhardiner mit dem Fässchen findet ihn und schleckt ihm das Gesicht ab."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "bernhardiner"
TITEL = "Der Bernhardiner"
MODELL = "Opus 5.5"

KOPF = ["..........bbbb..", "w........bbbwkw.", ".w.......bbwwwwk", ".wwbbbbbbbwwww..", "..wbbbbbbwwRR...", "..wwbbbbwwwoo...", "..wwwwwwwwwoo..."]
BEINE = [["..ww.ww..ww.ww..", "..ww.ww..ww.ww.."], ["..ww..ww.ww..ww.", ".ww...ww..ww.ww."]]
FARBEN = {"b": (200, 85, 10), "w": (240, 240, 250), "k": (0, 0, 0), "R": ROT, "o": (255, 170, 40)}


def hund(bild, x, f, laeuft, links=False):
    zeilen = KOPF + BEINE[f // 4 % 2 if laeuft else 0]
    hoch = f // 4 % 2 if laeuft else 0
    bild.figur(round(x) - 8, 5 - hoch, zeilen, FARBEN, spiegeln=links)


def extra(bild, f, leer):
    if 46 <= f < 176:                           # der Wanderer liegt im Schnee
        z, farben = gestalt("wanderer", liegend=True)
        bild.figur(44, 14 - len(z), z, farben)
        if f < 150:
            hoch = min(3, (f - 46) // 24)
            bild.rechteck(46, 14 - hoch, 9, hoch, WEISS)
    if 78 <= f < 124:
        hund(bild, zwischen(f, 78, 122, -10, 33), f, f < 122)
    elif 124 <= f < 206:
        hund(bild, 33 + (f // 5 % 2 if f < 176 else 0), f, False)
        if f < 176 and f // 5 % 2:
            bild.rechteck(41, 8, 3, 1, (255, 60, 110))
    elif f >= 206:
        hund(bild, zwischen(f, 206, 248, 33, -12), f, True, links=True)


bilder = szene("schneefeld", [
    fig("wanderer", P(0, 64, **L), P(40, 50, haltung="beugt", **L), P(46, 50)),
    fig("wanderer", P(176, 50, haltung="schaut", **L), P(184, 50, haltung="jubelt", bewegung="huepfen", **L), P(204, 50, **L), P(248, 8, **L))],
    [eff("frage", 22, 16, 56, 1), eff("ausruf", 104, 16, 30, 1), eff("herz", 146, 24, 44, 4), eff("herz", 184, 26, 42, 3)], wetter="schnee", ende=248, extra=extra)
