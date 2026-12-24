"""Die drei Könige gehen dem Stern nach, da wird er auf einmal rot, und alle drei bleiben erschrocken stehen. Vor ihnen watschelt eine Entenmutter mit ihren Küken über den Weg, ganz gemütlich, eines nach dem anderen. Als auch das letzte drüben ist, wird der Stern grün, und die Könige gehen weiter zum Stall."""
from szene import szene
from _form import mal
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import grosser_stern, herzchen
from _stell import zu
from _tiere import KOENIGF
from _truhe import Ausschnitt

NAME = "sternampel"
TITEL = "Der Stern zeigt Rot"
MODELL = "Opus 5.6"

HIMMEL, FELD, PFAD, STREIF = (12, 18, 70), (92, 112, 188), (46, 54, 118), (132, 148, 214)
STERNE = ((4, 2), (17, 1), (60, 1))
ENTE = ["..www...", "oowkw...", "..www..w", ".wwwwwww", ".wwwwww.", "..o..o.."]
KUEK = [".yyy.", "oyky.", ".yyyy", ".o.o."]
EF = {"w": (255, 255, 255), "k": (24, 14, 40), "o": (255, 140, 40), "y": (255, 222, 60)}
STALL = ["...ddd...", "..ddddd..", ".ddddddd.", "ddddddddd", ".hllllhh.", ".hllllhh."]
SF = {"d": (220, 130, 74), "h": (150, 84, 70), "l": (255, 220, 110)}
GELB, ROT, GRUEN = (255, 214, 60), (255, 40, 50), (60, 230, 90)
WEG_Y = 12                                              # Füße der Könige
XE = 37                                                 # hier geht die Entenfamilie hinüber
ROT_AB, LOS, TAKT, GRUEN_AB, GEHT, DA, ENDE = 48, 56, 29, 188, 194, 242, 276


def feld(b):
    b.rechteck(0, 0, 64, 8, HIMMEL)
    b.rechteck(0, 8, 64, 8, FELD)
    b.rechteck(0, 10, 64, 4, PFAD)
    for x in range(XE - 4, XE + 6, 3):                  # ein Zebrastreifen
        b.rechteck(x, 10, 2, 4, STREIF)


def hinten(bild, f, leer):
    feld(leer)
    feld(bild)
    for b in (bild, leer):
        for x, y in STERNE:
            b.setze(x, y, (180, 190, 250))
    mal(bild, 57.5, 13, STALL, SF)


KOENIG = ["y.y.y", "yyyyy", ".hhkh", ".hhhh", ".rrr.", "rrrrr", "rrwrr", "rrwrr"]


def koenig(b, x, y, f, n, geht):
    """König mit breitem Gesicht, 5 breit und 8 hoch, schaut nach rechts."""
    z = list(KOENIG)
    if zu(f, 48, 9 + 6 * n):
        z[2] = ".hhhh"
    if geht and (f // 4 + n) % 2:
        z[-1] = ".rwr."
    mal(b, x + 0.5, y, z, {**KOENIGF[n], "y": (255, 205, 50), "k": (24, 14, 40), "w": (255, 250, 235)})


def extra(bild, f, leer):
    rot, gruen = ROT_AB <= f < GRUEN_AB, f >= GRUEN_AB
    # die Entenfamilie kommt hinter dem Hügel hervor, geht über den Weg und nach vorn aus dem Bild
    for k in range(3, -1, -1):
        t = LOS + TAKT * k + (8 if k == 3 else 0)
        u = f - t
        if 0 <= u < 70:
            y = 13 - 5 * min(1, u / 10) if u < 10 else 8 + 0.24 * (u - 10)
            if u < 10:
                mal(Ausschnitt(bild, 0, 0, 63, 7), XE, y, KUEK if k else ENTE, EF)
            elif y < 22:
                mal(bild, XE + (f // 5 + k) % 2, y, KUEK if k else ENTE, EF)
    # die Könige
    geht = f < ROT_AB or GEHT <= f < DA
    for n in range(3):
        x = wegpunkt(f, ((0, -20 + 8 * n), (ROT_AB + 4, 5 + 8 * n), (GEHT, 5 + 8 * n), (DA, 34 + 7 * n)))
        hop = 1 if ROT_AB <= f < ROT_AB + 8 or f >= DA + 4 and (f // 8 + n) % 2 else 0
        koenig(bild, x, WEG_Y - hop, f, n, geht=geht)
    # der Stern zieht voraus, dann ist er eine Ampel
    sx = wegpunkt(f, ((0, 5), (ROT_AB, 28), (GEHT, 28), (DA - 6, 57)))
    c = ROT if rot else GRUEN if gruen and f < DA else GELB
    if ROT_AB <= f < ROT_AB + 14 and (f // 3) % 2 or GRUEN_AB <= f < GRUEN_AB + 12 and (f // 3) % 2:
        c = (255, 255, 255)
    grosser_stern(bild, sx, 3, c)
    if f >= DA + 6:
        herzchen(bild, 22, (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
