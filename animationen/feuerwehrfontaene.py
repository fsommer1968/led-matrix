"""Das kleine Feuerwehrauto sieht den Himmel rot leuchten, saust los und löscht mit seinem Strahl eine Rakete nach der anderen. Da schauen alle enttäuscht, und zur Wiedergutmachung spritzt es eine Fontäne in allen Regenbogenfarben."""
import math

from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _stell import bluete, stell

NAME = "feuerwehrfontaene"
TITEL = "Die Feuerwehrfontäne"
MODELL = "Opus 5.6"

HIMMEL = (16, 22, 84)
ROT, ROT_D, WEISS, GLAS, RAD, FELGE = (235, 30, 40), (150, 10, 30), (255, 255, 255), (130, 200, 255), (60, 62, 84), (190, 195, 215)
WASSER, WASSER_H, DAMPF = (90, 170, 255), (210, 235, 255), (170, 180, 205)
REGENBOGEN = [(255, 60, 70), (255, 150, 40), (255, 230, 60), (80, 230, 110), (70, 170, 255), (190, 100, 255)]
AX = 11                                                 # Mitte des Autos, wenn es steht
RAKETEN = [(8, 32, 4, (255, 80, 90)), (28, 43, 4, (255, 200, 60))]          # vor dem Einsatz
LOESCHT = [(70, 31, 4, (255, 90, 170)), (91, 43, 3, (255, 210, 60)), (112, 36, 5, (120, 235, 130))]
FAEHRT, DA, TRAURIG, IDEE, FONTAENE, FREUT, ENDE = 32, 58, 134, 152, 160, 170, 224


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def auto(bild, f):
    if f < FAEHRT:
        return
    x = round(-14 + (AX + 14) * weich(f, FAEHRT, DA))
    faehrt = f < DA
    y = 13 - ((f // 3) % 2 if faehrt else 0)
    bild.rechteck(x - 9, y - 6, 12, 5, ROT)             # Aufbau mit weißem Streifen
    bild.rechteck(x - 9, y - 4, 12, 1, WEISS)
    bild.rechteck(x + 3, y - 7, 6, 6, ROT)              # Fahrerhaus
    bild.rechteck(x + 5, y - 6, 3, 2, GLAS)
    bild.rechteck(x - 9, y - 1, 18, 1, ROT_D)
    bild.setze(x + 8, y - 2, (255, 230, 100))
    blau = (f // 4) % 2 and f < TRAURIG
    bild.rechteck(x + 4, y - 8, 2, 1, (90, 180, 255) if blau else (30, 60, 200))
    if blau:                                            # Blaulicht
        bild.setze(x + 2, y - 9, (90, 180, 255))
        bild.setze(x + 7, y - 9, (90, 180, 255))
    for dx in (-6, 4):
        bild.rechteck(x + dx - 1, 12, 4, 2, RAD)
        bild.rechteck(x + dx, 12, 2, 1, FELGE if (f // 3) % 2 or not faehrt else RAD)
    # die Leiter mit der Spritze
    for k in range(9):
        lx, ly = x - 7 + k, y - 7
        bild.setze(lx, ly, FELGE if k % 2 else WEISS)
    if f >= DA + 8:
        bild.rechteck(x + 1, y - 9, 1, 3, FELGE)
        bild.rechteck(x + 1, y - 10, 3, 1, FELGE)


def strahl(bild, f, x1, y1, laenge, farbe, hell):
    """Wasserbogen von der Spritze nach (x1, y1); laenge 0–1 = wie weit er schon reicht."""
    x0, y0 = AX + 4, 3
    n = 36
    for k in range(int(n * laenge)):
        p = k / n
        x = x0 + (x1 - x0) * p
        y = y0 + (y1 - y0) * p - 10 * p * (1 - p)
        bild.setze(x, y, hell if (k + f) % 7 < 2 else farbe)


def einsatz(bild, f):
    for t, x, y, c in LOESCHT:
        u = f - t
        if -8 <= u < 0:                                 # die Rakete steigt
            bild.setze(x, 13 - (13 - y) * (u + 8) / 8, WEISS)
            bild.setze(x, 14 - (13 - y) * (u + 8) / 8, (255, 180, 60)) if u < -1 else None
        if 0 <= u < 8:                                  # sie platzt …
            bluete(bild, u + t, t, x, y, c, HIMMEL, 5)
        if 2 <= u < 14:                                 # … und schon kommt das Wasser
            strahl(bild, f, x, y, min(1, (u - 2) / 5), WASSER, WASSER_H)
        if 8 <= u < 20:                                 # zisch: nur noch Dampf
            r = 1.5 + (u - 8) * 0.12
            for k, dx in enumerate((-2, 1, 3)):
                scheibe(bild, x + dx, y - (u - 8) * 0.25 + (k % 2), max(0.6, r - (u - 8) * 0.15), DAMPF if u < 16 else (90, 98, 140))
        if 10 <= u < 22:
            for dx in (-2, 0, 3):
                yy = y + 2 + (u - 10) * 0.8
                if yy < 14:
                    bild.setze(x + dx, yy, WASSER)


def fontaene(bild, f):
    if f < FONTAENE:
        return
    p = weich(f, FONTAENE, FONTAENE + 16)
    x0, weit = AX + 4, 31
    for dx in range(int(weit * p) + 1):                 # ein Bogen aus sechs Farben übereinander
        q = dx / weit
        y = 4 - 17 * q * (0.42 - q) + 1.3 * q
        for n, c in enumerate(REGENBOGEN):
            zeile = round(max(0, y)) + n
            if zeile < 14 and n < 2 + dx:
                bild.setze(x0 + dx, zeile, c)
    if p >= 1:                                          # wo er landet, spritzt es bunt
        for k in range(4):
            u = (f + 4 * k) % 16
            bild.setze(x0 + 30 + k + u * 0.2, 13 - round(3 * math.sin(math.pi * u / 16)), REGENBOGEN[(k + f // 16) % 6])


def kinder(bild, f):
    for n, (name, x) in enumerate((("kind_gelb", 52), ("kind_pink", 60))):
        h, y = "steht", 13
        if f < TRAURIG - 66 or FREUT <= f:
            h = "jubelt" if (f // 8 + n) % 2 else "steht"
            y = 13 - (f // 8 + n) % 2
        stell(bild, name, x, y, h, 0, True)
        if TRAURIG <= f < IDEE:                         # eine Träne
            bild.setze(x - 2, 8 + (f // 5 + n) % 3, (150, 210, 255))


def extra(bild, f, leer):
    for t, x, y, c in RAKETEN:
        bluete(bild, f, t, x, y, c, HIMMEL, 5)
    einsatz(bild, f)
    fontaene(bild, f)
    auto(bild, f)
    kinder(bild, f)


bilder = szene("kammer", [], [eff("ausruf", DA - 6, 12, 26, 1), eff("frage", TRAURIG - 6, 16, 56, 0), eff("ausruf", IDEE - 4, 12, 24, 2), eff("herz", FREUT + 10, 32, 56, 3)], ende=ENDE, hinten=hinten, extra=extra)
