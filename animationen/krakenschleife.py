"""Vor dem Wichtel stapeln sich lauter graue Kartons, und er kommt mit dem Einpacken einfach nicht nach, da hilft ihm der Krake mit all seinen Armen zugleich. Im Nu hat jeder Karton buntes Papier und ein Band, nur der Krake selbst hat seine Arme dabei zu einer riesigen Schleife verknotet, und so ist er das schönste Geschenk von allen."""
import math

from szene import szene
from _buehne import scheibe
from _form import oval, strich, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import WEISS, wichtel
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen
from _stell import zu

NAME = "krakenschleife"
TITEL = "Der Krake packt ein"
MODELL = "Opus 5.6"

WAND = (50, 110, 130)
KRAKE, KRAKE_D, KRAKE_H, DUNKEL = (255, 110, 190), (206, 60, 150), (255, 190, 226), (30, 14, 44)
KARTON, KARTON_D = (190, 160, 130), (150, 118, 96)
BUNT = (((230, 40, 66), (255, 220, 80)), ((50, 120, 240), (255, 255, 255)), ((60, 190, 90), (255, 90, 110)), ((255, 170, 40), (120, 60, 200)))
KISTEN = ((21, 13), (57, 13), (21, 8), (57, 8))          # Mitte und unterste Zeile
KOMMT, DA, PACKT, FERTIG, KNOTEN, SCHAUT, FROH, ENDE = 34, 58, 64, 128, 132, 164, 178, 226
CX = 39


def kiste(b, x, y, farben=None):
    """Karton, 9 breit und 5 hoch; mit farben als Geschenk mit Band und Schleife."""
    x0 = x - 4
    b.rechteck(x0, y - 4, 9, 5, farben[0] if farben else KARTON)
    if farben:
        b.rechteck(x, y - 4, 1, 5, farben[1])
        b.rechteck(x0, y - 2, 9, 1, farben[1])
    else:
        b.rechteck(x0, y - 4, 9, 1, KARTON_D)
        b.rechteck(x0 + 8, y - 4, 1, 5, KARTON_D)
        b.rechteck(x - 1, y - 3, 3, 1, (230, 206, 176))


def band_schleife(b, x, y, farbe):
    for s in (-1, 1):
        b.rechteck(x + 2 * s - (s < 0), y, 2, 1, farbe)
        b.setze(x + s, y + 1, farbe)


def krake(b, x, y, f, augen="auf", mund="froh", blick=0, flach=False):
    """Der große runde Kopf, 17 breit; y = Unterkante."""
    x, y = round(x), round(y)
    oval(b, x, y - (3 if flach else 5), 8, 3.2 if flach else 5, KRAKE)
    b.rechteck(x - 7, y - 3, 15, 4, KRAKE)
    b.rechteck(x - 5, y - (6 if flach else 8), 2, 1 if flach else 2, KRAKE_H)
    zu_ = augen == "zu" or zu(f, 52, 16) or augen == "froh" and (f // 9) % 2
    for s in (-1, 1):
        ex = x + 3 * s
        if zu_:
            b.rechteck(ex - 1, y - 4, 3, 1, KRAKE_D)
        else:
            b.rechteck(ex - 1, y - 6, 3, 3, WEISS)
            b.rechteck(ex + blick, y - (4 if augen == "unten" else 5), 1, 2 if augen != "unten" else 1, DUNKEL)
            if augen == "unten":
                b.rechteck(ex, y - 4, 1, 1, DUNKEL)
    if mund == "froh":
        b.rechteck(x - 1, y - 1, 3, 1, (160, 20, 90))
    else:
        b.rechteck(x, y - 2, 1, 2, (160, 20, 90))


# rechte Hälfte der Schleife aus Armen, von der Mitte nach außen: k Arm, s Saugnapf, i Loch der Schlaufe, n Knoten
SCHLEIFE = ["........kkkkk.", ".....kkkkkksk.", "nn.kkksiiiikk.", "nnkkkiiiiiiks.", "nnkkkkiiiiikk.", "nn..kkkskkkks.", ".kk...kkkkkk..", ".kkk..........", "..kks........."]


def arm(b, punkte):
    strich(b, punkte, KRAKE_D, 2)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    froh = f >= FROH
    # Kartons werden der Reihe nach zu Geschenken
    for k, (x, y) in enumerate(KISTEN):
        t = PACKT + 12 + 14 * k
        fertig = f >= t
        kiste(bild, x, y, BUNT[k] if fertig else None)
        if fertig and (k > 1 or f < PACKT + 12 + 14 * (k + 2)):
            band_schleife(bild, x, y - 6 if y > 5 else 0, BUNT[k][1])
        if t - 12 <= f < t and (f // 2) % 2:            # Papier und Band wirbeln herum
            for q in range(7):
                w = f * 0.7 + q * 0.9
                bild.rechteck(round(x + 6 * math.cos(w)), round(y - 2 + 3.4 * math.sin(w)), 2, 1, BUNT[k][q % 2])
    # der Wichtel schwitzt, dann staunt er
    if f < DA:
        wichtel(bild, 8, 13, f, arme="vor" if (f // 5) % 2 else "")
        if (f // 4) % 3:
            bild.rechteck(2, 5 + (f // 4) % 3, 1, 2, (170, 226, 255))
            bild.rechteck(14, 4 + (f // 4 + 1) % 3, 1, 2, (170, 226, 255))
    else:
        wichtel(bild, 8, 13 - (huepft(f, 1, 8) if froh else 0), f, arme="hoch" if froh else "", froh=froh, staunt=SCHAUT <= f)
    # der Krake
    if f < KOMMT:
        return
    ky = wegpunkt(f, ((KOMMT, 26), (DA, 11)))           # er taucht hinter dem Tisch auf
    if f < PACKT:
        for s in (-1, 1):
            for q in range(3):
                arm(bild, [(CX + s * (2 + 2 * q), ky), (CX + s * (4 + 3 * q), ky + 2 + (f // 5 + q) % 2)])
        krake(bild, CX, ky, f)
    elif f < KNOTEN:                                    # alle Arme packen auf einmal
        n = min(3, (f - PACKT) // 14)
        for k, (x, y) in enumerate(KISTEN):
            s = -1 if x < CX else 1
            w = f * 0.8 + k * 1.7
            tx, ty = x - s * 3 + 2 * math.cos(w), y - 2 + 2 * math.sin(w)
            if k >= n - 1 or k == n:
                arm(bild, [(CX + s * 6, 10), (CX + s * 9, 11 + (k % 2) * 2 - 4 * (y < 10)), (tx, ty)])
            else:
                arm(bild, [(CX + s * 5, 10), (CX + s * (8 + (f // 3 + k) % 2), 12)])
        krake(bild, CX, 11, f, blick=-1 if n % 2 == 0 else 1)
    else:                                               # und schon sind sie zur Schleife verknotet
        hop = huepft(f, 1, 8) if froh else 0
        krake(bild, CX, 7 - hop, f, augen="zu" if f < KNOTEN + 16 else "unten" if SCHAUT <= f < FROH else "froh" if froh else "auf", mund="o" if KNOTEN + 16 <= f < FROH else "froh", flach=True)
        if f < KNOTEN + 16:                             # erst ein wildes Gewusel aus lauter Armen
            for k in range(7):
                w, v = f * 0.55 + k * 0.9, f * 0.4 + k * 1.7
                strich(bild, [(CX + 9 * math.cos(w), 11 + 3.2 * math.sin(w)), (CX + 4 * math.sin(v), 11 + 2 * math.cos(v)), (CX - 9 * math.cos(v), 11 + 3.2 * math.sin(w + 1))], KRAKE_D if k % 2 else KRAKE, 2)
        n = 0 if f < KNOTEN + 16 else 14
        for r, zeile in enumerate(SCHLEIFE):
            for q, c in enumerate(zeile):
                if c != "." and q < n:
                    farbe = {"k": KRAKE_D, "i": (140, 30, 112), "s": KRAKE_H, "n": (255, 150, 214)}[c]
                    for px in (CX - q, CX + q):
                        bild.setze(px, 7 + r - hop, farbe)
        zeichen(bild, f, "ausruf", KNOTEN + 18, 22, 50, 0, (255, 236, 90))
        if froh:
            herzchen(bild, 28, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)
