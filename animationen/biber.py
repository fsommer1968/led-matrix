"""Der Biber nagt eine Tanne um und schleppt sie nach Hause. Bald leuchtet auf seiner Burg der schönste Christbaum am See."""
import math

from basis import GELB, ROT, WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "biber"
TITEL = "Der Biber"
MODELL = "Opus 5.5"

STEHT = ["......bbb.", ".....bbkbb", ".....bbbbw", "...bbbbbb.", "kkbbbbbbb.", "kkk.bb.bb."]
GEHT = ["......bbb.", ".....bbkbb", ".....bbbbw", "...bbbbbb.", "kkbbbbbbb.", "kkk.b.bb.."]
FARBEN = {"b": (175, 85, 25), "k": (70, 35, 15), "w": WEISS}
FAELLT, ZIEHT, WEG, AN = 92, 120, 168, 186
KERZEN = [(53, 1), (51, 3), (55, 4), (50, 6), (53, 5), (56, 6)]


def tanne(bild, x, y, winkel, lang=10):
    """Eine Tanne mit Fuß bei (x, y), um den Winkel nach rechts geneigt."""
    c, s = math.cos(winkel), math.sin(winkel)
    for k in range(lang * 2 + 1):
        h = k / 2
        halb = 0.4 if h < 2 else (lang - h) * 0.42 + (0.8 if int(h) % 3 == 2 else 0)
        for q in range(-8, 9):
            b = q / 2
            if abs(b) <= halb:
                farbe = (130, 65, 20) if h < 2 else (0, 125, 45)
                bild.setze(round(x + h * s + b * c), round(y - h * c + b * s), farbe)


def burg(bild):
    for k, halb in enumerate((4, 6, 8, 9, 9, 10)):
        for x in range(53 - halb, 54 + halb):
            bild.setze(x, 8 + k, (140, 75, 25) if (x * 2 + k * 3) % 5 else (85, 42, 14))
    for x in range(50, 57):
        bild.setze(x, 8, (215, 225, 245))


def hinten(bild, f, leer):
    if f >= WEG + 10:
        tanne(bild, 53, 8 + round(max(0, 6 - (f - WEG - 10) / 2)), 0, 8)
        if f >= AN:
            for k, (x, y) in enumerate(KERZEN):
                bild.setze(x, y, (GELB, ROT, (0, 170, 255))[(k + f // 9) % 3])
    for b in (bild, leer):
        burg(b)
        b.rechteck(50, 11, 4, 3, (255, 190, 60) if f >= AN else (20, 10, 8))


def extra(bild, f, leer):
    if f < ZIEHT:
        w = math.pi / 2 * min(1, max(0, f - FAELLT) / 18) ** 2
        tanne(bild, 24, 13 - (1 if w > 1.4 else 0), w)
        if f >= 50:                             # der Stumpf
            bild.rechteck(23, 13, 3, 1, (130, 65, 20))
    elif f < WEG:
        bild.rechteck(23, 13, 3, 1, (130, 65, 20))
    if 46 <= f < FAELLT:                        # Späne fliegen
        for k in range(4):
            u = (f * 2 + k * 6) % 16
            bild.setze(22 - u * 0.6, 11 - u * 0.7 + u * u * 0.06, (255, 200, 120))
    if f < ZIEHT:
        x = zwischen(f, 8, 40, -10, 13)
        z = GEHT if f < 40 and f // 4 % 2 else STEHT
        if 46 <= f < FAELLT:
            x += f // 3 % 2
        bild.figur(round(x), 8, z, FARBEN)
    elif f < WEG:
        x = zwischen(f, ZIEHT, WEG, 13, 46)
        bild.figur(round(x), 8, GEHT if f // 4 % 2 else STEHT, FARBEN)
        # die Tanne liegt ihm über dem Rücken
        tanne(bild, round(x) + 7, 10, -math.pi / 2 - 0.12)
    elif f >= AN + 10:
        x = zwischen(f, AN + 10, AN + 34, 44, 32)
        laeuft = f < AN + 34
        bild.figur(round(x), 8 - (0 if laeuft else f // 6 % 2), GEHT if laeuft and f // 4 % 2 else STEHT, FARBEN, spiegeln=laeuft)


bilder = szene("schneefeld", [
    fig("hase", P(212, -8, **R), P(232, 14, haltung="maennchen", **R), P(250, 14))],
    [eff("ausruf", FAELLT - 4, 18, 20, 0), eff("funken", AN, 20, 53, 0), eff("herz", AN + 40, 28, 40, 2)], ende=250, hinten=hinten, extra=extra)
