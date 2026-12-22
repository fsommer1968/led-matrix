"""Der lange Dackel friert, findet ein großes aufgeschnittenes Brötchen, kriecht hinein wie in einen Schlafsack und schläft ein, da kommt der hungrige Kater und malt einen Streifen Senf darauf. Doch als er hineinbeißen will, hebt die Wurst den Kopf und schleckt ihm die Nase."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zimmer, zu
from _zutaten import zett

NAME = "broetchendackel"
TITEL = "Der Dackel im Brötchen"
MODELL = "Opus 5.6"

WAND = (34, 92, 110)
BROT, BROT_H, BROT_D, KRUME = (226, 148, 66), (248, 190, 104), (176, 100, 40), (255, 236, 190)
FELL, OHR, NASE = (206, 92, 62), (142, 52, 44), (30, 14, 30)
SENF, SENF_D = (255, 226, 40), (226, 170, 20)
KOPF = [".ooffff.", "oofffkff", "oofffffn", "oo.fff.."]
DACKEL = ["................ffff..", "...............oofkfff", "f..............oofffnn", ".f.fffffffffffffo.ff..", "..fffffffffffffffff...", "..ffffffffffffffff....", "..ff.ff.......ff.ff..."]
DF = {"f": FELL, "o": OHR, "k": (20, 12, 30), "n": NASE}
LEIB = [".ooooooo.", "ooooooooo", "ooowwwooo", ".oo...oo."]
OF = {"o": (255, 140, 40), "w": (255, 245, 230)}
BX0, BX1 = 13, 44                                       # linkes und rechtes Ende des Brötchens
KOMMT, KRIECHT, DRIN, KATER, DA, SENFT, FERTIG, BEISST, SCHLECK, FROH, ENDE = 4, 40, 66, 82, 104, 114, 142, 158, 168, 196, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def unterteil(b):
    b.rechteck(BX0, 11, BX1 - BX0 + 1, 2, BROT)
    b.rechteck(BX0 + 1, 13, BX1 - BX0 - 1, 1, BROT_D)
    b.rechteck(BX0 + 1, 10, BX1 - BX0 - 1, 1, KRUME)


def oberteil(b, hoch):
    y = 7 - hoch
    b.rechteck(BX0 + 1, y, BX1 - BX0 - 1, 1, KRUME)
    b.rechteck(BX0, y - 1, BX1 - BX0 + 1, 1, BROT)
    b.rechteck(BX0 + 1, y - 2, BX1 - BX0 - 1, 1, BROT)
    b.rechteck(BX0 + 3, y - 3, BX1 - BX0 - 5, 1, BROT_H)
    for x in range(BX0 + 7, BX1 - 4, 7):
        b.rechteck(x, y - 2, 3, 1, BROT_D)


def senf(b, x0, x1, y):
    for x in range(round(x0), round(x1) + 1):
        b.rechteck(x, y + (x // 3) % 2, 1, 1, SENF)


def kater(b, x, y, f, zunge=False, froh=False):
    """Sitzender Kater, schaut nach links."""
    mal(b, x + 1.5, y, LEIB, OF)
    for k in range(4):
        b.setze(round(x) + 6 + (1 if k > 1 and (f // 6) % 2 else 0), y - 2 - k, OF["o"])
    katerkopf(b, x - 0.5, y - 3, -1, zu_=zu(f, 46, 8) or froh and (f // 9) % 2, zunge=zunge)


def extra(bild, f, leer):
    drin = f >= DRIN
    atmet = (f // 14) % 2 if drin and f < BEISST else 0
    unterteil(bild)
    # der Dackel
    if f < KRIECHT:
        zittert = (f // 2) % 2 if f > 22 else 0
        x = -14 + 13 * weich(f, KOMMT, 26)
        z = list(DACKEL)
        if f < 26 and (f // 4) % 2:
            z[-1] = "...ff.ff.....ff.ff...."[:22]
        mal(bild, x + zittert, 13, z, DF)
        if 28 <= f < KRIECHT + 6:
            ausruf(bild, 10, 0)
    elif not drin:                                      # hinein in das warme Brötchen
        p = weich(f, KRIECHT, DRIN)
        x = -1 + 25 * p
        y = 13 - round(4 * min(1, p * 2.4))
        mal(bild, x, y + (1 if p > 0.4 else 0), DACKEL[:6 if p > 0.3 else 7], DF)
        unterteil(bild)
    else:                                               # nur noch Kopf und Schwanz schauen heraus
        bild.rechteck(BX0 - 2, 8, BX1 - BX0 + 5, 2, FELL)
        wedelt = (f // 4) % 2 if f >= SCHLECK else 0
        bild.setze(BX0 - 3, 7 - wedelt, FELL)
        bild.setze(BX0 - 4, 6, FELL)
        z = list(KOPF)
        hebt = round(2 * weich(f, BEISST + 2, SCHLECK))
        if f < BEISST + 2 or zu(f, 40, 12) or f >= FROH and (f // 9) % 2:
            z[1] = "oofffoff"
        mal(bild, BX1 + 4, 10 - hebt, z, DF)
        if hebt:
            bild.rechteck(BX1 + 1, 9, 3, 2, FELL)
        if SCHLECK <= f and (f // 5) % 2 and f < FROH + 8:
            bild.rechteck(BX1 + 7, 9 - hebt, 3, 1, (255, 110, 150))
    if f < DRIN:
        oberteil(bild, 1 + (2 if KRIECHT - 6 <= f < DRIN - 4 else 0))
    else:
        oberteil(bild, atmet)
    # Senf
    if f >= SENFT:
        x1 = BX1 - 3 - (BX1 - BX0 - 6) * weich(f, SENFT, FERTIG)
        senf(bild, x1, BX1 - 3, 3 - atmet)
        if f < FERTIG + 4:                              # die Tube wandert darüber
            y = 2 - atmet
            x = round(x1)
            bild.setze(x, y, SENF_D)
            bild.rechteck(x - 1 + 1, 0, 3, 2, (255, 250, 230))
            bild.rechteck(x + 1, 0, 5, 2, SENF)
            bild.rechteck(x + 2, 0, 1, 2, (230, 60, 60))
    # der Kater
    if f >= KATER:
        if f < DA:
            kx = 72 - 16 * weich(f, KATER, DA)
            ky = 13 - (f // 4) % 2
        elif f < BEISST + 4:
            kx, ky = 56, 13
        else:
            kx, ky = 56, 13 - (3 if SCHLECK - 4 <= f < SCHLECK + 2 else huepft(f, 1, 8) if f >= FROH else 0)
        kater(bild, kx, ky, f, zunge=DA <= f < SENFT and (f // 4) % 2 == 0 or FERTIG + 4 <= f < BEISST + 4 and (f // 4) % 2 == 0, froh=f >= FROH)
    if drin and f < KATER + 10 and f > DRIN + 4:
        zett(bild, f, 49, 3)
    if f >= FROH + 4:
        herz(bild, 47, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
