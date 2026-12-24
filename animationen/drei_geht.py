"""Auf dem Kalenderblatt steht die 31, die 3 und die 1 stehen dicht nebeneinander. Da schlägt es Mitternacht, die 3 setzt ihren Hut auf, winkt und spaziert davon, und die 1 bleibt ganz allein auf dem Blatt stehen. Erst schaut sie traurig, dann platzt über ihr das Feuerwerk, denn nun ist der erste Tag im neuen Jahr."""
import math

from szene import szene
from _figurinen import zittern
from _fundstuecke import DREI, malfest
from _gestalten import huepft
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import hut
from _setzkasten import feuerblume, nacht

NAME = "drei_geht"
TITEL = "Die Drei sagt Tschüss"
MODELL = "Opus 5.6"

EINS = ["...yy.", "..yyy.", ".yyyy.", "yy.yy.", "...yy.", "...yy.", "...yy.", "...yy.", ".yyyyy", ".yyyyy"]
BLAU, ROT, BLATT = (60, 140, 255), (235, 45, 65), (250, 248, 240)
STERNE = ((4, 5), (14, 2), (47, 9), (61, 11))
X0, X1 = 20, 42                                         # Rand des Kalenderblatts
GONG, LEBT, HUTAUF, WINKT, GEHT, WEG, TRAURIG, MITTE, FROH, ENDE = 22, 58, 70, 84, 104, 146, 146, 176, 190, 258
DUNKEL, SCHUH = (20, 14, 50), (240, 130, 40)


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def glocke(b, f):
    """Die Glocke rechts oben schlägt und schwingt hin und her."""
    s = round(1.6 * math.sin((f - GONG) * math.pi / 8)) if (GONG <= f < LEBT + 20 or f >= FROH) else 0
    x = 54 + s
    b.rechteck(50, 0, 9, 1, (170, 110, 80))
    b.figur(x - 3, 1, ["...g...", "..ggg..", ".ggggg.", ".ggggg.", "ggggggg", "...o..."], {"g": (255, 200, 60), "o": (255, 140, 40)})
    if (GONG <= f < LEBT + 20 or f >= FROH) and (f - GONG) % 16 < 8:
        q = (f - GONG) % 16 // 4
        for sx in (-1, 1):
            for dy in (-1, 0, 1):
                b.setze(54 + sx * (6 + q - abs(dy)), 4 + dy * 2, (255, 236, 150))


def drei(b, x, y, f, lebt, geht, winkt):
    x, y = round(x), round(y)
    malfest(b, x, y - (1 if lebt else 0), DREI, {"y": BLAU})
    if lebt:
        if f % 46 not in (10, 11, 12):
            b.setze(x + (4 if winkt and not geht else 2), y - 9, DUNKEL)   # beim Winken schaut sie zur Eins
        s = (f // 4) % 2 if geht else 0
        b.rechteck(x + 1 + s, y, 2, 1, SCHUH)
        b.rechteck(x + 4 + (1 - s if geht else 0), y, 2, 1, SCHUH)
        if winkt:
            h = (f // 5) % 2
            for dx, dy in ((1, -5), (0, -5), (-1, -6), (-2, -7), (-2, -8 - h)):
                b.setze(x + dx, y + dy, BLAU)


def eins(b, x, y, f, lebt, traurig, froh):
    x, y = round(x), round(y)
    malfest(b, x, y - (1 if lebt else 0), EINS, {"y": ROT})
    if lebt:
        b.rechteck(x + 1, y, 2, 1, SCHUH)
        b.rechteck(x + 4, y, 2, 1, SCHUH)
        if not (f % 50 in (20, 21, 22) or froh and (f // 9) % 2):
            b.setze(x + 3, y - 9, DUNKEL)
        if traurig:
            b.rechteck(x + 1, y - 7 + (f // 4) % 4, 1, 2, (50, 140, 255))


def extra(bild, f, leer):
    froh = f >= FROH
    for t, x, y, c, r in ((FROH, 7, 6, (255, 90, 110), 5), (FROH + 12, 14, 9, (90, 210, 255), 3), (FROH + 26, 6, 7, (255, 200, 70), 5), (FROH + 38, 14, 5, (120, 240, 130), 4)):
        feuerblume(bild, f - t, x, y, c, r, 28)
    glocke(bild, f)
    # das Kalenderblatt mit rotem Kopf und zwei Ringen
    bild.rechteck(X0, 1, X1 - X0 + 1, 13, BLATT)
    bild.rechteck(X0, 1, X1 - X0 + 1, 2, (30, 170, 140))
    for x in (X0 + 4, X1 - 4):
        bild.rechteck(x, 0, 1, 2, (230, 236, 255))
    zuckt = zittern(f) if GONG <= f < GONG + 30 and (f - GONG) % 16 < 6 else 0
    # die Eins rückt in die Mitte und hüpft
    traurig = TRAURIG - 20 <= f < MITTE
    ex = wegpunkt(f, ((MITTE, 33), (MITTE + 12, 28)))
    eins(bild, ex + zuckt, 13 - (huepft(f, 1, 9) if froh else 0), f, f >= LEBT, traurig, froh)
    # die Drei nimmt den Hut und geht
    dx = wegpunkt(f, ((LEBT, 23), (GEHT, 23)))
    if f >= GEHT:
        dx = 23 - 34 * (f - GEHT) / (WEG - GEHT)
    if f < WEG:
        geht = f >= GEHT
        drei(bild, dx + zuckt, 13 - (1 if geht and (f // 4) % 2 else 0), f, f >= LEBT, geht, WINKT <= f < GEHT + 16)
        if f >= HUTAUF:
            y = 3 if f >= HUTAUF + 10 else 3 - 5 * (1 - (f - HUTAUF) / 10)
            hut(bild, round(dx) + 3.5, y - (1 if geht and (f // 4) % 2 else 0), "zylinder")


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
