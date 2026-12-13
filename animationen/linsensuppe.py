"""Zu Neujahr steht ein Topf Linsensuppe auf dem Tisch, und das Kind löffelt fleißig, die Mutter schaut zu. Jede Linse im Löffel verwandelt sich dabei in einen glänzenden Taler, und neben dem Teller wächst ein goldener Stapel."""
from szene import P, R, L, eff, fig, szene

NAME = "linsensuppe"
TITEL = "Linsen bringen Taler"
MODELL = "Opus 5.5"

TISCH, TELLER, SUPPE, LOEFFEL = (60, 30, 6), (230, 230, 240), (110, 80, 10), (180, 180, 195)
GOLD, GLANZ = (255, 200, 30), (255, 255, 180)
ANF, TAKT, ZUEGE = 30, 26, 6
TX = 30                                                 # Teller


def hinten(bild, f, leer):
    pass


def extra(bild, f, leer):
    bild.rechteck(10, 11, 44, 1, TISCH)                 # Tisch vor den Figuren
    bild.rechteck(10, 12, 44, 2, (40, 20, 4))
    bild.rechteck(TX - 2, 9, 6, 2, TELLER)
    bild.rechteck(TX - 1, 9, 4, 1, SUPPE)
    n = max(0, min(ZUEGE, (f - ANF) // TAKT + 1)) if f >= ANF else 0
    fertig = min(ZUEGE, max(0, (f - ANF - 18) // TAKT + 1)) if f >= ANF + 18 else 0
    for k in range(fertig):                             # Stapel der Taler
        bild.rechteck(38, 10 - k, 3, 1, GOLD if k % 2 else (230, 160, 20))
    if fertig:
        bild.setze(38 + (f // 10) % 3, 11 - fertig, GLANZ)
    if ANF <= f < ANF + ZUEGE * TAKT:
        u = (f - ANF) % TAKT
        if u < 10:                                      # Löffel hebt eine Linse
            x, y = TX - u * 0.4, 8 - u * 0.2
            bild.rechteck(round(x) - 2, round(y) + 1, 2, 1, LOEFFEL)
            bild.setze(round(x), round(y), SUPPE if u < 5 else GOLD)
            if u >= 5:
                bild.setze(round(x), round(y) - 1, GLANZ)
        elif u < 18:                                    # Taler hüpft auf den Stapel
            p = (u - 10) / 8
            x, y = TX - 4 + p * 13, 6 - 8 * p * (1 - p) + p * (4 - fertig)
            bild.rechteck(round(x), round(y), 2, 1, GOLD)


bilder = szene("kammer", [
    fig("kind_pink", P(0, -5, **R), P(25, 22, **R), P(ANF + ZUEGE * TAKT + 10, 22, **R), P(ANF + ZUEGE * TAKT + 12, 22, haltung="jubelt", **R), P(240, 22, haltung="jubelt", **R)),
    fig("mama", P(0, 69, **L), P(25, 48, **L), P(240, 48, **L))],
    [eff("frage", ANF + 8, 20, 22, 0), eff("ausruf", ANF + 2 * TAKT, 15, 48, 0), eff("funken", ANF + ZUEGE * TAKT, 40, 39, 3), eff("herz", ANF + ZUEGE * TAKT + 20, 40, 48, 0)],
    ende=240, hinten=hinten, extra=extra)
