"""Der rote Zug fährt durch das verschneite Tal, unten glitzert der Fluss zwischen den Ufern. Am Bahnübergang steht ein Kind und winkt, und der Zug grüßt mit seinem Licht zurück."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "elztalbahn"
TITEL = "Der Zug im Tal"
MODELL = "Opus 5.5"


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=12)
        for x in range(64):                             # Berge
            h = 4 + abs((x % 32) - 16) // 3
            b.rechteck(x, h, 1, 12 - h, (200, 210, 230))
        b.rechteck(0, 11, 64, 1, (110, 100, 100))       # Gleis
        b.rechteck(0, 14, 64, 2, (60, 130, 210))        # Fluss
        b.rechteck(6, 6, 2, 5, (230, 230, 230))         # Kirchturm
        b.setze(6, 5, (230, 230, 230))
    for k in range(4):
        bild.setze((f // 3 + k * 17) % 64, 15, (200, 230, 255))
    for start in (20, 140):                             # Zug
        x = round((f - start) * 0.8) - 22
        if -24 < x < 66:
            for w in range(2):
                bild.rechteck(x + w * 11, 7, 10, 4, (220, 30, 30))
                bild.rechteck(x + w * 11 + 1, 8, 8, 1, (255, 230, 150))
            bild.setze(x + 21, 9, (255, 255, 200) if f % 8 < 4 else (220, 30, 30))


bilder = szene("kammer", [
    fig("kind_gelb", P(0, -4, **R), P(15, 30, y=13, **R), P(20, 30, y=13, haltung="winkt", **R), P(240, 30, y=13, haltung="winkt", **R))],
    [eff("herz", 70, 25, 30, 7), eff("herz", 190, 25, 30, 7)], ende=240, hinten=hinten)
