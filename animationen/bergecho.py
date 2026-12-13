"""Das Kind ruft vom Gipfel laut ins Tal hinaus, und von den Bergen kommt das Echo zurück – einmal, zweimal. Beim dritten Mal antwortet stattdessen ein Steinbock von gegenüber."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "bergecho"
TITEL = "Das Bergecho"
MODELL = "Opus 5.5"

RUFE = (20, 80, 140)
FELS, SCHNEE = (120, 120, 135), (235, 240, 255)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=16)
        for x in range(64):
            links = 8 + abs(x - 6) // 2 if x < 26 else 99
            rechts = 8 + abs(x - 56) // 2 if x > 38 else 99
            tal = 15
            h = min(links, rechts, tal)
            b.rechteck(x, h, 1, 16 - h, FELS)
            b.setze(x, h, SCHNEE)


def welle(bild, x, y, offen_rechts, farbe):
    d = 1 if offen_rechts else -1
    for dy in (-1, 0, 1):
        bild.setze(x + (abs(dy) == 0) * d, y + dy, farbe)


def extra(bild, f, leer):
    for i, t in enumerate(RUFE):
        u = f - t
        hell = (255, 255, 255) if i < 2 else (255, 230, 150)
        if 0 <= u < 22:                                 # Ruf hinüber
            welle(bild, 11 + u * 2, 3, True, (255, 255, 255))
        elif 22 <= u < 44 and i < 2:                    # Echo zurück
            welle(bild, 53 - (u - 22) * 2, 4, False, (190, 210, 255) if i == 0 else (150, 170, 220))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 6, y=8, haltung="winkt", **R), P(RUFE[2] + 50, 6, y=8, haltung="winkt", **R), P(RUFE[2] + 55, 6, y=8, haltung="jubelt", **R), P(240, 6, y=8, haltung="jubelt", **R)),
    fig("gaemse", P(RUFE[2] + 20, 56, y=18, **L), P(RUFE[2] + 32, 56, y=8, **L), P(RUFE[2] + 34, 56, y=8, haltung="lauscht", **L), P(240, 56, y=8, haltung="lauscht", **L))],
    [eff("note", RUFE[0], 15, 8, 1), eff("note", RUFE[1], 15, 8, 1), eff("note", RUFE[2], 15, 8, 1), eff("note", RUFE[2] + 40, 20, 52, 0), eff("frage", RUFE[2] + 60, 25, 8, 0), eff("herz", 220, 20, 30, 4)],
    ende=240, hinten=hinten, extra=extra)
