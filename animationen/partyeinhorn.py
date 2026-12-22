"""Das weiße Pony wäre so gern ein Einhorn, die Maus bindet ihm eine Möhre auf die Stirn, doch die frisst es selber auf. Um Mitternacht setzt sie ihm ihr spitzes Partyhütchen auf, da sprüht ein Regenbogen daraus hervor, und Mähne und Schweif leuchten in allen Farben."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "partyeinhorn"
TITEL = "Das Einhorn mit dem Partyhut"
MODELL = "Opus 5.6"

NACHT = (24, 30, 104)
PONY = ["...........w.w..", "..........mwwww.", ".........mmwkwww", "........mmmwwwpp", "tt......mmwww...", "ttwwwwwwwwwww...", "ttwwwwwwwwwww...", "t.wwwwwwwwwww...", "..www....www....", "..w.w....w.w...."]
TRAB = PONY[:8] + ["..www....www....", ".w..w...w..w...."]
FRISST = ["................", "...........w.w..", "..........mwwww.", ".........mmwkwww", "tt......mmmwwwpp"] + PONY[5:]
PF = {"w": (250, 250, 255), "k": (24, 18, 50), "p": (255, 190, 200), "m": (176, 184, 224), "t": (176, 184, 224)}
REGEN = ((255, 60, 80), (255, 170, 30), (255, 235, 60), (70, 220, 110), (80, 160, 255), (190, 90, 255))
TRAUM, HUT, HUT_P, BOMMEL = (84, 140, 240), (240, 50, 160), (120, 230, 255), (255, 235, 90)
PX = 26                                                 # Mitte des Ponys
TRAEUMT, KOMMT, BINDET, STOLZ, KNABBERT, WEG, TRAURIG, HOPP, SITZT, ZAUBER, ENDE = 12, 46, 66, 80, 92, 112, 118, 140, 154, 164, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for t, x, y, c in ((ZAUBER + 6, 8, 5, 0), (ZAUBER + 34, 12, 4, 4), (ZAUBER + 62, 7, 5, 3)):
        strahlen(bild, f, t, x, y, ((255, 250, 210), REGEN[c]), 5, NACHT, 28)


def extra(bild, f, leer):
    zauber = f >= ZAUBER
    if zauber:                                          # der Regenbogen wächst aus dem Hütchen
        p = weich(f, ZAUBER, ZAUBER + 26)
        for k in range(5):
            for w in range(0, 131):
                if w / 131 > p:
                    break
                a = math.radians(125 - w)
                bild.setze(46 + (17 - k) * math.cos(a), 14.4 - (13.4 - k) * math.sin(a), REGEN[k])
        bild.rechteck(0, 14, 64, 1, (225, 232, 250))
        bild.rechteck(0, 15, 64, 1, (120, 136, 192))
    # das Pony
    knabbert = KNABBERT <= f < WEG
    haengt = TRAURIG <= f < HOPP - 4
    tanzt = zauber and f > ZAUBER + 20
    z = list(FRISST if haengt or knabbert and (f // 5) % 2 else TRAB if tanzt and (f // 5) % 2 else PONY)
    n = 3 if z[0].strip(".") == "" else 2
    if zu(f, 44, 6) or haengt or tanzt and (f // 9) % 2 or knabbert:
        z[n] = z[n].replace("k", "w")
    farben = dict(PF)
    y = 13 - (huepft(f, 1, 10) if tanzt else 1 if STOLZ <= f < KNABBERT and (f // 4) % 2 else 0)
    mal(bild, PX, y, z, farben)
    if zauber:                                          # Mähne und Schweif werden bunt
        x0 = PX - 8
        for r, zeile in enumerate(z):
            for c, zeichen in enumerate(zeile):
                if zeichen in "mt":
                    bild.setze(x0 + c, y - len(z) + 1 + r, REGEN[(r + c + f // 6) % 6])
    kopf = 1 if n == 3 else 0
    # die Traumwolke mit dem Einhorn
    if TRAEUMT <= f < KOMMT:
        q = weich(f, TRAEUMT, TRAEUMT + 6)
        w = round(8 * q)
        bild.rechteck(46 - w, 1, 2 * w + 1, 8, TRAUM)
        bild.rechteck(46 - max(0, w - 1), 0, max(1, 2 * w - 1), 10, TRAUM)
        if q == 1:
            bild.rechteck(35, 5, 2, 1, TRAUM)
            mal(bild, 46, 8, ["........y.", ".......yy.", "...mwwww..", "..nmwkwww.", "..nmwwwwpp", ".onwww....", ".onwwww...", "..owwww..."],
                {**PF, "y": (255, 215, 40), "m": (255, 70, 120), "n": (255, 200, 40), "o": (60, 210, 110)})
    # die Möhre auf der Stirn
    if BINDET <= f < KNABBERT:
        moehre(bild, PX + 6, 3, 4)
    elif knabbert:                                      # die Möhre rutscht ihm ins Maul und wird kürzer
        lang = 4 - 4 * (f - KNABBERT) / (WEG - KNABBERT)
        yy = y - 6 + kopf
        bild.rechteck(PX + 8, yy, max(1, round(lang)), 2, (255, 130, 30))
        bild.rechteck(PX + 8 + max(1, round(lang)), yy - 1, 1, 2, (60, 200, 80))
        if (f // 3) % 2:
            bild.setze(PX + 7 + f % 4, 11 + f % 3, (255, 150, 50))
    # das Hütchen: erst auf der Maus, dann auf der Stirn
    hx, hy = None, None
    if f >= KOMMT:
        mx = 72 - 24 * weich(f, KOMMT, BINDET - 8)
        my = 13 - ((f // 3) % 2 if f < BINDET - 8 else 0)
        if BINDET - 6 <= f < BINDET + 2:                # sie hüpft hoch und bindet die Möhre fest
            my = 13 - round(5 * math.sin(math.pi * (f - BINDET + 6) / 8))
        elif HOPP <= f < SITZT:
            my = 13 - round(6 * math.sin(math.pi * (f - HOPP) / (SITZT - HOPP)))
        elif tanzt or STOLZ - 8 <= f < KNABBERT - 4:
            my = 13 - huepft(f + 3, 2, 8)
        if TRAURIG <= f:
            mx = 48 - 6 * weich(f, TRAURIG, HOPP - 6)
        maus(bild, mx, my, f, links=True, zu_=tanzt and (f // 9) % 2 == 1)
        if f < BINDET - 4:
            moehre(bild, mx - 5, my - 2, 4)
        if f < HOPP + 6:
            hx, hy = mx, my - 5
        elif f < SITZT:
            hx, hy = bogen((f - HOPP - 6) / (SITZT - HOPP - 6), mx, my - 5, PX + 6, 3, 1)
    if f >= SITZT:
        hx, hy = PX + 6, y - 10
    if hx is not None:
        hx, hy = round(hx), round(hy)
        for k, b in enumerate((3, 3, 1)):
            bild.rechteck(hx - b // 2, hy - k, b, 1, HUT if k != 1 else HUT_P)
        bild.setze(hx, hy - 3, BOMMEL)
    if STOLZ - 10 <= f < KNABBERT - 6:
        glanz(bild, f, PX + 9, 2)
    if WEG <= f < WEG + 14:
        ausruf(bild, 46, 2)
    if tanzt:
        herz(bild, 50, 8 - (f // 10) % 2)


def moehre(b, x, y, lang):
    """Möhre, zeigt schräg nach oben wie ein Horn."""
    x, y = round(x), round(y)
    for k in range(lang):
        b.rechteck(x + k // 2, y - k, 2 if k < 2 else 1, 1, (255, 130, 30))
    b.setze(x - 1, y, (60, 200, 80))
    b.setze(x - 1, y - 1, (60, 200, 80))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
