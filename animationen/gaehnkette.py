"""Der Eisbär gähnt, davon muss die Robbe gähnen und dann der Pinguin, und einer nach dem anderen schläft ein. Zuletzt gähnt sogar der Mond und macht das Licht aus."""
from szene import schnarchen, szene
from basis import mischen

NAME = "gaehnkette"
TITEL = "Das ansteckende Gähnen"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D = (8, 14, 62), (225, 235, 255), (120, 160, 225)
AUGE, RACHEN, ZUNGE = (5, 5, 15), (110, 0, 25), (255, 90, 120)
BAER, BAER_S, OHR = (250, 246, 230), (200, 190, 165), (240, 150, 160)
ROBBE, ROBBE_H = (105, 125, 165), (175, 190, 215)
PINGU, PINGU_H, SCHNABEL = (35, 40, 110), (245, 245, 255), (255, 150, 0)
MOND = (255, 225, 110)
# wann wer gähnt (je 30 Bilder) und einschläft
DAUER = 30
BG, RG, PG, MG = 18, 56, 94, 132
AUS, ENDE = 170, 230


def zustand(f, t):
    """0 = wach, 1 = gähnt, 2 = schläfrig, 3 = schläft; dazu wie weit der Mund offen ist (0 bis 4)."""
    u = f - t
    if u < 0:
        return 0, 0
    if u < DAUER:
        return 1, min(4, 1 + u // 3, 1 + (DAUER - u) // 3)
    return (2, 0) if u < DAUER + 14 else (3, 0)


def augen(bild, x1, x2, y, art, blick=0):
    """Zwei Augen 2×2: wach, halb zu, zu."""
    for x in (x1, x2):
        if art == 0:
            bild.rechteck(x + blick, y, 2, 2, AUGE)
        elif art == 2:
            bild.rechteck(x, y + 1, 2, 1, AUGE)
        else:
            bild.rechteck(x - (0 if x == x2 else 1), y + 1, 3, 1, AUGE)


def mund(bild, mitte, y, auf, breit):
    """Der gähnende Mund, auf Zeilen hoch, mit Zunge."""
    for k in range(auf):
        b = breit - (2 if k in (0, auf - 1) and auf > 2 else 0)
        bild.rechteck(mitte - b // 2, y + k, b, 1, RACHEN)
    if auf >= 3:
        bild.rechteck(mitte - breit // 2 + 1, y + auf - 2, breit - 2, 1, ZUNGE)
        bild.rechteck(mitte - breit // 2 + 2, y + auf - 1, breit - 4, 1, ZUNGE)


def rund(bild, mitte, oben, form, farbe):
    for k, halb in enumerate(form):
        bild.rechteck(mitte - halb, oben + k, 2 * halb + 1, 1, farbe)


def baer(bild, f):
    art, auf = zustand(f, BG)
    y = 3 - (1 if auf >= 3 else 0) + (1 if art == 3 else 0)
    m = 9
    for ox in (m - 7, m + 4):
        bild.rechteck(ox, y - 1, 4, 3, BAER)
        bild.rechteck(ox + 1, y, 2, 2, OHR)
    rund(bild, m, y, (6, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7), BAER)
    augen(bild, m - 5, m + 4, y + 2, art, 1 if art == 0 and f < BG - 8 else 0)
    bild.rechteck(m - 3, y + 4, 7, 3, BAER_S)
    bild.rechteck(m - 1, y + 4, 3, 2, AUGE)
    if auf:
        mund(bild, m, y + 6, auf, 7)
    else:
        bild.rechteck(m - 1, y + 7, 3, 1, (120, 90, 80))


def robbe(bild, f):
    art, auf = zustand(f, RG)
    y = 4 - (1 if auf >= 3 else 0) + (1 if art == 3 else 0)
    m = 27
    rund(bild, m, y, (4, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7), ROBBE)
    schaut = -1 if BG <= f < RG else 0
    augen(bild, m - 4, m + 3, y + 2, art, schaut)
    bild.rechteck(m - 3, y + 4, 7, 2, ROBBE_H)
    bild.rechteck(m - 1, y + 4, 3, 1, AUGE)
    if auf:
        mund(bild, m, y + 5, auf, 7)
    else:
        bild.rechteck(m, y + 5, 1, 1, AUGE)


def pinguin(bild, f):
    art, auf = zustand(f, PG)
    y = 3 - (1 if auf >= 3 else 0) + (1 if art == 3 else 0)
    m = 43
    rund(bild, m, y, (4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5), PINGU)
    bild.rechteck(m - 4, y + 2, 4, 4, PINGU_H)
    bild.rechteck(m + 1, y + 2, 4, 4, PINGU_H)
    bild.rechteck(m - 4, y + 7, 9, 5, PINGU_H)
    schaut = -1 if RG <= f < PG else 0
    augen(bild, m - 3, m + 2, y + 3, art, schaut)
    if auf:                                         # der Schnabel klappt weit auf
        bild.rechteck(m - 1, y + 5 - (1 if auf > 2 else 0), 3, 1, SCHNABEL)
        bild.rechteck(m - 1, y + 6 - (1 if auf > 2 else 0), 3, max(1, auf - 1), RACHEN)
        if auf > 2:
            bild.rechteck(m, y + 4 + auf - 1, 1, 1, ZUNGE)
        bild.rechteck(m - 1, y + 5 + auf - 1, 3, 1, SCHNABEL)
    else:
        bild.rechteck(m - 1, y + 5, 3, 1, SCHNABEL)
        bild.rechteck(m, y + 6, 1, 1, SCHNABEL)


def mond(bild, f):
    art, auf = zustand(f, MG)
    aus = f >= AUS
    farbe = MOND if not aus else (70, 66, 80)
    m, y = 57, 0
    rund(bild, m, y, (3, 4, 5, 5, 5, 5, 5, 4, 3), farbe)
    schaut = -1 if f < MG else 0
    if art == 0:
        for x in (m - 3, m + 2):
            bild.rechteck(x + schaut, y + 2, 2, 2, AUGE)
        bild.rechteck(m - 1, y + 6, 3, 1, (170, 60, 20))
    else:
        for x in (m - 3, m + 1):
            bild.rechteck(x, y + 3, 3 if art != 2 else 2, 1, AUGE)
        if auf:
            mund(bild, m, y + 4 + (0 if auf > 3 else 1), auf, 5)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)


def extra(bild, f, leer):
    mond(bild, f)
    baer(bild, f)
    robbe(bild, f)
    pinguin(bild, f)
    bild.rechteck(0, 14, 64, 1, EIS)
    bild.rechteck(0, 15, 64, 1, EIS_D)
    if f >= AUS:                                    # das Mondlicht ist aus
        h = 1 - 0.3 * min(2, (f - AUS) // 3, (ENDE - f) // 4)
        for b in (bild, leer):
            b.px = [[mischen((0, 0, 14), c, h) for c in z] for z in b.px]
    for t, x in ((BG, 17), (RG, 33), (PG, 48)):
        if f >= t + DAUER + 16 and (f - t) % 84 < 42:
            schnarchen(bild, f - t, x, 3)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
