"""Im verschneiten Weinberg schneidet der Winzer Stock für Stock die alten Reben zurück. Zwei Raben sitzen auf den Pfählen und schauen ihm dabei zu."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "rebschnitt"
TITEL = "Rebschnitt im Weinberg"
MODELL = "Opus 5.5"

STOECKE = (14, 26, 38, 50)
SCHNITT = {x: 40 + i * 45 for i, x in enumerate(STOECKE)}
HOLZ = (110, 65, 30)
RABE = ((".kk", "kkk"), {"k": (25, 25, 35)})


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=12)
        b.rechteck(0, 6, 64, 1, (140, 140, 150))       # Draht
        for x in STOECKE:
            b.rechteck(x, 5, 1, 8, (150, 110, 70))     # Pfahl
            b.rechteck(x - 1, 9, 1, 4, HOLZ)           # Rebstock
    for x in STOECKE:
        if f < SCHNITT[x] + 4:                          # alte Ranken
            for d in range(1, 5):
                bild.setze(x - 1 - d, 7 + d % 2, HOLZ)
                bild.setze(x + d, 7 - d % 2, HOLZ)


def extra(bild, f, leer):
    for x, t in SCHNITT.items():
        u = f - t - 4
        if 0 <= u < 10:                                 # Ranken fallen
            for d in range(1, 4):
                bild.setze(x + d, 7 + u // 2, HOLZ)
    zeilen, farben = RABE
    for i, x in enumerate((26, 50)):
        hupf = 1 if (f + i * 30) % 90 < 6 else 0
        bild.figur(x - 1, 3 - hupf, zeilen, farben, i == 1)


bahn = [P(0, -4, **R)]
for x, t in SCHNITT.items():
    bahn += [P(t - 12, x - 4, **R), P(t, x - 4, haltung="steht", bewegung="wackeln", **R), P(t + 10, x - 4, **R)]
bilder = szene("kammer", [fig("opa", *bahn, P(240, 58, **R))],
    [eff("note", 220, 20, 26, 0)], ende=240, hinten=hinten, extra=extra)
