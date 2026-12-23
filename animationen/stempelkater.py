"""Die Maus zieht am Seil, und der große Stempel drückt jedem Päckchen auf dem Band einen goldenen Stern auf. Da kommt der schlafende Kater angefahren, und wumm, hat auch er einen Stern auf dem Fell, er reißt die Augen auf, hopst vom Band und landet mitten auf dem vollen Sack, und die Maus hüpft vor Lachen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _fundgrube import katerliegt
from _gestalten import maus
from _pfad import pfad
from _raffen import gerafft
from _stell import zimmer

NAME = "stempelkater"
TITEL = "Der gestempelte Kater"
MODELL = "Opus 5.6"

WAND = (44, 62, 128)
GOLD, ROT, SACK, SACK_D = (255, 215, 60), (240, 60, 80), (176, 60, 150), (120, 34, 112)
SX, BANDENDE, SACKX = 23, 38, 48
TAKT, FAHRT = 40, 24                                    # Bilder je Stempelschlag, davon fährt das Band
WEITE = 20                                              # Abstand der Sachen auf dem Band
DINGE = ((230, 70, 90), (70, 170, 255), (90, 210, 120), None)
LIEGT, ENDE = 190, 250


def band(f):
    """So weit ist das Band gefahren."""
    n, u = divmod(f, TAKT)
    return WEITE * (n + weich(u, 0, FAHRT)) if n < 5 else WEITE * 5


def schlag(f):
    """Wie tief ist der Stempel (0 bis 1)?"""
    u = f % TAKT - FAHRT
    if f // TAKT > 3 or u < 0:
        return 0
    return u / 4 if u < 4 else 1 if u < 8 else max(0, 1 - (u - 8) / 7)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 150, 110), (140, 84, 74))
    for b in (bild, leer):
        b.rechteck(SX, 0, 1, 1, (190, 200, 226))


def stern(b, x, y):
    b.rechteck(x - 1, y, 3, 1, GOLD)
    b.rechteck(x, y - 1, 1, 3, GOLD)


def kante(k):
    """Bild, in dem das Ding k über die Kante des Bandes rutscht."""
    return next(f for f in range(400) if SX - WEITE + band(f) - WEITE * k >= BANDENDE - 4)


def extra(bild, f, leer):
    s = band(f)
    tief = round(3 * schlag(f))
    # die Sachen auf dem Band und im Sprung in den Sack
    for k, farbe in enumerate(DINGE):
        x, y = SX - WEITE + s - WEITE * k, 11
        schlagt = TAKT * k + FAHRT + 4
        platt = schlagt <= f < schlagt + 5
        u = (f - kante(k)) / 16
        if u >= 0:
            if farbe:                                   # erst über den Rand hinauf, dann hinein
                x, y = pfad(min(1, u), [(0, BANDENDE - 4, 11), (0.25, 39, 7), (0.6, 47, 6), (1, SACKX, 19)])
            else:
                x, y = bogen(min(1, u), BANDENDE - 4, 11, SACKX, 7, 2)
        if x < -8 or u > 1 and farbe:
            continue
        if farbe:
            h = 5 if platt else 6
            bild.rechteck(round(x) - 3, round(y) - h + 1, 7, h, farbe)
            bild.rechteck(round(x) - 3, round(y) - h + 1, 7, 1, tuple(min(255, c + 70) for c in farbe))
            if f >= schlagt:
                stern(bild, round(x), round(y) - 2)
        else:
            wach = f >= schlagt
            if schlagt + 5 <= f < schlagt + 11:       # vor Schreck ein kleiner Hopser
                y -= 1
            katerliegt(bild, x, y, f, wach=wach and f % 40 not in (3, 4, 5))
            if wach:
                stern(bild, round(x) + 2, round(y) - 2)
                if schlagt + 4 <= f < schlagt + 12:
                    for dx, dy in ((-9, -4), (-10, -1), (9, -4), (10, -1)):
                        bild.setze(round(x) + dx, 11 + dy, (255, 240, 170))
    # Boden und Band davor
    bild.rechteck(0, 14, 64, 1, (214, 150, 110))
    bild.rechteck(0, 15, 64, 1, (140, 84, 74))
    bild.rechteck(0, 12, BANDENDE + 1, 1, (150, 158, 196))
    bild.rechteck(0, 13, BANDENDE + 1, 1, (84, 90, 136))
    for x in range(-6, BANDENDE + 1, 6):
        px = x + round(s) % 6
        if 0 <= px <= BANDENDE:
            bild.setze(px, 12, (226, 232, 255))
    # der Sack wird mit jedem Päckchen runder
    voll = sum(f >= kante(k) + 15 for k in range(3))
    for y in range(8, 14):
        w = 5 if y < 10 else 5 + (voll > 1) if y == 13 else 6 + (voll > 1)
        bild.rechteck(SACKX - w, y, 2 * w + 1, 1, SACK if y != 9 else (255, 225, 120))
        bild.setze(SACKX - w, y, SACK_D)
        bild.setze(SACKX + w, y, SACK_D)
    # der Stempel an der Decke
    bild.rechteck(SX, 0, 1, 1 + tief, (190, 200, 226))
    bild.rechteck(SX - 1, 0, 3, tief, (190, 200, 226))
    bild.rechteck(SX - 3, tief, 7, 1, (255, 130, 140))
    bild.rechteck(SX - 3, tief + 1, 7, 1, ROT)
    bild.rechteck(SX - 2, tief + 2, 5, 1, GOLD)
    # das Seil und die Maus
    zieht = schlag(f) > 0.4
    my = 13 - (round(1.4 * abs(math.sin((f - LIEGT) * 0.35))) if f > LIEGT + 6 else 0)
    bild.rechteck(57, 0, 1, 9 + 2 * zieht, (255, 240, 200))
    bild.rechteck(56, 8 + 2 * zieht, 2, 2, ROT)
    maus(bild, 61, my, f, links=True, zu_=f > LIEGT + 6 and (f // 9) % 2 == 0)
    if LIEGT <= f < LIEGT + 22:
        ausruf(bild, 38, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 251)
