"""Die Weihnachtspyramide auf dem Tisch dreht sich in der warmen Kerzenluft immer schneller. Schließlich hebt sie ab und schwebt wie ein Hubschrauber durch die Stube."""
from szene import P, L, eff, fig, flamme, szene

NAME = "pyramide_hebt_ab"
TITEL = "Die Pyramide hebt ab"
MODELL = "Opus 5.5"

ABHEBEN, LANDET = 130, 210
HOLZ, FLUEGEL = (170, 110, 50), (230, 200, 140)
FIGUREN = ((200, 40, 40), (40, 120, 210), (240, 190, 0))


def drehung(f):
    """Gesamter Drehwinkel in Achteln – wird immer schneller."""
    return int((f / 40) ** 2 * 8) if f < ABHEBEN else int((ABHEBEN / 40) ** 2 * 8 + (f - ABHEBEN) * 1.6)


def hoehe(f):
    if f < ABHEBEN:
        return 0
    if f < LANDET:
        return min(9, (f - ABHEBEN) // 5)
    return max(0, 9 - (f - LANDET) // 2)


def schwenk(f):
    return round(6 * __import__("math").sin((f - ABHEBEN) / 12)) if ABHEBEN + 45 <= f < LANDET else 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(22, 12, 20, 1, (120, 70, 30))        # Tisch
        b.rechteck(24, 13, 1, 1, (120, 70, 30))
        b.rechteck(39, 13, 1, 1, (120, 70, 30))


def extra(bild, f, leer):
    dy, dx = -hoehe(f), schwenk(f)
    w = drehung(f)
    cx = 32 + dx
    bild.rechteck(cx, 2 + dy, 1, 10, HOLZ)              # Achse
    for y, breit in ((5, 4), (8, 6), (11, 8)):          # Teller
        bild.rechteck(cx - breit, y + dy, 2 * breit + 1, 1, HOLZ)
        for k, farbe in enumerate(FIGUREN):             # kreisende Figürchen
            p = ((w + k * 5) % 16) / 16
            fx = cx + round((breit - 1) * __import__("math").cos(p * 6.283))
            bild.setze(fx, y - 1 + dy, farbe)
    if w % 2:                                           # Flügelrad
        bild.linie(cx - 6, 1 + dy, cx + 6, 1 + dy, FLUEGEL)
    else:
        bild.linie(cx - 3, 1 + dy, cx + 3, 1 + dy, FLUEGEL)
    for x in (cx - 7, cx + 6):                          # Kerzen
        bild.rechteck(x, 9 + dy, 2, 2, (240, 240, 230))
        flamme(bild, f, x, 8 + dy)


bilder = szene("stube", [
    fig("kind_rot", P(0, 70, **L), P(40, 48, **L), P(ABHEBEN, 48, **L), P(ABHEBEN + 5, 48, haltung="jubelt", **L), P(LANDET + 10, 48, haltung="jubelt", **L), P(LANDET + 15, 48, **L), P(240, 48, **L))],
    [eff("ausruf", ABHEBEN + 2, 20, 48, 0), eff("frage", LANDET + 15, 25, 48, 0)], ende=240, hinten=hinten, extra=extra)
