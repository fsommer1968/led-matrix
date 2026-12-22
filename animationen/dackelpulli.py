"""Oma will dem frierenden Dackel einen Pullover stricken, doch der Dackel kommt herein und nimmt gar kein Ende. Also strickt und strickt sie, Streifen um Streifen, bis nur noch die wedelnde Schwanzspitze herausschaut."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "dackelpulli"
TITEL = "Der Dackelpulli"
MODELL = "Opus 5.6"

WAND, DIELE, FUGE = (24, 34, 66), (130, 66, 16), (76, 36, 6)
OF = {"s": (208, 210, 232), "h": (236, 190, 156), "k": (30, 40, 90), "v": (190, 40, 220), "m": (190, 20, 50)}
# Oma, Blick nach rechts
OMA = ["..ssss...", ".ssssss..", ".ssssss..", ".sshhhhh.", ".sshkhkh.", ".sshhhhh.", ".sshhmhh.", ".vvvvvv..", ".vvvvvvv.", ".vvvvvvv.", ".vvvvvvv.", ".vvvvvvv.", ".vvvvvvv."]
DF = {"c": (190, 92, 28), "d": (120, 50, 12), "k": (12, 8, 14), "w": (255, 255, 255), "s": (236, 160, 80), "r": (230, 20, 50)}
# der Kopf des Dackels, Blick nach links zu Oma
KOPF = {"da": ["....ccc..", "...cccdd.", "..cwkcddd", "kcccccddd", "kccccsddd", "..sss.dd."], "zu": ["....ccc..", "...cccdd.", "..ckkcddd", "kcccccddd", "kccccsddd", "..sss.dd."]}
NADEL = (235, 240, 255)
STREIFEN = ((230, 20, 50), (255, 200, 0), (40, 130, 255), (60, 210, 90), (255, 90, 190))
LANG, KX, BREIT = 35, 15, 4                             # Länge des Leibes, linke Kante des Kopfes, Breite eines Streifens
KOMMT, DA, STRICKT, FERTIG, FROH, ENDE = 8, 60, 72, 188, 194, 236


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, DIELE)
        b.rechteck(0, 15, 64, 1, FUGE)


def fertig(f):
    """So viele Spalten des Leibes stecken schon im Pullover; zwischendurch verschnauft Oma."""
    if f < STRICKT:
        return 0
    halbe = (STRICKT + FERTIG) // 2
    return round(LANG * (0.5 * min(1, (f - STRICKT) / (halbe - STRICKT - 10)) + 0.5 * min(1, max(0, (f - halbe) / (FERTIG - halbe)))))


def dackel(bild, f):
    weg = 56 * (1 - weich(f, KOMMT, DA)) if f < DA else 0
    x0 = round(KX + weg)
    laeuft = KOMMT <= f < DA - 2
    zittert = (f // 2) % 2 if DA <= f < FERTIG and f % 30 < 12 else 0
    froh = f >= FROH
    n = fertig(f)
    leib = x0 + 8
    for i in range(LANG):
        bild.rechteck(leib + i, 7, 1, 5, DF["c"])
        bild.setze(leib + i, 11, DF["s"])
    # vier kurze Beinchen
    for k, bx in enumerate((2, 6, LANG - 8, LANG - 4)):
        d = (1 if (f // 3 + k) % 2 else 0) if laeuft else 0
        bild.rechteck(leib + bx + d, 12, 2, 2, DF["d"] if k % 2 else DF["c"])
    # der Schwanz
    w = round(1.6 * math.sin(f * (0.8 if froh else 0.25)))
    bild.linie(leib + LANG, 8, leib + LANG + 4, 5 + w, DF["c"])
    bild.setze(leib + LANG + 4, 5 + w, DF["d"])
    # der Pullover, vom Hals nach hinten
    for i in range(n):
        farbe = STREIFEN[(i // BREIT) % 5]
        bild.rechteck(leib + i, 6, 1, 6, farbe)
        if i in (2, 3, 6, 7, LANG - 8, LANG - 7, LANG - 4, LANG - 3):
            bild.setze(leib + i, 12, farbe)
    art = "zu" if froh or f % 61 < 3 or zittert else "da"
    hopp = 1 if froh and (f // 6) % 2 else 0
    bild.figur(x0 + zittert, 4 - hopp, KOPF[art], DF)
    if froh:
        bild.setze(x0 + 2, 9 - hopp, DF["r"])
    if n:
        bild.rechteck(leib - 1, 6, 2, 6, DF["w"])       # der Kragen
    return leib + n, n


def oma(bild, f, naht, n):
    strickt = STRICKT <= f < FERTIG
    halbe = (STRICKT + FERTIG) // 2
    pause = halbe - 10 <= f < halbe
    froh = f >= FROH
    hopp = 1 if froh and (f // 6 + 1) % 2 else 0
    bild.figur(0, 1 - hopp, OMA, OF)
    if froh:
        return
    # die Hände mit den Nadeln klappern
    k = (f // 2) % 2 if strickt and not pause else 0
    bild.rechteck(8, 9, 2, 1, OF["v"])
    bild.setze(10, 9, OF["h"])
    bild.linie(10, 8 + k, 13, 6 + k, NADEL)
    bild.linie(10, 9 - k, 13, 11 - k, NADEL)
    if pause and (f // 3) % 2:                          # puh!
        bild.setze(9, 3, (120, 210, 255))
        bild.setze(10, 1, (120, 210, 255))
    if strickt:                                         # der Faden läuft vom Knäuel zu den Nadeln und zur Naht
        farbe = STREIFEN[(max(0, n - 1) // BREIT) % 5]
        bild.linie(12, 5, 14, 2, farbe)
        bild.rechteck(14, 1, naht - 14, 1, farbe)
        bild.rechteck(naht - 1, 1, 1, 6, farbe)


def extra(bild, f, leer):
    naht, n = dackel(bild, f)
    oma(bild, f, naht, n)


bilder = szene("kammer", [], [eff("ausruf", DA - 12, 14, 12, 0), eff("herz", FROH + 2, 26, 13, 2)], ende=ENDE, hinten=hinten, extra=extra)
