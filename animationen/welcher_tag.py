"""Zwischen den Jahren auf dem Sofa: Die Wochentage wirbeln durcheinander, Montag, Freitag, Sonntag. Am Ende weiß keiner mehr, welcher Tag eigentlich ist."""
from szene import P, eff, fig, gestalt, schnarchen, szene

NAME = "welcher_tag"
TITEL = "Welcher Tag ist heute?"
MODELL = "Opus 5.5"

TAGE = ["MO", "DI", "MI", "DO", "FR", "SA", "SO"]
STOPP = 180
SOFA = (40, 70, 130)
PAPA, FP = gestalt("laeufer", liegend=True)


def tag(f):
    if f >= STOPP:
        return None
    takt = max(3, 24 - f // 8)
    return TAGE[(f // takt * 3) % 7]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(3, 8, 28, 4, SOFA)
        b.rechteck(1, 5, 3, 7, SOFA)
        b.rechteck(30, 5, 3, 7, SOFA)
        b.rechteck(38, 0, 22, 10, (230, 230, 235))      # der Kalender
        b.rechteck(38, 0, 22, 2, (220, 30, 40))


def extra(bild, f, leer):
    bild.figur(6, 4, PAPA, FP)
    bild.rechteck(10, 5, 18, 3, (200, 80, 60))         # die Wolldecke
    t = tag(f)
    if t:
        bild.text(43, 2, t, (30, 30, 40))
    if f < 60 or f >= STOPP + 30:
        schnarchen(bild, f, 6, 0)


bilder = szene("kammer", [], [eff("frage", STOPP, 50, 46, 1), eff("frage", STOPP + 10, 40, 52, 2), eff("frage", 100, 30, 14, 0), eff("stern", 60, 16, 8, 1)],
               ende=244, hinten=hinten, extra=extra)
