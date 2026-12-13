"""Der Nikolaus bückt sich, um ein Geschenk aufzuheben, und dabei fällt ihm der Bart ab. Das Kind erkennt sofort den Opa – und zwinkert ihm verschwörerisch zu."""
from szene import P, L, eff, fig, szene, gestalt

NAME = "nikolaus_opa"
TITEL = "Der Nikolaus verliert den Bart"
MODELL = "Opus 5.5"

BUECKEN, AB = 90, 100
X0 = 24
ZEILEN, FARBEN = gestalt("nikolaus", "steht")
FARBEN = dict(FARBEN, e=(150, 150, 160))
OHNE = list(ZEILEN)
OHNE[4] = "g..fffaf."
OHNE[5] = "g..feeff."
OHNE[6] = "g.rrfffrr"


def extra(bild, f, leer):
    gebueckt = BUECKEN <= f < BUECKEN + 20
    zeilen = OHNE if f >= AB else ZEILEN
    bild.figur(X0, 1 + gebueckt, zeilen, FARBEN, False)
    if f < BUECKEN + 10:
        bild.rechteck(35, 10, 4, 4, (40, 160, 60))      # Geschenk
        bild.rechteck(36, 10, 1, 4, (255, 210, 0))
    if f >= AB:                                         # Bart liegt am Boden
        y = min(12, 7 + (f - AB) // 2)
        bild.rechteck(30, y, 5, 2, (255, 255, 255))


bilder = szene("stube", [
    fig("kind_pink", P(0, 46, **L), P(AB + 10, 46, **L), P(AB + 12, 46, haltung="jubelt", **L), P(AB + 40, 46, **L), P(AB + 45, 46, haltung="winkt", **L), P(240, 46, haltung="winkt", **L))],
    [eff("ausruf", AB + 5, 15, 46, 0), eff("frage", AB + 8, 20, 30, 0), eff("stern", AB + 50, 10, 44, 1), eff("herz", AB + 70, 40, 38, 1)],
    ende=240, extra=extra)
