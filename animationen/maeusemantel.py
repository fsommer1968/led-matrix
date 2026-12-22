"""Der Kater bewacht den Keksteller, da wackelt ein seltsam dünner langer Weihnachtsmann mit sehr kleinem Kopf herein, der Kater verneigt sich und reicht ihm einen Keks nach dem anderen. Da springen die Knöpfe auf, und im Mantel stehen drei Mäuse übereinander, jede mit einem Keks."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zimmer, zu
from _truhe import MVF, katersitzt

NAME = "maeusemantel"
TITEL = "Drei Mäuse in einem Mantel"
MODELL = "Opus 5.6"

WAND = (22, 70, 104)
ROT, ROT_D, GOLD, KEKS = (226, 36, 54), (150, 20, 44), (255, 205, 60), (240, 170, 80)
KX, TISCH = 47, 58
HALT = 22                                               # wo der lange Weihnachtsmann stehen bleibt
KOMMT, DA, VERNEIGT, GIBT, DICK, AUF, SPRINGT, LACHT, ENDE = 6, 54, 60, (76, 94, 112), 130, 142, 168, 190, 250
FELL = ((206, 210, 236), (150, 160, 206), (206, 210, 236))
MAUS = ["a...a", ".bbb.", "bkbkb", ".bab."]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(TISCH - 5, 9, 11, 1, (226, 150, 90))
        b.rechteck(TISCH - 4, 10, 1, 4, (166, 96, 60))
        b.rechteck(TISCH + 4, 10, 1, 4, (166, 96, 60))
        b.rechteck(TISCH - 4, 8, 9, 1, (235, 240, 255))


def keks(b, x, y):
    b.rechteck(round(x) - 1, round(y) - 1, 3, 3, KEKS)
    b.setze(x, y, (110, 50, 40))
    b.setze(x + 1, y - 1, (110, 50, 40))


def maus(b, x, y, f, n, muetze=False, froh=False, schreck=False, ganz=False):
    z = list(MAUS)
    if zu(f, 44, 6 + 11 * n) or froh and (f // 8 + n) % 2:
        z[2] = "bbbbb"
    if schreck:
        z[3] = ".bkb."
    if ganz:                                            # steht sie allein, sieht man auch den Leib
        z.append(".bbb.")
    mal(b, x + 0.5, y, z, {**MVF, "b": FELL[n]})
    y -= 1 if ganz else 0
    if muetze:
        x = round(x)
        b.rechteck(x - 2, y - 3, 5, 1, (255, 255, 255))
        b.rechteck(x - 1, y - 4, 3, 1, ROT)
        b.setze(x + 2, y - 4, (255, 255, 255))


def extra(bild, f, leer):
    # die Kekse auf dem Teller
    geholt = sum(f >= t for t in GIBT)
    for k in range(4 - geholt):
        keks(bild, TISCH - 3 + 3 * (k % 3), 6 - 2 * (k // 3))
    # der Kater
    froh = f >= LACHT
    nickt = 2 if VERNEIGT <= f < VERNEIGT + 6 or VERNEIGT + 10 <= f < VERNEIGT + 16 else 1 if any(0 <= f - t < 6 for t in GIBT) else 0
    if AUF <= f < LACHT:
        augen, maul = "weit", "auf"
    elif froh:
        augen, maul = "zu" if (f // 9) % 2 else "auf", "zunge"
    else:
        augen, maul = "zu" if nickt == 2 else "links", "zu"
    katersitzt(bild, KX, 13, f, augen=augen, maul=maul, nickt=nickt)
    # der lange Weihnachtsmann
    x = -7 + (HALT + 7) * (f - KOMMT) / (DA - KOMMT) if f < DA else HALT
    geht = f < DA
    w = [round((1.4 if geht else 0.6) * math.sin(f * (0.32 if geht else 0.14) - 0.9 * n)) for n in range(3)]
    if f < KOMMT:
        x = -9
    if f < AUF:
        dick = [f >= GIBT[n] + 14 for n in range(3)]
        bebt = (f // 2) % 2 if f >= DICK else 0
        # Mantel von unten nach oben, jedes Drittel schwankt für sich
        for y in range(6, 14):
            n = 0 if y > 10 else 1 if y > 7 else 2
            h = 3 + (1 if y > 11 else 0) + (1 if dick[0] and y in (10, 11, 12) else 0) + (1 if dick[1] and y in (7, 8, 9) else 0) + (1 if f >= DICK and y in (8, 9, 10, 11) else 0)
            mx = round(x) + w[n] + bebt
            bild.rechteck(mx - h, y, 2 * h + 1, 1, ROT)
            bild.setze(mx + h, y, ROT_D)
            if y in (7, 9, 11):
                bild.setze(mx, y, GOLD)
        mx = round(x) + w[0] + bebt
        bild.rechteck(mx - 4, 13, 9, 1, (255, 255, 255))
        if geht and (f // 4) % 2:
            bild.rechteck(mx - 3, 14, 2, 1, (60, 40, 70))
        else:
            bild.rechteck(mx + 1, 14, 2, 1, (60, 40, 70))
        ox = round(x) + w[2] + bebt
        maus(bild, ox, 5, f, 2, muetze=True)
        bild.rechteck(ox - 2, 5, 5, 1, (255, 255, 255))  # der Wattebart
        bild.rechteck(ox - 1, 6, 3, 1, (255, 255, 255))
        greift = any(-4 <= f - t < 16 for t in GIBT)
        ax = round(x) + w[1] + bebt
        if greift:
            bild.rechteck(ax + 4, 8, 4, 2, ROT)
            bild.rechteck(ax + 8, 8, 1, 2, (255, 255, 255))
        for t in GIBT:
            if 0 <= f - t < 14:
                kx, ky = bogen((f - t) / 14, TISCH - 6, 5, HALT + 9, 8, 2)
                keks(bild, kx, ky)
    else:
        u = f - AUF
        weit = round(5 * weich(f, AUF, AUF + 8))
        faellt = weich(f, SPRINGT, SPRINGT + 12)
        if faellt < 1:                                  # der Mantel klappt auf und rutscht dann zu Boden
            oben = 6 + round(6 * faellt)
            for y in range(oben, 14):
                for s in (-1, 1):
                    bild.rechteck(HALT + s * (3 + weit) - (1 if s > 0 else 2), y, 3 + (1 if y > 10 else 0), 1, ROT if y < 13 else (255, 255, 255))
            bild.rechteck(HALT - 2 - weit, max(5, oben - 1), 5 + 2 * weit, 14 - max(5, oben - 1), (92, 14, 44))
        else:
            bild.rechteck(HALT - 9, 12, 19, 1, ROT)
            bild.rechteck(HALT - 11, 13, 23, 1, ROT_D)
            bild.rechteck(HALT - 11, 13, 3, 1, (255, 255, 255))
            bild.rechteck(HALT + 9, 13, 3, 1, (255, 255, 255))
        for n, zx in enumerate((HALT, HALT + 11, HALT - 12)):
            p = weich(f, SPRINGT + 4 * n, SPRINGT + 14 + 4 * n)
            x = HALT + (zx - HALT) * p
            y = 13 - 4 * n * (1 - p) - 3 * math.sin(p * math.pi) * (n > 0)
            if p >= 1 and froh:
                y -= huepft(f + 4 * n, 1, 8)
            y = round(y)
            maus(bild, x, y, f, n, muetze=n == 2, froh=froh, schreck=not froh, ganz=p >= 1)
            keks(bild, x + ((5 if n % 2 else -5) if p < 0.5 else 4), y - 1)
        for k in range(3):                              # die Knöpfe springen davon
            if u < 18:
                bild.rechteck(round(HALT + (k - 1) * u * 1.3), round(8 + (k - 1) - 1.1 * u + 0.09 * u * u), 2, 2, GOLD)
        if u < 20:
            ausruf(bild, 36, 1)
    if froh and f > LACHT + 8:
        herz(bild, 38, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
