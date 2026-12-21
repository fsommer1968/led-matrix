"""Den Weihnachtsmann kitzelt es im Bart, er schaut nach links und nach rechts, und der Bart wackelt immer stärker. Da schauen zwei Mäuschen heraus, die es sich darin gemütlich gemacht haben, und er lacht, dass die Mütze hüpft."""
import math

from szene import eff, szene

NAME = "bartmaus"
TITEL = "Die Mäuse im Bart"
MODELL = "Opus 5.6"

GRUND, ROT, ROT_D, WEISS = (0, 40, 34), (225, 0, 20), (140, 0, 16), (245, 247, 255)
BART, STRAEHNE, HAUT, NASE, AUGE, MUND, WANGE = (225, 230, 250), (140, 155, 205), (225, 175, 145), (240, 90, 80), (10, 10, 30), (150, 0, 25), (240, 130, 110)
MX = 32                                             # Mitte des Gesichts
MF = {"b": (125, 125, 145), "a": (255, 110, 155), "k": (0, 0, 0), "w": (255, 255, 255), "n": (255, 50, 100), "h": (170, 170, 190)}
MAUS = ["aa.....aa", "aaabbbaaa", ".bbbbbbb.", ".bkkbkkb.", ".bkwbkwb.", ".bbbnbbb.", "..bbbbb.."]
MAUS_ZU = ["aa.....aa", "aaabbbaaa", ".bbbbbbb.", ".bbbbbbb.", ".bkkbkkb.", ".bbbnbbb.", "..bbbbb.."]
# halbe Breite des Barts, Zeile 8 bis 15
HALB = (15, 17, 18, 18, 18, 17, 16, 14)
KITZELT = ((22, -1), (62, 1), (100, 0))             # Beginn, Seite des Wackelns
RAUS1, RAUS2, LACHT = 128, 150, 172
M1, M2 = 15, 41                                     # linke Kanten der beiden Mäuse


def blick(f):
    """(Blick nach links/rechts, Blick nach unten, Augen zu)"""
    if f >= LACHT:
        return 0, 0, True
    if RAUS2 + 4 <= f:
        return 1, 1, False
    if RAUS1 + 4 <= f:
        return -1, 1, False
    if 30 <= f < 56:
        return -1, 0, False
    if 70 <= f < 96:
        return 1, 0, False
    if 104 <= f < RAUS1:
        return (-1, 0, 1, 0)[(f // 6) % 4], 1, False
    return 0, 0, f % 50 < 3


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, GRUND)


def beule(f):
    """Mitte der Beule, wo unter dem Bart etwas krabbelt, sonst None."""
    for t, seite in KITZELT:
        u = f - t
        if 0 <= u < 28:
            return round(MX + (seite * 9 if seite else 12 * math.sin(u * 0.42)) + 2 * math.sin(u * 0.8))
    return None


def maus(bild, f, x, t):
    """Eine Maus schiebt sich aus dem Bart nach oben."""
    u = f - t
    if u < 0:
        return
    hoch = min(7, 1 + u // 2)
    zeilen = MAUS_ZU if f >= LACHT and (f // 9 + x) % 3 == 0 else MAUS
    wippt = (f // 6 + x) % 2 if f >= LACHT else 0
    oben = 14 - hoch - wippt
    for k in range(hoch):
        bild.figur(x, oben + k, [zeilen[k]], MF)
    # zwei Pfötchen und eine Locke vor der Brust
    bild.rechteck(x - 1, 14 - wippt, 11, 2 + wippt, BART)
    if hoch > 4:
        bild.rechteck(x + 1, 13 - wippt, 2, 1, MF["h"])
        bild.rechteck(x + 6, 13 - wippt, 2, 1, MF["h"])


def extra(bild, f, leer):
    lacht = f >= LACHT
    huepft = round(1.4 * abs(math.sin((f - LACHT) * 0.3))) if lacht else 0
    wackelt = (f // 3) % 2 if lacht else 0
    # die Mütze
    bild.rechteck(MX - 11, 3 - huepft, 23, 2, WEISS)
    for k, (a, b) in enumerate(((-6, 12), (-8, 11), (-10, 10))):
        bild.rechteck(MX + a, k - huepft, b - a + 1, 1, ROT)
    bild.rechteck(MX + 9, 0 - huepft, 6, 2, ROT)
    bild.rechteck(MX + 13, 1 - huepft, 2, 3, ROT_D)
    bild.rechteck(MX + 12, 4 - huepft, 4, 3, WEISS)
    # das Gesicht
    bild.rechteck(MX - 10, 5, 21, 4, HAUT)
    if huepft:
        bild.rechteck(MX - 10, 5 - huepft, 21, huepft, (120, 60, 20))
    bild.rechteck(MX - 9, 7, 3, 1, WANGE)
    bild.rechteck(MX + 7, 7, 3, 1, WANGE)
    dx, dy, zu = blick(f)
    for ax in (MX - 6, MX + 4):
        if zu:
            bild.rechteck(ax, 6, 3, 1, AUGE)
            if lacht:
                bild.rechteck(ax, 6, 3, 1, HAUT)
                bild.setze(ax, 6, AUGE)
                bild.setze(ax + 1, 5, AUGE)
                bild.setze(ax + 2, 6, AUGE)
        else:
            bild.rechteck(ax - 1, 5, 5, 2, WEISS)
            bild.rechteck(ax + (-1, 1, 2)[dx + 1], 5 if not dy else 6, 2, 2 if not dy else 1, AUGE)
    # der Bart
    for k, halb in enumerate(HALB):
        y = 8 + k
        for x in range(MX - halb, MX + halb + 1):
            bild.setze(x + (wackelt if k > 3 else 0), y, BART)
    mitte = beule(f)
    for x0 in (-13, -7, 0, 7, 13):                  # Strähnen
        for k in range(3, 8):
            if mitte is None or abs(MX + x0 - mitte) > 4:
                bild.setze(MX + x0 + (k // 2) % 2 + (wackelt if k > 3 else 0), 8 + k, STRAEHNE)
    if mitte is not None:                           # die Beule wandert unter dem Bart
        for k, (halb, dick) in enumerate(((1, 3), (3, 2), (4, 1), (4, 1))):
            bild.rechteck(mitte - halb, 11 + k, 2 * halb + 1, 1, WEISS)
            bild.rechteck(mitte - halb, 11 + k, min(dick, halb + 1), 1, STRAEHNE)
            bild.rechteck(mitte + halb - min(dick, halb + 1) + 1, 11 + k, min(dick, halb + 1), 1, STRAEHNE)
    # Schnurrbart, Nase und Mund
    bild.rechteck(MX - 7, 8, 6, 2, WEISS)
    bild.rechteck(MX + 2, 8, 6, 2, WEISS)
    bild.rechteck(MX - 9, 9, 3, 1, WEISS)
    bild.rechteck(MX + 7, 9, 3, 1, WEISS)
    bild.rechteck(MX - 1, 7, 3, 2, NASE)
    if lacht:
        bild.rechteck(MX - 2, 10, 5, 1 + (f // 4) % 2, MUND)
    elif f >= 104:
        bild.rechteck(MX - 1, 10, 3, 1, MUND)
    maus(bild, f, M1, RAUS1)
    maus(bild, f, M2, RAUS2)


bilder = szene("kammer", [],
    [eff("frage", 34, 20, 8, 3), eff("frage", 74, 20, 57, 9), eff("ausruf", RAUS1, 16, 7, 3), eff("ausruf", RAUS2, 16, 58, 9),
     eff("herz", LACHT + 10, 44, 7, 6), eff("herz", LACHT + 22, 36, 57, 12)],
    ende=240, hinten=hinten, extra=extra)
