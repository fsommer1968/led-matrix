"""Der kleine Schneepflug schiebt den Schnee im Dorf zu einem großen Haufen zusammen. Kaum ist er weg, bauen die Kinder daraus eine Burg mit zwei Türmen und einer Fahne."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "bagger_schnee"
TITEL = "Die Schneeburg"
MODELL = "Opus 5.5"

WEISS, GRAU, TOR, FAHNE = (240, 245, 255), (170, 185, 215), (40, 50, 90), (230, 30, 30)
SCHIEB, BAU = 90, 140


def px(f):
    """Mitte des Pflugs: fährt bis BAU-50 nach rechts, dann rückwärts hinaus."""
    if f < SCHIEB:
        return -12 + (f / SCHIEB) * 30
    return 18 - max(0, f - SCHIEB - 10) * 0.7


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    if f < BAU:                                         # Schneehaufen vor dem Schild
        rand = round(px(min(f, SCHIEB))) + 10
        h = 1 + round(min(SCHIEB, f) / SCHIEB * 5)
        for k in range(h):
            bild.rechteck(rand + h - 1 - k, 13 - h + k, 2 * k + 2, 1, WEISS if k else GRAU)
        return
    s = min(3, (f - BAU) // 20)                         # Burg wächst in drei Schritten
    bild.rechteck(30, 9, 12, 4, WEISS)
    if s >= 1:
        bild.rechteck(30, 6, 3, 3, WEISS)
        bild.rechteck(39, 6, 3, 3, WEISS)
        bild.setze(31, 5, WEISS)
        bild.setze(40, 5, WEISS)
    if s >= 2:
        bild.rechteck(35, 10, 2, 3, TOR)
        for x in (33, 36, 38):
            bild.setze(x, 8, WEISS)
    if s >= 3:
        bild.rechteck(40, 1, 1, 4, GRAU)
        bild.rechteck(41, 1, 2 + (f // 8) % 2, 2, FAHNE)


bilder = szene("kammer", [
    fig("schneepflug", P(0, -12, **R), P(SCHIEB, 18, **R), P(SCHIEB + 10, 18, **R), P(SCHIEB + 45, -14, **R)),
    fig("kind_rot", P(BAU - 25, -5, **R), P(BAU, 24, **R), P(BAU + 70, 24, bewegung="wackeln", **R), P(BAU + 72, 24, haltung="jubelt", **R), P(240, 24, haltung="jubelt", **R)),
    fig("kind_gelb", P(BAU - 25, 70, **L), P(BAU, 48, **L), P(BAU + 70, 48, bewegung="wackeln", **L), P(BAU + 72, 48, haltung="jubelt", **L), P(240, 48, haltung="jubelt", **L))],
    [eff("ausruf", BAU - 5, 15, 48, 0), eff("herz", BAU + 75, 40, 36, 4)],
    ende=240, hinten=hinten)
