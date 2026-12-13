"""Am ersten Weihnachtsfeiertag fällt endlich der erste Schnee. Die Kinder stürmen aus den Häusern, tanzen und fangen Flocken."""
from szene import P, R, L, eff, fig, szene

NAME = "weihnachtsschnee"
TITEL = "Endlich Schnee"
MODELL = "Opus 5.5"

BEGINN = 40


def extra(bild, f, leer):
    n = max(0, min(20, (f - BEGINN) // 4))
    for k in range(n):
        x = (k * 23 + (f // 7) * (1 if k % 2 else -1)) % 64
        y = (k * 5 + f // 3 + k * k) % 14
        bild.setze(x, y, (235, 240, 255))


J = dict(haltung="jubelt")
bilder = szene("dorf", [
    fig("kind_rot", P(70, 8, **R), P(95, 22, **R), P(100, 22, **J), P(150, 22, **J), P(165, 18, **R), P(185, 24, **R), P(240, 22, **J)),
    fig("kind_pink", P(80, 55, **L), P(105, 42, **L), P(110, 42, **J), P(160, 42, **J), P(175, 46, **L), P(195, 40, **L), P(240, 42, **J)),
    fig("kind_gelb", P(100, 55, **L), P(130, 48, **L), P(135, 48, haltung="winkt", **L), P(240, 48, haltung="winkt", **L)),
    fig("hund", P(115, 8, **R), P(140, 30, bewegung="huepfen", **R), P(240, 30, bewegung="huepfen", **R))],
    [eff("ausruf", BEGINN + 20, 20, 8, 3), eff("ausruf", BEGINN + 24, 20, 55, 3), eff("stern", 150, 10, 22, 2), eff("stern", 165, 10, 42, 2), eff("herz", 205, 30, 32, 2)],
    ende=240, extra=extra)
