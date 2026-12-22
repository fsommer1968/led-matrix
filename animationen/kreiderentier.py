"""Das Kind malt mit Kreide ein Rentier an die Tafel, doch weil es ein Bein vergisst, kippt das Rentier um. Schnell malt es das vierte Bein dazu und eine rote Nase, da galoppiert das Kreiderentier los und springt aus der Tafel heraus."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import kind
from _raffen import gerafft

NAME = "kreiderentier"
TITEL = "Das Kreiderentier"
MODELL = "Opus 5.6"

TAFEL, HOLZ = (10, 74, 62), (240, 180, 90)
KREIDE, NASE = (240, 250, 255), (255, 50, 70)
# das Rentier als Strichzeichnung, Blick nach rechts; g = Geweih, x = das vergessene Bein, n = Nase
STEHT = ["..........w.w.w", "..........www.w", "...........wwww", "...........wkwwn", "w..........wwww", ".wwwwwwwwwwww..", ".ww.......ww...", ".wwwwwwwwwww...", ".w.w.....x.w...", ".w.w.....x.w...", ".w.w.....x.w..."]
LAUF = ["..........w.w.w", "..........www.w", "...........wwww", "w..........wkwwn", ".w.........wwww", ".wwwwwwwwwwww..", ".ww.......ww...", ".wwwwwwwwwww...", "w.w.......w.ww.", "w..w.....w....w"]
LAUF2 = ["..........w.w.w", "..........www.w", "...........wwww", "w..........wkwwn", ".w.........wwww", ".wwwwwwwwwwww..", ".ww.......ww...", ".wwwwwwwwwww...", "..ww.....ww....", "..w.w...w.w...."]
LIEGT = ["w..............", ".wwww..........", ".ww.wwww.......", ".wwww..www.....", ".w.wwwww.wwwww.", ".w.w...www.wkww", ".w.w.....w.wwww", "...........www."]
TX, TB = 14, 32                                         # linke Kante und Breite der Tafel
RX = 32                                                 # Mitte des Rentiers auf der Tafel
MALT, FERTIG, KIPPT, LIEGT_T, HILFT, AUFSTEHT, NASE_T, LOS, RAUS, DA, ENDE = 14, 82, 90, 100, 118, 136, 146, 166, 190, 204, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (54, 60, 150))
        b.rechteck(0, 14, 64, 1, (170, 98, 50))
        b.rechteck(0, 15, 64, 1, (104, 56, 28))
        b.rechteck(TX - 1, 0, TB + 2, 14, HOLZ)
        b.rechteck(TX, 1, TB, 12, TAFEL)


def _striche():
    """Reihenfolge, in der die Kreide die Punkte setzt: Rücken, Kopf, Geweih, Bauch, Beine."""
    p = [(x, y) for y, z in enumerate(STEHT) for x, c in enumerate(z) if c in "wk"]
    def rang(q):
        x, y = q
        if y in (4, 5, 6, 7) and x < 12:
            return (0 if y < 6 else 3, x if y < 6 else -x)
        if y >= 8:
            return (4, x * 20 + y)
        return (1 if y > 1 else 2, x + (5 - y) * 3)
    return sorted(p, key=rang)


STRICHE = _striche()


def rentier(bild, x, unten, zeilen, farbe=KREIDE, nase=False, bein=False, grenze=None):
    """grenze = (linke, rechte Spalte), außerhalb wird nicht gezeichnet."""
    oben = round(unten) - len(zeilen) + 1
    breit = 15
    for y, z in enumerate(zeilen):
        for k, c in enumerate(z):
            px = round(x - breit / 2) + k
            if grenze and not grenze[0] <= px <= grenze[1]:
                continue
            if c == "w" or c == "x" and bein:
                bild.setze(px, oben + y, farbe)
            elif c == "k":
                bild.setze(px, oben + y, (20, 30, 60))
            elif c == "n" and nase:
                bild.rechteck(px, oben + y, 1, 1, NASE)
    if nase and zeilen is not LIEGT:
        ny = next(i for i, z in enumerate(zeilen) if "n" in z)
        for dx, dy in ((14, 0), (15, 0), (14, 1), (15, 1)):
            px = round(x - breit / 2) + dx
            if not grenze or grenze[0] <= px <= grenze[1]:
                bild.setze(px, oben + ny + dy, NASE)


def extra(bild, f, leer):
    kx, ky = 7, 13
    stift = None
    x0 = round(RX - 7.5)
    if f < FERTIG:                                      # Punkt für Punkt wächst das Bild
        n = int(len(STRICHE) * min(1, max(0, (f - MALT) / (FERTIG - 4 - MALT))))
        for x, y in STRICHE[:n]:
            bild.setze(x0 + x, 2 + y, (20, 30, 60) if STEHT[y][x] == "k" else KREIDE)
        if MALT <= f < FERTIG - 4 and n:
            x, y = STRICHE[min(n, len(STRICHE) - 1)]
            stift = (x0 + x, 2 + y)
            kx = 7 + 15 * weich(f, MALT, FERTIG - 10)
        elif f >= FERTIG - 4:
            kx = 22 - 14 * weich(f, FERTIG - 4, KIPPT + 4)
    elif f < LIEGT_T:                                   # es wackelt auf drei Beinen und kippt
        kx = 22 - 14 * weich(f, FERTIG - 4, KIPPT + 4)
        if f < KIPPT + 4:
            rentier(bild, RX + (1 if (f // 3) % 2 else -1) * (f > KIPPT - 6), 12, STEHT)
        else:
            rentier(bild, RX, 12, LIEGT)
    elif f < AUFSTEHT:
        rentier(bild, RX, 12, LIEGT)
        kx = 8 + 11 * weich(f, LIEGT_T + 6, HILFT)
        if f >= HILFT:
            h = min(3, 1 + (f - HILFT) // 5)
            bild.rechteck(x0 + 7, 10, 1, h, KREIDE)
            bild.rechteck(x0 + 8, 10, 1, h, KREIDE)
            stift = (x0 + 7, 9 + h)
    elif f < LOS:                                       # steht auf vier Beinen, bekommt die Nase
        kx = 19 - 11 * weich(f, NASE_T + 10, LOS - 2)
        rentier(bild, RX, 12 - (huepft(f, 1, 5) if f < AUFSTEHT + 10 or f > NASE_T + 8 else 0), STEHT, nase=f >= NASE_T + 4, bein=True)
        if AUFSTEHT + 6 <= f < NASE_T + 6:
            stift = (x0 + 13, 6)
    else:
        kx = 8 + 30 * weich(f, DA - 6, DA + 14)
        if f < RAUS:                                    # Galopp: links hinaus und von links wieder herein
            p = (f - LOS) / (RAUS - LOS)
            x = RX - 4 + 6 * math.sin(math.pi * 2 * p) + 8 * p
            rentier(bild, x, 12 - huepft(f, 2, 6), LAUF if (f // 3) % 2 else LAUF2, nase=True, bein=True, grenze=(TX, TX + TB - 1))
        else:                                           # Satz über den Rahmen
            q = weich(f, RAUS, DA)
            x = RX + 4 + (54 - RX - 4) * q
            y = 12 - 3 * math.sin(math.pi * q) + q
            froh = huepft(f, 1, 7) if f > DA + 14 else 0
            z = STEHT if f >= DA else LAUF
            rentier(bild, x, y - froh, z, farbe=(255, 255, 255), nase=True, bein=True)
            if RAUS + 4 <= f < DA + 10:                 # Kreidestaub
                for k in range(6):
                    u = (f + 5 * k) % 14
                    bild.setze(46 + 3 * k % 11 - u * 0.3, 5 + k % 4 * 2 + u * 0.4, (200, 215, 235))
    lauf = f in range(MALT, FERTIG + 14) and (f // 6) % 2 or DA - 6 < f < DA + 14
    hopp = huepft(f, 2, 6) if RAUS - 14 <= f < DA - 6 or f > DA + 16 else 0
    kind(bild, kx, ky - hopp, f, links=False, geht=lauf, froh=f > DA + 14)
    if stift:                                           # Arm und Kreide
        sx, sy = stift
        ax, ay = round(kx) + 3, 11
        n = max(abs(sx - ax), abs(sy - ay), 1)
        if sx > ax:
            for k in range(0, n):
                qx, qy = ax + (sx - ax) * k / n, ay + (sy - ay) * k / n
                bild.setze(qx, qy, (50, 130, 245) if k < n * 0.7 else (245, 200, 165))
        bild.setze(sx, sy, (255, 240, 120))


bilder = gerafft(szene("kammer", [], [eff("ausruf", KIPPT + 4, 14, 7, 0), eff("ausruf", RAUS, 12, 7, 0), eff("herz", DA + 18, 24, 41, 3)], ende=ENDE, hinten=hinten, extra=extra), 236)
