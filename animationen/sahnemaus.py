"""Die Maus fällt in die große Schüssel mit flüssiger Sahne und strampelt und strampelt, dass es spritzt. Da wird die Sahne immer steifer, und auf einmal steht sie oben auf einem weißen Berg, der Wichtel setzt alles auf den Kuchen, und sie rutscht jubelnd hinunter."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen, wichtel
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer

NAME = "sahnemaus"
TITEL = "Strampeln, bis die Sahne steht"
MODELL = "Opus 5.6"

WAND = (92, 44, 104)
GLAS, FLUESSIG, STEIF, FALTE = (120, 200, 240), (232, 214, 190), (255, 252, 242), (226, 212, 226)
SX, KX = 17, 48                                         # Schüssel und Kuchen
FAELLT, DRIN, FEST, OBEN, HOLT, FLIEGT, LANDET, RUTSCHT, ENDE = 18, 32, 74, 124, 144, 160, 178, 196, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 140, 84), (140, 84, 64), 14)


def schuessel(b, SX=SX):
    for y, h in ((7, 13), (8, 13), (9, 12), (10, 12), (11, 11), (12, 9), (13, 6)):
        b.rechteck(SX - h, y, 1, 1, GLAS)
        b.rechteck(SX + h, y, 1, 1, GLAS)
    b.rechteck(SX - 8, 13, 17, 1, GLAS)
    b.rechteck(SX - 15, 6, 2, 1, GLAS)
    b.rechteck(SX + 14, 6, 2, 1, GLAS)


def innen(b, farbe):
    for y, h in ((8, 12), (9, 11), (10, 11), (11, 10), (12, 8)):
        b.rechteck(SX - h, y, 2 * h + 1, 1, farbe)


def berg(b, x, unten, hoch, breit, f=0):
    """Steife Sahne in runden Stufen, die nach oben schmaler werden."""
    for k in range(round(hoch)):
        h = round(breit * (1 - (k / hoch) ** 1.3 * 0.78))
        b.rechteck(round(x) - h, unten - k, 2 * h + 1, 1, STEIF)
        if k % 2 == 0 and h > 2:
            b.setze(round(x) - h, unten - k, FALTE)
            b.setze(round(x) + h, unten - k, FALTE)
            b.rechteck(round(x) - h // 2, unten - k, 2, 1, FALTE)


def kuchen(b, x):
    x = round(x)
    b.rechteck(x - 11, 9, 23, 4, (240, 130, 160))
    b.rechteck(x - 11, 10, 23, 1, (255, 232, 200))
    b.rechteck(x - 11, 12, 23, 1, (255, 232, 200))
    b.rechteck(x - 12, 13, 25, 1, (170, 220, 255))


def extra(bild, f, leer):
    fest = weich(f, FEST, OBEN)
    # der Kuchen und der Wichtel kommen
    if f >= HOLT - 14:
        kx = 78 - (78 - KX) * weich(f, HOLT - 14, FLIEGT - 4)
        # der Wichtel schiebt ihn heran; er steht hinter Schüssel und Kuchen
        wx = max(34, 90 - 57 * weich(f, HOLT - 14, FLIEGT - 4)) - 7 * weich(f, LANDET + 4, LANDET + 16)
        if wx < 70:
            wichtel(bild, wx, 13 - (huepft(f, 2, 8) if f > LANDET + 4 else 0), f, links=f < FLIEGT, froh=f > LANDET)
        kuchen(bild, kx)
    # die Sahne in der Schüssel
    if f < FLIEGT:
        if fest < 0.05:
            innen(bild, FLUESSIG)
            welle = 1 if DRIN < f < FEST and (f // 3) % 2 else 0
            if welle:
                bild.rechteck(SX - 8, 7, 4, 1, FLUESSIG)
                bild.rechteck(SX + 5, 7, 4, 1, FLUESSIG)
        else:
            innen(bild, STEIF if fest > 0.3 else FLUESSIG)
            berg(bild, SX, 8, max(1, 4 * fest), 11)
    # die Maus
    if f < FAELLT:                                      # sie balanciert auf dem Rand
        maus(bild, SX - 13 + (1 if (f // 4) % 2 else 0), 5, f)
    elif f < DRIN:
        x, y = bogen((f - FAELLT) / (DRIN - FAELLT), SX - 13, 5, SX, 9, 2)
        maus(bild, x, y, f)
        ausruf(bild, SX + 4, 0)
    elif f < OBEN:                                      # strampeln!
        dx = 2.5 * math.sin(f * 0.5) * (1 - fest * 0.7)
        y = 9 - round(5 * fest) + (f // 2) % 2 * (1 if fest < 0.9 else 0)
        maus(bild, SX + dx, y, f)
        s = 1 if (f // 2) % 2 else -1
        bild.setze(SX + dx + 4 * s, y - 3, (185, 188, 210))
        for k in range(4):                              # es spritzt
            u = (f + 5 * k) % 14
            w = 1 if k % 2 else -1
            if fest < 0.8 and u < 11:
                bild.setze(SX + w * (4 + u * 0.7), y - 2 - 3.2 * math.sin(u * math.pi / 11), STEIF)
        if fest < 0.9:                                  # was in der Sahne steckt, sieht man nicht
            top = 8 - round(4 * fest) + 1
            for yy in range(top, 12):
                h = 12 if yy > 7 else 4
                bild.rechteck(SX - min(h, 5), yy, 2 * min(h, 5) + 1, 1, STEIF if fest > 0.3 else FLUESSIG)
    elif f < FLIEGT:
        maus(bild, SX, 4 - (huepft(f, 1, 6) if f < HOLT + 4 else 0), f)
        if f < OBEN + 14:
            ausruf(bild, SX + 7, 0)
    schuessel(bild, round(SX - 36 * weich(f, LANDET, LANDET + 16)))
    if FLIEGT <= f < LANDET:                            # hinüber auf den Kuchen
        p = (f - FLIEGT) / (LANDET - FLIEGT)
        x, y = bogen(p, SX, 8, KX, 8, 1)
        berg(bild, x, round(y), 4, 10)
        maus(bild, x, max(4, round(y) - 4), f)
    if f >= LANDET:
        berg(bild, KX, 8, 4, 10)
        if f < RUTSCHT:
            maus(bild, KX, 4, f)
        else:                                           # rutschen, wieder hinauf, rutschen
            u = (f - RUTSCHT) % 30
            if u < 12:
                p = u / 12
                x, y = KX + 1 + 11 * p, 4 + 9 * p ** 1.5
                maus(bild, x, min(8 if x < KX + 11 else 12, round(y)), f)
            else:
                x, y = bogen((u - 12) / 18, KX + 12, 12, KX, 4, 1)
                maus(bild, x, max(4, y), f, links=True)
        if f > LANDET + 6:
            bild.rechteck(KX - 6, 4, 2, 2, (235, 30, 60))   # eine Kirsche dazu
            bild.setze(KX - 5, 3, (90, 210, 90))
    if f > RUTSCHT:
        herzen(bild, f, RUTSCHT, ((18, 4), (59, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
