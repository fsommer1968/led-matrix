"""Der Christbaum kommt auf dem Lastenrad nach Hause und ragt weit nach vorn hinaus. Beim Halt an der Laterne steckt die Spitze genau vor der Nase eines Kindes, und Schnee rieselt aus den Zweigen."""
from basis import HAUT
from szene import L, P, eff, fig, szene, zwischen

NAME = "lastenrad_baum"
TITEL = "Der Baum auf dem Lastenrad"
MODELL = "Opus 5.5"

HALT = 120
GRUEN, DUNKEL, STAMM = (0, 140, 50), (0, 95, 35), (120, 70, 30)
LANG = 30


def bx(f):
    if f < HALT:
        return round(zwischen(f, 0, HALT, -40, 22))
    if f < HALT + 40:
        return 22
    return round(zwischen(f, HALT + 40, 250, 22, 90))


def extra(bild, f, leer):
    x = bx(f)
    steht = HALT <= f < HALT + 40
    tritt = 0 if steht else (f // 4) % 2
    bild.rechteck(x, 9, 8, 3, (30, 90, 200))            # Kasten vorn
    bild.rechteck(x + 1, 13, 2, 1, (40, 40, 50))
    bild.rechteck(x - 7, 13, 2, 1, (40, 40, 50))
    bild.linie(x - 6, 12, x + 1, 12, (150, 150, 160))
    bild.rechteck(x - 7, 4, 2, 2, HAUT)                 # der Fahrer
    bild.rechteck(x - 7, 3, 2, 1, (220, 20, 40))
    bild.rechteck(x - 7, 6, 2, 4, (220, 20, 40))
    bild.linie(x - 5, 7, x - 2, 8, HAUT)
    bild.setze(x - 7 + tritt, 10, (40, 40, 60))
    bild.setze(x - 6 - tritt, 11, (40, 40, 60))
    wipp = 1 if steht and f < HALT + 14 and (f // 3) % 2 else 0
    bild.rechteck(x - 3, 8, 4, 1, STAMM)                # der Baum, Spitze weit vorn
    for c in range(LANG):
        h = round(2.8 * (1 - c / LANG)) + (1 if c % 5 == 1 and c < 22 else 0)
        bild.rechteck(x + 1 + c, 7 - h + (wipp if c > 18 else 0), 1, 2 * h + 1, GRUEN if c % 3 else DUNKEL)
    for n in range(0, max(0, x), 9):                    # Nadeln auf der Straße
        bild.setze(n, 14, DUNKEL)


bilder = szene("strasse", [
    fig("kind_pink", P(0, 58, **L), P(HALT - 10, 58, **L), P(HALT, 58, bewegung="wackeln", **L), P(HALT + 14, 58, **L), P(HALT + 40, 58, haltung="winkt", **L), P(250, 58, haltung="winkt", **L))],
    [eff("frage", 60, 26, 58, 0), eff("ausruf", HALT, 12, 58, 0), eff("rauch", HALT, 26, 52, 4), eff("herz", HALT + 22, 24, 15, 0), eff("stern", HALT + 30, 20, 58, 0)],
    wetter="schnee", ende=250, extra=extra)
