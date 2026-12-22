"""Mitten im Schnee steht ein großer roter Knopf, die Maus drückt darauf, und der Mond wird grün, sie drückt noch einmal, und der Schnee wird rosa. Beim dritten Mal wird es stockdunkel, und beim vierten Mal platzt das ganze Feuerwerk auf einmal."""
from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, hase
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "roter_knopf"
TITEL = "Der rote Knopf"
MODELL = "Opus 5.6"

NACHT, SCHWARZ = (20, 28, 104), (0, 0, 0)
WEISS, WEISS_D, ROSA, ROSA_D = (230, 236, 252), (130, 146, 200), (255, 120, 200), (190, 60, 150)
MOND, GRUEN = (255, 226, 120), (90, 235, 110)
KNOPF, KNOPF_H, SOCKEL, SOCKEL_D = (240, 30, 50), (255, 150, 150), (240, 200, 70), (170, 120, 40)
KX = 32                                                 # Mitte des Knopfs
D1, D2, D3, D4, ENDE = 42, 84, 124, 166, 250
DRUCK = (D1, D2, D3, D4)
FEUER = ((0, 11, 5, 0, 5), (2, 53, 5, 1, 5), (5, 32, 3, 2, 4), (12, 22, 4, 3, 4), (16, 37, 3, 0, 4), (30, 8, 4, 2, 4), (34, 57, 5, 3, 5), (38, 30, 4, 1, 4), (52, 37, 4, 2, 4), (54, 16, 4, 0, 4))
PAARE = (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)), ((255, 130, 220), (255, 240, 200)))


def dunkel(f):
    return D3 <= f < D4


def farben(f):
    """(Himmel, Mond, Schnee, Schatten) im Bild f."""
    if dunkel(f):
        return SCHWARZ, SCHWARZ, SCHWARZ, SCHWARZ
    zurueck = weich(f, D4 + 40, D4 + 60)
    g = weich(f, D1, D1 + 5) * (1 - zurueck)
    r = weich(f, D2, D2 + 5) * (1 - zurueck)
    return NACHT, mischen(MOND, GRUEN, g), mischen(WEISS, ROSA, r), mischen(WEISS_D, ROSA_D, r)


def hinten(bild, f, leer):
    himmel, mond, schnee, schatten = farben(f)
    for b, h, s, d in ((bild, himmel, schnee, schatten), (leer, NACHT, WEISS, WEISS_D)):
        b.rechteck(0, 0, 64, 14, h)
        b.rechteck(0, 14, 64, 1, s)
        b.rechteck(0, 15, 64, 1, d)
    if f < D3:
        scheibe(bild, 55, 5, 3.4, mond)
        for s in (-2, 1):
            bild.rechteck(55 + s, 4, 1, 1 if f % 50 in (20, 21, 22) else 2, (60, 40, 60))
        staunt = D1 + 4 < f < D1 + 24
        bild.rechteck(54, 7, 2, 2 if staunt else 1, (180, 70, 70))


def maus_ort(f):
    """Die Maus läuft an und springt viermal auf den Knopf; dazwischen steht sie daneben und schaut."""
    if f < 16:
        return -5 + 24 * weich(f, 0, 16), 13, f % 6 < 3
    for t in DRUCK:
        if t - 10 <= f < t:
            x, y = bogen((f - t + 10) / 10, 19, 13, KX, 9, 5)
            return x, y, False
        if t <= f < t + 6:
            return KX, 10, False
        if t + 6 <= f < t + 16:
            x, y = bogen((f - t - 6) / 10, KX, 9, 19, 13, 4)
            return x, y, False
    return 19, 13, False


def extra(bild, f, leer):
    finster = dunkel(f)
    gedrueckt = any(t <= f < t + 6 for t in DRUCK)
    if not finster:
        # das Feuerwerk platzt hinter allem
        for t, x, y, c, r in FEUER:
            strahlen(bild, f, D4 + t, x, y, PAARE[c], r, NACHT, 30)
        for k in range(3):                              # der gelbe Sockel
            bild.rechteck(KX - 5 - k // 2, 11 + k, 11 + 2 * (k // 2), 1, SOCKEL if k < 2 else SOCKEL_D)
        o = 10 if gedrueckt else 9
        bild.rechteck(KX - 4, o + 1, 9, 10 - o, KNOPF)
        if o == 9:
            bild.rechteck(KX - 3, 9, 7, 1, KNOPF)
            bild.rechteck(KX - 2, 9, 2, 1, KNOPF_H)
    x, y, lauf = maus_ort(f)
    # der Hase steht rechts und traut seinen Augen nicht
    hx = 44
    if finster:                                         # nur noch Augen im Dunkeln
        if f > D3 + 5 and f % 24 not in (8, 9, 10):
            for ax, ay in ((x + 1, y - 2), (x - 2, y - 2), (hx - 2, 9), (hx + 1, 9)):
                bild.rechteck(round(ax) - 1, round(ay) - 1, 2, 2, (255, 245, 170))
        return
    froh = f >= D4 + 10
    hase(bild, hx, 13 - (huepft(f, 3, 8) if froh else 0), f, links=True, froh=froh)
    maus(bild, x, y - (1 if lauf else 0) - (huepft(f, 3, 7) if f > D4 + 18 else 0), f)


bilder = gerafft(szene("kammer", [], [eff("frage", 18, 14, 19, 2), eff("ausruf", D1 + 8, 14, 44, 0), eff("ausruf", D2 + 8, 14, 44, 0), eff("herz", D4 + 50, 24, 25, 5)], ende=ENDE, hinten=hinten, extra=extra), 236)
