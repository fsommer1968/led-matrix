"""Die Maus blättert im großen Klappbuch, auf der ersten Seite steht ein Haus auf, auf der zweiten ein Schiff, auf der dritten eine Rakete. Die zischt los, fliegt aus dem Buch heraus und platzt darüber als bunte Blume."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer
from _strahlen import strahlen

NAME = "aufklappbuch"
TITEL = "Das Aufklappbuch"
MODELL = "Opus 5.6"

WAND = (40, 34, 112)
SEITE, SEITE_D, DECKEL = (252, 248, 235), (206, 200, 214), (220, 50, 70)
MITTE, BREIT, UNTEN = 34, 19, 12                        # Buchrücken, Seitenbreite, Zeile der Seiten
HAUS = [".............w.............", "............rrr............", "...........rrrrr...........", "..g.......rrrrrrr.......g..", "..g......rrrrrrrrr......g..", ".ggg.....yyyyyyyyy.....ggg.", ".ggg.....ybbyyybby.....ggg.", "ggggg....ybbyyybby....ggggg", "ggggg....yyydddyyy....ggggg", "..d......yyydddyyy......d.."]
SCHIFF = ["..............s..............", ".............ws..............", "............wws..............", "...........wwwsww............", "..........wwwwswww...........", ".........wwwwwswwww..........", "..............s..............", "...h...rrrrrrrrrrrrrrr...h...", ".mhmhm..rrrrrrrrrrrrr..mhmhm.", "mmmmmmmhmmmmmhmmmmmhmmmmmmmmm"]
RAKETE = ["..............r..............", "...a.........rrr.........a...", "..aaa........www........aaa..", "...a........wwbww........a...", "............wbbbw............", "............wwbww............", "............wwwww............", "............wwwww............", "...........rrwwwrr...........", "...........r.wow.r..........."]
F = {"w": (255, 255, 255), "r": (240, 50, 70), "y": (255, 215, 100), "b": (80, 180, 255), "d": (190, 90, 60), "s": (220, 150, 90), "m": (50, 130, 240), "h": (190, 230, 255), "o": (255, 170, 40), "g": (60, 190, 90), "a": (255, 215, 60)}
AUF = (30, 82, 134)                                     # hier wird umgeblättert (18 Bilder lang)
DREHT, START, OBEN, ENDE = 16, 172, 194, 254
MX = 7


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))


def buch(bild):
    bild.rechteck(MITTE - BREIT - 1, UNTEN + 1, 2 * BREIT + 3, 1, DECKEL)
    bild.rechteck(MITTE - BREIT, UNTEN, 2 * BREIT + 1, 1, SEITE)
    bild.rechteck(MITTE, UNTEN, 1, 2, SEITE_D)


def seite(bild, p):
    """Eine Seite schwingt von rechts (p = 0) über oben nach links (p = 1)."""
    w = math.pi * p
    for q in range(0, 2 * BREIT):
        r = q / 2
        x = MITTE + r * math.cos(w)
        y = UNTEN - 1 - r * 0.6 * math.sin(w) - 0.8 * math.sin(math.pi * r / BREIT)
        bild.setze(x, y, SEITE)
        bild.setze(x, y + 1, SEITE_D)


def steht_auf(bild, zeilen, p, x=MITTE, hebt=0):
    """Pappfigur klappt aus dem Buch: von flach (p = 0) bis zur vollen Höhe."""
    n = len(zeilen)
    h = round(n * p)
    b = len(zeilen[0])
    for k in range(h):
        z = zeilen[min(n - 1, int((k + 0.5) * n / h))]
        for dx, c in enumerate(z):
            if c != ".":
                bild.setze(x - b // 2 + dx, UNTEN - h + k - hebt, F[c])


def extra(bild, f, leer):
    buch(bild)
    # die drei Pappbilder: klappen auf, wenn die Seite offen liegt, und zu, wenn umgeblättert wird
    for n, zeilen in enumerate((HAUS, SCHIFF, RAKETE)):
        auf = weich(f, AUF[n] + DREHT - 6, AUF[n] + DREHT + 6)
        zu = weich(f, AUF[n + 1] - 8, AUF[n + 1]) if n < 2 else 0
        p = auf * (1 - zu)
        if not p:
            continue
        hebt, x = 0, MITTE
        if n == 1:                                      # das Schiff schaukelt
            x += round(math.sin(f * 0.16)) if p >= 1 else 0
        if n == 0 and p >= 1 and (f // 5) % 3 < 2:      # Rauch steigt aus dem Schornstein
            bild.setze(MITTE + 1 + (f // 5) % 2, 1, (225, 230, 250))
        if n == 2:
            if START - 14 <= f < START:                 # zittert, unten sprüht es schon
                x += (f // 2) % 2
            elif f >= START:
                hebt = round(30 * weich(f, START, OBEN) ** 1.6)
            if f >= START - 14 and hebt < 14:
                for k in range(4):
                    bild.rechteck(x - 2 + k, UNTEN - hebt + (f + k) % 2, 1, 2 if hebt else 1, ((255, 215, 70), (255, 120, 40))[(f // 2 + k) % 2])
            steht_auf(bild, [z[:9] + "." * 11 + z[20:] for z in zeilen], p)
            if hebt > 14:
                continue
            steht_auf(bild, ["." * 9 + z[9:20] + "." * 9 for z in zeilen], p, x, hebt)
            continue
        steht_auf(bild, zeilen, p, x, hebt)
    for t in AUF:
        if t <= f < t + DREHT:
            seite(bild, weich(f, t, t + DREHT))
    # oben platzt sie, und bunte Sterne fallen über das Buch
    for t, x, y, c, r in ((0, 34, 5, 0, 6), (14, 13, 5, 1, 4), (22, 56, 5, 2, 5), (32, 34, 5, 3, 6)):
        strahlen(bild, f, OBEN + t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((255, 130, 220), (255, 240, 200)), ((140, 240, 140), (255, 240, 200)))[c], r, WAND, 28)
    # die Maus blättert um und staunt
    p = weich(f, 2, 18)
    x = -5 + (MX + 5) * p
    hoch = (f // 3) % 2 if 0 < p < 1 else 0
    if any(t - 6 <= f < t + 4 for t in AUF):            # sie hüpft und stupst die Seite an
        hoch = 2
        x += 3
    if f >= OBEN + 6:
        hoch = huepft(f, 2, 8)
    maus(bild, x, 13 - hoch, f)


bilder = gerafft(szene("kammer", [], [eff("ausruf", START - 8, 14, 9, 2), eff("herz", OBEN + 24, 24, 9, 4)], ende=ENDE, hinten=hinten, extra=extra), 253)
