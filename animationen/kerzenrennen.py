"""Vier Kerzen brennen auf dem Fensterbrett um die Wette herunter, die große geht als Erste aus. Ganz zum Schluss leuchtet nur noch die kleinste – sie hält am längsten durch."""
from szene import flamme, sternchen, szene

NAME = "kerzenrennen"
TITEL = "Das Kerzenrennen"
MODELL = "Opus 5.5"

KERZEN = [(14, 10, 0.065, (220, 40, 40)), (26, 8, 0.045, (60, 120, 220)), (38, 6, 0.03, (40, 160, 70)), (50, 3, 0.01, (240, 190, 0))]


def hoehe(start, rate, f):
    return max(0, round(start - rate * f))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 13, 64, 3, (110, 65, 30))


def extra(bild, f, leer):
    alle_aus = True
    for x, start, rate, farbe in KERZEN:
        h = hoehe(start, rate, f)
        if h:
            bild.rechteck(x, 13 - h, 2, h, farbe)
            flamme(bild, f, x, 12 - h)
            alle_aus = False if rate > 0.01 else alle_aus
        else:
            bild.rechteck(x - 1, 12, 4, 1, farbe)       # Wachspfütze
            if f % 24 < 12:
                bild.setze(x, 11 - (f % 12) // 4, (120, 120, 130))
    if alle_aus and f % 10 < 6:
        sternchen(bild, 51, 2, gross=f % 20 < 10)


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
