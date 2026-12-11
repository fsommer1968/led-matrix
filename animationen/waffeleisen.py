"""Der Deckel klappt zu, es dampft, und heraus springt eine Herzwaffel. Zum Schluss rieselt der Puderzucker – auch auf den Kater."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "waffeleisen"
TITEL = "Das Waffeleisen"
MODELL = "Opus 5.5"

ZU, AUF, STREU = 60, 124, 172
HERZ = [".ww.ww.", "wdwdwdw", "wwwwwww", ".wdwdw.", "..www..", "...w..."]
WF = {"w": (255, 185, 80), "d": (185, 105, 30)}


def waffel(bild, x, y):
    bild.figur(x, y, HERZ, WF)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(18, 12, 18, 2, (70, 72, 90))  # das Eisen unten
        b.rechteck(17, 11, 20, 1, (130, 134, 155))
        b.rechteck(44, 13, 15, 1, (215, 220, 240))  # der Teller
        b.rechteck(46, 12, 11, 1, (235, 240, 250))
    heiss = ZU <= f < AUF
    bild.rechteck(19, 13, 2, 1, (255, 40, 30) if heiss else (0, 220, 90))


def extra(bild, f, leer):
    if 24 <= f < 48:                            # der Teig fließt hinein
        bild.rechteck(26, 0, 3, 3, (200, 205, 225))
        bild.rechteck(27, 3, 1, 8, (255, 230, 150))
    if 40 <= f < ZU + 10:
        bild.rechteck(22, 10, 11, 1, (255, 230, 150))
    if ZU <= f < AUF:                           # der Deckel
        fall = zwischen(f, ZU, ZU + 8, 0, 1)
    elif f < ZU:
        fall = 0
    else:
        fall = 1 - zwischen(f, AUF, AUF + 8, 0, 1)
    if fall > 0.9:
        ruck = f // 4 % 2 if f > ZU + 16 else 0
        bild.rechteck(18, 8 - ruck, 18, 3, (90, 92, 115))
        bild.rechteck(18, 8 - ruck, 18, 1, (150, 155, 180))
        bild.rechteck(26, 6 - ruck, 3, 2, (70, 72, 90))
    else:
        ex, ey = round(18 - 1 * (1 - fall)), round(10 - 9 * (1 - fall))
        bild.linie(17, 10, round(17 + 17 * fall), ey, (150, 155, 180))
        bild.linie(16, 10, round(16 + 17 * fall), ey, (90, 92, 115))
    u = f - AUF - 4
    if 0 <= u < 30:                             # die Waffel hüpft auf den Teller
        p = u / 30
        waffel(bild, round(23 + 25 * p), round(6 - 5 * 4 * p * (1 - p)))
    elif u >= 30:
        waffel(bild, 48, 6)
    if STREU <= f < STREU + 44:                 # Puderzucker
        dx = (f - STREU) // 6 % 4
        bild.rechteck(50 + dx, 0, 4, 2, (170, 175, 200))
        for k in range(6):
            bild.setze(48 + (k * 5 + f) % 9, 2 + (k * 3 + f // 2) % 5, WEISS)
    if f >= STREU + 14:
        n = min(7, (f - STREU - 14) // 4)
        for k in range(n):
            bild.setze(49 + (k * 4) % 6, 7 + k % 3, WEISS)
        if f >= STREU + 30:                     # und der Kater wird weiß
            for k in range(min(8, (f - STREU - 30) // 3)):
                bild.setze(57 + (k * 5) % 5, 8 + (k * 3) % 5, WEISS)


bilder = szene("kammer", [
    fig("wichtel", P(4, -6, **R), P(30, 10, **R), P(ZU - 4, 12, bewegung="huepfen", **R), P(ZU + 8, 10, **R), P(AUF, 10, bewegung="huepfen", **R), P(AUF + 30, 10, **R), P(250, 10)),
    fig("kater", P(STREU - 30, 72, **L), P(STREU + 6, 60, haltung="sitzt", **L), P(250, 60))],
    [eff("rauch", ZU + 10, AUF - ZU - 12, 20, 6), eff("rauch", ZU + 16, AUF - ZU - 18, 33, 6), eff("stern", AUF, 14, 27, 3), eff("ausruf", STREU + 36, 16, 60, 1), eff("herz", STREU + 50, 22, 44, 1)], ende=250, hinten=hinten, extra=extra)
