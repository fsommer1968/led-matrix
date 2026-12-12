"""Neujahrsmorgen: Überall liegt noch Konfetti. Papa findet es im Schuh, die Katze schüttelt sich eine bunte Wolke aus dem Fell – und der Staubsauger hat viel zu tun."""
from basis import BUNT
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "konfetti_ueberall"
TITEL = "Konfetti überall"
MODELL = "Opus 5.5"

SCHUH, KATZE, SAUGER = 40, 90, 150
PUNKTE = [((k * 23) % 62 + 1, 13 + (k % 2), k) for k in range(30)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (210, 200, 180))
        b.rechteck(0, 13, 64, 3, (150, 110, 70))
        b.rechteck(44, 1, 16, 7, (130, 190, 240))      # Fenster mit Morgenlicht


def extra(bild, f, leer):
    sx = round(zwischen(f, SAUGER, SAUGER + 70, 66, -4))
    for x, y, k in PUNKTE:
        if f >= SAUGER and x > sx:
            continue
        bild.setze(x, y, BUNT[k % len(BUNT)])
    if SCHUH <= f < SCHUH + 24:                         # Konfetti rieselt aus dem Schuh
        for k in range(3):
            bild.setze(12 + k, 6 + (f - SCHUH + 3 * k) % 6, BUNT[k])
    if KATZE <= f < KATZE + 24:
        for k in range(10):
            u = f - KATZE
            bild.setze(34 + (k - 5) * (1 + u // 6), 9 - (k % 3) - u // 8, BUNT[k % len(BUNT)])
    if f >= SAUGER and sx < 64:                         # Staubsauger
        bild.rechteck(sx, 11, 5, 3, (200, 40, 40))
        bild.linie(sx + 4, 11, sx + 7, 6, (80, 80, 90))


bilder = szene("kammer", [
    fig("laeufer", P(0, 10, **R), P(SCHUH, 10, **R), P(SCHUH + 4, 10, bewegung="wackeln", **R), P(SAUGER, 10, **R), P(SAUGER + 10, 52, **L), P(SAUGER + 70, -4, **L), P(240, -4, **L)),
    fig("katze", P(0, 28, haltung="sitzt", **R), P(KATZE, 28, haltung="sitzt", **R), P(KATZE + 4, 28, haltung="sitzt", bewegung="wackeln", **R), P(KATZE + 24, 28, haltung="sitzt", **R), P(SAUGER + 20, 28, haltung="sitzt", **R), P(SAUGER + 26, 30, haltung="springt", bogen=6, **R), P(SAUGER + 40, 46, haltung="lauert", **R), P(240, 46, haltung="sitzt", **L))],
    [eff("frage", SCHUH + 6, 24, 10, 0), eff("ausruf", SAUGER + 24, 14, 30, 0), eff("herz", 215, 20, 46, 0)],
    ende=240, hinten=hinten, extra=extra)
