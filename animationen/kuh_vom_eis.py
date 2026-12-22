"""Die Kuh steht mit gespreizten Beinen mitten auf dem glatten Eis und kommt nicht mehr herunter, der Hund schiebt von hinten, der Hase zieht vorn am Seil, doch beide rutschen aus. Da bringt die Maus vier rote Schlittschuhe, die Kuh läuft elegante Kreise und springt sogar, und nun will sie gar nicht mehr vom Eis."""
import math

from szene import szene
from _beiwerk import frage, herz, tropfen
from _buehne import huepft, weich
from _figurinen import hase, zittern
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _truhe import hund

NAME = "kuh_vom_eis"
TITEL = "Die Kuh muss vom Eis"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, SCHNEE, SCHNEE_D = (40, 84, 170), (150, 205, 250), (96, 150, 226), (244, 248, 255), (170, 190, 238)
RUMPF = ["...........h.h.", "...........www.", "w.........wwkww", "wwwkkwwwwwwwppp", "wwkkkkwwkkwwppp", "wwwkkwwwkkww...", ".wwwwwwwwwww..."]
STEHT = [".ww......ww....", ".ww......ww...."]
SPREIZT = ["ww.......wwww..", "w...........ww."]
WACKELT = [".ww......www...", "ww.........ww.."]
SITZT = ["wwwwwwwwwwwwwww"]
KUFEN = [".ww......ww....", ".rr......rr....", "ssss....ssss..."]
HEBT = ["ww.......ww....", "rr.......rr....", "........ssss..."]
KF = {"w": (250, 250, 255), "k": (56, 48, 84), "h": (240, 200, 120), "p": (255, 160, 180), "r": (240, 40, 60), "s": (215, 225, 255)}
SCHIEBT, RUTSCHT1, ZIEHT, RUTSCHT2, MAUS, KUFE, LOS, SPRUNG, RUFT, ENDE = 14, 42, 58, 86, 100, 124, 136, 172, 196, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)
        for x0, br in ((0, 9), (55, 9)):                # verschneites Ufer links und rechts
            b.rechteck(x0, 14, br, 1, SCHNEE)
            b.rechteck(x0, 15, br, 1, SCHNEE_D)
        for x in (18, 34, 47):
            b.rechteck(x, 15, 4, 1, EIS)


def kuh(b, x, y, f, beine, links=False, froh=False):
    z = list(RUMPF)
    if froh and (f // 10) % 2 or zu(f, 46, 14):
        z[2] = "w.........wwwww"
    mal(b, x, y, z + beine, KF, links)


def extra(bild, f, leer):
    kx, ky, beine, links, froh = 30, 13, SPREIZT, False, False
    if f < KUFE:
        beine = SPREIZT if (f // 5) % 2 else WACKELT
        if SCHIEBT + 8 <= f < RUTSCHT1:                 # sie rückt und rückt nicht vom Fleck
            kx += zittern(f)
        elif ZIEHT + 8 <= f < RUTSCHT2:
            kx += zittern(f)
        elif RUTSCHT2 <= f < MAUS + 4 or RUTSCHT1 <= f < RUTSCHT1 + 10:
            beine = SITZT
    elif f < LOS:
        beine = KUFEN
        ky -= huepft(f, 1, 6)
    else:                                               # und jetzt läuft sie Schlittschuh
        froh = True
        u = f - LOS
        w = u * 0.085
        kx = 30 + 4 * weich(f, LOS, LOS + 20) + 11 * math.sin(w)
        links = math.cos(w) < 0
        beine = HEBT if (u // 9) % 2 else KUFEN
        if SPRUNG <= f < SPRUNG + 18:                   # Sprung mit Drehung
            ky -= round(4 * math.sin((f - SPRUNG) / 18 * math.pi))
            links = (f // 3) % 2 == 1
            beine = KUFEN
    # Seil und Hase rechts
    if f < ZIEHT - 12:
        hase(bild, 59, 13, f)
    elif f < RUTSCHT2:
        hx = 59 - 7 * weich(f, ZIEHT - 12, ZIEHT)
        zieht = f >= ZIEHT
        hase(bild, hx + (zittern(f) if zieht else 0), 13, f, links=True, geht=True)
        if zieht:
            bild.linie(round(kx) + 6, 9, round(hx) - 3, 10, (255, 210, 90))
            tropfen(bild, f, 56, 5)
    elif f < RUTSCHT2 + 16:                             # Hase liegt auf dem Rücken
        z = ["..w..w......", ".wwww.wwww..", "wwwwwwwkwwpp", "wwwwwwwwpwww", ".wwwwwwwww.."]
        mal(bild, 50, 13, z, {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 15, 40)})
    else:
        hx = 50 + 9 * weich(f, RUTSCHT2 + 16, RUTSCHT2 + 26)
        hase(bild, hx, 13 - (huepft(f, 2, 9) if f > LOS + 10 else 0), f, geht=f < RUTSCHT2 + 26, froh=f > LOS)
    # der Hund links
    if f < RUTSCHT1:
        dx = -8 + 24 * weich(f, 0, SCHIEBT + 6)
        schiebt = f >= SCHIEBT + 8
        hund(bild, dx + (zittern(f) if schiebt else 0), 13, f, geht=True)
        if schiebt:
            tropfen(bild, f, 13, 3, weit=-1)
    elif f < RUTSCHT1 + 16:                             # Bauchplatscher
        z = ["......bb....", ".....bhhh...", "h....bhkhh..", ".h...bhhhhn.", "hhhhhhhhhh..", "hhhhhhhhhhhh"]
        mal(bild, 14 - 3 * weich(f, RUTSCHT1, RUTSCHT1 + 8), 13, z, {"h": (250, 228, 184), "b": (196, 106, 50), "k": (24, 16, 40), "n": (60, 40, 70)})
    else:
        p = weich(f, RUTSCHT1 + 16, RUTSCHT1 + 30)
        if p < 1:
            hund(bild, 11 - 6 * p, 13, f, links=True, geht=True)
        else:
            hund(bild, 5, 13 - (huepft(f, 1, 8) if f > LOS + 10 else 0), f, sitzt=True, froh=f > LOS + 6)
    kuh(bild, kx, ky, f, beine, links, froh)
    if froh and SPRUNG <= f < SPRUNG + 18:
        bild.rechteck(round(kx) - 4, 13, 8, 1, (110, 165, 235))
    # die Maus bringt die Schlittschuhe
    if MAUS <= f < LOS + 12:
        mx = 12 + 7 * weich(f, MAUS, KUFE - 6) if f < KUFE + 4 else 19 - 6 * weich(f, KUFE + 4, LOS + 10)
        maus(bild, mx, 13, f, links=f >= KUFE + 4)
        if f < KUFE:
            for k in range(2):
                bild.rechteck(round(mx) - 2 + 4 * k, 6, 2, 1, KF["r"])
                bild.rechteck(round(mx) - 3 + 4 * k, 7, 3, 1, KF["s"])
    elif f >= LOS + 12:
        maus(bild, 13, 13 - (huepft(f + 4, 1, 8)), f)
    if RUTSCHT2 + 4 <= f < MAUS + 10:
        frage(bild, 30, 0)
    if f > LOS + 16:
        herz(bild, 52, 1 + (f // 10) % 2) if kx < 38 else herz(bild, 17, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
