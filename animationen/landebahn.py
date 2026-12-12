"""Auf dem Dach haben die Wichtel eine Landebahn mit Lichtern gebaut. Mit leuchtenden Kellen winken sie den Schlitten ein – er landet genau auf dem Punkt."""
from basis import BUNT
from szene import P, R, eff, fig, szene, zwischen

NAME = "landebahn"
TITEL = "Die Landebahn"
MODELL = "Opus 5.5"

LAND = 150
LICHTER = list(range(2, 40, 4))


def extra(bild, f, leer):
    lauf = (f // 3) % len(LICHTER)
    for i, x in enumerate(LICHTER):                     # Lauflicht zur Landestelle
        an = i == lauf or i == (lauf + 1) % len(LICHTER) if f < LAND else (f // 6 + i) % 2
        bild.setze(x, 11, BUNT[i % len(BUNT)] if an else (60, 60, 80))
    for wx, k in ((10, 0), (30, 1)):                    # die Leuchtkellen
        hoch = (f // 8 + k) % 2 if f < LAND else 1
        farbe = (255, 120, 0)
        bild.linie(wx + 2, 6 - 2 * hoch, wx + 3, 5 - 2 * hoch, farbe)
        bild.linie(wx - 3, 5 - 2 * hoch, wx - 2, 6 - 2 * hoch, farbe)


bilder = szene("dach", [
    fig("wichtel", P(0, 10, haltung="steht", **R), P(LAND, 10, haltung="steht", bewegung="huepfen", **R), P(LAND + 4, 10, haltung="jubelt"), P(240, 10, haltung="jubelt")),
    fig("wichtel", P(0, 30, haltung="steht", **R), P(LAND, 30, haltung="steht", bewegung="huepfen", **R), P(LAND + 4, 30, haltung="jubelt"), P(240, 30, haltung="jubelt")),
    fig("weihnachtsschlitten", P(0, -12, y=1, **R), P(60, 30, y=3, bewegung="schweben", **R), P(100, 6, y=6, bewegung="schweben", **R), P(LAND, 20, y=11, **R), P(LAND + 2, 20, y=11, bewegung="huepfen", **R), P(LAND + 10, 20, y=11, **R), P(240, 20, y=11, **R))],
    [eff("frage", 70, 24, 30, 0), eff("stern", LAND, 20, 20, 0), eff("konfetti", LAND + 4, 40, 20, 0), eff("herz", LAND + 30, 30, 10, 0), eff("herz", LAND + 40, 30, 30, 0)],
    wetter="schnee", ende=240, extra=extra)
