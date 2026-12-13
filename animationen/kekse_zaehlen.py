"""Der Weihnachtsmann zählt die Kekse auf dem Teller, einen nach dem anderen. Auf dem Teller ist eine Lücke, einer fehlt – und der Wichtel daneben hat verdächtige Krümel am Mund."""
from szene import P, R, L, eff, fig, szene

NAME = "kekse_zaehlen"
TITEL = "Wer hat den Keks gegessen?"
MODELL = "Opus 5.5"

KEKSE = (26, 29, 32, 35)
ZAEHLEN, FEHLT = 40, 130
KEKS, TELLER, KRUEMEL = (220, 160, 70), (235, 235, 245), (230, 180, 90)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 10, 24, 1, (120, 70, 30))
        b.rechteck(22, 11, 1, 3, (120, 70, 30))
        b.rechteck(41, 11, 1, 3, (120, 70, 30))
        b.rechteck(24, 9, 15, 1, TELLER)


def extra(bild, f, leer):
    for i, x in enumerate(KEKSE):
        hell = ZAEHLEN + i * 20 <= f < ZAEHLEN + i * 20 + 10
        bild.rechteck(x, 7, 2, 2, (255, 220, 120) if hell else KEKS)
    if ZAEHLEN + 80 <= f < FEHLT + 40 and f % 8 < 4:    # leerer Platz
        bild.rechteck(38, 7, 2, 2, (90, 40, 30))
    if f >= FEHLT:                                      # Krümel am Mund des Wichtels
        bild.setze(43, 10, KRUEMEL)
        bild.setze(45, 9, KRUEMEL)


bilder = szene("stube", [
    fig("weihnachtsmann", P(0, -6, haltung="geht", **R), P(ZAEHLEN - 10, 16, **R), P(240, 16, **R)),
    fig("wichtel", P(0, 45, **L), P(FEHLT + 10, 45, **L), P(FEHLT + 50, 45, bewegung="wackeln", **L), P(FEHLT + 70, 45, **L), P(FEHLT + 75, 45, haltung="jubelt", **L), P(240, 45, haltung="jubelt", **L))],
    [eff("note", ZAEHLEN, 80, 16, 0), eff("ausruf", FEHLT, 20, 16, 0), eff("frage", FEHLT + 25, 30, 16, 0), eff("ausruf", FEHLT + 35, 15, 45, 2), eff("herz", FEHLT + 80, 30, 32, 1)],
    ende=240, hinten=hinten, extra=extra)
