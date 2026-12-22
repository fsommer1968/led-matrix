"""Der Wichtel packt ein Geschenk nach dem anderen ein, da bekommt der letzte Karton Arme und Beine und nimmt ihm das Papier weg. Er wickelt den Wichtel von unten bis oben ein, setzt ihm eine Schleife auf den Kopf und stellt ihn unter den Christbaum."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen, kugel, paket, stern, wichtel
from _form import tannenbaum
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "schleifenwichtel"
TITEL = "Der Schleifenwichtel"
MODELL = "Opus 5.6"

WAND = (60, 40, 110)
KARTON, KARTON_H, KARTON_D, AUGE = (226, 160, 92), (250, 200, 130), (150, 92, 50), (24, 16, 34)
ROT, ROT_H, GOLD_, HAUT_ = (235, 40, 70), (255, 130, 140), (255, 225, 80), (245, 200, 165)
BAUM_X = 53
DINGE = ((22, 40, 60), (66, 84, 47))                    # (liegt bereit, wird verpackt, Platz unter dem Baum)
KOMMT, LEBT, WICKELT, SCHLEIFE, TRAEGT, STEHT, ENDE = 100, 122, 142, 180, 192, 218, 252
WX, DX = 9, 19                                          # Wichtel und Packplatz


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))


def spielzeug(bild, n, x, y):
    x, y = round(x), round(y)
    if n == 0:                                          # Ball
        bild.rechteck(x - 1, y - 4, 3, 5, (80, 180, 255))
        bild.rechteck(x - 2, y - 3, 5, 3, (80, 180, 255))
        bild.rechteck(x - 2, y - 2, 5, 1, (255, 255, 255))
    else:                                               # Ente
        bild.rechteck(x - 3, y - 2, 6, 3, (255, 220, 60))
        bild.rechteck(x, y - 5, 3, 3, (255, 220, 60))
        bild.setze(x + 1, y - 4, AUGE)
        bild.rechteck(x + 3, y - 4, 2, 1, (255, 130, 40))


def wirbel(bild, f, t, x, y, farbe):
    """Papier und Band wirbeln um den Packplatz."""
    if t <= f < t + 12:
        for k in range(10):
            w = f * 0.7 + k * 0.63
            bild.rechteck(round(x + 5 * math.cos(w)), round(y - 3 + 4 * math.sin(w)), 1, 1, farbe if k % 3 else GOLD_)


def karton(bild, f, x, y, lebt, arme, froh):
    """Brauner Karton, 9 breit; lebendig bekommt er Beine, Arme und ein Gesicht."""
    x, y = round(x), round(y)
    b = 2 if lebt else 0
    if lebt:
        geht = (f // 4) % 2 if arme == "geht" else 0
        bild.rechteck(x - 3 + geht, y - 1, 2, 2, KARTON_D)
        bild.rechteck(x + 2 - geht, y - 1, 2, 2, KARTON_D)
        if arme == "hoch":
            bild.rechteck(x - 6, y - 8, 1, 4, KARTON_D)
            bild.rechteck(x + 6, y - 8, 1, 4, KARTON_D)
            bild.setze(x - 5, y - 5, KARTON_D)
            bild.setze(x + 5, y - 5, KARTON_D)
        else:                                           # greift nach links zum Wichtel
            bild.rechteck(x - 7, y - 5 + (f // 3) % 2, 3, 1, KARTON_D)
            bild.rechteck(x + 5, y - 5, 1, 3, KARTON_D)
    bild.rechteck(x - 4, y - b - 6, 9, 7, KARTON)
    bild.rechteck(x - 4, y - b - 6, 9, 1, KARTON_H)
    bild.rechteck(x, y - b - 6, 1, 2, KARTON_D)
    if lebt:
        for s in (-1, 1):
            if froh or zu(f, 40):
                bild.rechteck(x + 2 * s - (1 if s > 0 else 0), y - b - 3, 2, 1, AUGE)
            else:
                bild.rechteck(x + 2 * s, y - b - 4, 1, 2, AUGE)
        bild.rechteck(x - 1, y - b - 1, 3, 1, (170, 30, 60))


def verpackter(bild, f, x, y, p, schleife):
    """Der Wichtel, von unten her bis p (0 bis 1) in rotes Papier gewickelt."""
    x, y = round(x), round(y)
    if p < 1:
        wichtel(bild, x, y, f, versatz=20)
    hoch = round(9 * p)
    if not hoch:
        return
    if p >= 1:                                          # fertig: ein rotes Päckchen mit Gesicht
        bild.rechteck(x - 4, y - 8, 9, 9, ROT)
        bild.rechteck(x - 4, y - 3, 9, 1, GOLD_)
        bild.rechteck(x - 2, y - 7, 5, 3, HAUT_)
        for s in (-1, 1):
            if schleife and (f // 12) % 3 == 0:
                bild.setze(x + s, y - 6, HAUT_)
            else:
                bild.setze(x + s, y - 6, AUGE)
        bild.setze(x, y - 5, (200, 50, 70))
    else:
        for k in range(hoch):
            bild.rechteck(x - 4, y - k, 9, 1, ROT if k % 3 else ROT_H)
    if schleife:
        for s in (-1, 1):
            bild.rechteck(x + s * 2 - 1 + (0 if s > 0 else 0), y - 11, 2 if s < 0 else 3, 2, GOLD_)
            bild.setze(x + s, y - 9, GOLD_)
        bild.rechteck(x, y - 10, 1, 2, (255, 160, 40))


def extra(bild, f, leer):
    tannenbaum(bild, BAUM_X, 2, 12)
    stern(bild, BAUM_X, 2, gross=False)
    for x, y, c in ((51, 6, (255, 70, 90)), (55, 8, (255, 220, 70)), (50, 10, (90, 190, 255)), (56, 12, (255, 70, 90))):
        bild.rechteck(x, y, 2, 2 if y < 12 else 1, c)
    # zwei brave Geschenke
    for n, (liegt, packt, platz) in enumerate(DINGE):
        farbe = ((60, 170, 240), (70, 200, 100))[n]
        if f < packt + 6 and f >= liegt - 14 - 6 * n:
            y = 13 - 14 * (1 - weich(f, liegt - 14, liegt - 2))
            spielzeug(bild, n, DX, y)
        elif packt + 6 <= f:
            q = weich(f, packt + 12, packt + 26)
            zx = platz
            paket(bild, DX + (zx - DX) * q, 13 - round(3 * math.sin(math.pi * q)), 7 if n == 0 else 5, 5, farbe, (255, 255, 255))
        wirbel(bild, f, packt, DX, 13, farbe)
    # der dritte Karton
    if f >= KOMMT:
        if f < LEBT:
            y = 13 - 14 * (1 - weich(f, KOMMT, KOMMT + 12))
            karton(bild, f, DX + 1 + ((f // 2) % 2 if f > LEBT - 10 else 0), y, False, "", False)
        elif f < TRAEGT:
            hoch = "hoch" if f < WICKELT - 8 or SCHLEIFE <= f else "greift"
            x = DX + 3
            if WICKELT <= f < SCHLEIFE:                 # läuft im Kreis um ihn herum
                w = 2 * math.pi * 3 * (f - WICKELT) / (SCHLEIFE - WICKELT)
                x = WX + (DX + 3 - WX) * math.cos(w)
                hoch = "geht"
            karton(bild, f, x, 13, True, hoch, SCHLEIFE <= f)
        else:
            p = weich(f, TRAEGT, STEHT)
            x = WX - 10 + (37 - WX) * p if p < 1 else 27
            karton(bild, f, max(x, -1), 13 - (huepft(f, 2, 8) if f >= STEHT + 4 else 0), True, "geht" if p < 1 else "hoch", True)
    # der Wichtel
    if f < WICKELT:
        packt = any(t <= f < t + 12 for _, t, _ in DINGE)
        erschrickt = LEBT <= f < LEBT + 12
        p = weich(f, 2, 16)
        wichtel(bild, WX - 14 * (1 - p), 13 - ((f // 2) % 2 if packt or 0 < p < 1 else 2 if erschrickt and f < LEBT + 6 else 0), f)
    else:
        p = min(1, (f - WICKELT) / (SCHLEIFE - WICKELT - 4))
        q = weich(f, TRAEGT, STEHT)
        x = WX + (37 - WX) * q
        verpackter(bild, f, x, 13 - (round(1.5 * abs(math.sin(q * 9))) if 0 < q < 1 else 0), p, f >= SCHLEIFE + 5)
        if WICKELT <= f < SCHLEIFE:                     # die Papierbahn zwischen beiden
            y = 13 - round(8 * p)
            w = 2 * math.pi * 3 * (f - WICKELT) / (SCHLEIFE - WICKELT)
            x1 = WX + (DX + 3 - WX) * math.cos(w)
            if x1 > WX:
                bild.rechteck(WX + 4, y, max(0, round(x1) - WX - 6), 2, ROT)


bilder = gerafft(szene("kammer", [], [eff("ausruf", LEBT, 14, WX, 0), eff("herz", STEHT + 6, 22, 17, 4)], ende=ENDE, hinten=hinten, extra=extra), 253)
