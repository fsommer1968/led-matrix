"""Unter dem Christbaum wackelt ein Paket, es hüpft sogar ein Stück. Das Kind hebt den Deckel – und heraus springt ein Welpe."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "paket_welpe"
TITEL = "Das wackelnde Paket"
MODELL = "Opus 5.5"

WACKEL, AUF = 40, 120
BLAU, GOLD = (30, 80, 210), (255, 190, 0)


def extra(bild, f, leer):
    w = 0
    if WACKEL <= f < AUF and (f // 3) % 4 == 0:
        w = 1 if (f // 12) % 2 else -1
    hops = 1 if WACKEL + 40 <= f < AUF and f % 24 < 4 else 0
    x, y = 30 + w, 8 - hops
    bild.rechteck(x, y, 9, 6, BLAU)
    bild.rechteck(x + 4, y, 1, 6, GOLD)
    if f < AUF:                                         # der Deckel
        bild.rechteck(x - 1, y - 1, 11, 2, BLAU)
        bild.rechteck(x + 4, y - 1, 1, 2, GOLD)
        bild.setze(x + 3, y - 2, GOLD)
        bild.setze(x + 5, y - 2, GOLD)
    else:
        dx = round(zwischen(f, AUF, AUF + 8, 0, -12))
        bild.rechteck(x - 1 + dx, round(zwischen(f, AUF, AUF + 8, y - 1, 12)), 11, 2, BLAU)


bilder = szene("stube", [
    fig("tannenbaum", P(0, 20), P(240, 20)),
    fig("kind_pink", P(0, 70, **L), P(WACKEL + 20, 46, **L), P(WACKEL + 24, 46, haltung="steht", bewegung="wackeln", **L), P(AUF - 8, 42, **L), P(AUF + 10, 46, haltung="jubelt", bewegung="huepfen"), P(240, 46, haltung="jubelt")),
    fig("welpe", P(AUF + 2, 34, y=10), P(AUF + 12, 34, y=8, haltung="hechelt", bogen=4), P(AUF + 22, 26, y=13, haltung="hechelt"), P(240, 26, y=13, haltung="sitzt"))],
    [eff("frage", WACKEL + 26, 30, 46, 0), eff("ausruf", WACKEL + 44, 14, 34, 0), eff("stern", AUF, 20, 34, 2), eff("herz", AUF + 20, 30, 26, 2), eff("herz", AUF + 40, 30, 46, 0)],
    ende=240, extra=extra)
