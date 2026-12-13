"""Der Schlitten ist beladen, das Rentier steht zum Abflug bereit, doch seine Nase kitzelt. Ein gewaltiges Niesen lässt den Schlitten hüpfen, die Geschenke purzeln in den Schnee, und ein Wichtel wirft sie wieder hinauf."""
from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "rentier_niesen"
TITEL = "Hatschi!"
MODELL = "Opus 5.5"

NIESEN, X0, NASE = 100, 26, (51, 7)
PINK, BLAU = (255, 0, 160), (0, 200, 255)
# Farbe, Platz auf dem Schlitten (x, y, b, h), Landeplatz im Schnee, zurückgeworfen ab
GABEN = [(PINK, (X0 + 1, 6, 2, 2), (6, 11), 168), (BLAU, (X0, 8, 4, 2), (15, 11), 196)]


def flug(f, t, a, b, dauer=16, bogen=7):
    p = min(1, max(0, (f - t) / dauer))
    return round(a[0] + (b[0] - a[0]) * p), round(a[1] + (b[1] - a[1]) * p - bogen * 4 * p * (1 - p))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    zeilen, farben = gestalt("weihnachtsschlitten")
    zeilen = [z.replace("p", ".").replace("b", ".") for z in zeilen]
    hub = 3 if NIESEN <= f < NIESEN + 6 else 0
    bild.figur(X0, 4 - hub, zeilen, farben)
    for farbe, (x, y, b, h), boden, zurueck in GABEN:
        if f < NIESEN or f >= zurueck + 16:
            bild.rechteck(x, y - hub, b, h, farbe)
        elif f < NIESEN + 16:                           # fliegt in den Schnee
            px, py = flug(f, NIESEN, (x, y), boden, bogen=8)
            bild.rechteck(px, py, b, h, farbe)
        elif f < zurueck:
            bild.rechteck(boden[0], boden[1], b, h, farbe)
        else:                                           # vom Wichtel zurückgeworfen
            px, py = flug(f, zurueck, boden, (x, y), bogen=7)
            bild.rechteck(px, py, b, h, farbe)


def extra(bild, f, leer):
    u = f - NIESEN
    if 0 <= u < 18:                                     # die Niesewolke
        r = min(2.5, 0.5 + u / 4)
        hell = (240, 245, 255) if u < 14 else (120, 130, 160)
        bild.kreis(NASE[0] + 1 + r + u // 4, NASE[1] - u // 6, r, hell)
        if u < 10:                                      # Tröpfchen spritzen voraus
            for k in (-1, 0, 1):
                bild.setze(NASE[0] + 3 + u, NASE[1] + k * (1 + u // 3), hell)


bilder = szene("kammer", [
    fig("rentier", P(0, 46, **R), P(60, 46, **R), P(61, 46, bewegung="wackeln", **R), P(NIESEN - 4, 46, bewegung="wackeln", **R),
        P(NIESEN, 46, bewegung="wackeln", **R), P(NIESEN + 10, 46, **R), P(240, 46, **R)),
    fig("wichtel", P(130, -4, **R), P(155, 9, **R), P(166, 9, **R), P(168, 9, haltung="jubelt", **R), P(176, 9, **R),
        P(186, 16, **R), P(194, 16, **R), P(196, 16, haltung="jubelt", **R), P(240, 16, haltung="jubelt", **R))],
    [eff("frage", 66, 20, 49, 0), eff("ausruf", NIESEN + 8, 18, 31, 0), eff("frage", NIESEN + 30, 22, 44, 0),
     eff("herz", 214, 26, 31, 0)],
    ende=240, hinten=hinten, extra=extra)
