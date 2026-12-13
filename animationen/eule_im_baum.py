"""Durch das offene Fenster fliegt eine kleine Eule herein und setzt sich mitten in den Christbaum. Dort sitzt sie still wie ein Schmuckstück und blinzelt nur ab und zu."""
from szene import P, L, eff, fig, szene
from _baum_klein import baum, kugeln
from _pfad import pfad

NAME = "eule_im_baum"
TITEL = "Die Eule im Christbaum"
MODELL = "Opus 5.5"

X, OBEN = 36, 2
LANDET = 110
FLUG = [(30, 4, 3), (60, 16, 1), (85, 26, 4), (LANDET, 35, 6)]
BRAUN, HELL, AUGE = (140, 95, 55), (200, 170, 120), (255, 210, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(2, 1, 9, 8, (150, 100, 55))          # offenes Fenster
        b.rechteck(3, 2, 7, 6, (20, 30, 70))
        baum(b, X, OBEN)
        kugeln(b, X, OBEN)


def extra(bild, f, leer):
    if f < 30:
        return
    x, y = pfad(min(f, LANDET), FLUG)
    x, y = round(x), round(y)
    bild.rechteck(x, y, 3, 3, BRAUN)
    bild.rechteck(x, y + 2, 3, 1, HELL)
    blinzelt = f >= LANDET and f % 40 < 3
    for dx in (0, 2):
        bild.setze(x + dx, y, BRAUN if blinzelt else AUGE)
    if f < LANDET and f % 6 < 3:
        bild.setze(x - 1, y + 1, BRAUN)
        bild.setze(x + 3, y + 1, BRAUN)


bilder = szene("kammer", [fig("kind_gelb", P(0, 70, **L), P(60, 54, **L), P(LANDET + 5, 54, **L), P(LANDET + 8, 54, haltung="jubelt", **L), P(240, 54, haltung="jubelt", **L))],
               [eff("ausruf", 40, 15, 54, 0), eff("herz", LANDET + 30, 40, 36, 0)], ende=240, hinten=hinten, extra=extra)
