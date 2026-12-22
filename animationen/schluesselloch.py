"""Durch das Schlüsselloch sieht man ein Stück vom Christbaum, dann huscht der Weihnachtsmann vorbei, und es rutscht ein Geschenk ins Bild. Da wird es dunkel, und ein riesiges Auge schaut von der anderen Seite zurück und zwinkert."""
from basis import Bild
from szene import szene
from _buehne import weich

NAME = "schluesselloch"
TITEL = "Durch das Schlüsselloch"
MODELL = "Opus 5.6"

TUER, FUGE, BESCHLAG, BESCHLAG_H, KLINKE = (96, 40, 18), (60, 22, 8), (225, 160, 50), (255, 215, 120), (255, 205, 80)
WAND, BODEN, GRUEN = (130, 40, 70), (190, 110, 50), (10, 150, 60)
HAUT, IRIS, WEISS, SCHWARZ = (245, 200, 165), (40, 130, 235), (255, 255, 255), (8, 8, 20)
CX = 32
WM = [                                                  # sein Kopf ganz groß, Blick nach rechts
    "....rrrrrrr.....",
    "..rrrrrrrrrrr...",
    ".rrrrrrrrrrrr...",
    "wwrrrrrrrrrrrr..",
    "wwwwwwwwwwwwwww.",
    "..wwwwwwwwwwwww.",
    "...hhhhhhhhkhh..",
    "...hhhhhhhhkhhn.",
    "...wwhhhhhhhhhnn",
    "..wwwwwwwwwwwwn.",
    "..wwwwwwwwmmmw..",
    "..wwwwwwwwwwww..",
    "...wwwwwwwwww...",
    "..rrwwwwwwwwrr..",
    ".rrrrwwwwwwrrrr.",
    "rrrrrrwwwwrrrrrr",
]
WC = {"r": (225, 20, 35), "w": WEISS, "h": HAUT, "k": SCHWARZ, "n": (255, 110, 110), "m": (150, 20, 40)}
HUSCHT, HIN, GESCHENK, DA, DUNKEL, AUGE, ZWINKERT, GEHT, ENDE = 34, 66, 74, 92, 118, 128, 168, 196, 226


def im_loch(x, y):
    """Liegt der Punkt in der Öffnung? Oben rund, unten ein breiter Schlitz."""
    if (x - CX + 0.5) ** 2 + (y - 5.5) ** 2 <= 7.2 ** 2 and y <= 10:
        return True
    return y > 9 and abs(x - CX + 0.5) <= 3.6 + (y - 9) * 0.75


def hinten(bild, f, leer):
    pass


def stube(b, f):
    b.rechteck(16, 0, 32, 13, WAND)
    b.rechteck(16, 13, 32, 3, BODEN)
    for k, halb in enumerate((2, 4, 6, 8, 9, 10)):      # ein Stück vom Baum
        b.rechteck(30 - halb, -2 + 2 * k + (k > 2), 2 * halb + 1, 3, GRUEN)
    b.rechteck(29, 13, 3, 1, (120, 60, 20))
    an = (f // 12) % 2
    for n, (x, y, c) in enumerate(((30, 1, (255, 215, 60)), (27, 5, (240, 40, 60)), (32, 5, (80, 160, 255)), (29, 9, (255, 215, 60)), (35, 8, (240, 40, 60)))):
        b.rechteck(x, y, 2, 2, c if (n + an) % 2 else tuple(v * 2 // 3 for v in c))


def auge(b, f):
    """Das riesige Auge füllt das ganze Loch."""
    b.rechteck(16, 0, 32, 16, HAUT)
    offen = weich(f, AUGE, AUGE + 8)
    if f % 40 in (30, 31, 32) and f < ZWINKERT - 4:
        offen = 0.1
    if ZWINKERT <= f < ZWINKERT + 16:
        offen = 0
    hoch = 5.2 * offen
    dx = 0
    if AUGE + 10 <= f < ZWINKERT - 8:
        dx = (-3, 3, 0)[min(2, (f - AUGE - 10) // 11)]
    for y in range(16):
        for x in range(20, 44):
            if hoch > 0.6 and ((x - 31.5) / 8.5) ** 2 + ((y - 7) / hoch) ** 2 <= 1:
                d = ((x - 31.5 - dx) ** 2 + (y - 7) ** 2) ** 0.5
                b.setze(x, y, SCHWARZ if d <= 1.9 else IRIS if d <= 4 else WEISS)
    if hoch > 3:
        b.rechteck(29 + dx, 4, 2, 2, WEISS)
    else:                                               # das Lid mit den Wimpern
        for x in range(24, 40):
            b.setze(x, 7 + (1 if 26 < x < 37 else 0), (120, 60, 40))
        for x in (25, 29, 34, 38):
            b.rechteck(x, 9, 1, 2, (120, 60, 40))
    b.rechteck(24, 1, 16, 1, WEISS)                     # die buschige weiße Braue
    if ZWINKERT <= f:
        b.rechteck(25, 12, 13, 4, (255, 150, 140))


def tuer(b):
    b.rechteck(0, 0, 64, 16, TUER)
    for x in (8, 56):
        b.rechteck(x, 0, 1, 16, FUGE)
    b.rechteck(20, 0, 24, 16, BESCHLAG)
    b.rechteck(20, 0, 1, 16, BESCHLAG_H)
    b.rechteck(50, 6, 11, 3, KLINKE)                    # die Klinke
    b.rechteck(48, 4, 4, 7, BESCHLAG_H)


def extra(bild, f, leer):
    tuer(bild)
    tuer(leer)
    raum = Bild()
    if f < DUNKEL + 4 or f >= GEHT + 6:
        stube(raum, f)
        if HUSCHT <= f < HIN:
            x = 12 + 40 * (f - HUSCHT) / (HIN - HUSCHT)
            raum.figur(round(x) - 8, (f // 4) % 2, WM, WC)
        if f >= GESCHENK:                               # ein Geschenk rutscht herein
            x = round(46 - 13 * weich(f, GESCHENK, DA))
            raum.rechteck(x, 9, 8, 6, (40, 110, 240))
            raum.rechteck(x + 3, 9, 2, 6, (255, 215, 60))
            raum.rechteck(x, 11, 8, 1, (255, 215, 60))
            raum.rechteck(x + 1, 7, 2, 2, (255, 215, 60))
            raum.rechteck(x + 5, 7, 2, 2, (255, 215, 60))
    if DUNKEL <= f < DUNKEL + 4:                        # etwas schiebt sich davor
        raum.rechteck(16, 0, 32, round(16 * (f - DUNKEL + 1) / 4), SCHWARZ)
    elif DUNKEL + 4 <= f < AUGE:
        raum.rechteck(16, 0, 32, 16, SCHWARZ)
    elif AUGE <= f < GEHT:
        auge(raum, f)
    elif GEHT <= f < GEHT + 6:
        raum.rechteck(16, 0, 32, 16, SCHWARZ)
    for y in range(16):
        for x in range(20, 45):
            if im_loch(x, y):
                bild.px[y][x] = raum.px[y][x]
                leer.px[y][x] = SCHWARZ


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
