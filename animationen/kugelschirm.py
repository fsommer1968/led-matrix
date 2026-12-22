"""Der Kater schüttelt die Schneekugel, und der kleine Schneemann darin verschwindet jedes Mal bis zum Hut im Schnee. Beim dritten Mal spannt er rechtzeitig einen Schirm auf und streckt dem Kater die Zunge heraus."""
import math

from szene import eff, gestalt, szene
from _buehne import scheibe, weich

NAME = "kugelschirm"
TITEL = "Der Schirm in der Schneekugel"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (44, 16, 30), (150, 80, 24), (84, 40, 10)
GLAS, LUFT, SOCKEL, SOCKEL_H, FLOCKE = (150, 205, 255), (20, 60, 150), (190, 110, 0), (255, 190, 40), (240, 245, 255)
F = {"w": (255, 255, 255), "k": (12, 10, 24), "h": (230, 20, 40), "o": (255, 120, 0), "s": (0, 170, 80), "z": (255, 60, 120), "g": (255, 210, 0), "p": (255, 50, 150)}
MANN = ["..hhh..", "..hhh..", ".hhhhh.", ".wwwww.", ".wkwkw.", ".wwoww.", "..sss..", ".wwwww.", ".wwkww.", ".wwwww."]
SCHIRM = ["....ggg....", "..ppgggpp..", ".pppgggppp.", "ppppgggpppp"]
CX, CY, R = 42, 6, 7
KATER = {h: [gestalt("kater", h, k)[0] for k in range(len(gestalt.__globals__["bk"].FIGUREN["kater"]["haltungen"][h]))] for h in ("sitzt", "aufgerichtet", "geht", "buckel")}
KF = gestalt("kater")[1]
S1, S2, S3, LANG, FREI1, FREI2, ZUNGE, LACHT, ENDE = 22, 82, 142, 14, 58, 118, 186, 206, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, KANTE)


def schuettelt(f):
    return any(t <= f < t + LANG for t in (S1, S2, S3))


def innen(x, y):
    return math.hypot(x - CX, y - CY) <= R - 0.8


def kugel(bild, f):
    dx = (0, 1, 0, -1)[f % 4] if schuettelt(f) else 0
    x0 = CX + dx
    scheibe(bild, x0, CY, R, GLAS)
    scheibe(bild, x0, CY, R - 1, LUFT)
    bild.rechteck(x0 - 5, 13, 11, 1, SOCKEL_H)
    bild.rechteck(x0 - 6, 14, 13, 1, SOCKEL)
    # so hoch liegt der Schnee: nach dem Schütteln bis zum Hut, dann schüttelt er ihn ab
    hoch = 11
    for t, frei in ((S1, FREI1), (S2, FREI2)):
        if f >= t + LANG:
            hoch = 11 - round(6 * weich(f, t + LANG, t + LANG + 16)) if f < frei else 5 + round(6 * weich(f, frei, frei + 5))
    schirm = f >= S3 - 8

    def setze(x, y, farbe):
        if innen(x, y):
            bild.setze(x + dx, y, farbe)

    ruettelt = (f // 2) % 2 if any(t <= f < t + 6 for t in (FREI1 - 3, FREI2 - 3)) else 0
    for y, z in enumerate(MANN):
        for x, c in enumerate(z):
            if c != ".":
                setze(CX - 3 + x + ruettelt, 2 + y, F[c])
    if any(t <= f < t + LANG for t in (S1, S2)) or FREI2 + 8 <= f < S3:      # böser Blick
        setze(CX - 2, 5, F["k"])
        setze(CX + 2, 5, F["k"])
    if schirm:
        n = 4 if f >= S3 - 4 else 2
        for y, z in enumerate(SCHIRM[:n]):
            for x, c in enumerate(z):
                if c != ".":
                    setze(CX - 5 + x, y + 1, F[c])
        for y in range(5, 10):
            setze(CX + 5, y, F["g"])
        setze(CX + 4, 9, F["k"])                        # sein Zweigarm hält ihn
    if f >= ZUNGE:                                      # bäh!
        n = 2 if (f // 6) % 2 else 1
        for k in range(n):
            setze(CX - 1, 8 + k, F["z"])
            setze(CX, 8 + k, F["z"])
    for y in range(hoch, 13):
        for x in range(CX - 7, CX + 8):
            setze(x, y, FLOCKE)
    if FREI1 <= f < FREI1 + 8 or FREI2 <= f < FREI2 + 8:            # er schüttelt sich frei
        u = (f - FREI1) % (FREI2 - FREI1)
        for s in (-1, 1):
            for k in range(3):
                setze(CX + s * (3 + k + u // 3), 5 + k + u // 2, FLOCKE)
    # der Schnee wirbelt und rieselt
    for t in (S1, S2, S3):
        u = f - t
        if 0 <= u < LANG + 30:
            for k in range(15):
                a = k * 2.4 + u * 0.35
                r = 1.5 + (k * 1.7) % 5
                if u < LANG:
                    x, y = CX + r * math.cos(a), CY + r * math.sin(a)
                else:
                    v = u - LANG
                    x, y = CX + ((k * 5) % 13) - 6 + round(math.sin(v * 0.3 + k)), (k * 3) % 9 - 3 + v * 0.35
                    if t == S3 and abs(x - CX) < 6 and y > 0:       # am Schirm ist Schluss
                        continue
                    if y >= hoch:
                        continue
                setze(x, y, FLOCKE)
    bild.setze(x0 - 4, CY - 4, (255, 255, 255))         # ein Glanzlicht
    bild.setze(x0 - 5, CY - 3, (255, 255, 255))


def kater(bild, f):
    if any(t - 5 <= f < t + LANG + 2 for t in (S1, S2, S3)):        # er packt die Kugel mit beiden Pfoten
        z = KATER["aufgerichtet"][(f // 2) % 2 % len(KATER["aufgerichtet"])]
        x = 29 + (1 if schuettelt(f) and f % 4 < 2 else 0)
    elif ZUNGE + 4 <= f < LACHT:                        # so eine Frechheit!
        z, x = KATER["buckel"][0], 21
    else:
        z = KATER["sitzt"][(f // 10) % len(KATER["sitzt"])]
        x = 24
    y = 14 - len(z) - (round(1.6 * abs(math.sin((f - LACHT) * 0.28))) if f >= LACHT else 0)
    bild.figur(x, y, z, KF, spiegeln=BLICK != "r")


BLICK = gestalt.__globals__["bk"].FIGUREN["kater"]["blick"]


def extra(bild, f, leer):
    kugel(bild, f)
    kater(bild, f)


bilder = szene("kammer", [], [eff("ausruf", ZUNGE + 4, 14, 14, 1), eff("herz", LACHT + 6, 22, 14, 5)], ende=ENDE, hinten=hinten, extra=extra)
