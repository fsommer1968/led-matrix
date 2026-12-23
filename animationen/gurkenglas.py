"""Der Bär bekommt das große Gurkenglas nicht auf, er zieht und zerrt, bis er ganz rot im Gesicht ist. Auch der Elefant müht sich mit dem Rüssel vergeblich, da tippt die Maus einmal mit der Pfote dagegen, und plopp, springt der Deckel ab, dem Bären als Hütchen auf den Kopf, und nun knabbern alle drei Gurken."""
from szene import szene
from _beiwerk import baer, tropfen
from _buehne import weich
from _figurinen import bogen
from _form import strich
from _fundus import elefant
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import mischen, platzer, zimmer

NAME = "gurkenglas"
TITEL = "Das Gurkenglas"
MODELL = "Opus 5.6"

WAND = (44, 40, 96)
FELL, ROT = (190, 114, 54), (240, 64, 56)
BX, GX, EX = 11, 27, 54                                 # Bär, Glas, Elefant
ZIEHT, MATT, RUESSEL, LAESST, GEHT, TIPP, ENDE = 14, 66, 80, 130, 140, 160, 254
FLUG = TIPP + 22
BISSE = (204, 218, 232)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def gurke(b, x, y, hoch=5):
    """Gurke, 2 breit, unterste Zeile y."""
    if hoch > 0:
        b.rechteck(round(x), round(y) - hoch + 1, 2, hoch, (70, 186, 66))
        b.setze(round(x), round(y) - hoch + 1 + (hoch > 1), (190, 240, 130))
        b.setze(round(x) + 1, round(y), (30, 130, 60))


def deckel(b, x, y):
    b.rechteck(round(x) - 6, round(y), 12, 1, (255, 130, 110))
    b.rechteck(round(x) - 6, round(y) + 1, 12, 1, (226, 46, 60))


def extra(bild, f, leer):
    zerrt = ZIEHT <= f < MATT
    hebt = RUESSEL + 10 <= f < LAESST
    ruck = (0, 1, 0, -1)[(f // 2) % 4] if zerrt and f > ZIEHT + 6 or hebt else 0
    offen = f >= TIPP + 2
    # das Glas mit drei Gurken
    bild.rechteck(GX - 5, 6, 10, 8, (150, 214, 236))
    bild.rechteck(GX - 4, 7, 8, 6, (206, 238, 226))
    bild.rechteck(GX - 5, 6, 1, 7, (232, 250, 255))
    for k in range(3):
        if f < TIPP + 12 + 5 * k:
            gurke(bild, GX - 4 + 3 * k, 12, 5)
    # der Bär
    p = weich(f, ZIEHT + 4, MATT - 10) * (1 - weich(f, MATT + 6, MATT + 30))
    p = round(p * 4) / 4
    isst = f >= FLUG + 4 and f < BISSE[-1] + 6
    baer(bild, BX + (ruck if zerrt else 0), 13, f, zu_=zerrt and f > ZIEHT + 10, schreck=TIPP + 2 <= f < FLUG,
         froh=f >= FLUG, farben={"b": mischen(FELL, ROT, p)})
    if ZIEHT <= f < MATT:
        arme = mischen(FELL, ROT, p * 0.6)
        strich(bild, [(BX + 4, 8), (GX - 8 + ruck, 5)], arme, 2)
    if MATT <= f < MATT + 30 or zerrt and f > ZIEHT + 20:
        tropfen(bild, f, BX - 6, 3, weit=-1)
    # der Elefant mit dem Rüssel
    if RUESSEL <= f < LAESST:
        q = weich(f, RUESSEL, RUESSEL + 10)
        ruessel = [(0, 0), (3 * q, -2 * q), (8 * q, -3 * q), (12 * q - ruck * q, -3 * q + 4 * (1 - q))]
    elif FLUG + 2 <= f:
        ruessel = [(0, 0), (2, 0), (4, -2)]
    else:
        ruessel = [(0, 0), (0, 2), (0, 5)]
    elefant(bild, EX, 13, f, ruessel, links=True, zu_=hebt and f > RUESSEL + 16, froh=f >= FLUG)
    if hebt and f > RUESSEL + 18 or LAESST <= f < LAESST + 24:
        tropfen(bild, f, EX + 7, 2)
    # die Maus geht hin und tippt
    if f < TIPP + 4:
        mx, geht = 39 - 4 * weich(f, GEHT, GEHT + 12), GEHT <= f < GEHT + 12
    else:
        mx, geht = 35 + 4 * weich(f, TIPP + 6, TIPP + 18), TIPP + 6 <= f < TIPP + 18
    maus(bild, mx - (1 if TIPP - 2 <= f < TIPP + 4 else 0), 13 - (huepft(f, 1, 9) if f > BISSE[-1] else 0) - (1 if geht and (f // 3) % 2 else 0),
         f, links=True, zu_=isst and (f // 3) % 2)
    if TIPP - 2 <= f < TIPP + 6:
        platzer(bild, f, TIPP - 1, GX + 5, 9, (255, 236, 120), r=3, dauer=7)
    # der Deckel springt ab, dem Bären auf den Kopf
    if not offen:
        deckel(bild, GX + ruck, 4)
    else:
        x, y = bogen((f - TIPP - 2) / (FLUG - TIPP - 2), GX, 4, BX, 1, 1.5)
        deckel(bild, x, max(0, y))
    # jeder bekommt eine Gurke
    rest = 5 - sum(2 if k < 2 else 1 for k, t in enumerate(BISSE) if f >= t)
    for k, (zx, zy) in enumerate(((17, 11), (34, 13), (41, 5))):
        t = TIPP + 12 + 5 * k
        if f >= t:
            x, y = bogen((f - t) / 14, GX - 4 + 3 * k, 6, zx, zy, 1.5)
            if k == 0 and f >= t + 8:                   # der Bär hält sie in der Pfote
                bild.rechteck(BX + 5, 9, 1, 2, FELL)
            gurke(bild, x, max(4, y) - (5 - rest) // 2, rest)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
