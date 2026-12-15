"""Das Kind zündet eine Rakete, doch die fliegt wild im Zickzack über den Hof und bohrt sich kopfüber in den Schneehaufen. Der Haufen bebt, zischt eine weiße Schneefontäne in die Luft, und dann schießt die Rakete doch noch nach oben und platzt in bunten Farben."""
from szene import P, R, L, blume, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "zickzackrakete"
TITEL = "Die Zickzackrakete"
MODELL = "Opus 5.5"

WEISS, HAUFEN = (240, 245, 255), (200, 215, 240)
HX, START, DRIN, ZISCH, RAUS, PLATZ = 48, 40, 100, 130, 158, 176
BAHN = [(START, 16, 10), (50, 17, 2), (60, 24, 1), (70, 33, 7), (78, 39, 2), (86, 45, 7), (93, 52, 1), (DRIN, HX, 10)]
ROT, GELB = (255, 30, 30), (255, 220, 60)


def haufen(b, wackel=0):
    for dx, oben in zip(range(-7, 8), (13, 12, 12, 11, 11, 10, 10, 10, 10, 10, 11, 11, 12, 12, 13)):
        b.rechteck(HX + dx + wackel, oben, 1, 14 - oben, HAUFEN)
        b.setze(HX + dx + wackel, oben, WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        haufen(b)
    if DRIN + 10 <= f < ZISCH:
        bild.rechteck(HX - 8, 9, 17, 4, (4, 6, 30))
        bild.rechteck(HX - 8, 13, 17, 1, WEISS)
        haufen(bild, (f // 2) % 2 * 2 - 1)


def extra(bild, f, leer):
    if f < START:                                       # die Rakete steht bereit
        bild.rechteck(16, 9, 1, 2, ROT)
        bild.setze(16, 8, WEISS)
        bild.rechteck(17, 10, 1, 3, (120, 70, 20))
    elif START <= f < DRIN:                               # Zickzackflug mit Funkenschweif
        x, y = pfad(f, BAHN)
        vx, vy = pfad(f - 3, BAHN)
        bild.setze(vx, vy, (255, 150, 0))
        bild.setze(round((x + vx) / 2), round((y + vy) / 2), GELB)
        bild.rechteck(round(x), round(y) - 1, 1, 2, ROT)
        bild.setze(round(x), round(y) - 2, WEISS)
    elif START <= f < DRIN + 6:                          # Schnee spritzt beim Einschlag
        for k in range(5):
            bild.setze(HX - 4 + 2 * k, 9 - (f - DRIN) // 2 - k % 2, WEISS)
    if ZISCH <= f < RAUS:                               # Schneefontäne
        stark = min(1, (f - ZISCH) / 8, (RAUS - f) / 6)
        for k in range(22):
            u = (f + k * 3) % 14
            dx = ((k * 7) % 11 - 5) * 0.11
            bild.setze(HX + dx * u, 10 - (u * 1.6 - 0.09 * u * u) * stark, WEISS if k % 3 else (150, 190, 255))
    if RAUS <= f < PLATZ:                               # endlich steil nach oben
        y = 9 - (f - RAUS) * 7 // (PLATZ - RAUS)
        bild.rechteck(HX, y - 1, 1, 2, ROT)
        bild.setze(HX, y + 1, GELB)
        bild.setze(HX, y + 2, (255, 150, 0))
    blume(bild, f, PLATZ, HX, 4, (255, 0, 160), 6)
    blume(bild, f, PLATZ + 8, HX - 12, 5, (0, 200, 255), 5)
    blume(bild, f, PLATZ + 16, HX + 8, 3, GELB, 5)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 8, **R), P(START, 8, **R), P(DRIN - 10, 8, **R), P(DRIN, 8, **R),
        P(PLATZ, 8, **R), P(PLATZ + 2, 8, haltung="jubelt", bewegung="huepfen", **R), P(240, 8, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 26, **R), P(68, 26, **R), P(72, 26, **L), P(80, 26, **R), P(PLATZ + 4, 26, **R),
        P(PLATZ + 6, 26, haltung="jubelt", **R), P(240, 26, haltung="jubelt", **R))],
    [eff("funken", START - 12, 12, 16, 11), eff("ausruf", 64, 18, 26, 0), eff("frage", DRIN + 8, 24, 20, 1), eff("rauch", DRIN + 10, 20, HX, 9),
     eff("ausruf", ZISCH, 16, 32, 1), eff("herz", 210, 26, 18, 2)],
    ende=240, hinten=hinten, extra=extra)
