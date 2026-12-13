"""Der Hund schnüffelt neugierig am frisch aufgestellten Weihnachtsbaum. Dann muss er gewaltig niesen – alle Kugeln wackeln, und eine kullert ihm vor die Pfoten."""
from szene import P, R, L, eff, fig, szene
from _baum_klein import baum, kugeln

NAME = "hund_tanne"
TITEL = "Der Hund niest"
MODELL = "Opus 5.5"

X, OBEN = 30, 2
NIESEN = 110


def hinten(bild, f, leer):
    for b in (bild, leer):
        baum(b, X, OBEN)
    wackeln = (f // 2) % 2 if NIESEN <= f < NIESEN + 30 else 0
    kugeln(bild, X, OBEN, dx=wackeln)


def extra(bild, f, leer):
    if NIESEN <= f < NIESEN + 8:                        # Niespuste
        for k in range(5):
            bild.setze(37 - (f - NIESEN) - k % 2, 8 + k % 3, (220, 230, 255))
    u = f - NIESEN - 10
    if u >= 0:                                          # Kugel fällt und rollt
        x = min(48, 33 + u // 3) if u > 12 else 33
        y = min(12, 8 + u // 3)
        bild.setze(x, y, (60, 120, 230))


bilder = szene("stube", [
    fig("hund", P(0, 72, **L), P(60, 44, **L), P(NIESEN - 5, 42, **L), P(NIESEN, 42, bewegung="wackeln", **L), P(NIESEN + 8, 44, **L), P(NIESEN + 40, 52, **L), P(NIESEN + 45, 52, haltung="sitzt", **L), P(240, 52, haltung="sitzt", **L))],
    [eff("frage", 70, 25, 44, 0), eff("ausruf", NIESEN, 15, 40, 2), eff("herz", NIESEN + 70, 40, 52, 4)],
    ende=240, hinten=hinten, extra=extra)
