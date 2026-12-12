"""Im Schneetreiben lädt das E-Auto an der Wallbox, Strich um Strich. Daneben bauen zwei Kinder einen Schneemann – als das Auto voll ist, ist auch er fertig."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "wallbox_schnee"
TITEL = "Laden im Schnee"
MODELL = "Opus 5.5"

VOLL = 180
ROT = (220, 20, 30)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        b.rechteck(0, 0, 8, 13, (110, 100, 120))        # Garagenwand
        b.rechteck(3, 5, 4, 5, (230, 230, 235))         # die Wallbox
        # das Auto
        b.rechteck(12, 8, 20, 4, ROT)
        b.rechteck(16, 5, 11, 3, ROT)
        b.rechteck(17, 6, 4, 2, (120, 170, 230))
        b.rechteck(22, 6, 4, 2, (120, 170, 230))
        b.rechteck(14, 12, 4, 2, (30, 30, 40))
        b.rechteck(26, 12, 4, 2, (30, 30, 40))


def extra(bild, f, leer):
    stand = min(8, f // 22)
    bild.setze(5, 6, (0, 255, 0) if f % 10 < 6 or f >= VOLL else (0, 90, 0))
    bild.linie(6, 9, 11, 10, (30, 30, 30))              # das Kabel
    bild.rechteck(18, 2, 10, 2, (40, 40, 50))           # Ladeanzeige
    for k in range(stand):
        bild.setze(19 + k, 2 if k % 2 else 3, (0, 220, 80))
        bild.setze(19 + k, 3 if k % 2 else 2, (0, 220, 80))
    if f >= VOLL and f % 12 < 6:                        # Scheinwerfer blinken
        bild.rechteck(31, 9, 1, 1, (255, 255, 200))
    # der Schneemann wächst mit
    s = min(3, f // 60)
    if s >= 1:
        bild.kreis(46, 10, 3, WEISS)
    if s >= 2:
        bild.kreis(46, 6, 2, WEISS)
    if s >= 3:
        bild.kreis(46, 3, 1, WEISS)
        bild.setze(47, 3, (255, 150, 0))
    if f >= VOLL:
        bild.rechteck(45, 0, 3, 2, (40, 40, 50))
        bild.rechteck(44, 2, 5, 1, (40, 40, 50))


bilder = szene("kammer", [
    fig("kind_gelb", P(0, 38, **R), P(VOLL, 38, bewegung="huepfen", **R), P(VOLL + 4, 38, haltung="jubelt"), P(244, 38, haltung="jubelt")),
    fig("kind_pink", P(0, 56, **L), P(VOLL, 56, bewegung="huepfen", **L), P(VOLL + 4, 56, haltung="jubelt"), P(244, 56, haltung="jubelt"))],
    [eff("stern", VOLL, 20, 22, 0), eff("herz", VOLL + 10, 30, 46, 0), eff("funken", VOLL + 2, 24, 5, 4)],
    wetter="schnee", ende=244, hinten=hinten, extra=extra)
