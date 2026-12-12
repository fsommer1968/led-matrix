"""Am Glühweinstand sammelt jemand alle Pfandtassen ein. Der Turm auf ihren Händen wird höher und höher und wankt – doch sie bringt ihn heil zur Bude und bekommt einen Regen aus Münzen."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "tassenpfand"
TITEL = "Der Tassenturm"
MODELL = "Opus 5.5"

ERST, ABSTAND, ANZAHL = 20, 12, 10
LOS = ERST + ANZAHL * ABSTAND + 4
FARBEN = [(200, 20, 40), (0, 120, 200), (200, 20, 40), (0, 150, 70), (220, 160, 0)]


def mx(f):
    if f < LOS:
        return 26
    return round(zwischen(f, LOS, LOS + 40, 26, 44))


def extra(bild, f, leer):
    x = mx(f)
    da = sum(1 for i in range(ANZAHL) if f >= ERST + i * ABSTAND + 8)
    abgegeben = f >= LOS + 44
    if not abgegeben:
        for k in range(da):                             # der wankende Turm
            hoehe = k / ANZAHL
            wank = round(1.6 * hoehe * hoehe * (1 if (f // (6 if f > LOS else 12)) % 2 else -1)) if da > 4 else 0
            tx, ty = x + 2 + wank, 7 - k
            bild.rechteck(tx, ty, 3, 1, FARBEN[k % len(FARBEN)])
            bild.setze(tx + 3, ty, FARBEN[k % len(FARBEN)])
    else:
        for k in range(ANZAHL):                         # abgestellt auf dem Tresen
            bild.rechteck(48 + (k % 5) * 3, 6 - (k // 5) * 1, 2, 1, FARBEN[k % len(FARBEN)])
    for i in range(ANZAHL):                             # Tassen fliegen von der Bude zu
        u = f - (ERST + i * ABSTAND)
        if 0 <= u < 8:
            p = u / 8
            ziel = 7 - da
            bild.rechteck(round(12 + (x + 2 - 12) * p), round(8 + (ziel - 8) * p - 8 * p * (1 - p)), 3, 1, FARBEN[i % len(FARBEN)])


bilder = szene("markt", [
    fig("mama", P(0, 26, **L), P(LOS, 26, **R), P(LOS + 40, 44, **R), P(LOS + 46, 44, haltung="steht", bewegung="huepfen", **R), P(LOS + 60, 44, **L), P(244, 44, **L)),
    fig("opa", P(0, 10, **R), P(244, 10, **R))],
    [eff("ausruf", ERST + 7 * ABSTAND, 14, 26, 0), eff("frage", LOS + 10, 20, 10, 0), eff("konfetti", LOS + 46, 30, 52, 0), eff("funken", LOS + 46, 30, 52, 3), eff("herz", LOS + 62, 30, 44, 0)],
    ende=244, extra=extra)
