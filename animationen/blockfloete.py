"""Ein Kind spielt Blockflöte, und die Töne sind ziemlich schief. Der Hund jault mit, aber die Oma ist begeistert."""
from szene import L, P, R, eff, fig, szene

NAME = "blockfloete"
TITEL = "Blockflöte"
MODELL = "Opus 5.5"

BUNT = ((255, 60, 60), (0, 200, 255), (255, 200, 0), (200, 80, 255), (0, 230, 120))


def noten(bild, f, t0, t1, x0, versatz):
    """Schiefe Töne: sie trudeln, statt aufzusteigen."""
    for k in range(8):
        u = f - t0 - k * 12
        if 0 <= u < 34 and t0 + k * 12 < t1:
            x = x0 + u // 3 * versatz + (u // 5 % 2)
            y = 7 + (k * 3) % 4 - u // 5 + (2 if u // 4 % 3 == 0 else 0)
            for dx, dy in ((0, 0), (0, -1), (0, -2), (1, -2), (-1, 0)):
                bild.setze(x + dx, y + dy, BUNT[k % 5])


def extra(bild, f, leer):
    if 40 <= f < 206:
        spielt = 56 <= f < 196
        dy = f // 4 % 2 if spielt else 0
        bild.linie(35, 9, 38, 10 + dy, (255, 190, 70))
    noten(bild, f, 60, 190, 39, 1)
    noten(bild, f, 110, 190, 37, 1)
    if 120 <= f < 196:                          # der Hund jault
        for k in range(2):
            u = (f + k * 11) % 22
            for d in range(-1 - u // 8, 2 + u // 8):
                bild.setze(50 - u // 4, 2 + d, (110, 130, 190))


bilder = szene("kammer", [
    fig("oma", P(0, 7, **R), P(150, 7, bewegung="wackeln", **R), P(200, 7, bewegung="huepfen", **R), P(234, 7, **R), P(254, 7)),
    fig("kind_rot", P(4, -6, **R), P(36, 33, **R), P(200, 33, haltung="jubelt", **R), P(206, 33, **R), P(254, 33)),
    fig("hund", P(0, 56, haltung="liegt", **L), P(82, 56, haltung="liegt", bewegung="wackeln", **L), P(118, 56, haltung="liegt", **L)),
    fig("jaulhund", P(119, 55, haltung="heult", **L), P(196, 55, **L), P(254, 55))],
    [eff("frage", 64, 22, 56, 3), eff("ausruf", 98, 18, 56, 3), eff("herz", 152, 26, 20, 2), eff("herz", 178, 26, 20, 2), eff("konfetti", 202, 34, 30, 0), eff("frage", 214, 26, 55, 0)], extra=extra)
