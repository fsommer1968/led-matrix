"""Die Maus hat keine Uhr, da macht die große Eule ihre runden Augen auf, und in jedem dreht sich ein Zeiger. Sie drehen sich schneller und schneller, bis beide auf zwölf stehen, da sprüht in jedem Auge ein Feuerwerk."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import schlaf
from _gestalten import maus

NAME = "eulenuhr"
TITEL = "Die Eulenuhr"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 92)
FEDER, FEDER_H, FEDER_D = (170, 112, 74), (226, 178, 124), (112, 68, 52)
AUGE, SCHNABEL, NACHT = (255, 232, 130), (255, 150, 40), (10, 12, 52)
AX = (20, 36)                                           # Mitte der Augen
AY = 7
WINKT, AUF, DREHT, ZWOELF, FERTIG, ENDE = 26, 52, 68, 148, 208, 226
FARBEN = ((255, 90, 130), (90, 220, 255), (255, 215, 70), (140, 250, 130), (220, 140, 255))


def winkel(f):
    """Zeiger beginnt auf sechs Uhr und wird immer schneller; bei ZWOELF steht er oben."""
    if f <= DREHT:
        return math.pi
    p = min(1, (f - DREHT) / (ZWOELF - DREHT))
    return math.pi + (2 * math.pi * 4 + math.pi) * p ** 1.8


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, (225, 232, 250))
        b.rechteck(0, 15, 64, 1, (120, 136, 192))
        for x, y in ((5, 3), (52, 2), (60, 5)):
            b.setze(x, y, (180, 190, 235))


def blitz(bild, u, ax, farbe):
    """Eine kleine Feuerwerksblume im Auge, in beiden Augen gleich."""
    if not 0 <= u < 24:
        return
    c = farbe if u < 16 else mischen(NACHT, farbe, 0.45)
    r = min(4, 1 + u // 3)
    for k in range(8):
        w = k * math.pi / 4
        bild.setze(ax + r * math.sin(w), AY - r * math.cos(w), c)
        if r > 2:
            bild.setze(ax + (r - 2) * math.sin(w), AY - (r - 2) * math.cos(w), (255, 255, 255) if u < 12 else c)


def eule(bild, f):
    mitte = (AX[0] + AX[1]) // 2
    bild.rechteck(mitte - 17, 4, 35, 10, FEDER)         # der große Kopf mit runden Ecken
    bild.rechteck(mitte - 16, 2, 33, 14, FEDER)
    bild.rechteck(mitte - 8, 1, 17, 1, FEDER)
    for s in (-1, 1):                                   # Federohren, außen spitz
        for y, von, bis in ((0, 14, 17), (1, 11, 17), (2, 9, 16)):
            a, b = sorted((mitte + s * von, mitte + s * bis))
            bild.rechteck(a, y, b - a + 1, 1, FEDER_D)
    for k in range(5):                                  # Brustfedern
        bild.rechteck(mitte - 13 + 6 * k, 15, 3, 1, FEDER_H)
    lider = 1 - weich(f, AUF, AUF + 10)
    if f >= FERTIG:
        lider = 0
    zwinkert = FERTIG - 4 <= f < FERTIG + 6
    for n, ax in enumerate(AX):
        scheibe(bild, ax, AY, 6.2, FEDER_H)
        if lider >= 1 or zwinkert and n == 1:           # Auge zu
            scheibe(bild, ax, AY, 5.1, FEDER)
            for k in range(-3, 4):
                bild.setze(ax + k, AY + (1 if abs(k) == 3 else 2), FEDER_D)
            continue
        feiert = f >= ZWOELF + 8
        scheibe(bild, ax, AY, 5.1, NACHT if feiert else AUGE)
        if feiert:                                      # im Auge blüht ein Feuerwerk nach dem anderen
            for k in range(4):
                blitz(bild, f - ZWOELF - 8 - 20 * k, ax, FARBEN[k % 5])
            bild.setze(ax, AY, (255, 255, 255))
        else:
            for k in range(4):                          # vier Striche wie auf der Uhr
                w = k * math.pi / 2
                bild.setze(ax + 4 * math.sin(w), AY - 4 * math.cos(w), (230, 60, 60) if k == 0 else (190, 120, 50))
            w = winkel(f)
            for r in range(0, 4):                       # der Zeiger ist ihre Pupille
                bild.setze(ax + r * math.sin(w), AY - r * math.cos(w), (24, 16, 50))
            bild.rechteck(ax, AY, 1, 1, (24, 16, 50))
            if f < DREHT:                               # noch sieht es wie ein gewöhnliches Auge aus
                bild.rechteck(ax - 1, AY - 1, 3, 3, (24, 16, 50))
                bild.setze(ax - 1, AY - 1, (255, 255, 255))
        if 0 < lider < 1:                               # das Lid geht langsam hoch
            for y in range(AY - 5, round(AY - 5 + 10 * lider)):
                for x in range(ax - 5, ax + 6):
                    if math.hypot(x - ax, y - AY) <= 5.3:
                        bild.setze(x, y, FEDER)
    for k, h in enumerate((1, 1, 0)):                   # Schnabel
        bild.rechteck(mitte - h, 10 + k, 2 * h + 1, 1, SCHNABEL)


def extra(bild, f, leer):
    eule(bild, f)
    if f < WINKT + 16:
        schlaf(bild, f, 48, 5)
    x = 70 - 14 * weich(f, 4, 24)
    hoch = 0
    if WINKT <= f < AUF:                                # Hallo, wie spät ist es?
        hoch = huepft(f, 3, 9)
    elif DREHT < f < ZWOELF:
        hoch = (f // 6) % 2
    elif f >= ZWOELF + 8:
        hoch = huepft(f, 2)
    maus(bild, x, 13 - hoch, f, True)
    if ZWOELF <= f < ZWOELF + 8 and (f // 2) % 2:       # Gong
        for ax in AX:
            for k in range(8):
                w = k * math.pi / 4
                bild.setze(ax + 7 * math.cos(w), AY + 7 * math.sin(w), (255, 255, 255))


bilder = szene("kammer", [], [eff("frage", WINKT, 26, 57, 1), eff("ausruf", ZWOELF - 2, 14, 57, 1), eff("herz", ZWOELF + 26, 26, 56, 3)], ende=ENDE, hinten=hinten, extra=extra)
