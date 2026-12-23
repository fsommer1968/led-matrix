"""Hinter der Entenmutter schwimmen drei gelbe Küken und ein graues, das niemand dabeihaben will, traurig bleibt es zurück und wird ganz zugeschneit. Da bricht aus dem Schneehaufen ein großer weißer Schwan hervor, und als die Küken vor Kälte zittern, hebt er seine Flügel, und alle schlüpfen darunter."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import platzer, zu

NAME = "graues_entlein"
TITEL = "Das graue Entlein"
MODELL = "Opus 5.6"

HIMMEL, SEE, SEE_H, SCHNEE = (70, 128, 220), (20, 60, 170), (70, 130, 230), (246, 250, 255)
ENTE = [".....www..", "....wwwkw.", "....wwwwoo", "w...www...", "wwwwwwww..", "wwwwwwwww.", ".wwwwwww.."]
EF = {"w": (214, 150, 96), "k": (24, 14, 40), "o": (255, 200, 50)}
KUEKEN = ["..yy..", "..yky.", "..yyoo", "yyyyy.", ".yyyy."]
GELB = {"y": (255, 220, 60), "k": (24, 14, 40), "o": (255, 120, 40)}
GRAU = {"y": (150, 156, 190), "k": (24, 14, 40), "o": (90, 96, 130)}
# Schwan, schaut nach links; einmal ruhig, einmal mit erhobenen Flügeln
SCHWAN = ["...www.............", "..wkwww............", "oowwwww............", ".o...ww............", "....www............", "....ww.....wwwwww..", "...www..wwwwwwwwwww", "...wwwwwwwwssswwww.", "...wwwwwwwwwwsssw..", "....wwwwwwwwwwwww..", ".....wwwwwwwwwww..."]
FLUEGEL = ["...www..........ww.", "..wkwww.......wwww.", "oowwwww.....wwwwww.", ".o...ww...wwwwssww.", "....www..wwwsswwww.", "....ww..wwwwwwsww..", "...www.wwwwwsswww..", "...wwwwwwwwwwwww...", "...wwwwwwwwwwwwww..", "....wwwwwwwwwwwww..", ".....wwwwwwwwwww..."]
SF = {"w": (255, 255, 255), "s": (186, 204, 246), "k": (24, 14, 40), "o": (255, 120, 40)}
DREHT, FORT, SCHNEIT, ZU, WACKELT, BRICHT, KOMMEN, HEBT, DRUNTER, ENDE = 34, 50, 76, 122, 130, 142, 158, 184, 212, 254
WASSER, GX = 12, 15                                     # Wasserlinie, Platz des grauen Entleins


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 10, 64, 2, (200, 218, 250))       # verschneites Ufer
        b.rechteck(0, 12, 64, 4, SEE)
        for x in (6, 26, 47):
            b.rechteck(x, 14, 6, 1, SEE_H)


def schwimmt(f, versatz=0):
    return round(0.5 + 0.5 * math.sin(f * 0.18 + versatz))


def kueken(b, x, y, f, farben, links=False, versatz=0, zittert=False):
    z = list(KUEKEN)
    if zu(f, 46, 8 + versatz):
        z[1] = z[1].replace("k", "y")
    if zittert:
        x += (f // 2 + versatz) % 2
    mal(b, x, y, z, farben, links)


def extra(bild, f, leer):
    # Mutter und gelbe Küken
    if f < KOMMEN:
        u = 0.62 * max(0, f - FORT)
        if u < 40:
            mal(bild, 54 + u, WASSER + schwimmt(f), ENTE, EF)
            for k in range(3):
                kueken(bild, 43 - 8 * k + u, WASSER + schwimmt(f, k + 1), f, GELB, links=DREHT - 10 <= f < FORT, versatz=7 * k)
        if DREHT - 10 <= f < FORT:                      # sie schnattern es fort
            for k in range(3):
                if (f // 4 + k) % 3 == 0:
                    bild.rechteck(21, 5 + k, 2, 1, (255, 240, 120))
    # das graue Entlein
    if f < ZU:
        x = 18 - 3 * weich(f, DREHT - 6, DREHT + 4)
        kueken(bild, x, WASSER + schwimmt(f, 4) * (f < SCHNEIT), f, GRAU, zittert=f >= SCHNEIT)
        if DREHT + 6 <= f < ZU - 10:
            t = (f - DREHT) % 16
            if t < 12:
                bild.setze(x + 2, 10 + t // 4, (190, 235, 255))
    if SCHNEIT <= f < BRICHT:                           # Schnee fällt und deckt es zu
        if f < ZU + 4:
            for k in range(9):
                bild.setze((k * 7 + 3 + (f // 8 + k) % 2) % 64 if k > 2 else GX - 5 + 5 * k, (f * 0.5 + k * 5.3) % 12, SCHNEE)
        p = weich(f, SCHNEIT + 6, ZU)
        wackel = (f // 2) % 2 if f >= WACKELT else 0
        h = round(8 * p)
        for q in range(h):
            breit = round(2 + 6 * math.sqrt(max(0, 1 - (q / max(1, h)) ** 2)))
            bild.rechteck(GX - breit + wackel, WASSER - q, 2 * breit, 1, SCHNEE)
    # der Schwan
    if f >= BRICHT:
        if f < BRICHT + 11:                             # der Schnee fliegt auseinander
            platzer(bild, f, BRICHT, GX + 2, 8, SCHNEE, 11, 16)
            platzer(bild, f, BRICHT + 2, GX + 2, 6, SCHNEE, 8, 14)
        hoch = HEBT <= f < DRUNTER
        x = 12 + 4 * weich(f, BRICHT, BRICHT + 10)
        y = WASSER + schwimmt(f, 2)
        z = list(FLUEGEL if hoch or f < BRICHT + 12 and (f // 4) % 2 else SCHWAN)
        if zu(f, 50, 20) or f >= DRUNTER + 14 and (f // 14) % 2:
            z[1] = z[1].replace("k", "w")
        # die Küken kommen zitternd zurück und schlüpfen unter die Flügel
        if f >= KOMMEN:
            for k in range(3):
                x0 = 70 + 8 * k - (70 - 37) * weich(f, KOMMEN, HEBT)
                x1 = 15 + 5 * k
                p = weich(f, HEBT + 4 + 5 * k, DRUNTER - 6 + 3 * k)
                kx = x0 + (x1 - x0) * p
                if p < 1:
                    kueken(bild, kx, WASSER + schwimmt(f, k + 1), f, GELB, links=True, versatz=7 * k, zittert=p == 0)
            if KOMMEN + 6 <= f < HEBT:
                ausruf(bild, 32, 2)
        mal(bild, x, y, z, SF, True)
        if f >= DRUNTER + 2:                            # drei Köpfchen schauen aus dem Gefieder
            for k in range(3):
                hx, hy = round(x) - 6 + 5 * k, y - 4 + (1 if k == 2 else 0)
                bild.rechteck(hx, hy, 3, 3, GELB["y"])
                if (f // 6 + 3 * k) % 9:
                    bild.setze(hx + 2, hy + 1, GELB["k"])
                bild.setze(hx + 3, hy + 2, GELB["o"])
            herzen(bild, f, DRUNTER + 8, ((34, 6),))
    # die Wasserlinie verdeckt die Unterseiten
    bild.rechteck(0, 13, 64, 1, SEE)
    for x in (2, 20, 38, 55):
        bild.rechteck((x + f // 12) % 64, 13, 3, 1, SEE_H)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
