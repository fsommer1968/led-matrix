"""Die Katze spielt mit dem Geschenkband: Sie tatzt danach, springt und rollt sich darin ein. Am Ende sieht sie selbst aus wie ein Paket – nur der Schwanz wedelt heraus."""
from szene import P, R, L, eff, fig, szene
import math

NAME = "katze_schleife"
TITEL = "Die Katze als Geschenk"
MODELL = "Opus 5.5"

PAKET = 140
FELL, BAND, GOLD = (255, 140, 0), (230, 20, 40), (255, 210, 0)


def extra(bild, f, leer):
    if f < PAKET:
        for x in range(22, 42):                         # Band auf dem Boden
            y = 13 - round(1.5 + 1.5 * math.sin(x / 2 + f / 5)) if 60 <= f else 13
            bild.setze(x, y, BAND)
        return
    bild.rechteck(26, 8, 11, 6, FELL)                   # das „Paket“
    bild.rechteck(26, 10, 11, 1, BAND)
    bild.rechteck(31, 8, 1, 6, BAND)
    bild.rechteck(30, 7, 3, 1, GOLD)
    bild.setze(29, 6, GOLD)
    bild.setze(33, 6, GOLD)
    bild.setze(37, 7, FELL)                             # Ohren und Augen
    bild.setze(37, 9, (0, 0, 0))
    w = (f // 6) % 2                                    # Schwanz
    bild.setze(25, 9 + w, FELL)
    bild.setze(24, 8 + 2 * w, FELL)


bilder = szene("stube", [
    fig("kater", P(0, -8, **R), P(40, 18, **R), P(60, 18, haltung="lauert", **R), P(75, 22, haltung="tatze", **R), P(95, 26, haltung="springt", bogen=3, **R),
        P(105, 34, haltung="tatze", **L), P(120, 30, haltung="springt", bogen=3, **L), P(PAKET - 4, 31, **L), P(PAKET, 31, **L)),
    fig("kind_pink", P(160, 70, **L), P(185, 45, **L), P(240, 45, **L))],
    [eff("frage", 190, 30, 45, 0), eff("herz", 215, 25, 31, 2)],
    ende=240, extra=extra)
