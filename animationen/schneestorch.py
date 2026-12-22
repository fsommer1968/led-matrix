"""Schneemann und Schneefrau warten Arm in Arm im Garten, da kommt der Storch mit einem Bündel im Schnabel geflogen. Er legt es vor ihnen in den Schnee, es wackelt, und heraus schaut ein winziger Schneemann."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import mal, oval
from _raffen import gerafft
from _stell import zu

NAME = "schneestorch"
TITEL = "Der Schneestorch"
MODELL = "Opus 5.6"

HIMMEL = (52, 84, 186)
MANN, AUGE, MOEHRE, ZWEIG = (252, 252, 255), (24, 20, 44), (255, 140, 40), (160, 100, 60)
HUT, SCHAL, TUCH, SCHLEIFE = (150, 90, 230), (240, 50, 70), (255, 120, 180), (90, 200, 255)
WEISS_, SCHWARZ_, SCHNABEL = (250, 250, 255), (30, 28, 56), (255, 70, 40)
WINDEL, WINDEL_D = (150, 220, 255), (90, 170, 240)
FLUG = {"w": WEISS_, "k": SCHWARZ_, "s": SCHNABEL, "e": AUGE}
AUF = ["...........kkkkk......", "..........kkwww.......", ".....ww...kwww........", "....wewwwwwwwwww......", "sssswwwwwwwwwwwwwkk...", ".......wwwwwwwwwkk....", "................ssssss"]
AB = [".....ww...............", "....wewww.wwwww.......", "sssswwwwwwwwwwwwwkk...", ".......wwwwwwwwwkk....", "..........wwww..ssssss", "...........kwww.......", "...........kkkk......."]
STEHT = ["...ww.........", "..weww........", "ssswww........", "....ww........", ".....www......", ".....wwwwwww..", ".....wwwwwwwkk", "......wwwwwkk.", "........s.s...", "........s.s...", "........s.s...", ".......ss.ss.."]
PICKT = ["..............", "..............", "..............", ".....wwwwww...", "...wwwwwwwwww.", "..wewwwwwwwwkk", "..swww.wwwkk..", ".ss.....s.s...", "ss......s.s...", "........s.s...", "........s.s...", ".......ss.ss.."]
BX = 34                                                 # hier landet das Bündel
KOMMT, LANDET, LEGT, TRITT, WACKELT, RAUS, ENDE = 34, 92, 106, 120, 138, 162, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        b.rechteck(24, 2, 9, 1, (150, 176, 236))        # ein Wölkchen
        b.rechteck(26, 1, 5, 1, (150, 176, 236))


def paar(bild, f):
    froh = f >= RAUS + 8
    staunt = LANDET <= f < RAUS + 8
    for n, x in enumerate((6, 17)):
        hoch = huepft(f + 6 * n, 2, 9) if froh else 0
        y = 13 - hoch
        oval(bild, x, y - 3.4, 4.2, 3.4, MANN)
        oval(bild, x, y - 8, 2.6, 2.2, MANN)
        if n == 0:                                      # er trägt Hut und Schal
            bild.rechteck(x - 3, y - 10, 7, 1, HUT)
            bild.rechteck(x - 2, y - 12, 5, 2, HUT)
            bild.rechteck(x - 2, y - 6, 5, 1, SCHAL)
        else:                                           # sie trägt ein Kopftuch mit Schleife
            bild.rechteck(x - 2, y - 11, 5, 2, TUCH)
            bild.rechteck(x - 3, y - 9, 1, 3, TUCH)
            bild.rechteck(x - 2, y - 6, 4, 1, TUCH)
            bild.setze(x, y - 3, SCHLEIFE)
            bild.setze(x, y - 1, SCHLEIFE)
        for s in (0, 2):
            if zu(f, 58, 12 + 20 * n) or froh and (f // 10) % 2:
                continue
            bild.setze(x + s, y - (9 if staunt else 8), AUGE)
        bild.rechteck(x + 2, y - 7, 2, 1, MOEHRE)
    if not froh:                                        # Arm in Arm
        bild.rechteck(10, 9, 4, 1, ZWEIG)
    # der äußere Arm der Frau zeigt zum Storch
    y = 9 - (huepft(f + 6, 2, 9) if froh else 0)
    for k in range(3):
        bild.setze(21 + k, y - (k if f >= KOMMT + 20 else -k // 2), ZWEIG)


def buendel(bild, x, y, wackel=0):
    """Windel mit Knoten; y = Zeile unten."""
    x, y = round(x) + wackel, round(y)
    oval(bild, x, y - 2, 3, 2, WINDEL)
    bild.rechteck(x - 2, y, 5, 1, WINDEL_D)
    bild.rechteck(x - 1, y - 5, 1, 1, WINDEL_D)
    bild.rechteck(x + 1, y - 5, 1, 1, WINDEL_D)
    bild.setze(x, y - 4, WINDEL_D)


def baby(bild, f, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 2, 5, 3, MANN)
    bild.rechteck(x - 1, y - 5, 3, 3, MANN)
    bild.rechteck(x - 1, y - 6, 3, 1, SCHAL)            # Mützchen
    bild.setze(x, y - 7, WEISS_)
    if not zu(f, 40):
        bild.setze(x - 1, y - 4, AUGE)
        bild.setze(x + 1, y - 4, AUGE)
    bild.setze(x, y - 3, MOEHRE)
    if (f // 6) % 2:                                    # winkt
        bild.setze(x + 3, y - 3, ZWEIG)
        bild.setze(x - 3, y - 3, ZWEIG)
    else:
        bild.setze(x + 3, y - 2, ZWEIG)
        bild.setze(x - 3, y - 2, ZWEIG)


def extra(bild, f, leer):
    paar(bild, f)
    # der Storch
    if KOMMT <= f < LANDET:
        p = (f - KOMMT) / (LANDET - KOMMT)
        q = weich(p, 0, 1)
        x, y = 82 - 34 * q, 7 + 3 * q + 1.2 * math.sin(f * 0.25)
        z = AUF if (f // 6) % 2 else AB
        # der Kopf bleibt auf gleicher Höhe, nur die Flügel schlagen
        oben = round(y) - (4 if z is AUF else 2)
        bild.figur(round(x) - 11, oben, z, FLUG)
        buendel(bild, round(x) - 11, round(y) + 5)
    elif LANDET <= f < TRITT:
        pickt = LEGT <= f
        mal(bild, 45, 13, PICKT if pickt else STEHT, FLUG)
        if not pickt:
            buendel(bild, 38, 8 + 0)
    elif f >= TRITT:
        x = 45 + 9 * weich(f, TRITT, TRITT + 14)
        geht = TRITT <= f < TRITT + 14
        klappert = f >= RAUS and (f // 4) % 2 and (f // 30) % 2
        mal(bild, x, 13 - ((f // 4) % 2 if geht else 0), STEHT, FLUG)
        if klappert:                                    # klappert mit dem Schnabel
            bild.rechteck(round(x) - 7, 5, 3, 1, SCHNABEL)
    # das Bündel und das Kind darin
    if LEGT <= f < RAUS:
        p = weich(f, LEGT, LEGT + 8)
        buendel(bild, 38 + (BX - 38) * p, 8 + 5 * p, ((f // 2) % 3) - 1 if f >= WACKELT and (f // 10) % 2 == 0 else 0)
    elif f >= RAUS:
        p = weich(f, RAUS, RAUS + 8)
        hoch = huepft(f, 2, 8) if f >= RAUS + 12 else 0
        baby(bild, f, BX, 14 - round(2 * p) - hoch + 1 - 1)
        bild.rechteck(BX - 4, 12, 9, 2, WINDEL)         # die Windel liegt offen
        bild.rechteck(BX - 5, 13, 11, 1, WINDEL_D)


bilder = gerafft(szene("kammer", [], [eff("ausruf", KOMMT + 26, 14, 24, 1), eff("frage", WACKELT, 16, 26, 2), eff("herz", RAUS + 14, 24, 25, 3), eff("herz", RAUS + 40, 24, 42, 3)], ende=ENDE, hinten=hinten, extra=extra), 244)
