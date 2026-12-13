"""Die Wichtel wachsen die Kufen des Schlittens, bis sie glänzen. Als der Weihnachtsmann einsteigen will, saust der Schlitten ganz ohne ihn davon."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "wichtel_kufen"
TITEL = "Zu gut gewachst"
MODELL = "Opus 5.5"

LOS = 140


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    if f < LOS:
        for k in range(2):
            if (f // 3 + k) % 2:
                bild.setze(28 + k * 6 + (f // 4) % 3, 13, (255, 255, 255))


bilder = szene("kammer", [
    fig("schlitten", P(0, 32, **R), P(LOS, 32, **R), P(LOS + 8, 34, **R), P(LOS + 40, 80, **R)),
    fig("wichtel", P(0, 23, haltung="steht", bewegung="wackeln", **R), P(LOS - 5, 23, haltung="steht", bewegung="wackeln", **R), P(LOS, 23, haltung="jubelt", **R), P(240, 23, haltung="jubelt", **R)),
    fig("wichtel", P(0, 41, haltung="steht", bewegung="wackeln", **L), P(LOS - 5, 41, haltung="steht", bewegung="wackeln", **L), P(LOS + 10, 41, **L), P(LOS + 14, 41, haltung="jubelt", **L), P(240, 41, haltung="jubelt", **L)),
    fig("weihnachtsmann", P(90, -6, haltung="geht", **R), P(LOS - 2, 14, **R), P(LOS + 30, 14, **R), P(LOS + 50, 14, haltung="jubelt", **R), P(LOS + 60, 14, **R), P(240, 14, **R))],
    [eff("stern", 30, 20, 28, 11), eff("stern", 80, 20, 36, 11), eff("ausruf", LOS + 10, 20, 14, 0), eff("frage", LOS + 60, 30, 14, 0)],
    ende=240, hinten=hinten, extra=extra)
