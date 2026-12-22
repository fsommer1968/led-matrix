"""Der Weihnachtsmann holt seinen Mantel aus der Waschmaschine, und er ist winzig klein eingelaufen, ratlos steht er in gepunkteter Unterwäsche da. Doch der Maus passt der Mantel wie angegossen, und stolz zieht sie mit dem riesigen Sack davon."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import glanz, mal, strich
from _gestalten import maus
from _raffen import gerafft
from _requisiten import santa
from _stell import zimmer

NAME = "eingelaufen"
TITEL = "Der eingelaufene Mantel"
MODELL = "Opus 5.6"

WAND, MASCHINE, MASCHINE_D, GLAS = (26, 78, 96), (236, 240, 252), (168, 180, 214), (60, 130, 200)
ROT, WEISS = (230, 35, 50), (255, 255, 255)
NACKT = ["...hh...", "..hhhh..", ".whhhhh.", ".whkhkh.", ".whhhnn.", ".wwwwww.", "aawwwwaa", "haawwaah", ".auaaua.", ".aaauaa.", ".auaaaa.", ".hh..hh."]
UF = {"a": (130, 190, 255), "u": (235, 50, 70), "k": (40, 28, 56)}
MANTEL = [".rr.", "rwwr", "rrrr", "wwww"]                # winzig: vier mal vier
MAUS = ["..rw..", ".rrr..", ".wwww.", ".bbkba", ".wwww.", "arrr.."]
MF = {"r": ROT, "w": WEISS, "b": (196, 199, 222), "k": (16, 12, 30), "a": (255, 120, 160)}
SX, MX = 27, 8                                          # Weihnachtsmann, Waschmaschine
FERTIG, HOLT, HOCH, MAUSKOMMT, WIRFT, AN, ZIEHT, ENDE = 34, 42, 58, 92, 122, 136, 164, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    maschine(leer, 0, False)


def maschine(bild, f, laeuft, offen=0):
    w = (f // 2) % 2 if laeuft else 0
    x = MX - 6 + w
    bild.rechteck(x, 1, 13, 13, MASCHINE)
    bild.rechteck(x, 13, 13, 1, MASCHINE_D)
    bild.rechteck(x + 1, 2, 4, 1, MASCHINE_D)
    bild.setze(x + 10, 2, (90, 230, 120) if not laeuft else (255, 80, 80))
    scheibe(bild, MX + w, 8, 4, MASCHINE_D)
    scheibe(bild, MX + w, 8, 3, GLAS if laeuft or not offen else (30, 40, 80))
    if laeuft:                                          # der rote Mantel dreht sich im Wasser
        a = f * 0.4
        for k in range(3):
            v = a + k * 0.55
            bild.rechteck(round(MX + w + 2 * math.cos(v)), round(8 + 2 * math.sin(v)), 1, 1, ROT)
            bild.rechteck(round(MX + w + 1.2 * math.cos(v)), round(8 + 1.2 * math.sin(v)), 1, 1, ROT)
        bild.setze(MX + w + 2 * math.cos(a + math.pi), 8 + 2 * math.sin(a + math.pi), WEISS)
    if offen:                                           # die Klappe steht zur Seite
        bild.rechteck(MX + 5, 5, 2, 7, MASCHINE_D)


def sack(bild, x, y):
    scheibe(bild, x, y - 5, 5.2, (206, 134, 70))
    bild.rechteck(round(x) - 5, round(y) - 2, 11, 3, (206, 134, 70))
    bild.rechteck(round(x) - 2, round(y) - 11, 5, 2, (206, 134, 70))
    bild.rechteck(round(x) - 2, round(y) - 9, 5, 1, (255, 215, 80))
    bild.rechteck(round(x) - 3, round(y) - 5, 2, 2, (160, 92, 46))
    bild.rechteck(round(x) + 1, round(y) - 3, 2, 2, (160, 92, 46))


def extra(bild, f, leer):
    maschine(bild, f, f < FERTIG, offen=f >= HOLT)
    if FERTIG <= f < HOLT + 4:
        glanz(bild, 0, MX + 5, 0)
    # der große Sack steht bereit, die Maus zieht ihn am Ende davon
    zug = 30 * weich(f, ZIEHT, ENDE + 14) if f >= ZIEHT else 0
    ruck = (f // 4) % 2 if f >= ZIEHT else 0
    kx = 42 + zug
    sack(bild, kx, 13)
    # der Weihnachtsmann in Unterwäsche
    staunt = HOCH <= f < WIRFT
    x = SX - 6 * weich(f, HOLT - 6, HOLT) + 6 * weich(f, HOLT + 6, HOCH)
    froh = f >= AN + 6
    z = list(NACKT)
    if staunt:
        z[4] = ".whhhnn."
        z[7] = ".aawwaa."
        z[6] = "haawwaah" if f < WIRFT else z[6]
    if froh:                                            # er winkt
        if (f // 5) % 2:
            z[6], z[5], z[7] = "aawwwwa.", ".wwwwwwh", "haawwaa."
    w = (f // 2) % 2 if HOCH + 4 <= f < HOCH + 16 else 0
    links = f < HOCH and f >= 12 or f < 12
    santa(bild, x + w, 13, 3 if staunt else f, links=links, froh=froh, blinzelt=False, zeilen=z, farben=UF)
    # der winzige Mantel
    if HOLT <= f < HOCH:
        p = weich(f, HOLT, HOCH)
        mal(bild, 11 + (SX + 5 - 11) * p, 10 - 1 * p, MANTEL, MF)
    elif f < WIRFT and f >= HOCH:
        mal(bild, SX + 5 + w, 9, MANTEL, MF)
        if HOCH + 6 <= f < MAUSKOMMT:
            frage(bild, SX + 5, 0)
    elif WIRFT <= f < AN:
        mx, my = bogen((f - WIRFT) / (AN - WIRFT), SX + 5, 9, 54, 11, 5)
        mal(bild, mx, my, MANTEL, MF)
    # die Maus
    if f >= MAUSKOMMT:
        mx = 70 - 16 * weich(f, MAUSKOMMT, MAUSKOMMT + 22)
        if f < AN:
            hopp = (f // 4) % 2 if f < MAUSKOMMT + 22 else 0
            maus(bild, mx, 13 - hopp, f, links=True)
            if MAUSKOMMT + 22 <= f < WIRFT + 4:
                ausruf(bild, 58, 4)
        else:
            if f < ZIEHT:                               # dreht sich stolz
                links = (f // 10) % 2 == 0
                mal(bild, 54, 13 - huepft(f, 2, 7), MAUS, MF, links=links)
                glanz(bild, f, 50, 4)
                glanz(bild, f + 9, 59, 5)
            else:
                mx = kx + 12
                strich(bild, [(kx + 2, 5), (mx - 2, 11)], (255, 215, 80))
                mal(bild, mx, 13 - ruck, MAUS, MF)
    if f >= ZIEHT + 10:
        herz(bild, SX + 7, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
