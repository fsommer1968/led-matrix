"""Die Wolke zieht weiter, die Sonne strahlt, und der Schneemann fängt an zu schwitzen und zu tropfen. Ein Kind kommt mit einem Schirm und hält ihn ihm als Schatten über den Kopf, bis er wieder glücklich ist."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "schattenspender"
TITEL = "Schatten für den Schneemann"
MODELL = "Opus 5.5"

SX, KX, SONNE, KOMMT, SCHIRM = 42, 34, 30, 100, 140
GELB, STRAHL, WOLKE = (255, 210, 0), (255, 140, 0), (225, 230, 245)
SCHIRMFARBE, STOCK, TROPFEN = (230, 0, 120), (60, 30, 8), (0, 120, 255)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(56, 1, 4, 4, GELB)                   # die Sonne
        b.rechteck(55, 2, 6, 2, GELB)
    if f % 16 < 10:
        for x, y in ((53, 0), (62, 0), (53, 5), (62, 5), (52, 2), (63, 3)):
            bild.setze(x, y, STRAHL)
    wx = 54 - max(0, f - 10) * 0.8 if f < SONNE + 30 else None
    if wx is not None and wx > -12:                     # die Wolke zieht ab
        bild.rechteck(round(wx), 1, 10, 3, WOLKE)
        bild.rechteck(round(wx) + 2, 0, 6, 5, WOLKE)


def schirm(bild, x, y):
    bild.rechteck(x - 5, y, 11, 1, SCHIRMFARBE)
    bild.rechteck(x - 3, y - 1, 7, 1, SCHIRMFARBE)


def extra(bild, f, leer):
    if SONNE + 20 <= f < SCHIRM + 10:                   # der Schneemann tropft
        for k, dx in enumerate((-3, 3, -1)):
            u = (f + 9 * k) % 24
            bild.setze(SX + dx, 6 + u // 3, TROPFEN)
    if KOMMT <= f < SCHIRM - 10:                        # das Kind trägt den Schirm
        x = round(-4 + (KX + 4) * (f - KOMMT) / 30) if f < KOMMT + 30 else KX
        bild.rechteck(x + 2, 4, 1, 6, STOCK)
        schirm(bild, x + 2, 3)
    elif f >= SCHIRM - 10:                              # und hält ihn über den Schneemann
        p = min(1, (f - SCHIRM + 10) / 10)
        sy = round(3 - 2 * p)
        bild.rechteck(KX + 2, sy + 1, 1, 10 - sy - 1, STOCK)
        schirm(bild, round(KX + 2 + (SX - KX - 3) * p), sy)

bilder = szene("kammer", [
    fig("schneemann", P(0, SX), P(SONNE + 20, SX), P(SONNE + 21, SX, bewegung="wackeln"), P(SCHIRM, SX),
        P(240, SX)),
    fig("kind_rot", P(KOMMT, -4, **R), P(KOMMT + 30, KX, **R), P(240, KX, **R))],
    [eff("ausruf", SONNE + 24, 16, SX, 0), eff("herz", SCHIRM + 20, 50, 52, 4)],
    ende=240, hinten=hinten, extra=extra)
