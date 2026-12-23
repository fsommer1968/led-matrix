"""Der kleine Bär steht auf der grünen Wiese und hat sich eine Ladung Schnee bestellt. Der Kipplaster kommt und kippt einen großen weißen Haufen aus, da bewegt er sich, und es sind lauter Pinguine, die legen sich hintereinander auf den Bauch, und der Bär rutscht jubelnd über sie hinweg."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _figurinen import bogen, pinguin, zittern
from _form import mal
from _gestalten import huepft
from _raffen import gerafft
from _sammelkiste import huegel
from _sammelsurium import baerchen
from _spielkiste import BAUCHPINGU, BPF, vieleck
from _stell import zu
from _zutaten import puff

NAME = "pinguinladung"
TITEL = "Eine Ladung Schnee, bitte"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D = (104, 160, 232), (90, 200, 70), (50, 140, 50)
GELB, GELB_D, BLAU, REIFEN = (255, 206, 50), (222, 150, 30), (230, 60, 80), (46, 36, 76)
HALT, KIPPT, AUS, FAEHRT, RUETTELT, AUF, LIEGT, RUTSCHT, UNTEN, ENDE = 42, 48, 78, 88, 108, 122, 152, 172, 204, 254
STEHEN, LIEGEN = (18, 27, 36), (19, 32, 45)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)


def laster(b, x, kipp, voll):
    """Kipplaster mit der Schnauze nach rechts; kipp = Winkel der Mulde, hinten links ist das Gelenk."""
    x = round(x)
    b.rechteck(x - 10, 11, 25, 1, (90, 90, 140))
    # Fahrerhaus
    b.rechteck(x + 8, 5, 6, 6, BLAU)
    b.rechteck(x + 13, 8, 3, 3, BLAU)
    b.rechteck(x + 10, 6, 3, 2, (190, 230, 255))
    b.rechteck(x + 15, 9, 1, 1, (255, 250, 190))
    # Mulde
    gx, gy, c, s = x - 10, 10, math.cos(kipp), math.sin(kipp)

    def p(u, v):
        return gx + u * c + v * s * -1, gy - u * s - v * c
    if voll > 0.05:                                     # die Ladung schaut oben heraus
        for k in range(5):
            u = 3 + 2.6 * k
            px, py = p(u, 4)
            scheibe(b, px, py, 1.4 * voll + 0.3, (255, 255, 255))
    vieleck(b, [p(0, 0), p(16, 0), p(17, 4.4), p(-1, 4.4)], GELB)
    for u in (4, 8, 12):
        for v in range(1, 4):
            b.setze(*p(u, v), GELB_D)
    for r in (-6, -1, 11):
        scheibe(b, x + r, 12, 1.4, REIFEN)
        b.setze(x + r, 12, (200, 200, 230))


def bauchpingu(b, x, f, froh):
    z = list(BAUCHPINGU)
    if zu(f, 50, 20 + x % 7) or froh:
        z[1] = z[1].replace("w", "k", 1)
    mal(b, x, 13, z, BPF)


def extra(bild, f, leer):
    # der Laster kommt rückwärts, kippt und fährt davon
    x = 84 - 38 * weich(f, 8, HALT) + 40 * weich(f, FAEHRT, FAEHRT + 26)
    kipp = 0.62 * (weich(f, KIPPT, KIPPT + 14) - weich(f, FAEHRT - 8, FAEHRT + 4))
    raus = weich(f, KIPPT + 10, AUS)
    if f < RUETTELT + 8:
        ruck = zittern(f) if KIPPT + 8 <= f < AUS else 0
        laster(bild, x + ruck, kipp, 1 - raus if f < AUS else 0)
    if 8 < f < HALT and (f // 4) % 2:                   # Rückfahrlicht blinkt
        bild.rechteck(round(x) - 11, 9, 1, 2, (255, 70, 60))
    # der weiße Haufen
    if KIPPT + 10 <= f < AUF:
        w = zittern(f) if RUETTELT <= f else 0
        huegel(bild, 27 - 13 * raus + w, 28 + 13 * raus + w, 8.4 * raus, (255, 255, 255), (214, 228, 255), 13)
        if KIPPT + 10 <= f < AUS:
            for k in range(6):                          # es rutscht nach
                q = ((f + 5 * k) % 12) / 12
                bild.rechteck(round(34 - 5 * q), round(6 + 5 * q) + k % 2, 2, 2, (255, 255, 255))
        if RUETTELT + 6 <= f and (f // 5) % 3:          # Augen im Schnee
            for ex, ey in ((19, 9), (26, 8), (34, 9)):
                bild.setze(ex + w, ey, (30, 24, 70))
                bild.setze(ex + 2 + w, ey, (30, 24, 70))
    # die Pinguine
    if AUF <= f < LIEGT:
        p = weich(f, LIEGT - 14, LIEGT - 2)
        for k in range(3):
            pinguin(bild, STEHEN[k] + (LIEGEN[k] - STEHEN[k]) * p + 0.5, 13 - (huepft(f + 4 * k, 2, 11) if f < LIEGT - 16 else 0), f, geht=0 < p < 1, versatz=6 * k)
    elif f >= LIEGT:
        for k in range(3):
            bauchpingu(bild, LIEGEN[k], f, RUTSCHT < f < UNTEN and (f // 8 + k) % 2)
    if AUF <= f < AUF + 12:
        for sx in (18, 27, 36):
            puff(bild, sx, 9, f - AUF, 12, (255, 255, 255), 6)
    # der kleine Bär
    if f < RUTSCHT - 10:
        bx, by = 6, 13
        if AUF <= f < AUF + 14:
            by -= huepft(f, 2, 14)
    elif f < RUTSCHT:
        bx, by = bogen((f - RUTSCHT + 10) / 10, 6, 13, 16, 8, 3)
    elif f < UNTEN:
        p = (f - RUTSCHT) / (UNTEN - RUTSCHT)
        bx, by = 16 + 34 * p ** 1.3, 8
        if f > UNTEN - 6:
            q = (f - UNTEN + 6) / 6
            bx, by = bogen(q, 46.5, 8, 58, 13, 1)
    else:
        bx, by = 58, 13 - huepft(f, 2, 12)
    baerchen(bild, bx, by, f, froh=f >= RUTSCHT)
    if RUTSCHT + 4 <= f < UNTEN - 6:                    # Fahrtwind
        for k in range(3):
            bild.rechteck(round(bx) - 8 - (f + 2 * k) % 4 - k, 3 + 2 * k, 2, 1, (255, 255, 255))
    if RUETTELT + 2 <= f < AUF:
        ausruf(bild, 6, 0)
    if f >= UNTEN + 8:
        herz(bild, 32, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
