"""Der Maus kippen die vier Adventskerzen immer wieder um, da legt sich das grüne Krokodil dazu. Zwischen seinen Rückenzacken stehen sie fest, eine nach der anderen leuchtet auf, und das Krokodil strahlt über sein ganzes langes Maul."""
from szene import eff, szene
from _buehne import weich
from _stell import stell, zimmer, zu

NAME = "krokokerzen"
TITEL = "Die Krokodilkerzen"
MODELL = "Opus 5.6"

WAND = (74, 26, 84)
ROT, ROT_H, DOCHT = (235, 30, 45), (255, 130, 130), (240, 230, 210)
C = {"g": (60, 195, 75), "d": (20, 120, 50), "h": (190, 240, 120), "w": (255, 255, 255), "k": (10, 14, 20), "m": (110, 10, 40), "s": (150, 235, 60), "r": (255, 120, 140)}
# Blick nach links; die Zacken stehen auf dem Rücken
KROKO = [
    "...........ggg..................................",
    "..........gwwgg.................................",
    ".gg.......gwkggg................................",
    "ggggggggggggggggggggggggggggggggggggggggg.......",
    "gggggggggggggggggggggggggggggggggggggggggggg....",
    "mwmwmwmwmwmmggggggggggggggggggggggggggggggggggg.",
    "gggggggggggggghhhhhhhhhhhhhhhhhhhhhhhhgggggggggg",
    ".gggggggggghhhhhhhhhhhhhhhhhhhhhhhhhh......gggg.",
]
ZACKEN, PLAETZE = (15, 21, 27, 33, 39), (18, 24, 30, 36)
KX = 16                                                 # hier bleibt es liegen (Maulspitze)
FAELLT1, HEBT, FAELLT2, KOMMT, LIEGT, WURF, LICHT, FREUT, ENDE = 16, 40, 62, 80, 112, 122, 178, 206, 250


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def kerze(bild, x, y, an=False, f=0):
    """Stehende Kerze, x = linke Kante, y = unterste Zeile."""
    bild.rechteck(x, y - 4, 3, 5, ROT)
    bild.rechteck(x, y - 4, 1, 4, ROT_H)
    bild.setze(x + 1, y - 5, DOCHT)
    if an:
        gross = (f // 5 + x) % 2
        bild.rechteck(x, y - 6, 3, 2, (255, 150, 20))
        bild.rechteck(x + 1, y - 6 - gross, 1, 2 + gross, (255, 245, 130))


def liegend(bild, x, y):
    bild.rechteck(x, y - 2, 5, 3, ROT)
    bild.rechteck(x, y - 2, 5, 1, ROT_H)
    bild.setze(x - 1, y - 1, DOCHT)


def schief(bild, x, y):
    """Mitten im Kippen, nach links geneigt."""
    for k in range(5):
        bild.rechteck(x - k + 1, y - k, 3, 1, ROT)
    bild.setze(x - 3, y - 5, DOCHT)


def kerzen_am_boden(bild, f):
    for n in range(4):
        x = 2 + 4 * n
        faellt = [t + 4 * (3 - n) for t in (FAELLT1, FAELLT2)]
        hoch = HEBT + 5 * n
        if f >= WURF + 12 * n:                          # diese ist schon unterwegs auf den Rücken
            continue
        if f < faellt[0] or hoch <= f < faellt[1]:
            kerze(bild, x, 13)
        elif 0 <= f - faellt[0] < 3 or 0 <= f - faellt[1] < 3:
            schief(bild, x, 13)
        else:
            liegend(bild, 1 + 3 * n, 13)


def kroko(bild, f):
    if f < KOMMT:
        return
    p = (f - KOMMT) / (LIEGT - KOMMT)
    x = round(66 - (66 - KX) * min(1, p))
    geht = f < LIEGT
    y = 6 if not geht or (f // 5) % 2 else 5
    # Beine
    for k, bx in enumerate((14, 32)):
        s = ((f // 5 + k) % 2) * 2 if geht else 0
        bild.rechteck(x + bx + s, 13, 4, 1, C["g"])
        bild.rechteck(x + bx + s + 1, 12, 3, 1, C["d"])
    froh = f >= FREUT
    zeilen = list(KROKO)
    if froh:                                            # es strahlt: Mundwinkel hoch, Auge ein Bogen
        zeilen[4] = "ggggggggggggmg" + zeilen[4][14:]
        zeilen[5] = "mwmwmwmwmwmmmg" + zeilen[5][14:]
        zeilen[3] = "ggggggggggggrrr" + zeilen[3][15:]
    bild.figur(x, y - 1, zeilen, C)
    if froh or zu(f):
        bild.rechteck(x + 11, y, 2, 2, C["g"])
        if froh:                                        # Auge als kleiner Bogen
            for dx, dy in ((10, 1), (11, 0), (12, 0), (13, 1)):
                bild.setze(x + dx, y + dy, C["k"])
        else:
            bild.rechteck(x + 11, y + 1, 2, 1, C["k"])
    for z in ZACKEN:
        bild.rechteck(x + z - 1, y + 1, 3, 1, C["s"])
        bild.setze(x + z, y, C["s"])
    if froh and (f // 7) % 2:                           # die Schwanzspitze klopft
        bild.rechteck(x + 43, 11, 5, 2, WAND)
        bild.rechteck(x + 44, 9, 4, 2, C["g"])
    for n, pl in enumerate(PLAETZE):
        t = WURF + 12 * n
        if f >= t + 11:
            kerze(bild, KX + pl - 1, 7, f >= LICHT + 6 * n, f)


def fliegende(bild, f):
    for n, pl in enumerate(PLAETZE):
        u = (f - WURF - 12 * n) / 11
        if 0 <= u < 1:
            x0, y0 = 2 + 4 * n, 13
            kerze(bild, round(x0 + (KX + pl - 1 - x0) * u ** 1.5), round(max(4, 13 - 60 * u) if u < 0.8 else 4 + 15 * (u - 0.8)))


def maus(bild, f):
    if f < KOMMT + 18:
        x, y = 21, 13
        haltung = "schreck" if 0 <= f - FAELLT1 < 18 or 0 <= f - FAELLT2 < 12 or f >= KOMMT + 6 else "steht"
        if HEBT <= f < HEBT + 20:                       # sie richtet alle wieder auf
            x = 21 - 15 * weich(f, HEBT, HEBT + 8) + 15 * weich(f, HEBT + 13, HEBT + 20)
            y = 9
        links = True
    else:                                               # sie hüpft zur Seite auf den Kerzenhaufen
        p = min(1, (f - KOMMT - 18) / 10)
        x, y = 21 - 16 * p, 13 - 3 * p - 14 * p * (1 - p)
        links, haltung = f < KOMMT + 28, "steht"
        if f >= WURF + 24:
            y = 13
        if any(0 <= f - WURF - 12 * n < 5 for n in range(4)):
            y -= 1
        if f >= LICHT:
            y -= (f // 6) % 2
    stell(bild, "maeuschen", x, y, haltung, f // 5, links)


def extra(bild, f, leer):
    kerzen_am_boden(bild, f)
    kroko(bild, f)
    fliegende(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", FAELLT1 + 8, 14, 28, 3), eff("frage", FAELLT2 + 10, 14, 29, 3), eff("herz", FREUT + 6, 30, 22, 3)], ende=ENDE, hinten=hinten, extra=extra)
