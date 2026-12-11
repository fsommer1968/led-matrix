"""Ein Waschbär schleicht nachts ans Vogelfutter. Immer wenn die Hoflampe angeht, erstarrt er mit vollen Backen – am Ende nimmt er gleich alles mit."""
from basis import GELB, WEISS, mischen
from szene import eff, szene, zwischen

NAME = "waschbaer"
TITEL = "Der Waschbär"
MODELL = "Opus 5.5"

TIER = ["..a.....a..", "..ggggggg..", ".gkkgggkkg.", ".gkwkgkwkg.", ".gwwwkwwwg.", "..gwwwwwg..", "...ggggg...", "..ggggggg..", "..gg...gg.."]
VOLL = ["..a.....a..", "..ggggggg..", ".gkkgggkkg.", ".gkWkgkWkg.", "wwwwwkwwwww", "wwwwwwwwwww", ".wwggggwww.", "..ggggggg..", "..gg...gg.."]
KAUT = TIER[:4] + [".wwwwkwwwg.", "..wwwwwwg..", *TIER[6:]]
SCHWANZ = ["...gg", "..kk.", "ggg..", "kk..."]
HELL = {"g": (120, 118, 130), "k": (12, 10, 18), "w": (225, 225, 230), "W": WEISS, "a": (70, 66, 80)}
DUNKEL = {"g": (34, 36, 58), "k": (4, 4, 10), "w": (62, 66, 100), "W": (90, 95, 140), "a": (20, 20, 36)}
AN = [(84, 116), (146, 176), (218, 255)]


def licht(f):
    return any(a <= f < b for a, b in AN)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 5, 14, (52, 22, 10))   # Hauswand
        b.rechteck(0, 0, 8, 1, (190, 200, 235))
        b.rechteck(5, 2, 3, 1, (120, 120, 135))
        b.rechteck(6, 3, 3, 2, GELB if licht(f) else (60, 55, 35))
    if licht(f):
        for y in range(5, 16):                  # Lichtkegel
            for x in range(7, min(64, 14 + (y - 4) * 8)):
                bild.px[y][x] = mischen(bild.px[y][x], (255, 215, 90), 0.28 if y < 14 else 0.4)


def haus(bild, x, y, voll):
    """Futterhaus: Brett mit Körnern auf einem Pfahl, Oberkante y."""
    bild.rechteck(x - 8, y, 17, 1, (170, 90, 25))
    bild.rechteck(x, y + 1, 1, 13 - y, (110, 55, 12))
    for k in range(voll):
        bild.setze(x - 7 + k * 2, y - 1, (255, 190, 40))


def extra(bild, f, leer):
    an = licht(f)
    farben = HELL if an else DUNKEL
    koerner = max(0, 8 - max(0, f - 64) // 12) if f < 180 else 0
    if f < 190:
        haus(bild, 42, 9, koerner)
        if f < 46:
            x, y = zwischen(f, 6, 42, -8, 28), 13 - (f // 5 % 2)
        else:
            x, y = zwischen(f, 46, 56, 28, 42), 13 - zwischen(f, 46, 56, 0, 5)
        x += 0
    else:
        x, y = zwischen(f, 190, 218, 42, 50), 13
        if not an:
            y -= f // 4 % 2
        bild.rechteck(round(x) - 9, round(y) - 10, 19, 1, (170, 90, 25) if an else (60, 32, 10))
        bild.rechteck(round(x) + 8, round(y) - 14, 1, 4, (110, 55, 12) if an else (40, 20, 6))
    form = VOLL if an and f < 200 or f >= 218 else KAUT if f > 60 and f < 190 and f // 4 % 2 else TIER
    x0, y0 = round(x) - 5, round(y) - 8
    bild.figur(x0 + 9, y0 + 4, SCHWANZ, farben)
    bild.figur(x0, y0, form, farben)


bilder = szene("schneefeld", [], [eff("ausruf", 86, 18, 54, 0), eff("ausruf", 148, 18, 54, 0), eff("ausruf", 220, 20, 34, 1)], hinten=hinten, extra=extra)
