"""Die Robbe schaut neugierig aus dem Eisloch zu den Raketen, doch bei jedem lauten Knall taucht sie blitzschnell ab. Erst als eine leise Rakete ganz sanft zu einem Herz aufgeht, bleibt sie oben und staunt."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import dimmen

NAME = "robbe_duckt_sich"
TITEL = "Die schreckhafte Robbe"
MODELL = "Opus 5.6"

HIMMEL, KANTE, EIS, WASSER, TIEF, GISCHT, STERN = (4, 6, 30), (240, 245, 255), (120, 170, 225), (0, 60, 155), (0, 34, 105), (190, 220, 255), (150, 150, 190)
FELL, SCHNAUZE, WANGE = (132, 140, 164), (205, 210, 228), (255, 110, 130)
KOPF = ["....aaaaaaa....",
        "..aaaaaaaaaaa..",
        ".aaaaaaaaaaaaa.",
        ".aaaaaaaaaaaaa.",
        ".aaaaaaaaaaaaa.",
        ".aaaammmmmaaaa.",
        ".aaammmmmmmaaa.",
        "aaaammmmmmmaaaa",
        "aaaaammmmmaaaaa",
        "aaaaaaaaaaaaaaa"]
OBEN = 12                                           # hier beginnen Eis und Wasser
L0, L1 = 21, 43                                     # das Eisloch: erste Spalte, erste Spalte danach
KX = 25                                             # linke Kante des Kopfes, Mitte bei 32
GANZ, AUGEN, WEG = 3, 7, 12                         # oberste Zeile: ganz oben, nur die Augen, abgetaucht
# laute Raketen: Knall, x, y, Farbe
LAUT = ((36, 9, 5, (255, 60, 170)), (78, 54, 5, (0, 200, 255)), (112, 10, 5, (255, 200, 0)), (134, 53, 5, (60, 230, 60)))
STEIGT = 14
LEISE, GEHT_AUF, HX, HY = 156, 182, 10, 5           # die leise Rakete, ihr Herz
TIEFE = [(0, WEG, 0), (8, WEG, 0), (16, GANZ, 0), (37, GANZ, 0), (41, WEG, 0), (54, WEG, 0), (58, AUGEN, 0), (64, AUGEN, 0), (68, GANZ, 0),
         (79, GANZ, 0), (83, WEG, 0), (94, WEG, 0), (98, AUGEN, 0), (102, AUGEN, 0), (106, GANZ, 0), (113, GANZ, 0), (117, WEG, 0),
         (124, WEG, 0), (129, AUGEN, 0), (135, AUGEN, 0), (138, WEG, 0), (158, WEG, 0), (164, AUGEN, 0), (192, AUGEN, 0), (202, GANZ, 0),
         (240, GANZ, 0)]
HERZEN = (["r.r", "rrr", ".r."], [".r.r.", "rrrrr", "rrrrr", ".rrr.", "..r.."],
          [".rr.rr.", "rRrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."],
          [".rrr.rrr.", "rRRrrrrrr", "rRrrrrrrr", "rrrrrrrrr", ".rrrrrrr.", "..rrrrr..", "...rrr...", "....r...."])


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, OBEN, HIMMEL)
        for x, y in ((19, 1), (41, 1), (62, 9)):
            b.setze(x, y, STERN)
        b.rechteck(0, OBEN, 64, 1, KANTE)
        b.rechteck(0, OBEN + 1, 64, 3, EIS)
        b.rechteck(L0, OBEN, L1 - L0, 4, WASSER)
        b.rechteck(L0, OBEN + 2, L1 - L0, 2, TIEF)


def knall(bild, f, t, x, y, farbe):
    """Laute Rakete: steigt flott, dann ein greller, zackiger Kranz."""
    u = f - t
    if -STEIGT <= u < 0:
        ry = y + (11 - y) * -u / STEIGT
        for k, c in enumerate(((255, 255, 255), (255, 170, 0), (200, 60, 0))):
            if round(ry + k) < OBEN:
                bild.setze(x, ry + k, c)
    elif 0 <= u < 24:
        c = dimmen(farbe, 1 if u < 13 else 0.5 if u < 19 else 0.25)
        rad = min(6, 2 + u * 1.3)
        for k in range(8):
            w = k * math.pi / 4
            for ab in range(0, 4 if u < 6 else 3, 1 if u < 6 else 2):
                if rad - ab > 1:
                    bild.setze(x + (rad - ab) * math.cos(w), y + (rad - ab) * 0.85 * math.sin(w), c)
        if u < 6:
            bild.rechteck(x - 1, y - 1, 3, 3, (255, 255, 255))


def auge(bild, x, y, art, blick):
    """art: offen, zu, gross; blick schiebt den Glanzpunkt und das Auge zur Seite."""
    if art == "zu":
        punkte = [(k, 1, (0, 0, 0)) for k in range(3)]
    else:
        punkte = [(k % 3, k // 3, (0, 0, 0)) for k in range(9)] + [(1 + blick, 0, (255, 255, 255))]
        if art == "gross":
            punkte.append((1 - blick, 2, (190, 205, 255)))
    for dx, dy, farbe in punkte:
        if y + dy < OBEN:                           # was unter Wasser ist, sieht man nicht
            bild.setze(x + dx, y + dy, farbe)


def extra(bild, f, leer):
    for t, x, y, farbe in LAUT:
        knall(bild, f, t, x, y, farbe)
    # die leise Rakete steigt langsam und schaukelnd
    if LEISE <= f < GEHT_AUF:
        p = (f - LEISE) / (GEHT_AUF - LEISE)
        x, y = HX + round(1.4 * math.sin(p * 9)), round(11 - 6 * p)
        bild.setze(x, y, (255, 120, 170))
        bild.setze(x, y + 1, (190, 40, 90)) if y + 1 < OBEN else None
    elif f >= GEHT_AUF:
        u = f - GEHT_AUF
        z = HERZEN[min(3, u // 5) if u < 40 else 3 - (f // 8) % 2]
        bild.figur(HX - len(z[0]) // 2, HY - len(z) // 2, z, {"r": (255, 0, 50), "R": (255, 130, 150)})
    # die Robbe
    oben = round(pfad(f, TIEFE)[0])
    if oben < WEG:
        for k, z in enumerate(KOPF):
            if oben + k < OBEN:
                bild.figur(KX, oben + k, [z], {"a": FELL, "m": SCHNAUZE})
        # wohin sie schaut
        ziel = next((x for t, x, _, _ in LAUT if t - STEIGT <= f < t + 6), HX if f >= LEISE else None)
        blick = 0 if ziel is None else -1 if ziel < 32 else 1
        erschrickt = any(t <= f < t + 6 for t, *_ in LAUT)
        art = "zu" if erschrickt or f in (28, 29, 30, 72, 73) or GEHT_AUF - 2 <= f < GEHT_AUF + 6 else "gross" if f >= 198 else "offen"
        auge(bild, KX + 3 + (blick if art == "offen" else 0), oben + 2, art, blick)
        auge(bild, KX + 9 + (blick if art == "offen" else 0), oben + 2, art, blick)
        if oben + 6 < OBEN:                         # die Nase
            bild.rechteck(KX + 6, oben + 6, 3, 1, (0, 0, 0))
        if oben + 7 < OBEN:
            bild.setze(KX + 7, oben + 7, (0, 0, 0))
        if f >= 198 and oben == GANZ:               # staunender Mund, rosige Wangen
            bild.rechteck(KX + 6, oben + 8, 3, 1, (190, 30, 60))
            bild.rechteck(KX + 2, oben + 6, 2, 1, WANGE)
            bild.rechteck(KX + 11, oben + 6, 2, 1, WANGE)
    # Wasser spritzt beim Abtauchen, Ringe und Blasen bleiben
    for t, *_ in LAUT:
        u = f - t - 2
        if 0 <= u < 13:
            for k, dx in enumerate((-9, -6, -3, 3, 6, 9)):
                y = OBEN - 1 - (1.1 + 0.35 * (k % 3)) * u + 0.13 * u * u
                if y < OBEN:
                    bild.setze(32 + dx * (1 + u * 0.03), y, GISCHT)
    if oben >= WEG - 1 and f > 40:
        for k, x in enumerate((29, 35, 32)):
            u = (f + k * 5) % 15
            if u < 9:
                bild.setze(x, 15 - u // 3, GISCHT)
    elif oben < WEG and (f // 7) % 2:               # kleine Wellen am Fell
        bild.rechteck(L0 + 1, OBEN, 2, 1, GISCHT)
        bild.rechteck(L1 - 3, OBEN, 2, 1, GISCHT)


bilder = szene("kammer", [],
    [eff("frage", 166, 16, 45, 3), eff("herz", 206, 32, 21, 4), eff("herz", 214, 26, 47, 4)],
    ende=240, hinten=hinten, extra=extra)
