"""Hoch im verschneiten Baumhaus brennt eine Laterne, und ein Kind lässt an einem Seil einen Korb herunter. Unten wartet sein Freund, nimmt sich Kekse heraus und winkt, bevor der Korb wieder nach oben schwebt."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "baumhaus"
TITEL = "Kekse aus dem Baumhaus"
MODELL = "Opus 5.5"

STAMM, HOLZ, WEISS = (45, 22, 4), (100, 55, 15), (240, 245, 255)
LICHT, SEIL, KORB, KEKS, HAUT = (255, 200, 40), (150, 150, 150), (160, 90, 20), (255, 170, 60), (214, 173, 143)
RUNTER, UNTEN, HOCH = 50, 110, 180


def korb_y(f):
    if f < RUNTER:
        return 6
    if f < UNTEN:
        return 6 + (f - RUNTER) * 5 / (UNTEN - RUNTER)
    if f < HOCH:
        return 11
    return max(6, 11 - (f - HOCH) * 5 / 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(43, 5, 3, 8, STAMM)
        b.rechteck(35, 1, 16, 4, HOLZ)
        b.rechteck(34, 0, 18, 1, WEISS)
        b.rechteck(46, 2, 2, 2, LICHT)
    bild.setze(47 - (f // 20) % 2, 2, (255, 240, 150))
    if 30 < f < 220:                                    # das Kind oben schaut heraus
        bild.rechteck(38, 2, 2, 2, HAUT)
        bild.rechteck(38, 1, 2, 1, (230, 210, 30))


def extra(bild, f, leer):
    y = round(korb_y(f))
    bild.rechteck(37, 5, 1, y - 5, SEIL)
    bild.rechteck(36, y, 3, 2, KORB)
    kekse = 3 if f < UNTEN + 20 else 2 if f < UNTEN + 40 else 1
    for k in range(kekse):
        bild.setze(36 + k, y - 1, KEKS)


bilder = szene("kammer", [
    fig("kind_rot", P(0, -5, **R), P(60, 32, **R), P(UNTEN + 50, 32, **R), P(UNTEN + 52, 32, haltung="winkt", **R), P(240, 32, haltung="winkt", **R))],
    [eff("ausruf", UNTEN + 2, 15, 30, 0), eff("herz", UNTEN + 55, 40, 30, 2), eff("herz", UNTEN + 75, 40, 40, 0)],
    ende=240, hinten=hinten, extra=extra)
