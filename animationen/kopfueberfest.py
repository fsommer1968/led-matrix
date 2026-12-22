"""Die Häuser hängen von oben herunter, und die Raketen fallen nach unten, nur die Fledermaus sitzt ganz normal da. Da dreht sich das ganze Bild, und man sieht: Sie ist es, die kopfüber am Ast hängt."""
import math

from basis import Bild
from szene import eff, szene
from _buehne import rakete, weich

NAME = "kopfueberfest"
TITEL = "Kopfüber ins neue Jahr"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, AST = (16, 22, 84), (228, 236, 252), (130, 146, 205), (150, 90, 50)
HAUS = [(200, 60, 50), (60, 130, 190)]
LICHT = (255, 215, 90)
F = {"p": (165, 100, 235), "d": (110, 60, 180), "f": (225, 190, 255), "w": (255, 255, 255), "k": (12, 10, 30), "r": (255, 90, 140), "o": (255, 170, 60)}
# die Fledermaus aufrecht, also so, wie sie sich selbst sieht
MAUS = ["....p.....p....", "....pp...pp....", "....ppppppp....", "d...pwwpwwp...d", "dd..pwkpwkp..dd", "dddd.ppppp.dddd", "ddddprwrwrpdddd", "ddddppfffppdddd", "d.dd.pfffp.dd.d", ".....o...o....."]
MX = 24
RAKETEN = [(4, 17, 5, (255, 80, 90)), (20, 46, 5, (90, 230, 120)), (40, 17, 4, (255, 210, 60)), (56, 46, 4, (90, 200, 255)),
           (76, 17, 5, (255, 120, 220)), (152, 46, 5, (255, 210, 60)), (166, 17, 5, (90, 230, 120)), (184, 46, 4, (255, 90, 90)), (200, 17, 4, (120, 200, 255))]
DREHT, AUFRECHT, ENDE = 100, 146, 246


def aufrechtes_bild(f):
    b = Bild(HIMMEL)
    for x, farbe in ((1, HAUS[0]), (53, HAUS[1])):
        b.rechteck(x, 8, 10, 6, farbe)
        b.rechteck(x - 1, 7, 12, 1, SCHNEE)
        b.rechteck(x + 1, 6, 8, 1, SCHNEE)
        b.rechteck(x + 2, 10, 2, 2, LICHT)
        b.rechteck(x + 6, 10, 2, 2, LICHT)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    b.rechteck(23, 0, 17, 1, AST)
    for t, x, y, farbe in RAKETEN:
        rakete(b, f, t, x, y, farbe, 4, 12)
    z = list(MAUS)
    if f % 46 > 42 or f >= AUFRECHT + 60 and f % 46 > 24:
        z[3], z[4] = "d...ppppppp...d", "dd..pkkpkkp..dd"
    elif (f // 24) % 2:                                 # sie schaut mal links, mal rechts
        z[4] = "dd..pkwpkwp..dd"
    schwingt = round(1.2 * math.sin((f - AUFRECHT) * 0.16)) if f >= AUFRECHT + 10 else 0
    for k, r in enumerate(reversed(z)):                 # Füße oben am Ast, Kopf unten
        b.figur(MX + round(schwingt * k / 9), 1 + k, [r], F)
    return b


def farbe_bei(b, x, y):
    """Auch jenseits des Randes geht die Welt weiter."""
    if y > 15:
        return SCHATTEN
    if y < 0 or not 0 <= x < 64:
        return HIMMEL if y < 14 else SCHNEE if y < 15 else SCHATTEN
    return b.px[y][x]


def hinten(bild, f, leer):
    # nur für Anfang (auf dem Kopf) und Ende (aufrecht)
    unten, oben = (14, 15) if f >= 100 else (1, 0)
    leer.rechteck(0, 0, 64, 16, HIMMEL)
    leer.rechteck(0, unten, 64, 1, SCHNEE)
    leer.rechteck(0, oben, 64, 1, SCHATTEN)


def extra(bild, f, leer):
    b = aufrechtes_bild(f)
    w = math.pi * (1 - weich(f, DREHT, AUFRECHT))
    c, s = math.cos(w), math.sin(w)
    for y in range(16):
        for x in range(64):
            u, v = x - 31.5, y - 7.5
            bild.px[y][x] = farbe_bei(b, round(31.5 + c * u + s * v), round(7.5 - s * u + c * v))


bilder = szene("kammer", [], [eff("herz", 214, 24, 40, 5)], ende=ENDE, hinten=hinten, extra=extra)
