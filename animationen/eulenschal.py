"""Die Maus hält der frierenden Eule das Ende eines langen Schals hin. Die Eule dreht einfach nur den Kopf immer rundherum, und der Schal wickelt sich ganz von allein auf, bis nur noch zwei zufriedene Augen herausschauen und auch die Maus mit drinsteckt."""
import math

from szene import eff, gestalt, szene
from _buehne import weich

NAME = "eulenschal"
TITEL = "Der Eulenschal"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, AST, AST_D = (38, 60, 150), (236, 242, 255), (130, 75, 40), (90, 48, 28)
FEDER, FEDER_H, BRUST, AUGE, PUPILLE, SCHNABEL, FUSS = (175, 110, 60), (225, 165, 95), (250, 225, 175), (255, 215, 40), (16, 14, 30), (255, 130, 30), (255, 160, 40)
ROT, STREIF = (225, 30, 55), (255, 245, 245)
EX, HALS = 18, 8                                        # Mitte der Eule, Zeile des Halses
FRIERT, MAUS_DA, GREIFT, DREHT, FERTIG, FLIEGT, GELANDET, ENDE = 8, 40, 48, 58, 154, 158, 174, 246
RUNDEN = 3


def winkel(f):
    """Kopfdrehung in Bogenmaß; am Ende schaut die Eule wieder nach vorn."""
    if f < DREHT:
        return 0.35 * weich(f, 26, 34) if f < DREHT - 4 else 0
    return 2 * math.pi * RUNDEN * weich(f, DREHT, FERTIG) * 1.0


def lagen(f):
    """Dicke des gewickelten Schals in Zeilen."""
    if f < GREIFT:
        return 0
    return 1 + round(5 * weich(f, DREHT, FERTIG))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 1, AST)
        b.rechteck(0, 15, 64, 1, AST_D)


def eule(bild, f):
    zittert = (f // 2) % 2 if FRIERT <= f < GREIFT and f % 26 < 15 else 0
    x = EX + zittert
    # Leib
    bild.rechteck(x - 6, HALS, 13, 4, FEDER)
    bild.rechteck(x - 5, 12, 11, 1, FEDER)
    bild.rechteck(x - 3, HALS, 7, 5, BRUST)
    for k in range(3):
        bild.setze(x - 2 + 2 * k, HALS + 2 + k % 2, FEDER_H)
    bild.rechteck(x - 3, 13, 2, 1, FUSS)
    bild.rechteck(x + 2, 13, 2, 1, FUSS)
    # Kopf
    bild.rechteck(x - 6, 1, 13, 7, FEDER)
    bild.rechteck(x - 5, 0, 11, 1, FEDER)
    w = winkel(f)
    for s in (-1, 1):                                   # Federohren
        ox = math.sin(w + s * 0.9)
        bild.rechteck(x + round(5.2 * ox) - (1 if ox < 0 else 0), 0, 2, 1, FEDER_H)
    if math.cos(w) < -0.2:                              # von hinten: nur Federn
        for k in range(4):
            bild.setze(x - 4 + 3 * k, 3 + k % 2 * 2, FEDER_H)
    schiebt = math.sin(w)
    zu = f >= GELANDET and (f // 26) % 2 or f % 60 in (4, 5, 6)
    for s in (-1, 1):                                   # die beiden großen Augen wandern mit
        a = w + s * 0.6
        if math.cos(a) <= 0.15:
            continue
        mitte, halb = 6.2 * math.sin(a), 2.4 * math.cos(a) + 0.3
        l, r = round(x + mitte - halb), round(x + mitte + halb)
        l, r = max(l, x - 6), min(r, x + 6)
        if zu:
            bild.rechteck(l, 4, r - l + 1, 1, PUPILLE)
            continue
        bild.rechteck(l, 2, r - l + 1, 5, FEDER_H)
        bild.rechteck(l, 2, r - l + 1, 4, AUGE)
        pb = 2 if r - l >= 3 else 1
        bild.rechteck(round((l + r) / 2 - (pb - 1) / 2), 3, pb, 2, PUPILLE)
    if math.cos(w) > 0.1:
        bild.rechteck(x + round(6.2 * schiebt), 6, 1, 2, SCHNABEL)
    elif abs(math.cos(w)) <= 0.1:
        bild.rechteck(x + (7 if schiebt > 0 else -7), 5, 1, 2, SCHNABEL)
    return x


def schal(bild, f, x):
    n = lagen(f)
    if not n:
        return
    oben = HALS - n // 2
    for k in range(n):
        y = oben + k
        breit = 7 if 0 < k < n - 1 or n < 3 else 6
        bild.rechteck(x - breit, y, 2 * breit + 1, 1, ROT)
        for q in range(-breit, breit + 1):              # die Streifen wandern beim Wickeln
            if (q + round(winkel(f) * 7) + 3 * k) % 6 == 0:
                bild.setze(x + q, y, STREIF)


def maus_x(f):
    if f < MAUS_DA:
        return 70 - 18 * (f - 10) / (MAUS_DA - 10) if f > 10 else 80
    if f < DREHT:
        return 52
    return 52 - 20 * weich(f, DREHT, FERTIG)            # der Schal zieht sie langsam heran


def extra(bild, f, leer):
    x = eule(bild, f)
    mx = round(maus_x(f))
    if GREIFT - 6 <= f < FLIEGT:                        # das freie Ende, straff gespannt
        x0 = x + 7 if f >= GREIFT else round(48 - 23 * (f - GREIFT + 6) / 6)
        for q in range(x0, mx - 3):
            bild.rechteck(q, HALS, 1, 2, STREIF if (q + round(winkel(f) * 7)) % 6 == 0 else ROT)
    elif 10 < f < GREIFT:
        bild.rechteck(mx - 6, HALS, 3, 3, ROT)
    if GREIFT - 6 <= f < GREIFT + 400:
        schal(bild, f, x)
    z, c = gestalt("maeuschen", "geht" if f < MAUS_DA or DREHT + 16 < f < FERTIG else "steht", (f // 4) % 2 if f < MAUS_DA else 0) if f < MAUS_DA else gestalt("maeuschen", "steht")
    if f < FLIEGT:
        rutscht = DREHT + 10 < f < FERTIG
        bild.figur(mx - 4, 7 + (0 if not rutscht or (f // 4) % 2 else 0), z, c, spiegeln=True)
    elif f < GELANDET:                                  # schwupp, in den Schal hinein
        p = (f - FLIEGT) / (GELANDET - FLIEGT)
        bild.figur(round(32 - 9 * p) - 4, round(7 - 0 * p - 14 * p * (1 - p)), z, c, spiegeln=True)
    else:                                               # nur der Kopf schaut heraus
        bild.figur(x + 4, 5, z[:4], c, spiegeln=False)
        bild.rechteck(x + 3, 9, 6, 2, ROT)
        bild.setze(x + 5, 9, STREIF)


bilder = szene("kammer", [], [eff("ausruf", 28, 14, 30, 1), eff("herz", GELANDET + 8, 26, 34, 4), eff("herz", GELANDET + 38, 24, 34, 4)], ende=ENDE, hinten=hinten, extra=extra)
