"""Aus der kupfernen Brennblase tropft das Kirschwasser ins Glas. Opa probiert, bekommt eine rote Nase – und spuckt Feuer."""
from basis import GELB, ORANGE, ROT
from szene import L, P, eff, fig, gestalt, szene

NAME = "schnapsbrenner"
TITEL = "Der Schnapsbrenner"
MODELL = "Opus 5.5"

KUPFER, HELL, TIEF = (215, 100, 40), (255, 165, 90), (140, 55, 20)
TRINKT, FEUER = 132, 168


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.kreis(12, 7, 4, KUPFER)               # die Brennblase
        b.rechteck(9, 5, 2, 2, HELL)
        b.rechteck(11, 1, 3, 3, KUPFER)
        b.rechteck(8, 10, 9, 1, TIEF)
        b.linie(14, 1, 24, 1, KUPFER)           # das Rohr
        b.linie(24, 1, 27, 6, KUPFER)
        b.rechteck(22, 12, 12, 1, (150, 85, 35))  # das Tischchen
        b.rechteck(24, 13, 1, 1, (100, 55, 20))
        b.rechteck(31, 13, 1, 1, (100, 55, 20))
    for k in range(5):                          # das Feuer darunter
        h = 1 + (f // 4 + k * 2) % 3
        bild.rechteck(10 + k, 14 - h, 1, h, (ORANGE, GELB, ROT)[(k + f // 4) % 3])


def glas(bild, x, y, voll):
    bild.rechteck(x, y, 1, 4, (150, 190, 230))
    bild.rechteck(x + 3, y, 1, 4, (150, 190, 230))
    bild.rechteck(x, y + 3, 4, 1, (150, 190, 230))
    if voll:
        bild.rechteck(x + 1, y + 3 - voll, 2, voll, (120, 230, 255))


def extra(bild, f, leer):
    if f < TRINKT:
        tropft = f % 24
        if 10 < f < 120 and tropft < 10:
            bild.setze(27, 7 + tropft // 3, (120, 230, 255))
        glas(bild, 26, 8, min(3, f // 34))
    z, farben = gestalt("opa")
    if f >= TRINKT:
        hopp = 0
        x = 40
        rot = f >= TRINKT + 18
        bild.figur(x, 4, z, farben, spiegeln=True)
        if rot:
            bild.setze(x, 6, (255, 0, 0))       # die rote Nase
            bild.setze(x - 1, 6, (255, 0, 0))
        if f < TRINKT + 18:                     # das Glas am Mund
            glas(bild, x - 5, 4, 2 if f < TRINKT + 9 else 1)
        else:
            glas(bild, 26, 8, 0)
    if FEUER <= f < FEUER + 22:
        lang = min(16, (f - FEUER) * 3)
        for k in range(lang):
            b = 1 + k // 5
            for dy in range(-b, b + 1):
                if (k + dy + f) % 3:
                    bild.setze(37 - k, 6 + dy, (GELB, ORANGE, ROT)[min(2, abs(dy) // 2 + (f + k) % 2)])


bilder = szene("kammer", [
    fig("opa", P(20, 72, **L), P(70, 41, **L), P(118, 41, **L), P(TRINKT - 1, 41, **L)),
    fig("kater", P(196, 74, **L), P(220, 54, haltung="sitzt", **L), P(250, 54))],
    [eff("frage", 76, 22, 41, 0), eff("ausruf", FEUER - 12, 12, 46, 0), eff("rauch", FEUER + 22, 30, 37, 4), eff("stern", FEUER + 30, 20, 46, 0), eff("frage", 226, 20, 55, 0)], ende=250, hinten=hinten, extra=extra)
