"""Der Christbaum wird in der Stube aufgerichtet und ist zu hoch: Die Spitze stößt an die Decke und biegt sich zur Seite. Der Stern rutscht langsam herunter und landet genau auf dem Kopf des neugierigen Katers."""
from szene import P, R, L, eff, fig, szene
from basis import GELB
from _baum_klein import GRUEN, STAMM, KUGELN
from _pfad import pfad

NAME = "deckenbaum"
TITEL = "Zu hoch für die Stube"
MODELL = "Opus 5.5"

X, DECKE = 38, (120, 60, 14)
HEBT, BIEGT, FAELLT, LANDET, SITZT = 50, 80, 128, 136, 168
STERN = [(BIEGT, X, 1), (96, 34, 2), (FAELLT, 33, 3), (LANDET, 31, 7), (SITZT, 31, 7), (SITZT + 4, 31, 5)]


def oben(f):
    return 8 - min(4, max(0, (f - HEBT) // 7))


def stern(bild, x, y):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(x + dx, y + dy, GELB)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, DECKE)
    o = oben(f)
    for i, y in enumerate(range(o, 13)):
        bild.rechteck(X - i, y, 2 * i + 1, 1, GRUEN)
    bild.setze(X, 13, STAMM)
    for k, (dy, dx) in enumerate(((2, -1), (4, 2), (6, -3), (7, 4), (5, 0))):
        if o + dy <= 12:
            bild.setze(X + dx, o + dy, KUGELN[k])
    if f < BIEGT:                                       # gerade Spitze mit Stern
        bild.rechteck(X, o - 2, 1, 2, GRUEN)
        stern(bild, X, o - 4)
    else:                                               # an der Decke umgebogen
        for x, y in ((X, 3), (X - 1, 2), (X - 2, 2), (X - 3, 2), (X - 4, 3), (X - 5, 4)):
            bild.setze(x, y, GRUEN)


def extra(bild, f, leer):
    if f >= BIEGT:
        x, y = pfad(min(f, SITZT + 4), STERN)
        if 104 <= f < FAELLT:
            x += (f // 4) % 2                           # baumelt an der Spitze
        stern(bild, round(x), round(y))


bilder = szene("kammer", [
    fig("opa", P(0, 74, **L), P(HEBT - 10, 52, **L), P(240, 52, **L)),
    fig("kater", P(70, -8, **R), P(100, 22, **R), P(102, 26, haltung="lauert", **R), P(SITZT, 26, haltung="lauert", **R),
        P(SITZT + 1, 28, haltung="sitzt", **R), P(240, 28, haltung="sitzt", **R))],
    [eff("ausruf", BIEGT, 16, 52, 0), eff("frage", 108, 20, 22, 2), eff("ausruf", LANDET, 14, 25, 1),
     eff("herz", 190, 36, 52, 1)],
    ende=240, hinten=hinten, extra=extra)
