"""Hieb um Hieb geht es den gefrorenen Wasserfall hinauf. Und wer sitzt oben schon gemütlich? Die Gämse."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "eisklettern"
TITEL = "Am gefrorenen Wasserfall"
MODELL = "Opus 5.5"

KL = [["..rr...", ".rrrr..", ".shh...", "..jj.gg", ".jjjjg.", "jjjj...", ".jjj...", ".b.b...", ".b..b.."],
      ["..rr...", ".rrrr..", ".shh.g.", "..jj.gg", ".jjjj..", "jjjj...", ".jjj...", ".bb....", ".b.b..."]]
FK = {"r": ROT, "s": (20, 20, 30), "h": (235, 180, 140), "j": (255, 170, 0), "g": (200, 205, 225), "b": (70, 80, 130)}
OBEN = 206


def wand(b, hub):
    """Felswand rechts mit Eisfall; hub = so viele Zeilen ist das Bild nach unten gerutscht."""
    kante = -22 + hub
    for y in range(16):
        tief = y - kante
        if tief < 0:
            continue
        for x in range(30, 64):
            if tief < 2:
                c = WEISS
            elif x < 46:                        # das Eis
                z = (tief + (x * 5) % 11) % 11
                c = (200, 235, 255) if x % 4 == 1 and z < 5 else (90, 160, 225) if x % 4 == 3 else (130, 195, 245)
            else:
                z = ((x // 4) * 7 + tief // 4 * 5) % 9
                c = (62, 58, 72) if z < 4 else (84, 80, 96) if z < 8 else (105, 100, 118)
            b.setze(x, y, c)


def hinten(bild, f, leer):
    n = min(max(0, f - 30), OBEN - 30)
    hub = round(n / (OBEN - 30) * 36)
    wand(bild, hub)
    boden = 13 + hub
    for b in (bild,):
        if hub:
            b.rechteck(0, 13, 30, 3, (0, 0, 20))
            if boden < 16:
                b.rechteck(0, boden, 30, 16 - boden, (200, 215, 255))
    if f >= 230 or f < 4:
        wand(leer, hub)
    for k in range(3):                          # ferne Gipfel
        gy = 18 - k + hub // 12
        for d in range(8):
            if gy + d - 6 < (boden if boden < 16 else 16):
                bild.rechteck(5 + k * 9 - d, gy + d - 6, 2 * d + 1, 1, (40, 48, 80) if d > 1 else (160, 170, 200))


def extra(bild, f, leer):
    n = min(max(0, f - 30), OBEN - 30)
    hub = round(n / (OBEN - 30) * 36)
    # die Gämse oben
    z, farben = gestalt("gaemse")
    farben = dict(farben, b=(140, 75, 30), e=(90, 45, 15))
    gy = -22 + hub - len(z)
    bild.figur(46, gy, z, farben, spiegeln=True)
    klettert = 30 < f < OBEN
    k = f // 8 % 2 if klettert else 0
    y = 6 if f < OBEN - 20 else round(zwischen(f, OBEN - 20, OBEN, 6, 7))
    x = 23 if f < OBEN else round(zwischen(f, OBEN + 4, OBEN + 14, 23, 31))
    if f >= OBEN + 4:
        y = round(zwischen(f, OBEN + 4, OBEN + 12, 7, 5))
    bild.figur(x, y - (k if klettert else 0), KL[k], FK)
    if klettert and f % 16 < 5:
        for j in range(3):
            bild.setze(29 - j, 8 + j * 2 + f % 16, (200, 235, 255))
    for yy in range(y + 8, 16):                 # das Seil
        bild.setze(x, yy, (255, 60, 160))


bilder = szene("himmel", [], [eff("ausruf", OBEN - 8, 22, 26, 0), eff("frage", OBEN + 16, 24, 34, 0)], ende=250, hinten=hinten, extra=extra)
