"""Alle warten im Schnee auf den Bus. Dann kommt der Schneepflug, und der Schneehaufen nebenan ist der Bus."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "bus_verschneit"
TITEL = "Wo bleibt der Bus?"
MODELL = "Opus 5.5"

PFLUG, AB = 96, 196
BUS = [".aaaaaaaaaaaaaaaaaaaaaaa.", "aaaaaaaaaaaaaaaaaaaaaaaaa", "awwwwawwwwawwwwawwwwadwwa", "awwwwawwwwawwwwawwwwadwwa", "awwwwawwwwawwwwawwwwadwwa", "rrrrrrrrrrrrrrrrrrrrrdwwr", "aaaaaaaaaaaaaaaaaaaaadwwl", "aaakkkaaaaaaaaaaakkkadaaa", "...kgk...........kgk....."]
FB = {"a": (255, 180, 0), "w": (110, 190, 255), "d": (170, 110, 0), "r": (225, 0, 40), "k": (30, 30, 40), "g": (150, 150, 165), "l": (255, 255, 190)}


def schnee_oben(x):
    """Oberkante des Schneehaufens über dem Bus."""
    return 4 + (abs(x - 45) ** 2) // 100


def extra(bild, f, leer):
    bx = 32 if f < AB else 32 + round((f - AB) ** 2 * 0.02)
    wack = f // 3 % 2 if AB - 20 < f else 0
    bild.figur(bx, 5 - (wack if f < AB else f // 4 % 2), BUS, FB)
    px = round(zwischen(f, PFLUG, PFLUG + 70, 72, -22))
    for x in range(26, 64):                     # der Schnee liegt darüber, bis der Pflug vorbei ist
        if f >= PFLUG and x >= px + 2:
            continue
        for y in range(min(13, schnee_oben(x)), 14):
            bild.setze(x, y, WEISS if y == schnee_oben(x) else (190, 200, 235))
    for x in (22,):                             # die Haltestelle
        bild.rechteck(x, 3, 1, 11, (150, 155, 175))
        bild.rechteck(x - 2, 0, 5, 4, (0, 150, 60))
        bild.rechteck(x - 1, 1, 3, 2, GELB)
    if f >= PFLUG:
        for k in range(8):
            bild.setze(px - 1 - k % 4, 12 - (f + k * 3) % 8, WEISS)


bilder = szene("schneefeld", [
    fig("schneepflug", P(PFLUG, 82, y=13, **L), P(PFLUG + 70, -12, **L)),
    fig("kind_rot", P(0, 5, **R), P(30, 5, bewegung="wackeln", **R), P(PFLUG, 5, **R), P(PFLUG + 60, 5, haltung="jubelt", bewegung="huepfen", **R), P(AB - 24, 5, **R), P(AB - 6, 40, **R)),
    fig("opa", P(0, 15, **R), P(AB - 24, 15, **R), P(AB - 4, 44, **R))],
    [eff("frage", 40, 24, 5, 0), eff("frage", 66, 24, 15, 0), eff("ausruf", PFLUG + 62, 20, 15, 0), eff("rauch", AB, 36, 30, 10)], wetter="schnee", ende=244, extra=extra)
