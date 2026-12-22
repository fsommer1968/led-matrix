"""Das Zebra schleckt an der großen rot-weißen Zuckerstange, und bei jedem Schleck wandert ein roter Streifen von der Stange auf sein Fell. Am Ende ist das Zebra selbst eine Zuckerstange auf vier Beinen, und die Maus schleckt am Zebra."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _stell import zu

NAME = "zuckerzebra"
TITEL = "Das Zuckerzebra"
MODELL = "Opus 5.6"

HIMMEL, WEISS_, SCHWARZ_, ROT, ZUNGE = (30, 52, 150), (252, 252, 255), (22, 20, 40), (240, 30, 55), (255, 120, 150)
# Ziffern sind die Streifengruppen: Bei jedem Schleck wird eine davon rot
ZEBRA = ["..............k.wk.....",
         "..............kkww.....",
         ".............kkwwwwww..",
         ".............kw1wwewww.",
         "............kww1wwwwnnn",
         "............kw2ww1wwnnn",
         ".www4ww3www2ww2ww......",
         "wwww4ww3www2www........",
         "k5ww4ww3www2wwm........",
         "k.5w4ww3www2ww.........",
         "k.wwwwwwwwwwww.........",
         "..66.ww......77.ww.....",
         "..ww.66......ww.77.....",
         "..kk.kk......kk.kk....."]
GEHT = ["..66..ww....77...ww....", "..ww..66....ww...77....", "..kk..kk....kk...kk...."]
STANGE_X = 47
DA, TAKT, SCHLECKE, ENDE = 34, 17, 7, 252
MAUS_T, MAUS_DA = 158, 186


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((5, 3), (60, 10)):
            b.setze(x, y, (130, 150, 225))


def geschleckt(f):
    """Wie viele Streifen sind schon hinübergewandert?"""
    return max(0, min(SCHLECKE, (f - DA - 9) // TAKT + 1)) if f >= DA + 9 else 0


def stange(bild, n):
    """Zuckerstange mit Haken nach rechts; n rote Streifen sind schon abgeschleckt (von unten nach oben bleibt Weiß)."""
    weg = [(STANGE_X, y) for y in range(13, 3, -1)] + [(STANGE_X, 3), (STANGE_X + 1, 2), (STANGE_X + 2, 1), (STANGE_X + 4, 1), (STANGE_X + 6, 1), (STANGE_X + 7, 2), (STANGE_X + 8, 3), (STANGE_X + 8, 4), (STANGE_X + 8, 5)]
    for x, y in weg:
        bild.rechteck(x, y, 3, 1, WEISS_)
    bild.rechteck(STANGE_X + 2, 1, 6, 2, WEISS_)
    bild.rechteck(STANGE_X + 3, 0, 5, 1, WEISS_)
    baender = [[(0, 13), (1, 12), (2, 11), (0, 12), (1, 11)], [(0, 10), (1, 9), (2, 8), (0, 9), (1, 8)], [(0, 7), (1, 6), (2, 5), (0, 6), (1, 5)], [(0, 4), (1, 3), (2, 2), (0, 3), (1, 2)],
               [(4, 0), (4, 1), (5, 1), (5, 2)], [(7, 0), (7, 1), (8, 1), (7, 2)], [(8, 5), (9, 4), (10, 4), (9, 5)]]
    reihe = (3, 2, 1, 0, 4, 5, 6)                       # zuerst, was vor der Zunge liegt
    for k, b in enumerate(baender):
        if reihe.index(k) >= n:
            for dx, y in b:
                bild.setze(STANGE_X + dx, y, ROT)


def zebra(bild, f, x, y, n, laeuft, schleckt, froh, blinzelt):
    z = list(ZEBRA)
    if laeuft and (f // 4) % 2:
        z[-3:] = GEHT
    if froh or blinzelt:
        z[3] = z[3].replace("e", "w")
        z[4] = z[4][:18] + "l" + z[4][19:]
    farben = {"w": WEISS_, "k": SCHWARZ_ if n < SCHLECKE else ROT, "e": SCHWARZ_, "l": SCHWARZ_, "n": (60, 56, 90), "m": WEISS_}
    for k in range(1, 8):
        farben[str(k)] = ROT if k <= n else SCHWARZ_
    mal(bild, x, y, z, farben)
    if schleckt:                                        # rosa Zunge an der Stange
        weit = STANGE_X - round(x + 11)
        bild.rechteck(round(x + 11), y - 9, max(2, weit), 2, ZUNGE)


def extra(bild, f, leer):
    n = geschleckt(f)
    stange(bild, n)
    p = weich(f, 4, DA - 4)
    x = -14 + 45.5 * p
    u = (f - DA) % TAKT
    schleckt = DA <= f < DA + SCHLECKE * TAKT and u in range(4, 12)
    kichert = f >= MAUS_DA + 8
    y = 13 - (huepft(f, 1, 6) if kichert else 1 if n == SCHLECKE and f < MAUS_T and (f // 5) % 4 == 0 else 0)
    zebra(bild, f, x, y, n, p < 1 and f > 4, schleckt, kichert or n == SCHLECKE and f < MAUS_T, zu(f, 61, 30))
    if schleckt and u >= 8:                             # süß!
        for k in range(3):
            w = f * 0.5 + k * 2.1
            bild.setze(STANGE_X + 1 + 4 * math.cos(w), 5 + 3 * math.sin(w), (255, 235, 150))
    if f >= MAUS_T:                                     # die Maus kommt von links und schleckt am Zebra
        q = weich(f, MAUS_T, MAUS_DA)
        mx = -5 + 19 * q
        maus(bild, mx, 13 - ((f // 3) % 2 if q < 1 else 0), f)
        if q >= 1 and (f - MAUS_DA) % 16 < 9:
            bild.rechteck(17, 11, 4, 1, ZUNGE)


bilder = szene("kammer", [], [eff("herz", DA + SCHLECKE * TAKT + 4, 20, 24, 4), eff("frage", MAUS_DA - 6, 14, 13, 3), eff("herz", MAUS_DA + 18, 24, 12, 4), eff("herz", MAUS_DA + 40, 20, 14, 3)], ende=ENDE, hinten=hinten, extra=extra)
