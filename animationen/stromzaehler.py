"""Der Nachbar steckt seine Lichterkette ein, das ganze Haus leuchtet. Der Stromzähler dreht sich schneller und schneller, bis es puff macht und alles dunkel ist."""
from basis import BUNT, WEISS, klein_text
from szene import P, R, eff, fig, flamme, szene

NAME = "stromzaehler"
TITEL = "Der Stromzähler dreht durch"
MODELL = "Opus 5.5"

AN, PUFF = 34, 122
WAND, DACH, FENSTER_AUS, FENSTER_AN = (62, 64, 92), (120, 38, 40), (18, 18, 40), (255, 200, 80)
KETTE = [(x, 7) for x in range(4, 23, 4)]

TEMPO, STAND, LAUF = [], [], []
v, s, l = 0.0, 4711.0, 0.0
for f in range(256):
    v = 0.05 if f < AN else 0 if f >= PUFF else 0.05 + 2.6 * ((f - AN) / (PUFF - AN)) ** 2
    s += v * 0.6
    l += v
    TEMPO.append(v), STAND.append(int(s)), LAUF.append(l)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        for sx, sy in ((30, 1), (37, 4), (60, 0), (27, 6)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(3, 7, 20, 7, WAND)
        for k in range(5):
            b.rechteck(11 - 2 * k, 2 + k, 4 + 4 * k, 1, DACH)
        b.rechteck(40, 1, 19, 13, (160, 160, 172))          # der Zählerkasten
        b.rechteck(41, 2, 17, 11, (26, 26, 36))
        b.linie(23, 12, 33, 12, (90, 90, 100))              # Kabel
        b.linie(49, 13, 49, 13, (90, 90, 100))
        b.linie(34, 13, 48, 13, (90, 90, 100))
    hell = AN <= f < PUFF
    for x in (6, 15):
        bild.rechteck(x, 9, 4, 3, FENSTER_AN if hell else FENSTER_AUS)
    for i, (x, y) in enumerate(KETTE):
        if hell:
            schnell = 4 if f > PUFF - 40 else 8
            bild.rechteck(x, y, 2, 1, BUNT[(i + f // schnell) % len(BUNT)])
        else:
            bild.rechteck(x, y, 2, 1, (58, 58, 70))


def extra(bild, f, leer):
    klein_text(bild, 43, 4, str(STAND[f])[-4:], WEISS if f < PUFF else (90, 90, 100))
    bild.rechteck(43, 10, 13, 1, (130, 130, 145))       # die Zählerscheibe
    m = 43 + int(LAUF[f] * 1.3) % 13
    if f < PUFF or (f - PUFF) % 30 < 15:
        bild.rechteck(m, 10, 2, 1, (255, 30, 30))
    if PUFF <= f < PUFF + 4:                            # der Blitz
        for k in range(8):
            bild.linie(49, 6, 49 + [6, 4, 0, -4, -6, -4, 0, 4][k], 6 + [0, 4, 6, 4, 0, -4, -6, -4][k], WEISS)
    if f >= PUFF + 44:                                  # die Kerze
        bild.rechteck(34, 8, 1, 3, WEISS)
        flamme(bild, f, 34, 8)


bilder = szene("kammer", [
    fig("wanderer", P(0, -6, **R), P(26, 31, **R), P(30, 31, haltung="beugt", **R), P(AN, 31, haltung="jubelt"), P(AN + 24, 31, haltung="schaut", **R), P(PUFF, 31, haltung="steht", bewegung="wackeln", **R), P(PUFF + 20, 31, **R), P(194, 31, **R))],
    [eff("funken", PUFF - 30, 30, 49, 6), eff("rauch", PUFF - 20, 70, 49, 0), eff("ausruf", PUFF - 4, 18, 31, 0), eff("frage", PUFF + 48, 30, 28, 0), eff("stern", AN + 2, 14, 12, 0)], ende=194, hinten=hinten, extra=extra)
