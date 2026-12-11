"""Der Wanderer klopft an die Hütte, da rutscht der ganze Schnee vom Dach. Opa macht auf – und sieht niemanden."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "berghuette"
TITEL = "Die Berghütte"
MODELL = "Opus 5.5"

KLOPFT, RUTSCHT, AUF, KOPF = 66, 100, 136, 190


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(30, 7, 26, 7, (120, 60, 22))  # Hütte
        for y in (9, 11, 13):
            b.rechteck(30, y, 26, 1, (88, 42, 14))
        for k in range(5):
            b.rechteck(28 + k * 2, 6 - k, 30 - 4 * k, 1, (70, 34, 14))
        b.rechteck(46, 8, 5, 4, (255, 190, 70))
        b.rechteck(48, 8, 1, 4, (120, 60, 22))
        b.rechteck(50, 0, 2, 3, (120, 80, 70))
    offen = f >= AUF and f < 236
    bild.rechteck(33, 8, 5, 6, (255, 200, 90) if offen else (60, 26, 8))
    if not offen:
        bild.setze(37, 11, GELB)


def extra(bild, f, leer):
    # der Schnee auf dem Dach
    if f < RUTSCHT + 12:
        u = max(0, f - RUTSCHT)
        for k in range(5):
            breit = 30 - 4 * k
            if f < RUTSCHT:
                bild.rechteck(28 + k * 2, 5 - k, breit, 1, WEISS)
            else:                               # nur die linke Hälfte rutscht
                for x in range(28 + k * 2, 43):
                    bild.setze(x - u * 1.3, 5 - k + u * (0.6 + u * 0.05), WEISS)
    if f >= RUTSCHT:
        for k in range(5):
            bild.rechteck(43, 5 - k, 15 - 2 * k, 1, WEISS)
    if AUF + 2 <= f < 236:                      # Opa schaut heraus
        z, farben = gestalt("opa")
        dreht = f // 14 % 2 and f < KOPF
        bild.figur(34, 14 - len(z) + 4, z[:6], farben, spiegeln=f >= KOPF or dreht)
    if f >= RUTSCHT + 8:                        # der Schneehaufen
        if f >= KOPF:
            z, farben = gestalt("wanderer")
            hoch = min(5, (f - KOPF) // 2 + 1)
            wipp = f // 5 % 2 if f >= KOPF + 16 else 0
            bild.figur(21, 8 - hoch - wipp, z[:hoch + 1], farben)
        h = round(zwischen(f, RUTSCHT + 8, RUTSCHT + 16, 2, 7))
        for x in range(15, 31):
            hx = round(h * min(1, 1.35 - abs(x - 22.5) / 9))
            if hx > 0:
                bild.rechteck(x, 14 - hx, 1, hx, WEISS)


bilder = szene("schneefeld", [
    fig("wanderer", P(6, -6, **R), P(50, 26, **R), P(KLOPFT, 28, **R), P(KLOPFT + 20, 28, bewegung="wackeln", **R), P(RUTSCHT - 4, 26, haltung="schaut", **R), P(RUTSCHT + 10, 24))],
    [eff("ausruf", KLOPFT, 14, 34, 1), eff("ausruf", RUTSCHT - 6, 14, 22, 0), eff("frage", AUF + 10, 22, 40, 1), eff("frage", AUF + 34, 18, 30, 1), eff("ausruf", KOPF + 2, 16, 36, 1), eff("herz", KOPF + 28, 22, 30, 1)], ende=246, hinten=hinten, extra=extra)
