"""Die kleine Tanne sieht den Wichtel mit einer großen Kiste kommen, zittert vor Angst und versteckt sich auf Zehenspitzen hinter dem Schneemann, der Wichtel sucht und setzt sich enttäuscht hin. Da klappt er die Kiste auf, und lauter bunte Kugeln leuchten darin, verlegen kommt die Tanne hervor und lässt sich schmücken."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz, tropfen
from _buehne import draussen, huepft, weich
from _figurinen import WICHTEL, WICHTELF, bogen, zittern
from _form import mal
from _raffen import gerafft
from _stell import zu
from _werkbank import wichtelsitzt

NAME = "angsttanne"
TITEL = "Die kleine Tanne hat Angst"
MODELL = "Opus 5.6"

HIMMEL = (36, 60, 140)
TANNE = ["....t....", "...ttt...", "..ttttt..", "...ttt...", "..wkwkw..", ".ttttttt.", "..ttttt..", ".ttttttt.", "ttttttttt", "...bbb...", "...b.b..."]
TF = {"t": (20, 150, 70), "w": (255, 255, 255), "k": (12, 20, 40), "b": (190, 120, 70), "r": (255, 120, 130), "s": (225, 232, 250)}
SCHNEEMANN = ["..kkkk..", "..kkkk..", ".rrrrrr.", "..wwww..", ".wkwwkw.", ".wwoowww", "..wwww..", ".wwwwww.", "wwwkkwww", "wwwwwwww", "wwwkkwww", ".wwwwww."]
SMF = {"k": (40, 40, 84), "r": (235, 45, 65), "w": (240, 244, 255), "o": (255, 140, 30)}
KUGELN = ((255, 70, 80), (255, 210, 60), (90, 180, 255), (255, 120, 220), (255, 150, 40))
PLAETZE = ((-3, -3, 2), (2, -3, 2), (0, -4, 1), (-3, -5, 1), (3, -5, 1))  # zur Mitte und zu den Füßen der Tanne
SX = 48                                                 # der Schneemann
KOMMT, SIEHT, FLIEHT, WEG, SUCHT, SETZT, AUF, LUGT, VOR, DA, ENDE = 6, 24, 34, 60, 66, 96, 112, 128, 146, 164, 254
HAENGT = 172                                            # ab hier fliegt alle 9 Bilder eine Kugel


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 2), (22, 1), (36, 4), (60, 2)):
            b.setze(x, y, (190, 205, 250))


def tanne(b, x, y, f, blick="auf", geht=False, rot=False, n=0):
    z = list(TANNE)
    if blick == "links":
        z[4] = "..kwkwt.."
    elif blick == "zu" or blick == "auf" and zu(f, 47, 20):
        z[4] = "..tttttt."[:9]
        z[4] = "..tkktk.."[:9] if blick == "zu" else z[4]
    if rot:
        z[5] = ".trttrtt."[:9]
        z[5] = ".rtttttr."
    if geht:
        z[-1] = "...b.b..." if (f // 3) % 2 else "..b...b.."
    mal(b, x, y, z, TF)
    for k in range(n):
        dx, dy, g = PLAETZE[k]
        bx, by = round(x - 4.5) + 4 + dx, round(y) + dy
        b.rechteck(bx, by, g, 2, KUGELN[k])
    if n >= 5:
        for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1)):
            b.setze(round(x - 4.5) + 4 + dx, round(y) - 10 + dy, (255, 225, 80))


def kiste(b, x, y, offen, f, rest=5):
    """Holzkiste, 9 breit und 5 hoch; der Deckel klappt auf."""
    x, y = round(x), round(y)
    b.rechteck(x - 4, y - 4, 9, 5, (200, 130, 70))
    b.rechteck(x - 4, y - 2, 9, 1, (140, 84, 56))
    b.rechteck(x - 4, y - 4, 1, 5, (140, 84, 56))
    b.rechteck(x + 4, y - 4, 1, 5, (140, 84, 56))
    if offen:
        b.rechteck(x - 5, y - 8, 1, 4, (230, 160, 90))
        b.rechteck(x - 3, y - 4, 7, 1, (255, 235, 150))
        for k in range(rest):
            b.rechteck(x - 3 + (3 * k) % 7, y - 5 - (k > 2), 2, 2, KUGELN[4 - k])
    else:
        b.rechteck(x - 5, y - 5, 11, 1, (230, 160, 90))


def extra(bild, f, leer):
    fertig = HAENGT + 9 * 5
    n = max(0, min(5, (f - HAENGT - 8) // 9 + 1)) if f >= HAENGT + 8 else 0
    fort = max(0, min(5, (f - HAENGT) // 9 + 1)) if f >= HAENGT else 0
    # die Tanne – hinter dem Schneemann
    if f < FLIEHT:
        angst = f > SIEHT
        tanne(bild, 30 + (zittern(f) if angst else 0), 13, f, blick="links" if angst else "auf")
        if angst:
            ausruf(bild, 37, 1)
            tropfen(bild, f, 35, 5)
    elif f < VOR:
        x = 30 + (SX + 1 - 30) * weich(f, FLIEHT, WEG)
        if f >= LUGT:                                   # sie lugt hervor
            x = SX + 1 - 7 * weich(f, LUGT, LUGT + 8)
        tanne(bild, x + (zittern(f) if WEG < f < SETZT else 0), 13 - (1 if FLIEHT < f < WEG and (f // 3) % 2 else 0), f,
              blick="links" if f >= LUGT else "auf", geht=f < WEG)
    if f < VOR or f > DA:
        mal(bild, SX, 13, SCHNEEMANN, SMF)
    if f >= VOR:
        if f < DA:
            x = 42 - 11 * weich(f, VOR, DA)
            mal(bild, SX, 13, SCHNEEMANN, SMF)
            tanne(bild, x, 13, f, blick="links", geht=True, rot=True)
        else:
            froh = f > fertig
            tanne(bild, 31, 13 - (huepft(f, 2, 9) if froh else 0), f, rot=f < fertig, n=n)
    # der Wichtel mit der Kiste
    kx = -10 + 26 * weich(f, KOMMT, WEG + 4)
    offen = f >= AUF
    if f < SETZT:
        such = f >= SUCHT
        links = such and ((f - SUCHT) // 9) % 2 == 1
        wx = kx - 9 if not such else 6 + 3 * math.sin((f - SUCHT) * 0.2)
        z = list(WICHTEL)
        if not such:
            z[6] = "ggwwgg"
            z[7] = ".ggggh"
        if f < WEG and (f // 4) % 2:
            z[-1] = "d..d.."
        kiste(bild, kx, 13, False, f)
        mal(bild, wx, 13, z, WICHTELF, links)
        if such:
            frage(bild, 15, 2)
    elif f < DA + 2:
        kiste(bild, kx, 13, offen, f, 5)
        wichtelsitzt(bild, 6, 13, f)
        if f < AUF:
            bild.setze(9, 11 + (f // 5) % 3, (150, 215, 255))
    else:
        kiste(bild, kx, 13, True, f, 5 - fort)
        froh = f > fertig
        z = list(WICHTEL)
        if froh or (f - HAENGT) % 9 < 4 and f < fertig and f >= HAENGT:
            z[5], z[6] = "hwwwwh", "gggggg"
            z[7] = ".gggg."
        if froh and (f // 9) % 2:
            z[3] = ".hhhh."
        mal(bild, 7, 13 - (huepft(f + 4, 2, 9) if froh else 0), z, WICHTELF)
        for k in range(5):
            u = f - HAENGT - 9 * k
            if 0 <= u < 9:
                x, y = bogen(u / 8, 15, 8, 30 + PLAETZE[k][0], 13 + PLAETZE[k][1], 4)
                bild.rechteck(round(x), round(y), 2, 2, KUGELN[k])
        if froh:
            herz(bild, 19, 1 + (f // 10) % 2)
            if (f // 8) % 2:
                for dx, dy in ((-7, -6), (7, -4), (6, -10)):
                    bild.setze(31 + dx, 13 + dy, (255, 250, 200))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)
