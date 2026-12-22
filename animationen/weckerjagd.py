"""Mitten im Winterschlaf klingelt beim Bären der Wecker, er schubst ihn aus dem Bett, doch der Wecker läuft auf seinen kurzen Beinen klingelnd durch den Schnee davon, der Bär mit der Schlafmütze hinterher. Endlich hat er ihn und stülpt ihm die Mütze über, da wird der Wecker selber müde, und beide schnarchen aneinandergekuschelt."""
from szene import szene
from _beiwerk import baer, herz
from _buehne import draussen, huepft, scheibe, weich
from _form import mal
from _gestalten import wurf
from _raffen import gerafft
from _zutaten import zett

NAME = "weckerjagd"
TITEL = "Der Bär jagt den Wecker"
MODELL = "Opus 5.6"

NACHT = (22, 30, 100)
MUETZE, MUETZE_H = (90, 150, 255), (255, 255, 255)
KLINGELT, SCHUBST, FLUCHT, HINTERHER, LINKS, FAENGT, MUETZT, SCHLAF, ENDE = 14, 38, 52, 64, 100, 138, 152, 172, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((30, 2), (44, 5), (60, 1)):
            b.setze(x, y, (180, 190, 240))
        b.rechteck(0, 5, 2, 9, (196, 120, 70))          # das Bett: Kopfteil, Matratze, Fußteil
        b.rechteck(2, 11, 15, 2, (245, 245, 255))
        b.rechteck(2, 13, 1, 1, (196, 120, 70))
        b.rechteck(17, 9, 2, 5, (196, 120, 70))


def schlafmuetze(b, x, y, links=False):
    """Zipfelmütze, 7 breit und 4 hoch; unterste Zeile y."""
    mal(b, x, y, ["w.bbb..", "bbbbbb.", ".bbbbbb", "wwwwwww"], {"b": MUETZE, "w": MUETZE_H}, links)


def wecker(b, x, y, f, klingelt=True, zu_=False, laeuft=False, muetze=False):
    """Roter Wecker mit Gesicht, 9 breit und 9 hoch; Füße auf Zeile y."""
    d = (f // 2) % 2 if klingelt else 0
    x, y = round(x), round(y)
    s = (f // 3) % 2 if laeuft else 0
    b.rechteck(x - 3 + s, y, 2, 1, (255, 200, 60))
    b.rechteck(x + 2 - s, y, 2, 1, (255, 200, 60))
    scheibe(b, x, y - 4, 3.2, (250, 50, 70))
    scheibe(b, x, y - 4, 2.2, (250, 250, 255))
    if not muetze:
        b.rechteck(x - 4 + d, y - 8, 3, 1, (255, 200, 60))
        b.rechteck(x - 4 + d, y - 7, 2, 1, (255, 200, 60))
        b.rechteck(x + 2 - d, y - 8, 3, 1, (255, 200, 60))
        b.rechteck(x + 3 - d, y - 7, 2, 1, (255, 200, 60))
        b.rechteck(x, y - 8, 1, 1, (200, 206, 240))
    if zu_:
        b.rechteck(x - 2, y - 4, 2, 1, (40, 30, 80))
        b.rechteck(x + 1, y - 4, 2, 1, (40, 30, 80))
    else:
        for ex in (x - 1, x + 1):
            b.rechteck(ex, y - 5, 1, 2, (40, 30, 80))
        b.rechteck(x - (1 if klingelt else 0), y - 2, 3 if klingelt else 1, 1, (40, 30, 80))
    if klingelt and (f // 4) % 2:                       # Klingelstriche
        for s2 in (-1, 1):
            b.setze(x + 6 * s2, y - 8, (255, 235, 120))
            b.setze(x + 7 * s2, y - 9, (255, 235, 120))
            b.rechteck(x + (6 if s2 > 0 else -7), y - 5, 2, 1, (255, 235, 120))


def extra(bild, f, leer):
    imbett = f < HINTERHER - 6
    # der Bär im Bett: nur der Kopf schaut aus der Decke
    if imbett:
        wach = f >= KLINGELT + 8
        o = {"b": (206, 130, 66), "n": (250, 214, 160), "k": (24, 14, 34)}
        kopf = [".bb..bb.", "bbbbbbbb", "bbkbbkbb", "bbbnnbbb", "bbnkknbb"]
        if not wach:
            kopf[2] = "bbbbbbbb"
            kopf[3] = "bkknnkkb"
        mal(bild, 6, 10, kopf, o)
        schlafmuetze(bild, 5.5, 6)
        bild.rechteck(2, 11, 15, 2, (240, 80, 110))
        bild.rechteck(8, 10, 9, 1, (240, 80, 110))
        bild.rechteck(2, 11, 15, 1, (255, 170, 180))
        if not wach:
            zett(bild, f, 13, 4)
        if SCHUBST <= f < SCHUBST + 8:                  # die Tatze schnellt vor
            bild.rechteck(10, 8, 5 + 2 * ((f - SCHUBST) // 3), 2, o["b"])
    else:
        bild.rechteck(6, 10, 11, 1, (240, 80, 110))     # die zerwühlte Decke
        bild.rechteck(4, 11, 13, 1, (255, 170, 180))
        bild.rechteck(4, 12, 13, 1, (240, 80, 110))
    # der Wecker
    if f < SCHUBST + 2:
        wecker(bild, 23, 13 - (huepft(f, 2, 6) if f >= KLINGELT else 0), f, klingelt=f >= KLINGELT)
    elif f < FLUCHT:
        x, y = wurf((f - SCHUBST - 2) / (FLUCHT - SCHUBST - 2), 23, 13, 34, 13, 1)
        wecker(bild, x, max(9, y), f)
    elif f < FAENGT:
        if f < LINKS:
            x = 34 + 22 * weich(f, FLUCHT + 4, LINKS - 8)
        else:
            x = 56
        y = 13 - (huepft(f, 2, 6) if f < FAENGT - 6 else 0)
        wecker(bild, x, max(9, y), f, laeuft=f < LINKS - 8)
    elif f < MUETZT + 6:
        wecker(bild, 56, 13, f, klingelt=f < MUETZT, muetze=f >= MUETZT)
    else:
        wecker(bild, 56, 13, f, klingelt=False, zu_=f >= SCHLAF - 6 or f % 12 > 6, muetze=True)
    # der Bär jagt hinterher und kuschelt sich an
    if not imbett:
        if f < FAENGT:
            p = weich(f, HINTERHER - 6, FAENGT - 4)
            x, y = 14 + 28 * p, 13 - huepft(f, 2, 7)
        else:
            x, y = 42 + 4 * weich(f, SCHLAF - 14, SCHLAF), 13
        muetze = f < MUETZT - 6
        schlaeft = f >= SCHLAF
        baer(bild, x, y, f, zu_=schlaeft, farben={"b": (206, 130, 66)}, schreck=f < FAENGT - 6 and (f // 14) % 2 == 0)
        if muetze:
            schlafmuetze(bild, x + 0.5, max(3, y - 10))
        elif f < MUETZT:                                # die Mütze wandert hinüber
            q = (f - MUETZT + 6) / 6
            schlafmuetze(bild, x + (56 - x) * q, 3 + 3 * q)
        if f >= MUETZT:
            schlafmuetze(bild, 56.5, 7)
        if schlaeft:
            zett(bild, f, 34, 4)
            if f > SCHLAF + 16:
                herz(bild, 25, 3 + (f // 14) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
