"""Zwei Kinder schauen dem Silvesterfeuerwerk zu, die erste Rakete platzt in bunten Funken. Die zweite aber zerstiebt in lauter Schneeflocken, die sacht auf die staunenden Kinder herabrieseln, und die beiden fangen sie jubelnd auf."""
import math

from szene import P, R, L, blume, eff, fig, szene
from _winterbild import winterhimmel

NAME = "funkenschnee"
TITEL = "Schnee aus der Rakete"
MODELL = "Opus 5.5"

WEISS, HELL = (240, 245, 255), (160, 190, 255)
RX, ERSTE, ZWEITE = 32, 30, 100
PLATZ = ZWEITE + 14
FLOCKEN = [((k * 37) % 29 - 14, (k * 53) % 7 - 3, (k * 11) % 5) for k in range(16)]


def rakete(bild, f, t, x):
    u = f - t
    if 0 <= u < 14:
        y = 12 - u * 9 // 14
        bild.rechteck(x, y - 1, 1, 2, (255, 30, 30))
        bild.setze(x, y + 1, (255, 200, 80))
        bild.setze(x, y + 2, (255, 120, 0))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    rakete(bild, f, ERSTE, RX)
    blume(bild, f, ERSTE + 14, RX, 3, (255, 0, 160), 6)
    blume(bild, f, ERSTE + 22, 56, 4, (255, 220, 60), 5)
    rakete(bild, f, ZWEITE, RX)
    u = f - PLATZ
    if 0 <= u < 120:                                    # die Schneeflocken: erst auseinander, dann sacht hinunter
        for dx, dy, p in FLOCKEN:
            aus = min(1, u / 10)
            x = RX + dx * aus + math.sin((f + p * 9) / 9)
            y = 3 + dy * aus + max(0, u - 10 - p * 4) * 0.11
            if y < 13:
                bild.setze(x, y, WEISS if p % 2 else HELL)
                if u < 10:
                    bild.setze(x + 1, y, HELL)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 20, **R), P(ERSTE + 16, 20, **R), P(ERSTE + 18, 20, haltung="jubelt", **R), P(70, 20, haltung="jubelt", **R),
        P(72, 20, **R), P(PLATZ + 50, 20, **R), P(PLATZ + 52, 20, haltung="jubelt", bewegung="huepfen", **R), P(240, 20, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 44, **L), P(ERSTE + 18, 44, **L), P(ERSTE + 20, 44, haltung="jubelt", **L), P(72, 44, haltung="jubelt", **L),
        P(74, 44, **L), P(PLATZ + 56, 44, **L), P(PLATZ + 58, 44, haltung="jubelt", bewegung="huepfen", **L), P(240, 44, haltung="jubelt", **L))],
    [eff("frage", PLATZ + 16, 26, 26, 0), eff("frage", PLATZ + 22, 26, 50, 0),
     eff("herz", PLATZ + 70, 40, 32, 2)],
    ende=240, hinten=hinten, extra=extra)
