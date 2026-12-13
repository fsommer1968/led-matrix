"""Auf dem winterlichen Fluss paddeln Enten zwischen treibenden Eisschollen gegen die Strömung. Eine wird müde, klettert auf eine Scholle und lässt sich gemütlich mitnehmen."""
from szene import szene
from _winterbild import winterhimmel

NAME = "elz_enten"
TITEL = "Enten auf dem Fluss"
MODELL = "Opus 5.5"

AUF = 90
ENTE = (["..g.", ".ggy", "bbb.", "bbbb"], {"g": (0, 140, 70), "y": (255, 190, 0), "b": (140, 100, 60)})
SCHOLLEN = ((0, 8, 11), (25, 6, 13), (50, 9, 12))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=8)
        b.rechteck(0, 9, 64, 7, (50, 110, 190))
    for k in range(6):
        bild.setze((f // 2 + k * 11) % 64, 10 + k % 5, (150, 200, 250))


def scholle_x(start, f):
    return (start + f // 2) % 80 - 12


def extra(bild, f, leer):
    for start, w, y in SCHOLLEN:
        x = scholle_x(start, f)
        bild.rechteck(x, y, w, 2, (235, 240, 255))
    zeilen, farben = ENTE
    for i, x0 in enumerate((44, 52)):                   # paddeln auf der Stelle
        bild.figur(x0 + (f // 8 + i) % 2, 10 + (f // 6 + i) % 2, zeilen, farben, True)
    if f < AUF:
        x = 20 - f // 9
        bild.figur(x, 11, zeilen, farben, True)
    else:
        x = scholle_x(SCHOLLEN[0][0], f) + 3
        bild.figur(x, 6, zeilen, farben, True)


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
