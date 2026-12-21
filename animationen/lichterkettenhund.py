"""Der Hund verfängt sich in der Lichterkette und rennt damit vor Schreck immer wieder um den kahlen Christbaum. Mit jeder Runde leuchtet eine Reihe mehr, und als er müde stehen bleibt, ist der Baum fertig geschmückt."""
from szene import eff, gestalt, szene, sternchen

NAME = "lichterkettenhund"
TITEL = "Der Hund in der Lichterkette"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (42, 14, 34), (120, 60, 14), (70, 32, 6)
GRUEN, STAMM, KABEL = (0, 100, 40), (100, 60, 30), (0, 160, 70)
BUNT = ((255, 0, 0), (255, 200, 0), (0, 120, 255), (255, 0, 160))
GEHT, HF = gestalt("hund", "geht")
LAUF = [gestalt("hund", "geht", k)[0] for k in range(2)]
SITZT, _ = gestalt("hund", "sitzt")
KF = gestalt("kind_gelb")[1]
KGEHT = [gestalt("kind_gelb", "geht", k)[0] for k in range(2)]
JUBELT, _ = gestalt("kind_gelb", "jubelt")
MITTE, OBEN = 32, 2                                 # Baum: Spitze bei Zeile 2, unten 19 breit
VERFANGEN, LOS, VORN, HINTEN = 34, 46, 16, 14       # eine Runde: 16 Bilder vorn, 14 hinten
REIHEN = (10, 8, 6, 4)                              # Zeilen der Lichterreihen, von unten nach oben
FERTIG = LOS + 3 * (VORN + HINTEN) + VORN
KIND_DA = FERTIG + 26


def baum(b):
    for i, y in enumerate(range(OBEN, 12)):
        b.rechteck(MITTE - i, y, 2 * i + 1, 1, GRUEN)
    b.rechteck(MITTE - 1, 12, 3, 1, STAMM)


def lichter(bild, y, bis, f):
    """Eine Lichterreihe quer über den Baum, leicht durchhängend, bis zur Spalte bis."""
    halb = y - OBEN
    for x in range(MITTE - halb, MITTE + halb + 1):
        if x > bis:
            break
        u = x - MITTE + halb
        yy = y + (1 if 1 < u < 2 * halb - 1 and halb > 2 else 0)
        if u % 3 == 1:
            hell = (u // 3 + y // 2 + f // 16) % 4
            bild.setze(x, yy, BUNT[hell])
        else:
            bild.setze(x, yy, KABEL)


def hund_ort(f):
    """(x linke Kante, vorn?, Runde)"""
    if f < LOS:
        return min(4, -14 + f * 0.7), True, 0
    u = f - LOS
    r, v = divmod(u, VORN + HINTEN)
    if f >= FERTIG:
        return 49, True, 4
    if v < VORN:
        return 4 + 43 * v / VORN, True, r
    return 47 - 43 * (v - VORN) / HINTEN, False, r


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
    x, vorn, r = hund_ort(f)
    if not vorn:                                    # hinter dem Baum zurück
        schnur(bild, f, MITTE, REIHEN[min(3, r)] + 1, round(x) + 6)
        bild.figur(round(x), 6, LAUF[(f // 2) % 2], HF, spiegeln=True)
        bild.setze(round(x) + 6, 7, BUNT[0])
    for b in (bild, leer):
        baum(b)


def schnur(bild, f, x0, y0, x1):
    """Das Stück Lichterkette zwischen Baum und Hund."""
    n = max(1, abs(x1 - x0))
    for k in range(n + 1):
        x = round(x0 + (x1 - x0) * k / n)
        y = round(y0 + (8 - y0) * k / n)
        bild.setze(x, y, BUNT[(k // 3) % 4] if k % 3 == 1 else KABEL)


def extra(bild, f, leer):
    x, vorn, r = hund_ort(f)
    for k, y in enumerate(REIHEN):
        if k < r:
            lichter(bild, y, 64, f)
        elif k == r and f >= LOS and r < 4:
            lichter(bild, y, x + 2 if vorn else 64, f)
    if f < LOS:                                     # die Kette liegt als Knäuel auf dem Boden
        kx = 18
        for k, (dx, dy) in enumerate(((0, 0), (1, -1), (2, 0), (3, -1), (4, 0), (5, 0), (2, -2), (4, -2), (6, -1), (1, 1), (3, 1), (5, 1))):
            bild.setze(kx + dx, 11 + dy, BUNT[k % 4] if k % 2 else KABEL)
    if vorn and f < FERTIG:
        if f >= LOS:
            halb = REIHEN[r] - OBEN
            schnur(bild, f, max(MITTE - halb, min(MITTE + halb, round(x) - 3)), REIHEN[r], round(x) + 6)
        laeuft = f < 26 or f >= LOS
        wackelt = VERFANGEN <= f < LOS and (f // 2) % 2
        bild.figur(round(x) + (1 if wackelt else 0), 7, LAUF[(f // 2) % 2 if f >= LOS else (f // 4) % 2] if laeuft else GEHT, HF)
        if f >= VERFANGEN:
            bild.setze(round(x) + 6, 8, BUNT[0])
            bild.setze(round(x) + 9, 8, BUNT[1])
    elif f >= FERTIG:
        bild.figur(50, 5, SITZT, HF, spiegeln=True)
        for k in range(3):                          # ein Rest Lichterkette als Halsband
            bild.setze(54 + k, 9, BUNT[(k + f // 16) % 4])
        if f >= KIND_DA + 6 and (f // 8) % 3:
            bild.figur(53, 1, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})
    if f >= FERTIG + 8:
        sternchen(bild, MITTE, 1)
    if f >= FERTIG + 12:                            # das Kind kommt und jubelt
        u = f - FERTIG - 12
        kx = min(8, -7 + u)
        if f < KIND_DA:
            bild.figur(kx, 5, KGEHT[(f // 4) % 2], KF)
        else:
            bild.figur(kx, 5 - (f // 5) % 2, JUBELT, KF)


bilder = szene("kammer", [],
    [eff("ausruf", VERFANGEN, 12, 14, 0), eff("stern", FERTIG + 8, 10, 32, 1)],
    ende=240, hinten=hinten, extra=extra)
