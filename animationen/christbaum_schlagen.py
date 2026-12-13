"""Die Familie zieht in den verschneiten Wald und sucht sich ihren Christbaum selbst aus. Opa sägt, das Bäumchen fällt in den Schnee, und das Kind zieht es auf dem Schlitten heim."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "christbaum_schlagen"
TITEL = "Den Christbaum selbst schlagen"
MODELL = "Opus 5.5"

SAEGEN, FAELLT, HEIM = 60, 110, 140
LIEGT = (["..tttt...", "bbttttttt", "..tttt..."], {"t": (0, 120, 40), "b": (110, 60, 25)})
SCHLITTEN = [(HEIM, 30, 0), (215, 72, 0)]


def extra(bild, f, leer):
    if SAEGEN <= f < FAELLT:                            # Säge
        s = (f // 3) % 2 * 2
        bild.rechteck(27 + s, 12, 4, 1, (180, 180, 195))
        if f % 6 < 3:
            bild.setze(31, 13, (220, 190, 140))
    if f >= FAELLT:
        x = 30 if f < HEIM else round(pfad(f, SCHLITTEN)[0])
        if f >= FAELLT + 15:
            bild.rechteck(x - 4, 13, 10, 1, (150, 90, 40))     # Schlitten
            bild.setze(x + 6, 12, (150, 90, 40))
        zeilen, farben = LIEGT
        bild.figur(x - 4, 10, zeilen, farben, False)


bilder = szene("wald", [
    fig("tanne", P(0, 33), P(FAELLT, 33)),
    fig("opa", P(0, -4, **R), P(SAEGEN - 5, 25, **R), P(FAELLT + 10, 25, **R), P(200, 60, **R)),
    fig("kind_rot", P(10, -6, **R), P(SAEGEN, 18, **R), P(HEIM, 18, **R), P(HEIM + 5, 38, **R), P(215, 80, **R)),
    fig("hund", P(20, -10, **R), P(SAEGEN + 5, 13, **R), P(FAELLT, 13, haltung="sitzt", **R), P(HEIM + 5, 13, **R), P(220, 66, **R))],
    [eff("ausruf", FAELLT, 20, 33, 4), eff("herz", HEIM, 25, 20, 0)],
    ende=220, extra=extra)
