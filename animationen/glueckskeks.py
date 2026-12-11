"""Der riesige Glückskeks wackelt und knackt. Heraus springt ein ausgewachsenes Glücksschwein."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "glueckskeks"
TITEL = "Der Glückskeks"
MODELL = "Opus 5.5"

WACKELT, AUF = 70, 124
KEKS = ["........aaaa........", "......aabbbbaa......", "....aabbbbbbbbaa....", "...abbcbbbbbbbbba...", "..abbcbbbbbbbbbbba..", ".abbbbbbbddbbbbbbba.", ".abbbbbbdddbbbbbbba.", "abbbbbbddd.ddbbbbbba", "abbbbbdd....ddbbbbba", ".abbba........abbba.", "..aaa..........aaa.."]
FK = {"a": (170, 95, 25), "b": (240, 165, 70), "c": (255, 225, 160), "d": (190, 110, 35)}
KLEE = [".g.g.", "ggggg", ".ggg.", "ggggg", ".gsg."]


def extra(bild, f, leer):
    if f < AUF:                                 # ganzer Keks
        stark = f >= WACKELT and f // 14 % 2 == 0
        dx = (f // 2 % 2) * 2 - 1 if stark else 0
        hopp = 1 if stark and f % 8 < 4 else 0
        bild.figur(22 + dx, 3 - hopp, KEKS, FK)
        if f > WACKELT + 20:                    # Risse
            for x, y in ((32, 3), (31, 4), (32, 5), (31, 6), (32, 7)):
                bild.setze(x + dx, y - hopp, (70, 30, 0))
            if f > WACKELT + 38:
                for x, y in ((30, 4), (33, 5), (30, 7), (34, 6)):
                    bild.setze(x + dx, y - hopp, (70, 30, 0))
    else:
        u = f - AUF
        weg = round(min(9, u * 0.8))
        links = [r[:10] for r in KEKS]
        rechts = [r[10:] for r in KEKS]
        bild.figur(22 - weg, 3, links, FK)
        bild.figur(32 + weg, 3, rechts, FK)
        if u < 18:
            for k in range(8):
                bild.setze(32 + (k - 3.5) * u * 0.3, 4 - u * 0.5 + u * u * 0.05, FK["b"])
        z, farben = gestalt("schwein", "geht" if f > 208 else "steht", 0)
        hopp = f // 6 % 2 * 2 if AUF + 16 < f < 206 else 0
        hoch = round(max(0, 8 - abs(u - 8))) if u < 16 else 0
        x = round(zwischen(f, 208, 246, 25, 66))
        bild.figur(x, 14 - len(z) - hopp - hoch // 2, z, farben)
        bild.figur(x + 12, max(0, 1 - hopp), KLEE, {"g": (0, 230, 70), "s": (0, 120, 40)})


bilder = szene("kammer", [
    fig("kind_gelb", P(4, -6, **R), P(44, 12, **R), P(WACKELT, 12, bewegung="wackeln", **R), P(AUF, 8, **R), P(AUF + 20, 5, haltung="jubelt", bewegung="huepfen", **R), P(250, 5)),
    fig("kind_pink", P(4, 70, **L), P(44, 52, **L), P(WACKELT, 52, bewegung="wackeln", **L), P(AUF, 56, **L), P(AUF + 20, 59, haltung="jubelt", bewegung="huepfen", **L), P(250, 59))],
    [eff("frage", 48, 20, 12, 0), eff("ausruf", WACKELT + 30, 18, 12, 0), eff("ausruf", WACKELT + 34, 18, 52, 0), eff("konfetti", AUF, 40, 32, 0), eff("herz", AUF + 40, 24, 18, 1)], ende=244, extra=extra)
