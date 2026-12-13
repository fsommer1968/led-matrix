"""Der Weihnachtsmann will die Wunschliste lesen, findet aber seine Brille nicht und sucht überall. Ein Wichtel zeigt nach oben – die Brille sitzt die ganze Zeit auf seinem Kopf."""
from szene import P, R, L, eff, fig, szene

NAME = "brille_auf_dem_kopf"
TITEL = "Wo ist die Brille?"
MODELL = "Opus 5.5"

X0 = 16                                                 # linke Kante des Weihnachtsmanns (x = 20)
ZEIGT, AUF_NASE = 150, 175
GLAS, RAHMEN = (200, 230, 255), (255, 210, 0)


def extra(bild, f, leer):
    y = 2 if f < AUF_NASE else 4
    for dx in (1, 4):
        bild.setze(X0 + dx, y, RAHMEN)
        bild.setze(X0 + dx + 1, y, GLAS)
    bild.setze(X0 + 3, y, RAHMEN)
    if f < AUF_NASE:                                    # Wunschliste auf dem Tisch
        bild.rechteck(36, 10, 4, 3, (245, 240, 220))
    else:
        bild.rechteck(25, 6, 3, 4, (245, 240, 220))
        for k in range(3):
            bild.setze(26, 7 + k, (60, 60, 80))


bahn = [P(0, 20, **R)]
for i, t in enumerate(range(20, ZEIGT - 10, 22)):
    bahn.append(P(t, 20, bewegung="wackeln", **(L if i % 2 else R)))
bilder = szene("stube", [
    fig("weihnachtsmann", *bahn, P(ZEIGT, 20, **R), P(AUF_NASE, 20, **R), P(AUF_NASE + 20, 20, haltung="jubelt", **R), P(240, 20, haltung="jubelt", **R)),
    fig("wichtel", P(ZEIGT - 40, 70, **L), P(ZEIGT - 5, 30, **L), P(ZEIGT, 30, haltung="jubelt", **L), P(240, 30, haltung="jubelt", **L))],
    [eff("frage", 30, 25, 20, 0), eff("frage", 80, 25, 20, 0), eff("frage", 120, 20, 20, 0), eff("ausruf", ZEIGT + 5, 20, 30, 2), eff("herz", AUF_NASE + 25, 35, 26, 2)],
    ende=240, extra=extra)
