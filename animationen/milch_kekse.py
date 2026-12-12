"""Das Kind stellt Milch und Kekse für den Weihnachtsmann hin und geht ins Bett. Der Hund ist schneller – der Weihnachtsmann findet nur noch Krümel und einen sehr zufriedenen Hund."""
from szene import L, P, R, eff, fig, schnarchen, szene

NAME = "milch_kekse"
TITEL = "Milch und Kekse"
MODELL = "Opus 5.5"

HIN, HUND, WM = 30, 80, 150
KEKS = (190, 120, 50)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(24, 9, 14, 1, (120, 72, 36))
        b.rechteck(26, 10, 1, 4, (120, 72, 36))
        b.rechteck(35, 10, 1, 4, (120, 72, 36))


def extra(bild, f, leer):
    if f < HIN:
        return
    bild.rechteck(26, 8, 6, 1, (220, 220, 230))        # der Teller
    gegessen = min(3, max(0, (f - HUND - 16) // 8)) if f >= HUND + 16 else 0
    for k in range(3 - gegessen):
        bild.rechteck(26 + 2 * k, 7, 2, 1, KEKS)
    if gegessen:
        for k in range(gegessen):
            bild.setze(27 + 2 * k, 8, (150, 90, 30))    # Krümel
    milch = f < HUND + 36
    bild.rechteck(33, 5, 2, 4, (240, 240, 250) if milch else (120, 150, 200))
    if not milch:
        bild.rechteck(33, 8, 2, 1, (240, 240, 250))
    if HUND + 40 <= f < WM:
        schnarchen(bild, f, 48, 6, (200, 200, 230))


bilder = szene("stube", [
    fig("kind_rot", P(0, -6, **R), P(HIN - 6, 22, **R), P(HIN + 4, 22, haltung="winkt"), P(HIN + 16, 22, **L), P(HIN + 36, -8, **L)),
    fig("hund", P(HUND, -8, **R), P(HUND + 14, 22, **R), P(HUND + 16, 22, bewegung="wackeln", **R), P(HUND + 38, 22, **R), P(HUND + 40, 44, haltung="liegt", **R), P(WM + 30, 44, haltung="liegt", **R), P(WM + 32, 44, haltung="sitzt", bewegung="wackeln", **R), P(240, 44, haltung="sitzt", **R)),
    fig("weihnachtsmann", P(WM, 72, **L), P(WM + 24, 36, **L), P(WM + 30, 36, bewegung="wackeln", **L), P(WM + 50, 36, **R), P(WM + 54, 36, haltung="jubelt"), P(240, 36, haltung="jubelt"))],
    [eff("stern", HIN + 2, 20, 30, 2), eff("herz", HUND + 20, 24, 26, 0), eff("frage", WM + 26, 30, 36, 0), eff("ausruf", WM + 34, 14, 44, 2), eff("herz", WM + 60, 30, 40, 0)],
    ende=240, hinten=hinten, extra=extra)
