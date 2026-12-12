"""Aus einem Samenkorn wächst im Zeitraffer eine Tanne heran, Sommer und Winter ziehen vorbei. Dann kommt einer mit der Säge, überlegt es sich anders und schmückt sie lieber draußen."""
from basis import BUNT, GELB, WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "tanne_waechst"
TITEL = "Die Tanne wächst"
MODELL = "Opus 5.5"

SAAT, WINTER, SAEGE, LICHT = 14, 116, 138, 182
X = 40
DUNKEL, GRAS, SCHNEE, KANTE = (4, 6, 30), (20, 90, 30), (120, 130, 175), (215, 225, 250)
NADEL, HELL, STAMM = (0, 120, 30), (0, 180, 50), (110, 60, 25)
LICHTER = [(X - 1, 3), (X + 2, 5), (X - 3, 7), (X + 1, 8), (X - 2, 10), (X + 4, 10), (X - 5, 11), (X + 3, 7)]


def hoehe(f):
    return round(zwischen(f, SAAT + 4, WINTER + 4, 0, 11))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, DUNKEL)
        b.rechteck(0, 13, 64, 3, GRAS)
    if f >= WINTER:
        bild.rechteck(0, 13, 64, 1, KANTE)
        bild.rechteck(0, 14, 64, 2, SCHNEE)
    if f < WINTER + 10:                                 # Sonne und Mond ziehen schnell vorbei
        u = f % 24
        sx = round(u * 64 / 24)
        bild.rechteck(sx - 1, 1 + abs(12 - u) // 4, 2, 2, GELB if f // 24 % 2 else (200, 200, 230))


def extra(bild, f, leer):
    if f < SAAT:                                        # das Samenkorn fällt
        bild.setze(X, round(zwischen(f, 0, SAAT, 0, 12)), (150, 100, 40))
        return
    h = hoehe(f)
    if h == 0:
        bild.setze(X, 12, (150, 100, 40))
    if h > 0:
        stamm = 1 if h < 6 else 2
        bild.rechteck(X, 13 - stamm, 1, stamm, STAMM)
        krone = h - stamm
        for k in range(krone):                          # von der Spitze nach unten breiter
            y = 13 - stamm - krone + k
            b = 1 + (k * 2 // 3) * 2 - (k % 3 == 2) * 2
            bild.rechteck(X - b // 2, y, max(1, b), 1, HELL if k % 3 == 0 else NADEL)
        if f >= WINTER:                                 # Schnee auf den Zweigen
            for k in range(0, krone, 3):
                y = 13 - stamm - krone + k
                b = 1 + (k * 2 // 3) * 2
                bild.setze(X - b // 2, y, WEISS)
                bild.setze(X + b // 2, y, WEISS)
    if SAEGE <= f < SAEGE + 44:                         # die Säge
        bild.rechteck(30, 9, 5, 1, (170, 170, 190))
        bild.rechteck(29, 8, 1, 2, (120, 60, 20))
    elif f >= SAEGE + 44:
        bild.rechteck(22, 12, 5, 1, (170, 170, 190))
    for i, (lx, ly) in enumerate(LICHTER):              # die Lichter
        if f >= LICHT + i * 4:
            bild.setze(lx, ly, BUNT[(i + f // 8) % len(BUNT)])
    if f >= LICHT + 36:
        bild.setze(X, 1, GELB)
        bild.rechteck(X - 1, 2, 3, 1, GELB)


bilder = szene("kammer", [
    fig("wanderer", P(SAEGE - 22, -6, **R), P(SAEGE, 28, **R), P(SAEGE + 14, 28, haltung="schaut", **R), P(SAEGE + 40, 28, **R), P(LICHT, 33, **R), P(LICHT + 30, 33, haltung="beugt", **R), P(LICHT + 40, 33, haltung="jubelt"), P(246, 33, haltung="jubelt"))],
    [eff("frage", SAEGE + 18, 26, 28, 0), eff("ausruf", SAEGE + 36, 14, 28, 0), eff("herz", LICHT + 42, 26, 46, 1), eff("funken", LICHT + 38, 20, 40, 1)], ende=246, hinten=hinten, extra=extra)
