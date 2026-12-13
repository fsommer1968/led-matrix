"""Der Nachbar stellt den größten Kracher der ganzen Straße auf und zündet ihn feierlich an. Alle halten sich die Ohren zu – heraus kommt nur ein kleines Fähnchen mit der Aufschrift „Prost Neujahr“."""
from szene import P, R, L, eff, fig, szene

NAME = "boeller_faehnchen"
TITEL = "Der größte Kracher"
MODELL = "Opus 5.5"

ZUENDEN, PUFF = 60, 110


def extra(bild, f, leer):
    if f < PUFF:
        bild.rechteck(30, 6, 5, 7, (220, 20, 30))      # Riesenkracher
        bild.rechteck(30, 8, 5, 1, (255, 210, 0))
        lunte = 4 - max(0, (f - ZUENDEN) * 4 // (PUFF - ZUENDEN)) if f >= ZUENDEN else 4
        bild.rechteck(32, 6 - lunte, 1, lunte, (200, 200, 200))
        if f >= ZUENDEN and f % 4 < 2:
            bild.setze(32, 5 - lunte, (255, 220, 100))
    else:
        bild.rechteck(30, 9, 5, 4, (120, 20, 20))
        h = min(6, (f - PUFF) // 2)
        bild.rechteck(32, 9 - h, 1, h, (150, 150, 160))   # Stab
        if h >= 6:
            bild.rechteck(33, 3, 6, 3, (255, 255, 255))     # Fähnchen
            bild.rechteck(34, 4, 4, 1, (220, 20, 30))


bilder = szene("strasse", [
    fig("opa", P(0, 70, **L), P(ZUENDEN - 10, 36, **L), P(ZUENDEN, 36, **L), P(ZUENDEN + 15, 46, **R), P(PUFF + 20, 46, **L), P(240, 46, **L)),
    fig("kind_gelb", P(0, 14, **R), P(PUFF, 14, **R), P(PUFF + 25, 14, haltung="jubelt", **R), P(240, 14, haltung="jubelt", **R)),
    fig("hund", P(0, 22, haltung="sitzt", **R), P(ZUENDEN + 10, 22, haltung="sitzt", **R), P(ZUENDEN + 20, 4, **L), P(PUFF + 30, 4, **L), P(PUFF + 50, 22, **R), P(240, 22, haltung="sitzt", **R))],
    [eff("ausruf", ZUENDEN + 5, 25, 14, 0), eff("frage", PUFF + 15, 40, 46, 0), eff("stern", PUFF + 12, 10, 36, 4)],
    ende=240, extra=extra)
