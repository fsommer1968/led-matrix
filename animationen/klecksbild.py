"""Der Bär will eine Weihnachtskarte malen, da kippt ihm der Farbtopf um, und auf der Karte prangt ein dicker grüner Klecks. Die Maus klappt sie einfach zu, stampft kräftig darauf und klappt sie wieder auf, und aus dem halben Klecks ist ein ganzer Christbaum geworden."""
import math

from szene import szene
from _beiwerk import ausruf, baer
from _buehne import weich
from _figurinen import bogen, stern
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer
from _werkbank import gedreht

NAME = "klecksbild"
TITEL = "Der Klecks auf der Weihnachtskarte"
MODELL = "Opus 5.6"

WAND = (46, 36, 96)
FALZ, OBEN, BREIT, HOCH, BX = 43, 2, 13, 12, 12         # Karte: Falz, oberste Zeile, Breite einer Hälfte, Höhe, Bär
KARTE, AUSSEN, KLECKS, HELL = (252, 250, 240), (226, 50, 76), (0, 150, 66), (60, 205, 110)
KIPPT, LAEUFT, FERTIG, KOMMT, ZU, LIEGT, STAMPFT, STEHT, AUF, OFFEN, ENDE = 18, 28, 52, 66, 78, 104, 112, 146, 158, 184, 254
# halber Klecks: Breite je Zeile, vom Falz aus
HALB = (0, 1, 2, 4, 2, 4, 6, 3, 6, 9, 2, 0)
TROPFEN = ((7, 3), (10, 7), (4, 2))
TOPF = ["yyyyyy", "gggggg", "wwwwww", "wwwwww", ".wwww."]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def klecks(b, seite, p=1.0, breit=1.0, oben=OBEN, hoch=1.0):
    """Der halbe Klecks auf der linken (seite = -1) oder rechten Kartenhälfte; p = wie weit er schon verlaufen ist."""
    for k, n in enumerate(HALB):
        if k <= p * len(HALB):
            for q in range(round(n * min(1, 1.5 * p))):
                b.setze(FALZ + seite * (1 + q) * breit, oben + k, KLECKS if q % 4 != 2 or k % 3 != 0 else HELL)
    if p >= 1:
        for q, k in TROPFEN:
            b.setze(FALZ + seite * q * breit, oben + k, KLECKS)


def extra(bild, f, leer):
    # die Karte
    c = 1.0                                             # 1 = rechte Hälfte offen, -1 = zugeklappt
    if ZU <= f < LIEGT - 6:
        c = math.cos(math.pi * weich(f, ZU, LIEGT - 8))
    elif LIEGT - 6 <= f < AUF:
        c = -1.0
    elif AUF <= f < OFFEN:
        c = -math.cos(math.pi * weich(f, AUF, OFFEN - 2))
    flach = weich(f, LIEGT - 6, LIEGT + 4) * (1 - weich(f, STEHT, AUF - 2))
    fertig = f >= AUF
    if flach > 0:
        h = round(HOCH - (HOCH - 2) * flach)
        bild.rechteck(FALZ - BREIT, 14 - h, BREIT + 1, h, AUSSEN)
        bild.rechteck(FALZ - BREIT, 14 - h, BREIT + 1, 1, KARTE)
        if h > 6:
            stern(bild, FALZ - 6, 14 - h // 2 - 1)
    else:
        bild.rechteck(FALZ - BREIT, OBEN, BREIT + 1, HOCH, KARTE)
        if f >= LAEUFT + 5:
            klecks(bild, -1, min(1, (f - LAEUFT - 5) / 16))
        w = round(BREIT * abs(c))
        if c > 0:
            bild.rechteck(FALZ, OBEN, w + 1, HOCH, KARTE)
            if fertig and c > 0.15:
                klecks(bild, 1, breit=c)
        elif w:
            bild.rechteck(FALZ - w, OBEN, w + 1, HOCH, AUSSEN)
            if w > 8:
                stern(bild, FALZ - w // 2, 7)
        bild.rechteck(FALZ, OBEN, 1, HOCH, (190, 196, 226) if not (fertig and c > 0) else KLECKS)
        if not fertig and f >= LAEUFT + 5:
            bild.rechteck(FALZ, OBEN + 1, 1, HOCH - 2, (120, 180, 150))
        if fertig and c > 0:
            bild.setze(FALZ, OBEN, KARTE)
            bild.setze(FALZ, OBEN + HOCH - 1, KARTE)
    # der Bär mit dem Farbtopf
    schreck = LAEUFT <= f < KOMMT + 10
    froh = f >= OFFEN
    p = weich(f, KIPPT, LAEUFT) * (1 - weich(f, FERTIG, FERTIG + 8))
    by = 13 - (huepft(f, 2, 9) if froh else 0)
    baer(bild, BX, by, f, schreck=schreck or AUF + 14 <= f < OFFEN, froh=froh)
    if f < FERTIG + 8:
        tx, ty = 23 + round(p), 6 - round(p)
        strich(bild, [(BX + 4, 9), (tx - 4, ty + 2)], (176, 102, 46), 2)
        gedreht(bild, tx, ty, TOPF, {"y": (255, 220, 120), "g": KLECKS, "w": (120, 170, 255)}, 1.5 * p)
    else:                                               # er hat ihn abgestellt
        bild.rechteck(20, 10, 5, 4, (120, 170, 255))
        bild.rechteck(20, 10, 5, 1, (255, 220, 120))
    if LAEUFT - 1 <= f < FERTIG:                        # die Farbe platscht in dicken Batzen auf die Karte
        for k in range(6):
            u = f - LAEUFT + 1 - 3 * k
            if 0 <= u < 8:
                x, y = bogen(u / 7, 27, 5, FALZ - 3 - k % 3, 5 + k, 1.0)
                bild.rechteck(round(x), round(y), 3 if k % 2 else 2, 2, KLECKS)
                bild.setze(x, y, HELL)
    if FERTIG - 8 <= f < KOMMT:
        ausruf(bild, 18, 0)
    # die Maus
    links, my = True, 13
    rand = FALZ + round(BREIT * c)
    if f < ZU:
        mx = 69 - 9 * weich(f, KOMMT - 8, ZU - 2) if f >= KOMMT - 8 else 70
    elif f < LIEGT - 6:
        mx = max(48, rand + 4)
    elif f < STAMPFT:
        p = weich(f, LIEGT + 2, STAMPFT)
        mx, my = 48 - 11 * p, 13 - round(2 * p + 3 * math.sin(math.pi * p))
    elif f < STEHT:                                     # sie stampft auf der Karte
        mx, my = 37, 11 - huepft(f - STAMPFT, 4, 11)
    elif f < AUF:
        p = weich(f, STEHT - 1, STEHT + 8)
        mx, my, links = 37 + 11 * p, 13 - round(2 * (1 - p) + 5 * math.sin(math.pi * p)), False
    elif f < OFFEN:
        mx, links = max(48, rand + 4), False
    else:
        mx, my = 60, 13 - huepft(f, 2, 8)
    geht = KOMMT - 8 <= f < LIEGT - 6 or AUF <= f < OFFEN
    maus(bild, mx, my - (1 if geht and (f // 3) % 2 else 0), f, links=links, zu_=froh and (f // 9) % 2)
    if STAMPFT <= f < STEHT and (f - STAMPFT) % 11 < 4 and f > STAMPFT + 6:
        for s in (-1, 1):
            u = (f - STAMPFT) % 11
            bild.setze(37 + s * (9 + u) - 1, 12 - u // 2, KARTE)
            bild.setze(37 + s * (8 + u) - 1, 13, KARTE)
    # Stern und Kugeln
    if f >= OFFEN + 4:
        stern(bild, FALZ, 2, gross=False, farbe=(255, 170, 0))
        for k, (dx, y, cc) in enumerate(((-2, 7, (240, 50, 70)), (3, 8, (60, 130, 255)), (-5, 11, (255, 170, 0)), (5, 11, (240, 50, 70)), (0, 10, (60, 130, 255)))):
            if f >= OFFEN + 8 + 5 * k:
                bild.setze(FALZ + dx, y, cc)
                bild.setze(FALZ + dx + 1, y, cc)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
