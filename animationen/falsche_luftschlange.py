"""Vom Sofa hängen drei Luftschlangen, und die Maus zieht vergnügt eine nach der anderen herunter. Die dritte lässt sich nicht abziehen, es ist der Schwanz der schlafenden Tigerkatze, und als die gähnend hervorschaut, deckt die Maus ihn ganz leise mit einem Deckchen zu."""
import math

from szene import eff, gestalt, schnarchen, szene
from _pfad import pfad

NAME = "falsche_luftschlange"
TITEL = "Die falsche Luftschlange"
MODELL = "Opus 5.6"

WAND, DIELE, FUGE = (42, 14, 34), (120, 60, 14), (70, 32, 6)
LEHNE, SITZ, ARM = (0, 74, 92), (0, 122, 138), (0, 100, 116)
SCHLANGEN = ((19, ((255, 40, 110), (255, 220, 0))), (33, ((60, 170, 255), (250, 250, 255))))
SO, SU = 5, 10                                          # Oberkante der Lehne, unterste Zeile der Schlangen
SX = 47                                                 # der Schwanz
FELL, STREIF = (255, 116, 0), (130, 34, 0)
KF = {"b": FELL, "a": STREIF, "k": (20, 10, 10), "c": (90, 255, 90), "d": (240, 240, 250), "n": (255, 110, 140), "m": (190, 20, 40)}
KATZE = {"schlaeft": ["bb.....bb", "bbbababbb", "bkkbbbkkb", "bbbdndbbb", "bbddkddbb"],
         "wach": ["bb.....bb", "bbbababbb", "bckbbbckb", "bbbdndbbb", "bbddkddbb"],
         "gaehnt": ["bb.....bb", "bbbababbb", "bkkbbbkkb", "bbbdndbbb", "bbdmmmdbb"]}
KX = 25                                                 # linke Kante des Katzenkopfs
DF = {"r": (230, 20, 50), "w": (255, 235, 235)}
DECKE = ["rrrrrrr", "wwwwwww", "rrrrrrr", "wwwwwww", "rrrrrrr"]
GEFALTET = ["rrrr", "wwww", "rrrr"]
MAUS, MF = gestalt("maeuschen", "geht", 0)[0], gestalt("maeuschen")[1]
MAUS2, SCHRECK = gestalt("maeuschen", "geht", 1)[0], gestalt("maeuschen", "schreck")[0]
MF = {**MF, "d": (255, 170, 150)}
Z1, Z2, ZIEHT, FAELLT = 18, 68, 18, 5                    # so lange rutscht eine Luftschlange, so lange fällt sie
ZUPFT, STUTZT, RUCK, KOPF, GAEHNT, SCHLAEFT, GEHT, NIMMT, DECKT, RUHT, ENDE = 118, 134, 146, 158, 177, 191, 196, 209, 218, 226, 251


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, DIELE)
        b.rechteck(0, 15, 64, 1, FUGE)
    katze(bild, f)
    for b in (bild, leer):
        b.rechteck(6, SO, 52, 6, LEHNE)
        b.rechteck(6, 11, 52, 2, SITZ)
        b.rechteck(6, 13, 52, 1, LEHNE)
        for x in (2, 58):
            b.rechteck(x, 8, 4, 6, ARM)
    if f < NIMMT:                                       # das Deckchen liegt auf der Armlehne bereit
        bild.figur(58, 7, GEFALTET, DF)


def katze(bild, f):
    """Der Kopf taucht hinter der Lehne auf und legt sich dann schlafend darauf."""
    h = round(pfad(f, [(KOPF, 0, 0), (KOPF + 5, 5, 0), (SCHLAEFT - 6, 5, 0), (SCHLAEFT, 4, 0)])[0])
    if h <= 0:
        return
    art = "wach" if KOPF + 6 <= f < GAEHNT else "gaehnt" if GAEHNT <= f < SCHLAEFT - 6 else "schlaeft"
    if h > 3:                                           # der Rücken bis hin zum Schwanz
        atmet = f >= SCHLAEFT and (f // 14) % 2
        bild.rechteck(KX + 8, SO - 1, 15, 1, FELL)
        bild.rechteck(KX + 11, SO - (3 if atmet else 2), 10, 2 if atmet else 1, FELL)
        for x in range(KX + 12, KX + 21, 4):
            bild.rechteck(x, SO - (3 if atmet else 2), 1, 3 if atmet else 2, STREIF)
    bild.figur(KX, SO - h, KATZE[art][:h], KF)


def welle(y):
    return (0, 1, 1, 0, -1, -1)[y % 6]


def schlange(bild, k, f):
    """Luftschlange k hängt über der Lehne; beim Ziehen rutscht sie nach vorn und fällt in ein Häufchen."""
    x, farben = SCHLANGEN[k]
    u = f - (Z1, Z2)[k]
    weg = max(0, u) // 2
    oben = SO - 1 if u < ZIEHT else SO + (u - ZIEHT) * 6 // FAELLT
    for y in range(oben, SU + 1):
        dx = welle(y + 2 * k) if u < 0 else -round((y - SO) / 5 * (2 + (u // 3) % 2)) if y > SO else 0
        bild.rechteck(x + dx, y, 2, 1, farben[((y - weg) // 2) % 2])
    if u >= 4:                                          # das Häufchen auf dem Sitz wächst
        n = min(3, 1 + u // 8)
        bild.figur(x - 2, 11 - n, ["..aabb..", ".bba.ab.", "aabbaabb"][-n:], {"a": farben[0], "b": farben[1]})


def zug(f):
    """So weit zieht die Maus den Schwanz nach links."""
    if ZUPFT <= f < STUTZT:
        return 2.4 * abs(math.sin((f - ZUPFT) * math.pi / 8))
    if RUCK <= f < KOPF + 6:
        return min(6, (f - RUCK) * 0.6)
    return 0


def schwanz(bild, f):
    """Getigert, und er hängt genau wie eine Luftschlange."""
    z = zug(f)
    wach = KOPF + 6 <= f < SCHLAEFT
    for y in range(SO - 1, SU + 1 - (1 if wach else 0)):
        dx = -round(z * (y - SO) / 5) if z > 0.4 and y > SO else welle(y + 4) if z <= 0.4 else 0
        bild.rechteck(SX + dx, y, 2, 1, STREIF if y % 3 == 0 else FELL)
    if wach:                                            # aufgewacht zuckt die Spitze hin und her
        bild.rechteck(SX + (2 if (f // 5) % 2 else -1), SU, 2, 1, FELL)
    elif f >= RUHT and (f // 9) % 3 == 0 or f < ZUPFT - 8 and f % 34 > 28:
        bild.setze(SX + 3, SU, FELL)                    # im Schlaf zuckt sie nur ein wenig


def maus(bild, f):
    x, y, k, links, z = 10, 10, 0, False, None
    for a, t in ((10, Z1), (24, Z2)):                   # ziehen, freuen, über das Häufchen hüpfen
        if t + ZIEHT + 18 <= f:
            p = min(1, (f - t - ZIEHT - 18) / 11)
            x, y = a + (14 if t == Z1 else 15) * p, 10 - round(5 * math.sin(math.pi * p))
            k = 1 if 0 < p < 1 else 0
        elif t <= f:
            u = f - t
            x = a - (1 if u < ZIEHT and (u // 3) % 2 else 0)
            k = (u // 3) % 2 if u < ZIEHT else 0
            if u >= ZIEHT + 2:
                y = 10 - round(3 * abs(math.sin((u - ZIEHT - 2) * math.pi / 8)))
    if ZUPFT <= f < STUTZT:
        x, k = 39 - round(zug(f)), (f // 3) % 2
    elif RUCK <= f < KOPF + 6:
        x, k = 39 - round(zug(f)), (f // 2) % 2
    elif KOPF + 6 <= f < SCHLAEFT:                      # ertappt, jetzt nur nicht rühren
        x, z = 36, SCHRECK
    elif SCHLAEFT <= f < GEHT:
        x = 34
    elif GEHT <= f < NIMMT:                             # auf Zehenspitzen am Schwanz vorbei
        x, k = 34 + 17 * (f - GEHT) / (NIMMT - 2 - GEHT) if f < NIMMT - 2 else 51, (f // 4) % 2
    elif f >= NIMMT:
        links = f >= NIMMT + 3
        x = pfad(f, [(NIMMT, 51, 0), (DECKT, 50, 0), (RUHT, 50, 0)])[0]
        if f >= RUHT + 4:
            y = 10 - ((f // 6) % 2 if f < RUHT + 12 else 0)
    bild.figur(round(x), y - 5, z or (MAUS2 if k else MAUS), MF, spiegeln=links)
    return round(x)


def extra(bild, f, leer):
    schlange(bild, 0, f)
    schlange(bild, 1, f)
    schwanz(bild, f)
    if f >= RUHT:
        bild.figur(SX - 3, SO, DECKE, DF)
    x = maus(bild, f)
    if NIMMT <= f < RUHT:                               # das Deckchen schwebt hinüber auf den Schwanz
        p = max(0, (f - DECKT) / (RUHT - DECKT))
        if f < NIMMT + 3:
            bild.figur(56, 6, GEFALTET, DF)
        else:
            n = 3 + round(2 * p)
            bild.figur(round(x - 5 + (SX - 3 - 45) * p), round(5 - 2 * math.sin(math.pi * p)), DECKE[:n], DF)
    if f >= SCHLAEFT + 6:
        schnarchen(bild, f, 16, 3)


bilder = szene("kammer", [], [eff("note", Z1 + ZIEHT + 2, 17, 7, 2), eff("note", Z2 + ZIEHT + 2, 17, 21, 2), eff("frage", STUTZT - 2, 13, 42, 0), eff("herz", RUHT + 4, 20, 60, 4)], ende=ENDE, hinten=hinten, extra=extra)
