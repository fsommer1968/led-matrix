"""Zwei Mäuse mit Grubenlampen graben einen Gang in den riesigen Christstollen und schaffen Rosine um Rosine im kleinen Wagen heraus, da stößt die Hacke auf eine dicke Ader aus Marzipan, die glänzt wie Gold. Sie ziehen den Klumpen aus der Wand, da ächzt der hohle Stollen und sackt mit einer Wolke aus Puderzucker zusammen, und plopp, sitzen die Mäuse mit ihrem Marzipan obendrauf und schmausen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import oval
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer
from _zutaten import puff

NAME = "rosinenmine"
TITEL = "Bergleute im Christstollen"
MODELL = "Opus 5.6"

WAND = (44, 74, 150)
TEIG, KRUSTE, ZUCKER = (232, 176, 104), (176, 104, 56), (255, 255, 255)
GANG, ROSINE, KIRSCHE, GOLD, GOLD_H = (70, 34, 62), (96, 34, 110), (236, 40, 70), (255, 214, 60), (255, 246, 170)
LINKS = 19                                              # hier beginnt der Stollen
STUECKE = ((24, 9, ROSINE), (29, 12, ROSINE), (34, 9, KIRSCHE), (39, 11, ROSINE), (45, 9, ROSINE), (24, 5, KIRSCHE), (32, 5, ROSINE), (41, 4, ROSINE), (50, 5, KIRSCHE), (59, 5, ROSINE), (61, 11, ROSINE))
GRAB, FINDET, STAUNT, ZIEHT, KRACH, UNTEN, SITZT, ENDE = 6, 108, 114, 134, 160, 172, 188, 254
MX, MY = 53, 11                                         # die Marzipanader


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 180, 236), (96, 120, 190))


def front(f):
    return LINKS + 2 + (MX - 5 - LINKS - 2) * min(1, max(0, (f - GRAB) / (FINDET - GRAB)))


def laib(b, f):
    """Der Christstollen; nach dem Krach ist er flach."""
    p = weich(f, KRACH, UNTEN)
    hoch = 12 - 7 * p
    zittert = (f // 2) % 2 if KRACH - 14 <= f < KRACH else 0
    for x in range(LINKS, 64):
        d = min(1, (x - LINKS) / 9)
        oben = round(14 - hoch * (0.55 + 0.45 * math.sqrt(max(0, 1 - (1 - d) ** 2))))
        oben += 1 if p == 1 and x % 7 < 3 else 0
        b.rechteck(x + zittert, oben, 1, 14 - oben, TEIG)
        b.rechteck(x + zittert, oben, 1, 2, ZUCKER)
        if x % 5 == 1:
            b.setze(x + zittert, oben + 2, ZUCKER)
        b.setze(x + zittert, 13, KRUSTE)
    b.rechteck(LINKS + zittert, 9 if p < 1 else 12, 1, 4 if p < 1 else 1, KRUSTE)
    if p > 0.2:
        for x, y in ((26, 12), (35, 11), (44, 12), (52, 11), (60, 12)):
            b.rechteck(x, y, 2, 1, ROSINE if x != 44 else KIRSCHE)
        return
    vorn = front(f)
    b.rechteck(LINKS + zittert, 7, round(vorn) - LINKS, 7, GANG)
    b.rechteck(round(vorn) + zittert, 8, 1, 5, GANG)
    for x, y, c in STUECKE:
        if y < 7 or x > vorn:
            b.rechteck(x + zittert, y, 2, 2, c)


def klumpen(b, x, y, f, p=1.0):
    oval(b, x, y, 4 * p, 2.6 * p, GOLD)
    b.rechteck(round(x - 2 * p), round(y - 1.6 * p), max(1, round(2 * p)), 1, GOLD_H)
    if (f // 5) % 3 == 0 and p > 0.6:
        b.setze(x + 2, y - 1, (255, 255, 255))


def helm(b, x, y, links, f, strahl=True):
    """Grubenhelm mit Lampe für die Maus bei (x, y)."""
    x, s = round(x), -1 if links else 1
    b.rechteck(x - 2, y - 5, 5, 1, (255, 90, 50))
    b.rechteck(x - 1, y - 6, 3, 1, (255, 90, 50))
    b.setze(x + s * 2, y - 5, (255, 255, 200))
    if strahl:                                          # der Lichtkegel fällt nur auf dunklen Gang
        for d in range(1, 8):
            for q in range(-(d // 3), d // 3 + 1):
                px, py = x + s * (2 + d), y - 5 + 1 + q + d // 4
                if b.hole(px, py) == GANG:
                    b.setze(px, py, (122, 82, 84))


def wagen(b, x, y, voll, f):
    """Kleine Lore, 8 breit und 4 hoch; voll = Rosinen darin."""
    x = round(x)
    for k in range(voll):
        b.rechteck(x - 3 + 2 * (k % 3), y - 5 + (0 if k < 3 else -1), 2, 2, ROSINE if k != 1 else KIRSCHE)
    b.rechteck(x - 4, y - 4, 8, 1, (190, 214, 255))
    b.rechteck(x - 3, y - 3, 6, 2, (120, 150, 220))
    for s in (-3, 1):
        b.rechteck(x + s, y - 1, 2, 2, (255, 200, 80) if (f // 4) % 2 or s < 0 else (230, 160, 60))


def haufen(b, n):
    """Rosinen, die schon draußen liegen."""
    orte = ((2, 12), (5, 12), (8, 12), (3, 10), (6, 10), (4, 8))
    for k in range(min(n, 6)):
        x, y = orte[k]
        b.rechteck(x, y, 2, 2, KIRSCHE if k == 2 else ROSINE)


FAHRTEN = ((30, 58), (66, 104))                         # hinaus und wieder zurück


def extra(bild, f, leer):
    laib(bild, f)
    vorn = front(f)
    zug = 4 * weich(f, ZIEHT, KRACH - 12)               # so weit ist der Klumpen schon heraus
    if f < KRACH + 2 and vorn >= MX - 6:                # die Ader im Berg
        klumpen(bild, MX - zug, MY - 0.5, f)
        if STAUNT <= f < ZIEHT:                         # sie leuchtet
            for k in range(8):
                w = k * math.pi / 4 + (f // 6 % 2) * 0.4
                px, py = MX + 6.5 * math.cos(w), MY - 0.5 + 4.6 * math.sin(w)
                if py < 13.4:
                    bild.setze(px, py, GOLD_H)
    # die Hacke-Maus
    zittert = (f // 2) % 2 if ZIEHT <= f < KRACH - 14 else 0
    if f < KRACH + 2:
        x = vorn - 4 - zug - zittert
        maus(bild, x, 13, f)
        helm(bild, x, 13, False, f)
        if f < STAUNT:
            h = (f // 5) % 2
            bild.linie(round(x) + 2, 11, round(x) + 4, 9 + 2 * h, (255, 214, 150))
            bild.rechteck(round(x) + 4, 8 + 3 * h, 1, 3 if not h else 2, (230, 240, 255))
            if h:
                bild.setze(round(vorn) - 1, 8 + (f % 3), TEIG)
    # die Wagen-Maus
    aussen = 14
    nah = vorn - 14
    n, voll = 0, 0
    if f < FAHRTEN[0][0]:
        voll, links = min(3, f // 9), False
        wx = aussen + (nah - aussen) * weich(f, 4, 18) if nah > aussen else aussen
    elif f < FAHRTEN[0][1]:
        t0, t1 = FAHRTEN[0]
        wx = nah + (aussen - nah) * weich(f, t0, t1 - 6) if nah > aussen else aussen
        voll, links = (3 if f < t1 - 5 else 0), True
        n = 3 if f >= t1 - 5 else 0
    elif f < FAHRTEN[1][0]:
        wx, voll, links, n = aussen + (nah - aussen) * weich(f, FAHRTEN[0][1], FAHRTEN[1][0]), 0, False, 3
    elif f < FAHRTEN[1][1]:
        t0, t1 = FAHRTEN[1]
        wx = nah + (aussen - nah) * weich(f, t0 + 6, t1 - 6)
        voll, links = (3 if f < t1 - 5 else 0), True
        n = 6 if f >= t1 - 5 else 3
    else:
        wx, voll, links, n = aussen + (31 - aussen) * weich(f, FAHRTEN[1][1], STAUNT + 14), 0, False, 6
    haufen(bild, n)
    if f < KRACH + 2:
        wagen(bild, wx + 4, 13, voll, f)
        maus(bild, wx - 3, 13, f + 9)
        helm(bild, wx - 3, 13, False, f, strahl=False)
    elif f >= UNTEN:                                    # plopp, plopp: oben tauchen sie wieder auf
        weg = weich(f, SITZT + 8, ENDE - 14)
        for k, (art, x) in enumerate((("wagen", 23), ("maus", 34), ("gold", 42), ("maus", 50))):
            u = f - UNTEN - 5 * k
            if u < 0:
                continue
            h = -5 + 5 * min(1, u / 5) + (2 * math.sin(min(1, u / 12) * math.pi))
            if art == "wagen":
                wagen(bild, x, 8 - round(h), 0, f)
            elif art == "gold":
                klumpen(bild, x, max(3, 6.5 - h) + 0.8 * weg, f, 1 - 0.55 * round(weg * 5) / 5)
            else:
                isst = f >= SITZT + 6
                maus(bild, x, 8 - round(h) - (1 if isst and (f // 4 + k) % 2 else 0), f + 9 * k, links=k == 3)
        if f < SITZT + 4:
            laib(bild, f)
        if f >= SITZT + 10:
            herzen(bild, f, SITZT + 10, ((57, 4),), farbe=(255, 120, 170))
    if FINDET + 2 <= f < ZIEHT - 4 or KRACH - 14 <= f < KRACH:
        ausruf(bild, 12, 1)
    if KRACH <= f < KRACH + 22:                         # Puderzucker
        for k, x in enumerate((26, 38, 50, 60)):
            puff(bild, x, 9, f - KRACH - 2 * k, 14, ZUCKER, 6)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
