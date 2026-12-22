"""Der Pinguin wirft der Robbe Schneekugeln zu, und sie fängt eine nach der anderen mit der Nase und balanciert sie übereinander. Zuletzt wirft er ihr seine Mütze obenauf, und fertig ist der Schneemann auf der Nase."""
import math

from szene import eff, gestalt, szene
from _buehne import weich

NAME = "robbenschneemann"
TITEL = "Der Schneemann auf der Nase"
MODELL = "Opus 5.6"

HIMMEL, EIS, WASSER, STERN = (12, 24, 92), (200, 226, 255), (70, 130, 220), (150, 160, 210)
WEISS, SCHATTEN, AUGE, MOEHRE = (255, 255, 255), (170, 190, 235), (12, 10, 24), (255, 110, 0)
RF = {"a": (150, 160, 190), "d": (92, 100, 132), "k": (8, 8, 14), "w": (255, 255, 255), "h": (200, 208, 228)}
# die Robbe liegt rechts und reckt die Nase nach oben
ROBBE = ["..kk......aaaaaaa.......", ".aaaaa..aaaaaaaaaaa..d.d", "aawkaaaaaaaaaaaaaaaaaddd", "aakkaaaaaaaaaaaaaaaaadd.", ".hhhhaddddaaaaaaaaaa...."]
PINGUIN, PF = {h: gestalt("pinguin_blau", h)[0] for h in ("steht", "ausholen", "jubelt")}, gestalt("pinguin_blau")[1]
MUETZE = ["..a..", ".bbb.", "bbbbb"]
PX, RX = 7, 36                                          # linke Kante des Pinguins und der Robbe
NX, NY = RX + 2, 8                                      # hier liegt die unterste Kugel auf
W1, W2, W3, FLUG, FROH, ENDE = 28, 78, 128, 18, 160, 242


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((24, 2), (57, 3)):
            b.setze(x, y, STERN)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, WASSER)


def neigung(f):
    """So weit schwankt der Turm auf der Nase."""
    d = 0
    for t in (W1, W2, W3):
        u = f - t - FLUG
        if 0 <= u < 28:
            d += 1.8 * math.sin(u * 0.55) * (1 - u / 28)
    if f >= FROH:
        d += math.sin((f - FROH) * 0.24)
    return d


def kugel(bild, x, y, gross):
    """Schneekugel mit unterster Zeile y und Mitte x: 5×4 oder 3×3."""
    x, y = round(x), round(y)
    if gross:
        bild.rechteck(x - 2, y - 2, 5, 2, WEISS)
        bild.rechteck(x - 1, y - 3, 3, 4, WEISS)
        bild.rechteck(x - 1, y, 3, 1, SCHATTEN)
    else:
        bild.rechteck(x - 1, y - 2, 3, 3, WEISS)


def muetze(bild, x, y, klein=False):
    """Mütze mit der Krempe in Zeile y."""
    z = [".a.", "bbb"] if klein else MUETZE
    bild.figur(round(x) - len(z[0]) // 2, round(y) - len(z) + 1, z, PF)


def flugbahn(f, t, x0, y0, x1, y1, hoch):
    p = (f - t) / FLUG
    return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - 4 * hoch * p * (1 - p)


def robbe(bild, f):
    froh = f >= FROH
    wippt = 1 if any(t + FLUG <= f < t + FLUG + 3 for t in (W1, W2)) else 0            # sie federt den Wurf ab
    bild.figur(RX, 9 + wippt, ROBBE[: 5 - wippt], RF)
    if froh or f % 63 < 3:
        bild.rechteck(RX + 2, 11, 2, 1, RF["a"])
    if froh:                                            # sie klatscht mit der Flosse
        s = (f // 5) % 2
        bild.rechteck(RX + 6, 13 - s, 4, 1 + s, RF["d"])
    return wippt


def turm(bild, f, wippt):
    d = neigung(f)
    y = NY + wippt
    if f >= W1 + FLUG:
        kugel(bild, NX + 0.3 * d, y, True)
    if f >= W2 + FLUG:
        x = NX + 0.8 * d
        kugel(bild, x, y - 4, False)
        x = round(x)
        if f >= W3 + FLUG:                              # jetzt bekommt er ein Gesicht
            muetze(bild, NX + 1.1 * d, y - 7, klein=True)
        bild.setze(x - 1, y - 5, AUGE)
        bild.setze(x + 1, y - 5, AUGE)
        bild.setze(x, y - 4, MOEHRE)
        bild.setze(round(NX + 0.3 * d), y - 1, AUGE)


def pinguin(bild, f):
    holt = next((t for t in (W1, W2, W3) if t - 14 <= f < t), None)
    wirft = any(t <= f < t + 6 for t in (W1, W2, W3))
    froh = f >= FROH
    barhaupt = f >= W3 - 8
    z = PINGUIN["ausholen" if holt or wirft else "jubelt" if froh and (f // 5) % 2 else "steht"]
    y = 4
    if wirft:
        y -= 1
    elif froh:
        y -= round(2.4 * abs(math.sin((f - FROH) * 0.28)))
    if barhaupt:
        z = ["........"] * 3 + ["..ccc..."] + z[4:]
    bild.figur(PX, y, z, PF)
    # was er in den Flossen hält
    if holt:
        hx, hy = PX + 9, 9 - round(2 * weich(f, holt - 14, holt))
        if holt == W3:
            if barhaupt:
                muetze(bild, hx + 1, hy + 1)
        else:
            kugel(bild, hx + 1, hy + 1, holt == W1)
    for t, gross in ((W1, True), (W2, False)):          # am Boden liegen die Kugeln bereit
        if f < t - 14:
            kugel(bild, 21 + (0 if gross else 6), 13, gross)


def extra(bild, f, leer):
    wippt = robbe(bild, f)
    turm(bild, f, wippt)
    pinguin(bild, f)
    for t, ziel, hoch in ((W1, NY, 5), (W2, NY - 4, 4), (W3, NY - 7, 3)):
        if t <= f < t + FLUG:
            x, y = flugbahn(f, t, PX + 10, 8, NX, ziel, hoch)
            if t == W3:
                muetze(bild, x, max(1, y), klein=f > t + 9)
            else:
                kugel(bild, x, max(3, y), t == W1)


bilder = szene("kammer", [], [eff("ausruf", W3 - 24, 12, 18, 1), eff("herz", FROH + 2, 26, 26, 5)], ende=ENDE, hinten=hinten, extra=extra)
