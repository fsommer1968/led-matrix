"""Die Maus dreht und dreht an dem großen bunten Zauberwürfel, doch die Farben geraten nur immer mehr durcheinander, enttäuscht setzt sie sich hin. Da kommt der Kater und gibt ihm einen Stups, er purzelt einmal um sich selbst, und auf einmal stimmt alles, und jede Seite sprüht ein Feuerwerk in ihrer Farbe."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz, tropfen
from _buehne import huepft, weich
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zimmer
from _strahlen import strahlen

NAME = "zauberwuerfel"
TITEL = "Der Zauberwürfel"
MODELL = "Opus 5.6"

WAND, SCHWARZ = (30, 60, 112), (18, 14, 34)
ROT, GELB, BLAU, GRUEN, ORANGE, WEISS = (240, 40, 60), (255, 220, 50), (50, 120, 255), (50, 200, 90), (255, 140, 30), (250, 250, 255)
FARBEN = (ROT, GELB, BLAU, GRUEN, ORANGE, WEISS)
# je Zustand: vorn (9), oben (9), rechts (9) als Nummern der Farben – mit jedem Dreh wird es bunter
LAGEN = (("000000333", "111111111", "222222000"),
         ("300030333", "114114114", "252252050"),
         ("354030313", "124014514", "252052453"),
         ("354231013", "524310254", "152403451"),
         ("000000000", "111111111", "222222222"))
DREHT = (24, 46, 68)                                    # Bilder, in denen die Maus dreht
LEIB = [".oooooo.", "oooooooo", "oooooooo", ".oo..oo."]
OF = {"o": (255, 140, 40)}
CX = 26                                                 # linke Kante der Vorderseite
SITZT, KATER, DA, STUPST, ROLLT, STEHT, FEUER, ENDE = 92, 104, 124, 132, 138, 164, 176, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for t, x, y, r, c in ((0, 10, 4, 4, ROT), (14, 45, 6, 4, BLAU), (28, 10, 4, 4, GELB), (42, 45, 6, 4, ROT), (52, 10, 4, 4, BLAU)):
        strahlen(bild, f, FEUER + t, x, y, ((255, 255, 235), c), r, WAND, 28)


def wuerfel(b, x, y, lage, dreh=None):
    """Würfel in Schrägsicht: Vorderseite 11×11 mit der linken oberen Ecke (x, y), darüber und rechts die anderen Seiten.
    dreh = (Reihe, Schritt): diese Reihe ist gerade halb gedreht."""
    x, y = round(x), round(y)
    vorn, oben, rechts = LAGEN[lage]
    b.rechteck(x, y, 11, 11, SCHWARZ)
    for k in range(3):                                  # oben: drei schräg versetzte Zeilen
        b.rechteck(x + 1 + k, y - 1 - k, 11, 1, SCHWARZ)
        for c in range(3):
            b.rechteck(x + 1 + k + 4 * c, y - 1 - k, 3, 1, FARBEN[int(oben[6 - 3 * k + c])])
    for k in range(3):                                  # rechts: drei Spalten, jede eine Zeile höher
        b.rechteck(x + 11 + k, y - 1 - k + 1, 1, 11, SCHWARZ)
        for r in range(3):
            c = FARBEN[int(rechts[3 * r + k])]
            b.rechteck(x + 11 + k, y - k + 4 * r, 1, 3, tuple(v * 3 // 4 for v in c))
    for r in range(3):
        for c in range(3):
            v = 0
            if dreh and dreh[0] == r:
                v = dreh[1]
            b.rechteck(x + 4 * c + v, y + 4 * r, 3, 3, FARBEN[int(vorn[3 * r + c])])


def gekippt(b, cx, cy, winkel, lage):
    """Die Vorderseite um winkel gedreht, für den Purzelbaum."""
    vorn = LAGEN[lage][0]
    co, si = math.cos(winkel), math.sin(winkel)
    for py in range(-8, 9):
        for px in range(-8, 9):
            u, v = px * co + py * si + 5.5, -px * si + py * co + 5.5
            if -0.4 <= u < 11.4 and -0.4 <= v < 11.4:
                c, r = int(max(0, u) // 4), int(max(0, v) // 4)
                rand = u % 4 >= 3 or v % 4 >= 3 or u < 0 or v < 0 or u >= 11 or v >= 11
                b.setze(cx + px, cy + py, SCHWARZ if rand else FARBEN[int(vorn[3 * min(2, r) + min(2, c)])])


def kater(b, x, y, f, links=True, tatze=0, froh=False):
    x, y = round(x), round(y)
    z = list(LEIB)
    if (f // 5) % 2:
        z[3] = "oo....oo"
    mal(b, x + 3, y, z, OF)
    for k in range(4):
        b.setze(x + 7 + (1 if k > 1 and (f // 6) % 2 else 0), y - 2 - k, OF["o"])
    if tatze:
        b.rechteck(x - 3 - tatze, y - 3, 2 + tatze, 2, OF["o"])
    katerkopf(b, x - 1.5, y - 3, -1, zu_=froh and (f // 9) % 2)


def extra(bild, f, leer):
    lage = sum(f >= t + 8 for t in DREHT) if f < ROLLT else 3 if f < STEHT - 8 else 4
    x = CX
    dreh = None
    for n, t in enumerate(DREHT):
        if t <= f < t + 8:
            dreh = ((2, 0, 1)[n], (0, 1, 2, 1)[(f - t) // 2 % 4])
    # der Würfel
    if ROLLT <= f < STEHT:
        p = (f - ROLLT) / (STEHT - ROLLT)
        gekippt(bild, CX + 6, 7.5 - 0.6 * abs(math.sin(p * 4 * math.pi)), -p * 2 * math.pi, lage)
    else:
        ruck = (f // 2) % 2 if STEHT <= f < STEHT + 6 else 0
        wuerfel(bild, x, 3 - ruck, lage, dreh)
    if STEHT <= f < FEUER + 6:
        for gx, gy in ((CX - 3, 3), (CX + 17, 2), (CX + 5, 1), (CX + 17, 11)):
            glanz(bild, f, gx, gy)
    # die Maus dreht links und rechts am Würfel
    dran = next((f - t for t in DREHT if -6 <= f - t < 8), None)
    if f < SITZT:
        mx = -6 + 24 * weich(f, 0, 16)
        if dran is not None and dran >= 0:
            mx += 2 + (f // 2) % 2
        y = 13 - (round(4 * abs(math.sin((dran + 6) * math.pi / 14))) if dran is not None and DREHT[1] - 6 <= f < DREHT[1] + 8 else 0)
        maus(bild, mx, y, f, links=False)
        for t in DREHT:
            if t + 9 <= f < t + 17:
                frage(bild, 14, 1)
    else:
        mx = 18 - 7 * weich(f, SITZT, SITZT + 10)
        hopp = huepft(f, 2, 8) if f >= STEHT + 4 else 0
        maus(bild, mx, 13 - hopp, f, links=f < KATER + 6, zu_=SITZT + 8 <= f < KATER + 6 or f >= FEUER and (f // 9) % 2 == 1)
        if SITZT + 4 <= f < KATER + 4:
            tropfen(bild, f, 9, 8, weit=-1)
    # der Kater kommt und stupst
    if f >= KATER:
        kx = 72 - 21 * weich(f, KATER, DA) + 4 * weich(f, STEHT + 4, FEUER)
        stoss = 3 if STUPST <= f < ROLLT + 4 else 0
        hopp = huepft(f, 1, 8) if f >= FEUER else (f // 4) % 2 if f < DA else 0
        kater(bild, kx, 13 - hopp, f if f < DA or f >= FEUER else 0, tatze=stoss, froh=f >= FEUER)
    if STEHT <= f < STEHT + 12:
        ausruf(bild, 12, 2)
        ausruf(bild, 60, 1)
    if f >= FEUER + 64:
        herz(bild, 20, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 222)
