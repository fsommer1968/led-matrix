"""Ein Schneemann steht mitten auf der verschneiten Dorfstraße, da rumpelt der Schneepflug heran. Der Schneemann hüpft vorsichtig auf den Gehweg, lässt den Pflug vorbeiziehen und hüpft danach zufrieden zurück auf die frisch geräumte Straße."""
from szene import P, R, eff, fig, szene
from _pfad import pfad

NAME = "pflug_ausweichen"
TITEL = "Platz für den Pflug"
MODELL = "Opus 5.5"

HIMMEL, WALL, WEISS = (4, 6, 30), (200, 215, 240), (240, 245, 255)
STRASSE, SCHNEE = (45, 45, 60), (170, 185, 215)
SX, KOMMT, HOCH, RUNTER, NEU = 38, 30, 56, 168, 196
PFLUG = [(KOMMT, -14, 15), (150, 82, 15)]


def kante(f):
    """Bis zu dieser Spalte ist die Straße geräumt (Hinterkante des Pflugs)."""
    if f < KOMMT:
        return -1
    return round(pfad(f, PFLUG)[0]) - 4


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, HIMMEL)
        for sx, sy in ((5, 2), (19, 4), (33, 1), (50, 3), (60, 1)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(0, 11, 64, 2, WALL)                  # Gehweg mit Schneewall
        b.rechteck(0, 11, 64, 1, WEISS)
        b.rechteck(0, 13, 64, 3, STRASSE)
    for b in (bild, leer):                              # Schnee auf der Straße, nach dem Pflug weg, am Ende neu
        for x in range(64):
            if (f < NEU and x > kante(f)) or (f >= NEU and (x * 37) % 41 < f - NEU):
                b.rechteck(x, 13, 1, 2, SCHNEE)
                b.setze(x, 13, WEISS)


def extra(bild, f, leer):
    if KOMMT < f < 150:                                 # der Pflug schiebt Schnee vor sich her
        x = round(pfad(f, PFLUG)[0])
        for k in range(4):
            bild.setze(x + 11 + (f + k) % 3, 12 - ((f // 2 + k * 3) % 4), WEISS)


bilder = szene("kammer", [
    fig("schneemann", P(0, SX, y=14), P(HOCH - 6, SX, y=14, bewegung="wackeln"), P(HOCH, SX, y=14, bogen=4),
        P(HOCH + 10, SX, y=11), P(RUNTER, SX, y=11, bogen=3), P(RUNTER + 10, SX, y=14), P(240, SX, y=14)),
    fig("schneepflug", *[P(t, x, y=y, haltung="geht", **R) for t, x, y in PFLUG])],
    [eff("ausruf", 36, 18, SX + 6, 0), eff("frage", 120, 22, SX + 7, 0), eff("herz", RUNTER + 16, 40, SX + 6, 1)],
    ende=240, hinten=hinten, extra=extra)
