"""Der Weihnachtsmann steckt im Schornstein fest, oben schaut er heraus, unten baumeln seine Stiefel in der Stube. Da kitzelt ihn der Kater an den Sohlen, er schießt lachend wie ein Korken nach oben heraus, und zum Dank fällt ein Päckchen herunter."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "stiefelkitzel"
TITEL = "Der gekitzelte Weihnachtsmann"
MODELL = "Opus 5.6"

HIMMEL, KANTE, WAND, BODEN, DIELE = (5, 7, 34), (240, 245, 255), (85, 30, 60), (120, 60, 14), (70, 32, 6)
ZIEGEL, FUGE, SCHWARZ, PUNKT = (165, 40, 20), (95, 18, 10), (6, 4, 10), (150, 150, 190)
STIEFEL = (105, 105, 145)
JUBELT = [gestalt("weihnachtsmann", "jubelt", k)[0] for k in range(2)]
RF = dict(gestalt("weihnachtsmann")[1], a=(20, 10, 10), m=(150, 0, 20))
# so weit schaut er aus dem Schornstein: Zeile 0 bis 4, darunter der Bauch
STECKT = ["..rrrrw.", ".wwwwww.", "..hahah.", "..hhhhh.", "..wwwww.", ".rrwwwrr"]
KF = gestalt("kater")[1]
GEHT = [gestalt("kater", "geht", k)[0] for k in range(2)]
SITZT = [gestalt("kater", "sitzt", k)[0] for k in range(2)]
SX, RAND = 30, 5                                    # linke Kante des Weihnachtsmanns, Oberkante des Schornsteins
KOMMT, SITZT_T, KITZELT, SCHUSS, PAKET, DA = 40, 74, 92, 142, 168, 184
WEG = [(0, -13, 0), (KOMMT, -13, 0), (SITZT_T, 15, 0), (240, 15, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 6, HIMMEL)
        for x, y in ((5, 1), (16, 3), (50, 1), (59, 3)):
            b.setze(x, y, PUNKT)
        b.rechteck(0, 6, 64, 1, KANTE)              # Schnee auf dem Dach
        b.rechteck(0, 7, 64, 7, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, DIELE)
        b.rechteck(27, 5, 14, 9, ZIEGEL)            # Schornstein und Kamin in einem Stück
        b.rechteck(26, 5, 16, 1, KANTE)
        b.rechteck(29, 8, 10, 6, SCHWARZ)
        for y in (7, 10, 13):
            b.rechteck(27, y, 2, 1, FUGE)
            b.rechteck(39, y, 2, 1, FUGE)


def extra(bild, f, leer):
    lacht = KITZELT + 4 <= f < SCHUSS
    # oben: der Weihnachtsmann bis zum Bauch im Schornstein
    if f < SCHUSS + 14:
        hoch = 0
        if f >= SCHUSS:
            hoch = round((f - SCHUSS) * 1.6)
        ruckt = 0
        if f < KITZELT:                             # er zieht und zerrt
            ruckt = 1 if (f // 8) % 4 == 1 else 0
        elif lacht:
            ruckt = (f // 2) % 2
        zeilen = list(JUBELT[0] if f >= SCHUSS else STECKT)
        if lacht or f >= SCHUSS:                    # die Augen zu, der Mund offen
            k = 4 if f >= SCHUSS else 3
            zeilen[k] = zeilen[k].replace("hhhh", "hmmh")
        for k, z in enumerate(zeilen):
            y = k - ruckt - hoch
            if 0 <= y < RAND:
                bild.figur(SX, y, [z], RF)
        if f < SCHUSS:                              # die Arme: erst stemmen, dann vor Lachen wedeln
            auf = (f // 3) % 2 * 2 if lacht else ruckt
            for s in (-1, 1):
                ax = SX - 1 if s < 0 else SX + 8
                bild.linie(ax, 4, ax + s, 4 - auf, RF["r"])
                bild.setze(ax + 2 * s, 4 - auf, RF["h"])
    # unten: Hose und Stiefel
    if f < SCHUSS + 5:
        hoch = max(0, f - SCHUSS) * 2
        a = b = 0
        if lacht:                                   # sie strampeln
            a, b = ((0, 1), (1, 0))[(f // 3) % 2]
        elif f < KITZELT and (f // 8) % 4 == 1:
            a = b = 1
        for x, dy, zeh in ((31, a, 0), (35, b, 1)):
            for k, c in enumerate((RF["r"], RF["r"], KANTE, STIEFEL, STIEFEL)):
                y = 8 + k - 1 - dy - hoch
                if 8 <= y < 14:
                    bild.rechteck(x - (1 if k == 4 and not zeh else 0), y, 4 if k == 4 else 3, 1, c)
    # der Kater
    x = pfad(f, WEG)[0]
    if KOMMT <= f < SITZT_T:
        bild.figur(round(x), 7, GEHT[(f // 4) % 2], KF)
    elif f >= SITZT_T:
        zeilen = list(SITZT[(f // 8) % 2])
        if f >= DA + 14 and (f // 9) % 2 or lacht and (f // 12) % 3 == 0:
            zeilen[2] = zeilen[2].replace("b", "a")
        bild.figur(18, 7, zeilen, KF)
        if lacht or KITZELT <= f < SCHUSS:          # die Pfote geht unter der Sohle hin und her
            px = 29 + (0, 2, 4, 2)[(f // 3) % 4]
            bild.rechteck(26, 12, px - 26, 1, KF["a"])
            bild.setze(px, 12, KF["c"])
    if SCHUSS <= f < SCHUSS + 10:                   # Ruß und Schnee stieben
        u = f - SCHUSS
        for k in range(6):
            sx = (k - 2.5) * (1.5 + u * 0.5)
            bild.setze(34 + sx, 4 - u // 3 + abs(k - 2.5) * 0.6, KANTE if k % 2 else (120, 120, 140))
    # das Päckchen fällt durch den Schornstein in den Kamin
    if f >= PAKET:
        y = min(9, round(-5 + (f - PAKET) * 1.1))
        for k, z in enumerate((".g.g.", "pgggp", "ppgpp", "ppgpp", "ppgpp")):
            yy = y + k
            if yy < RAND or yy >= 8:
                bild.figur(32, yy, [z], {"g": (255, 210, 0), "p": (0, 150, 60)})


bilder = szene("kammer", [],
    [eff("frage", SITZT_T + 2, 14, 21, 0), eff("ausruf", SCHUSS + 2, 14, 23, 0), eff("herz", DA + 8, 40, 21, 3)],
    ende=240, hinten=hinten, extra=extra)
