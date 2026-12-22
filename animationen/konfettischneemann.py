"""Am Neujahrsmorgen liegt der Schnee voller Konfetti, und die Kinder rollen daraus einen kunterbunt gesprenkelten Schneemann. Da muss er niesen, das ganze Konfetti fliegt hoch, und nun steht er schneeweiß da, und die Kinder sind bunt."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen, kind
from _form import bunt, oval

NAME = "konfettischneemann"
TITEL = "Der Konfettischneemann"
MODELL = "Opus 5.6"

HIMMEL, WEISS_, KALT = (100, 165, 240), (250, 252, 255), (178, 196, 238)
SX = 32
ROLLT1, DA1, ROLLT2, DA2, ROLLT3, DA3, NASE, KITZELT, HATSCHI, ENDE = 10, 44, 50, 78, 84, 106, 112, 126, 150, 232
KONFETTI = [((k * 11 + 3) % 64, 14 + (k * 7) % 2, k) for k in range(22)]
# (Bild ab, bis, von, nach, Halbmesser am Ende, Zeile der Mitte am Ende)
KUGELN = ((ROLLT1, DA1, -6, SX, 3.4, 10), (ROLLT2, DA2, 70, SX, 2.4, 7), (ROLLT3, DA3, -5, SX, 1.8, 3))
GELB = {"r": (255, 200, 50), "b": (225, 80, 160)}


def geraeumt(f, x):
    """Wo eine Kugel gerollt ist, liegt kein Konfetti mehr."""
    if ROLLT1 <= f and x < -6 + 40 * weich(f, ROLLT1, DA1) - 1:
        return True
    return ROLLT2 <= f and x > 70 - 38 * weich(f, ROLLT2, DA2 - 8) + 1


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 3, WEISS_)
        b.rechteck(0, 15, 64, 1, KALT)
        b.rechteck(54, 1, 5, 3, (255, 235, 130))        # die Sonne
        b.rechteck(55, 0, 3, 5, (255, 235, 130))
    for x, y, k in KONFETTI:
        leer.rechteck(x, y, 2, 1, bunt(k))
        if not geraeumt(f, x):
            bild.rechteck(x, y, 2, 1, bunt(k))


def kugelbild(bild, x, y, r, dreh, voll, breit=1.0):
    """Schneekugel mit eingerolltem Konfetti; dreh = Winkel, voll = wie viele Schnipsel."""
    oval(bild, x, y, r * breit, r, WEISS_)
    for k in range(voll):
        w = dreh + k * 2.4
        q = r * (0.25 + 0.6 * ((k * 0.37) % 1))
        bild.setze(x + q * breit * math.cos(w), y + q * math.sin(w), bunt(k * 3 + 1))
    if r > 3:
        for k in range(-2, 3):
            bild.setze(x + k, y + r, KALT)


def extra(bild, f, leer):
    kitzelt = KITZELT <= f < HATSCHI
    weiss = f >= HATSCHI
    lehnt = round(-2 * weich(f, KITZELT + 8, HATSCHI - 2) + 4 * weich(f, HATSCHI - 1, HATSCHI + 2) - 2 * weich(f, HATSCHI + 6, HATSCHI + 14))
    # die drei Kugeln: rollen heran, die oberen hüpfen hinauf
    for n, (a, b, von, nach, r, y) in enumerate(KUGELN):
        if f < a:
            continue
        p = min(1, (f - a) / (b - a))
        voll = 0 if weiss else round((13, 9, 4)[n] * min(1, p * 1.3))
        gr = 1.3 + (r - 1.3) * min(1, p * 1.25)
        if n == 0:
            x, yy = von + (nach - von) * weich(f, a, b), 13.4 - gr
        else:
            q = max(0, (p - 0.7) / 0.3)
            ziel = nach + (7 if von > 0 else -7)
            x, yy = von + (ziel - von) * min(1, p / 0.7), 13.4 - gr
            if q > 0:
                x, yy = bogen(q, ziel, 13.4 - gr, nach, y, 3)
        if p >= 1:
            x, yy = SX + (lehnt if n == 2 else lehnt / 2 if n == 1 else 0), y
        kugelbild(bild, round(x), round(yy) if p >= 1 else yy, gr, (x / gr if p < 1 else n * 1.3), voll, 1.0 if p < 1 else (1.6, 1.45, 1.3)[n])
    if f >= NASE:                                       # Gesicht, Arme
        x = SX + lehnt
        augen_zu = kitzelt and f > KITZELT + 8 or weiss and (f // 12) % 3 == 0 and f > HATSCHI + 20
        for s in (-1, 1):
            bild.setze(x + s, 2, (150, 165, 215) if augen_zu else (20, 15, 45))
        zuckt = (f // 2) % 2 if kitzelt else 0
        bild.rechteck(x, 3 - zuckt, 3, 1, (255, 125, 30))
        for s in (-1, 1):
            bild.linie(SX + s * 4, 6, SX + s * 7, 4 + (0 if not weiss else -((f // 6) % 2)), (130, 74, 40))
    if HATSCHI <= f < HATSCHI + 6:                      # der Nieser
        bild.rechteck(SX + lehnt - 1, 4, 2, 1, (20, 15, 45))
    # die Kinder
    froh = f > HATSCHI + 24
    k1 = -14 + 40 * weich(f, ROLLT1, DA1) if f < DA1 + 4 else 26 - 13 * weich(f, DA1 + 4, DA1 + 18)
    if f >= ROLLT3 - 4 and f < DA3 + 4:
        k1 = 13 - 23 * weich(f, ROLLT3 - 14, ROLLT3 - 4) if f < ROLLT3 else -12 + 30 * weich(f, ROLLT3, DA3 - 6)
    if ROLLT3 - 14 <= f < ROLLT3 - 4:
        k1 = 13 - 25 * weich(f, ROLLT3 - 14, ROLLT3 - 4)
    if f >= DA3 + 4:
        k1 = 18 - 5 * weich(f, DA3 + 4, DA3 + 14)
    k2 = 78 - 31 * weich(f, ROLLT2, DA2 - 8) if f < DA2 + 4 else 47 + 4 * weich(f, DA2 + 4, DA2 + 12)
    weht = 3 * weich(f, HATSCHI, HATSCHI + 4)
    for n, (x, links, farben) in enumerate(((k1 - weht, False, None), (k2 + weht, True, GELB))):
        y = 13
        rollt = ROLLT1 <= f < DA1 if n == 0 else ROLLT2 <= f < DA2 - 8
        if rollt:
            y -= (f // 4) % 2
        elif froh or DA3 <= f < DA3 + 14:
            y -= huepft(f + 5 * n, 2)
        kind(bild, x, y, f, links, froh=froh, versatz=20 * n, farben=farben)
        if f >= HATSCHI + 12 + 3 * n:                   # über und über gesprenkelt
            for j, (dx, dy) in enumerate(((-2, -5), (1, -6), (2, -2), (-1, -1), (0, -4), (-3, -2), (1, -3))):
                bild.setze(round(x) + dx - (1 if n else 0), round(y) + dy, bunt(j * 2 + n))
    if HATSCHI <= f < HATSCHI + 46:                     # das ganze Konfetti fliegt hoch und rieselt herab
        u = f - HATSCHI
        for k in range(26):
            w = math.pi * (k + 0.5) / 26
            r = 24 * (1 - math.exp(-u / 7)) * (0.5 + 0.5 * ((k * 0.37) % 1))
            x, y = SX + 1.15 * r * math.cos(w), 6 - 0.45 * r * math.sin(w) + 0.006 * u * u
            if y < 13:
                bild.setze(x, max(0, y), bunt(k))
    if f >= HATSCHI + 30:                               # danach liegt wieder alles bunt da
        for x, y, k in KONFETTI:
            if (k * 5) % 22 < (f - HATSCHI - 30) * 0.9:
                bild.rechteck(x, y, 2, 1, bunt(k))


bilder = szene("kammer", [], [eff("ausruf", KITZELT + 6, 16, 44, 2), eff("herz", HATSCHI + 44, 26, 42, 3)], ende=ENDE, hinten=hinten, extra=extra)
