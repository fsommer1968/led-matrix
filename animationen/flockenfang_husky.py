"""Der Husky schnappt im Sprung nach den dicken Schneeflocken, die ihm immer wieder knapp entwischen. Endlich hat er eine im Maul, doch sie ist sofort verschwunden, und er sitzt verdutzt da und sucht sie überall."""
import math

from szene import P, R, L, eff, fig, gestalt, sternchen, szene
from _winterbild import winterhimmel

NAME = "flockenfang_husky"
TITEL = "Flockenfang"
MODELL = "Opus 5.5"

HX = 26                                             # linke Kante des Huskys
FLOCKE, FUNKEL = (235, 240, 255), (130, 150, 200)
FANG, SITZ = 132, 140
# (Start, Sprung, Flockenweg-Versatz): die ersten beiden entwischen, die dritte wird gefangen
WUERFE = ((10, 44, 6), (60, 96, -7), (104, FANG, 0))
SUCHE = ((150, 164, True), (176, 190, False))       # schaut nach links, dann wieder nach rechts


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=14)


def huepfer(f, t):
    """Höhe des Sprungs zum Zeitpunkt t (12 Bilder lang)."""
    u = f - t
    return round(4 * math.sin(math.pi * u / 12)) if 0 <= u < 12 else 0


def flockenort(f, start, sprung, weg):
    """Die Flocke sinkt schaukelnd zum Maul; kurz vor dem Biss wirbelt sie um weg Pixel zur Seite und nach oben."""
    p = min(1, (f - start) / (sprung + 8 - start))
    x = HX + 8 + 2 * math.sin(f / 7) * (1 - p)
    y = -1 + 8 * p
    if weg and f > sprung + 4:                      # vom Luftzug des Bisses davongewirbelt
        q = min(1, (f - sprung - 4) / 24)
        x += weg * q
        y -= 6 * q
    return round(x), round(y)


def extra(bild, f, leer):
    for sx, sy0, v in ((5, 0, 9), (52, 5, 11), (16, 9, 13)):     # ein paar kleine Flocken im Hintergrund
        bild.setze(sx + round(math.sin(f / 9 + sx)), (sy0 + f // v) % 14, FUNKEL)
    hoch = sum(huepfer(f, s + 2) for _, s, _ in WUERFE)
    if f < SITZ:
        haltung = "steht" if hoch == 0 else "geht"
        zeilen, farben = gestalt("husky", haltung, 1 if hoch else 0)
        bild.figur(HX, 8 - hoch, zeilen, farben)
        if hoch >= 3:                                   # Maul schnappt auf
            bild.setze(HX + 7, 11 - hoch, (20, 20, 40))
    else:
        links = any(a <= f < b and l for a, b, l in SUCHE)
        zeilen, farben = gestalt("husky", "sitzt")
        bild.figur(HX, 8, zeilen, farben, spiegeln=links)
        if f >= 200 and (f // 5) % 3 == 0:              # leckt sich ratlos das Maul
            bild.setze(HX + 8, 10, (255, 60, 120))
    for start, sprung, weg in WUERFE:
        ende = sprung + 8 if not weg else sprung + 40
        if start <= f < ende:
            x, y = flockenort(f, start, sprung, weg)
            sternchen(bild, x, y, farbe=FLOCKE)


bilder = szene("kammer", [],
    [eff("ausruf", 4, 14, HX + 2, 0), eff("frage", SITZ + 4, 30, HX + 10, 0), eff("frage", 196, 26, HX + 10, 0)],
    ende=240, extra=extra, hinten=hinten)
