"""Vor der Tür steht zum Nikolaus ein riesiger Gummistiefel. Der Nikolaus kratzt sich am Kopf, füllt ihn trotzdem – und am Morgen zieht das Kind einen ganzen Berg Geschenke heraus."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "stiefel_riesig"
TITEL = "Der Riesenstiefel"
MODELL = "Opus 5.5"

FUELL = [78, 92, 106, 120]
MORGEN = 168
STIEFEL = ["rgggggg....", "ggggggg....", "ggggggg....", "ggggggg....", "ggggggg....", "ggggggg....",
           "gggggggggg.", "ggggggggggg", "kkkkkkkkkkk"]
FS = {"g": (0, 150, 70), "r": (60, 200, 110), "k": (30, 30, 30)}
FARBEN = [(220, 30, 40), (40, 90, 255), (255, 200, 0), (180, 0, 200), (0, 200, 200)]


def extra(bild, f, leer):
    bild.figur(19, 5, STIEFEL, FS)
    for i, t in enumerate(FUELL):                       # Päckchen fliegen hinein
        u = f - t
        if 0 <= u < 10:
            p = u / 10
            bild.rechteck(round(36 - 12 * p), round(5 - 5 * p * (1 - p) * 4), 3, 3, FARBEN[i])
    if f >= MORGEN + 24:                                # der Berg kommt heraus
        n = min(6, (f - MORGEN - 24) // 6)
        for k in range(n):
            x, y = 19 + (k % 2) * 4 - (k // 4), 3 - 2 * (k // 2)
            bild.rechteck(x, y, 3, 2, FARBEN[k % len(FARBEN)])
            bild.setze(x + 1, y, (255, 230, 120))


bilder = szene("dorf", [
    fig("nikolaus", P(0, 70, **L), P(40, 38, bewegung="huepfen", **L), P(44, 38, **L), P(60, 38, bewegung="wackeln", **L), P(74, 38, **L), P(130, 38, **L), P(136, 38, bewegung="wackeln", **L), P(144, 38, **R), P(166, 72, bewegung="huepfen", **R)),
    fig("kind_rot", P(MORGEN, -6, **R), P(MORGEN + 20, 13, **R), P(MORGEN + 24, 13, haltung="jubelt", bewegung="huepfen"), P(240, 13, haltung="jubelt"))],
    [eff("frage", 46, 26, 38, 0), eff("frage", 130, 20, 38, 0), eff("ausruf", MORGEN + 20, 12, 13, 0), eff("herz", MORGEN + 40, 30, 22, 0), eff("stern", MORGEN + 54, 20, 26, 0)],
    wetter="schnee", ende=240, extra=extra)
