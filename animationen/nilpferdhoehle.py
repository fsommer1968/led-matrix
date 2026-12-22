"""Im Schneesturm finden drei Pinguine eine warme rosa Höhle unter einem Schneehügel und kuscheln sich hinein, da klappt sie zu. Es ist das Maul eines gähnenden Nilpferds, das verdutzt einen nach dem anderen wieder ausspuckt."""
import math

from szene import eff, szene
from _buehne import draussen, weich

NAME = "nilpferdhoehle"
TITEL = "Die Nilpferdhöhle"
MODELL = "Opus 5.6"

HIMMEL = (40, 62, 140)
HAUT, HAUT_H, HAUT_D = (168, 130, 200), (205, 172, 230), (120, 84, 156)
GAUMEN, ZUNGE, ZAHN, SCHNEE = (190, 40, 90), (255, 125, 155), (255, 255, 235), (240, 245, 255)
PINGU = [".kkk.", ".kwko", "kwwwk", "kwwwk", ".www.", ".o.o."]
PC = {"k": (24, 34, 90), "w": (255, 255, 255), "o": (255, 150, 0)}
KAPPEN = [(235, 40, 50), (255, 205, 40), (60, 200, 100)]
MX, MAUL = 30, 11                                       # vorderster Punkt des Mauls, Oberkante Unterkiefer
SIEHT, REIN, DRIN, ZU, GESCHLOSSEN, AUGE, MAMPFT, SPUCKT, SCHAUT, ENDE = 34, 44, 92, 106, 118, 124, 134, 152, 196, 240


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def sturm(bild, f):
    if f > GESCHLOSSEN:
        return
    for k in range(7):
        x = (k * 23 - f * 2) % 72 - 4
        y = (k * 5 + 1 + f // 4) % 13
        bild.rechteck(x, y, 3, 1, (150, 170, 225))


def oeffnung(f):
    if f < ZU:
        return 7
    if f < SPUCKT - 6:
        g = 7 * (1 - weich(f, ZU, GESCHLOSSEN))
        return g
    if f < SPUCKT + 40:
        return 6 * weich(f, SPUCKT - 6, SPUCKT)
    return 6 * (1 - weich(f, SPUCKT + 40, SPUCKT + 48))


def pinguin(bild, x, y, n, links=False):
    x, y = round(x), round(y)
    bild.figur(x - 2, y - 5, PINGU, PC, spiegeln=links)
    bild.rechteck(x - 1, y - 6, 3, 1, KAPPEN[n])


def nilpferd(bild, f, insassen):
    g = round(oeffnung(f))
    schlaeft = f < AUGE
    # Rumpf
    for y in range(4, 14):
        a = round(10 * math.sqrt(max(0, 1 - ((y - 10) / 7.2) ** 2)))
        bild.rechteck(52 - a, y, 2 * a, 1, HAUT)
    bild.rechteck(46, 12, 4, 2, HAUT_D)
    bild.rechteck(56, 12, 4, 2, HAUT_D)
    # Unterkiefer
    bild.rechteck(MX + 1, MAUL + 1, 20, 2, HAUT)
    bild.rechteck(MX + 2, MAUL + 2, 17, 1, HAUT_H)
    if g > 0:
        bild.rechteck(MX + 5, MAUL - g, 17, g + 1, GAUMEN)
        bild.rechteck(MX + 1, MAUL, 19, 1, ZUNGE)
    insassen()
    if g > 0:
        bild.rechteck(MX + 2, MAUL - 1, 2, 2, ZAHN)     # der große Zahn unten
    # Oberkiefer: dick und rund, darunter die oberen Zähne
    o = MAUL - g
    for k, (a, b) in enumerate(((3, 6), (1, 22), (0, 25), (0, 26), (1, 26))):
        y = o - 4 + k
        bild.rechteck(MX + a, y, b, 1, HAUT)
    bild.rechteck(MX + 14, o - 5, 5, 2, HAUT)           # Augenhügel
    bild.rechteck(MX + 21, o - 5, 3, 3, HAUT_H)         # Ohr
    bild.setze(MX + 22, o - 4, (255, 140, 170))
    if g > 1:
        bild.rechteck(MX + 3, o + 1, 2, 2, ZAHN)
        bild.rechteck(MX + 8, o + 1, 2, 1, ZAHN)
    else:
        bild.rechteck(MX + 1, MAUL, 21, 1, HAUT_D)      # das geschlossene Maul
    bild.rechteck(MX + 4, o - 3, 2, 1, HAUT_D)          # Nasenlöcher
    # Auge
    if schlaeft or (f % 50) in (20, 21, 22) or f >= SCHAUT + 10:
        bild.rechteck(MX + 15, o - 3, 3, 1, (50, 26, 80))
    else:
        bild.rechteck(MX + 15, o - 4, 3, 2, (255, 255, 255))
        bild.rechteck(MX + 15, o - 4, 1, 2, (20, 14, 40))
    if MAMPFT - 8 <= f < SPUCKT - 6:                    # es rumpelt in den Backen
        for n in range(3):
            if (f // 4 + n) % 3 == 0:
                bild.rechteck(MX + 5 + 5 * n, MAUL + 1, 4, 3, HAUT_H)
                bild.rechteck(MX + 5 + 5 * n, MAUL - 2, 4, 1, HAUT_H)
    # Schneedecke: tarnt es als Hügel, rutscht beim Zuklappen herunter
    if f < GESCHLOSSEN + 6:
        fall = max(0, f - ZU - 4) // 2
        for a, b, y in ((MX + 2, 9, o - 5), (MX + 1, 31, o - 4), (MX + 13, 20, o - 5)):
            bild.rechteck(a, y + fall, b, 1, SCHNEE)
        if not fall:
            bild.rechteck(MX + 13, o - 3, 6, 1, SCHNEE)
            for y, a in ((3, 56), (4, 58), (5, 59)):
                bild.rechteck(a, y, 4, 1, SCHNEE)


def platz(n):
    """Wo die drei im Maul sitzen (Mitte)."""
    return MX + 19 - 6 * n


def extra(bild, f, leer):
    draussen_, drinnen = [], []
    for n in range(3):
        rein = REIN + 14 * n
        if f < rein + 12:
            start = -4 - 9 * n
            steht = 24 - 8 * n
            x = start + (steht - start) * min(1, f / SIEHT) if f < rein else None
            if f < rein:
                y = 13 - ((f // 4 + n) % 2 if f < SIEHT else 0)
                draussen_.append((x, y, n, False))
            else:
                p = (f - rein) / 12
                draussen_.append((steht + (platz(n) - steht) * p, 13 + (MAUL - 1 - 13) * p - 8 * p * (1 - p), n, False))
        elif f < SPUCKT + 10 * n:
            drinnen.append((platz(n), MAUL - 1, n, True))
        else:
            q = (f - SPUCKT - 10 * n) / 14
            ziel = 5 + 8 * n
            if q < 1:                                   # hui, wieder hinaus
                draussen_.append((platz(n) + (ziel - platz(n)) * q, MAUL - 1 + (14 - MAUL) * q - 14 * q * (1 - q) * (0.4 + 0.6 * q), n, False))
            else:
                y = 13 - ((f // 6 + n) % 2 if f >= SCHAUT else 0)
                draussen_.append((ziel, y, n, False))
    zeigt = oeffnung(f) > 5.5
    nilpferd(bild, f, lambda: [pinguin(bild, *d) for d in drinnen] if zeigt else None)
    for d in draussen_:
        pinguin(bild, *d)
    sturm(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SIEHT - 6, 14, 28, 2), eff("herz", DRIN - 8, 20, 24, 5), eff("frage", AUGE + 4, 18, 26, 2), eff("herz", SCHAUT + 10, 28, 27, 4)], ende=ENDE, hinten=hinten, extra=extra)
