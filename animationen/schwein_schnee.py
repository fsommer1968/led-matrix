"""Das Hausschwein entdeckt zum ersten Mal den Schnee und schnuppert neugierig daran. Dann wirft es sich hinein und suhlt sich darin wie im schönsten Schlamm."""
from szene import P, R, L, eff, fig, szene

NAME = "schwein_schnee"
TITEL = "Das Schwein im Schnee"
MODELL = "Opus 5.5"

SUHLEN, AUF = 90, 175


def extra(bild, f, leer):
    if SUHLEN <= f < AUF:
        for k in range(6):
            if (f + k) % 3:
                bild.setze(24 + (f * 5 + k * 7) % 18, 3 + (f + k * 3) % 6, (240, 245, 255))
    if f >= SUHLEN + 20:                                # weiß gepudert
        for k in range(9):
            bild.setze(27 + (k * 5) % 13, 7 + (k * 3) % 5, (240, 245, 255))


bilder = szene("schneefeld", [
    fig("schwein", P(0, -10, **R), P(50, 30, **R), P(SUHLEN, 30, **R), P(SUHLEN + 1, 32, bewegung="wackeln", **L), P(SUHLEN + 30, 30, bewegung="wackeln", **R), P(SUHLEN + 60, 33, bewegung="wackeln", **L), P(AUF, 33, **R), P(240, 33, **R))],
    [eff("frage", 55, 25, 32, 2), eff("herz", AUF + 10, 50, 34, 1)], ende=240, extra=extra)
