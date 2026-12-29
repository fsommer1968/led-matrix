"""An Heiligabend liegen zwei Würstchen mit Senf neben dem Kartoffelsalat auf dem Teller, da kommt die große Gabel, und sie reißen die Augen auf, springen hinunter und rennen am Christbaum vorbei davon. Schnell stellen sie sich hinter den Dackel und wedeln und hecheln genau wie er, die Gabel sucht und wundert sich und zieht wieder ab, und der Dackel hat zwei neue Freunde."""
from szene import szene
from _form import mal, tannenbaum, zeichen
from _gestalten import huepft, wurf
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _schwenk import Blick
from _setzkasten import herzchen
from _stell import zu

NAME = "wuerstchen"
TITEL = "Die Würstchen laufen weg"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (58, 140, 180), (240, 214, 170), (190, 150, 120)
TUCH, TUCH_H = (220, 40, 60), (255, 240, 240)
WURST, ZIPFEL, SENF, BEIN = (232, 88, 40), (150, 44, 36), (255, 224, 40), (110, 24, 60)
SALAT, SALAT_D, GRUEN = (255, 236, 140), (240, 196, 80), (60, 180, 70)
GABEL, AERMEL = (232, 240, 255), (150, 60, 210)
W = ["nr.............rrn", ".rrryrryrryrrrkrkr", ".rryryyryyryrrkrkr", "..rrrrrrrrrrrrmmr.", "....ssssssssss...."]
WF = {"s": (186, 58, 30), "r": WURST, "n": ZIPFEL, "k": DUNKEL, "w": WEISS, "y": SENF, "m": (255, 236, 200), "o": (120, 20, 40), "z": (255, 150, 190)}
DACKEL = ["..............ffff..", ".............oofkfff", "f............oofffnn", ".f.fffffffffffo.ff..", "..fffffffffffffff...", "..fbbbbbbbbbbbff....", "..ff.ff.....ff.ff..."]
DF = {"f": (150, 80, 52), "o": (96, 44, 44), "b": (226, 160, 100), "k": (250, 250, 255), "n": (30, 14, 30), "z": (255, 100, 140)}
KOMMT, SCHRECK, EINS, ZWEI, STICHT, FAHRT, DA, SUCHT, FRAGT, GEHT, FROH, ENDE = 14, 38, 50, 58, 56, 57, 96, 104, 120, 152, 172, 212
SX = 100                                                # Anfang der zweiten Hälfte der Bühne


def wurst(b, x, y, f, art="steht", augen="auf", hechelt=False, froh=False, versatz=0):
    """Krummes Würstchen mit Senfstreifen, 18 breit und 7 hoch, schaut nach rechts; art: liegt (ohne Beine), steht, rennt."""
    x, y = round(x), round(y)
    z = list(W)
    if augen == "zu" or zu(f, 50, 8 + versatz) or froh and ((f + versatz) // 9) % 2:
        z[1], z[2] = z[1].replace("k", "r"), z[2].replace("k", "n")
    elif augen == "weit":
        z[1] = z[1].replace("krk", "wrw")
        z[3] = z[3].replace("mm", "oo")
    if augen == "zu":
        z[3] = z[3].replace("mm", "rr")
    if hechelt and (f // 6) % 2:
        z[4] = z[4][:14] + "zz.."
    if hechelt and (f // 3) % 2:                        # der Zipfel wedelt wie ein Schwanz
        z[0], z[1] = ".r" + z[0][2:], "n" + z[1][1:]
    mal(b, x, y - (0 if art == "liegt" else 2), z, WF)
    if art == "liegt":
        return
    v = ((f + versatz) // 2) % 2
    for d in (-4, 3):
        s = (1 if v else -1) if art == "rennt" else 0
        b.rechteck(x + d + s, y - 1, 1, 1, BEIN)
        b.rechteck(x + d + (2 * s if s < 0 else s), y, 2, 1, BEIN)


def gabel(b, x, y):
    """Große Gabel, die Spitzen bei x, die Mitte auf Zeile y; links hält sie eine Kinderhand."""
    x, y = round(x), round(y)
    for d in (-2, 0, 2):
        b.rechteck(x - 4, y + d, 5, 1, GABEL)
    b.rechteck(x - 5, y - 2, 1, 5, GABEL)
    b.rechteck(x - 12, y, 7, 1, GABEL)
    b.rechteck(x - 16, y - 1, 5, 3, HAUT)
    b.rechteck(x - 14, y - 2, 2, 1, HAUT)               # der Daumen
    b.rechteck(x - 13, y, 2, 1, (214, 150, 120))
    b.rechteck(x - 18, y - 2, 2, 5, WEISS)
    b.rechteck(x - 60, y - 2, 42, 5, AERMEL)


def dackel(b, x, y, f, links=False, froh=False, wedelt=False):
    z = list(DACKEL)
    if zu(f, 48, 10) or froh and (f // 9) % 2:
        z[1] = z[1].replace("k", "o")
    if wedelt and (f // 3) % 2:
        z[1], z[2] = ".f" + z[1][2:], ".f" + z[2][2:]
    if wedelt and (f // 6) % 2:
        z[3], z[4] = z[3][:17] + "zz.", z[4][:17] + "zz."
    mal(b, x, y, z, DF, links)


def tisch(b):
    """Festtisch mit Teller und Kartoffelsalat."""
    b.rechteck(-2, 13, 62, 1, TUCH_H)
    b.rechteck(-2, 14, 62, 2, TUCH)
    for x in range(0, 58, 6):
        b.rechteck(x, 14, 3, 1, TUCH_H)
    b.rechteck(6, 12, 50, 1, WEISS)
    b.rechteck(9, 13, 44, 1, (190, 204, 240))
    for r, (x, n) in enumerate(((14, 5), (12, 9), (10, 13), (9, 15), (8, 17))):
        b.rechteck(x, 7 + r, n, 1, SALAT)
    for x, y, c in ((13, 9, GRUEN), (17, 8, SALAT_D), (20, 10, GRUEN), (11, 11, SALAT_D), (16, 11, GRUEN), (22, 11, SALAT_D), (15, 10, SALAT_D)):
        b.rechteck(x, y, 2, 1, c)


def extra(bild, f, leer):
    cam = min(SX, max(0, 3 * (f - FAHRT)))
    b = Blick(bild, cam)
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, WAND)
        e.rechteck(0, 14, 64, 1, BODEN)
        e.rechteck(0, 15, 64, 1, BODEN_D)
    tannenbaum(b, 82, 1)                                # der Christbaum im Vorbeirennen
    for q, (x, y) in enumerate(((82, 4), (80, 6), (84, 7), (79, 9), (85, 10), (81, 12), (75, 12), (88, 12))):
        b.rechteck(x, y, 1, 1, ((255, 226, 80), (255, 80, 110), (150, 210, 255))[(q + f // 8) % 3])
    b.rechteck(81, 0, 3, 1, (255, 226, 80))
    dackel(b, SX + 53, 13 - (huepft(f, 1, 8, 2) if f >= FROH else 0), f, froh=f >= FROH, wedelt=f >= DA)
    if cam < 64:
        tisch(b)
    # die Würstchen: liegen, erschrecken, springen, rennen, tun wie Hunde
    for k, (t, ziel) in enumerate(((EINS, SX + 33), (ZWEI, SX + 14))):
        x0, y0 = (43, 7) if k == 0 else (38, 11)
        u = f - t
        if u < 0:
            wach = f >= SCHRECK
            zittert = (f // 2) % 2 if wach else 0
            wurst(b, x0 + zittert, y0 if u < -4 else y0 - 1, f, "liegt", augen="weit" if wach else "zu")
        elif u < 12:
            x, y = wurf(u / 12, x0, y0, 66, 13, 0 if k == 0 else 1)
            wurst(b, x, y, f, "rennt", augen="weit", versatz=5 * k)
        else:
            x = min(ziel, 66 + 2.5 * (u - 12))
            da = x >= ziel
            wurst(b, x, 13 - (huepft(f, 1, 8, 4 * k) if f >= FROH else 0), f, "steht" if da else "rennt", hechelt=da and f >= DA + 6, froh=f >= FROH, versatz=5 * k)
            if not da:
                for q in range(2):
                    b.rechteck(round(x) - 14 - 5 * q, 8 + 3 * q, 3, 1, WEISS)
    # die Gabel sticht ins Leere und sucht dann über den drei Hunden
    if f < FAHRT + 26:
        gx = wegpunkt(f, ((KOMMT, -8), (SCHRECK, 26), (STICHT, 26), (STICHT + 6, 30), (STICHT + 12, 29)))
        gy = wegpunkt(f, ((STICHT, 3), (STICHT + 6, 8), (STICHT + 12, 7)))
        if f >= KOMMT:
            gabel(b, gx, gy)
    elif SUCHT <= f < GEHT + 20:
        gx = wegpunkt(f, ((SUCHT, -8), (FRAGT - 4, 18), (FRAGT + 8, 36), (GEHT - 8, 24), (GEHT, 24), (GEHT + 20, -8)))
        gabel(bild, gx, 2 + (1 if FRAGT <= f < GEHT and (f // 8) % 2 else 0))
    zeichen(bild, f, "ausruf", SCHRECK, 12, 57, 1, (255, 236, 90))
    if FRAGT + 10 <= f < GEHT:                          # das Fragezeichen wandert mit der Gabel
        zeichen(bild, f, "frage", FRAGT + 10, GEHT - FRAGT - 10, round(gx) + 3, 0, (255, 236, 90))
    if f >= FROH:
        herzchen(bild, 42, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 208)
