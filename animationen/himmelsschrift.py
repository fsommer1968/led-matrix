"""Um Mitternacht steigen fünf Raketen nacheinander auf. Ihre Funken bleiben am Himmel stehen und schreiben dort in glitzernden Buchstaben „Prosit“."""
from szene import szene
from _winterbild import winterhimmel

NAME = "himmelsschrift"
TITEL = "Schrift am Himmel"
MODELL = "Opus 5.5"

SCHRIFT = {
    "P": ["xx.", "x.x", "xx.", "x..", "x.."], "R": ["xx.", "x.x", "xx.", "x.x", "x.x"],
    "O": [".x.", "x.x", "x.x", "x.x", ".x."], "S": [".xx", "x..", ".x.", "..x", "xx."],
    "I": ["x", "x", "x", "x", "x"], "T": ["xxx", ".x.", ".x.", ".x.", ".x."],
}
WORT = "PROSIT"
FARBEN = ((255, 90, 90), (255, 200, 60), (120, 220, 255), (200, 130, 255), (120, 255, 150), (255, 150, 220))
START, ABSTAND = 20, 22


def positionen():
    x, aus = 16, []
    for b in WORT:
        aus.append(x)
        x += len(SCHRIFT[b][0]) + 2
    return aus


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=14)
        for x in range(0, 64, 9):                       # Dächer
            b.rechteck(x, 12, 6, 2, (60, 40, 40))


def extra(bild, f, leer):
    for i, (b, x0) in enumerate(zip(WORT, positionen())):
        t = START + i * ABSTAND
        u = f - t
        mitte = x0 + len(SCHRIFT[b][0]) // 2
        if 0 <= u < 10:
            bild.setze(mitte, 12 - u, (255, 230, 180))
        elif u >= 10:
            n = min(99, (u - 10) * 2)
            for dy, z in enumerate(SCHRIFT[b]):
                for dx, c in enumerate(z):
                    if c == "x" and (dy * 3 + dx) <= n:
                        hell = (f + dx + dy) % 9 != 0
                        bild.setze(x0 + dx, 2 + dy, FARBEN[i] if hell else (255, 255, 255))


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
