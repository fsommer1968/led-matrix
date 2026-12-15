"""Zwei Kinder schwingen in der Silvesternacht ihre Wunderkerzen und malen gemeinsam jedes eine Hälfte in die Luft. Als sich die Linien treffen, bleibt ein leuchtendes Herz zwischen ihnen stehen und pocht, bis es in Funken zerfällt."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from basis import mischen

NAME = "wunderkerzenherz"
TITEL = "Das Wunderkerzenherz"
MODELL = "Opus 5.5"

HX, HY = 28, 1                                      # linke obere Ecke des Herzens
HAELFTE = [(4, 2), (3, 1), (2, 0), (1, 0), (0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6), (4, 7)]
HAENDE = ((26, 7), (38, 7))
STAB, GLUT, SPUR, ROT = (90, 90, 100), (255, 255, 200), (255, 200, 60), (255, 20, 60)
FUNKEN = ((255, 240, 120), (255, 255, 255), (255, 170, 30))
MALEN, FERTIG, ZERFALL, AUS = 50, 110, 176, 200
SCHRITT = (FERTIG - MALEN) / (len(HAELFTE) - 1)


def punkt(seite, i):
    x, y = HAELFTE[i]
    return (HX + x if seite == 0 else HX + 8 - x), HY + y


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def kerze(bild, f, seite, spitze):
    hx, hy = HAENDE[seite]
    bild.linie(hx, hy, spitze[0], spitze[1], STAB)
    if f < AUS:
        bild.setze(spitze[0], spitze[1], GLUT)
        for k in range(5):
            u = (f + k * 3 + seite * 4) % 7
            dx = ((k * 5 + seite) % 7 - 3) * u / 4
            bild.setze(spitze[0] + dx, spitze[1] - u * 0.5 + 0.1 * u * u, FUNKEN[(k + f // 3) % 3])


def extra(bild, f, leer):
    n = max(0, min(len(HAELFTE), int((f - MALEN) / SCHRITT) + 1))
    if MALEN <= f < ZERFALL + 12:                       # die Leuchtspur bleibt stehen
        if f < FERTIG:
            farbe = SPUR
        elif f < ZERFALL:
            farbe = ROT if (f - FERTIG) // 8 % 2 == 0 else (255, 110, 150)
        else:
            farbe = mischen((4, 6, 30), ROT, (ZERFALL + 12 - f) / 12)
        for seite in (0, 1):
            for i in range(n):
                x, y = punkt(seite, i)
                if f >= ZERFALL:
                    y += (f - ZERFALL) * ((x * 7 + y) % 3 + 1) / 8
                bild.setze(x, y, farbe)
        if FERTIG <= f < ZERFALL and (f - FERTIG) // 8 % 2 == 0:     # pochend gefüllt
            for y in range(HY + 1, HY + 7):
                for x in range(HX + 1, HX + 8):
                    if bild.hole(x, y) == leer.hole(x, y) and 0 < y - HY + abs(x - HX - 4) <= 7 and not (y == HY + 1 and x == HX + 4):
                        bild.setze(x, y, (150, 0, 40))
    for seite in (0, 1):
        if f < MALEN:                                   # Wunderkerzen schräg nach oben
            spitze = (HAENDE[seite][0] + (2 if seite == 0 else -2), 3)
        elif f < FERTIG:
            spitze = punkt(seite, min(len(HAELFTE) - 1, int((f - MALEN) / SCHRITT)))
        else:                                           # danach hoch über die Köpfe gehalten
            spitze = (HAENDE[seite][0] + (-2 if seite == 0 else 2), 3)
        kerze(bild, f, seite, spitze)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 24, haltung="jubelt", **R), P(240, 24, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 41, haltung="jubelt", **L), P(240, 41, haltung="jubelt", **L))],
    [eff("herz", AUS + 6, 30, 20, 3), eff("herz", AUS + 12, 30, 44, 3)],
    ende=240, hinten=hinten, extra=extra)
