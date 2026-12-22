"""Der Wichtel hat nur ein einziges Geschenk und legt es auf den großen Kopierer, da kommen lauter gleiche Päckchen heraus. Doch dann springt der Kater auf das warme Glas, und plötzlich laufen lauter Kater durch die Werkstatt."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen, wichtel
from _raffen import gerafft
from _stell import stell, zimmer

NAME = "katzenkopie"
TITEL = "Die Katzenkopien"
MODELL = "Opus 5.6"

WAND = (30, 44, 116)
KASTEN, KASTEN_D, GLAS, SCHEIN = (214, 220, 240), (140, 150, 190), (60, 150, 190), (190, 255, 220)
MX, BREIT = 21, 18                                      # Kopierer: linke Kante und Breite
PLATZ = MX + BREIT // 2                                 # hier liegt, was kopiert wird
PAKET_K, SPRUNG = (40, 60, 80), 122                     # in diesen Bildern läuft das Licht (12 Bilder lang)
KATER_K, ENDE = (142, 160, 178, 196), 252
ZIEL_K = (59, 51, 16, 43)                               # hier setzen sich die vier Kopien, die dritte links neben den Wichtel


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))


def leuchtet(f):
    for t in PAKET_K + KATER_K:
        if t <= f < t + 12:
            return (f - t) / 12
    return None


def geschenk(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 4, 5, 5, (240, 50, 70))
    bild.rechteck(x, y - 4, 1, 5, (255, 225, 90))
    bild.setze(x - 1, y - 5, (255, 225, 90))
    bild.setze(x + 1, y - 5, (255, 225, 90))


def kopierer(bild, f):
    p = leuchtet(f)
    bild.rechteck(MX, 8, BREIT, 6, KASTEN)
    bild.rechteck(MX, 8, BREIT, 1, GLAS)
    bild.rechteck(MX, 12, BREIT, 2, KASTEN_D)
    bild.rechteck(MX + BREIT - 2, 9, 2, 5, (50, 56, 90))    # Auswurf rechts
    bild.rechteck(MX + 2, 10, 2, 1, (255, 70, 80) if p is None else (80, 230, 120))
    bild.rechteck(MX + 5, 10, 2, 1, (255, 215, 70))
    if p is not None:                                   # der helle Balken wandert unter dem Glas
        x = MX + round((BREIT - 4) * p)
        bild.rechteck(x, 8, 4, 1, (255, 255, 255))
        for k in range(3):
            bild.rechteck(x + 1, 7 - k, 2, 1, SCHEIN)


def extra(bild, f, leer):
    # Kopien laufen hinter dem Gerät hervor
    for n, t in enumerate(PAKET_K):                     # drei gleiche Päckchen rutschen nach rechts
        u = f - t - 8
        if u >= 0:
            ziel = 60 - 7 * n
            x = 36 + (ziel - 36) * weich(u, 0, 14)
            if f >= KATER_K[0] - 4:                     # Platz für die Kater: weiter hinaus
                x += 34 * weich(f, KATER_K[0] - 8, KATER_K[0] + 8)
            geschenk(bild, x, 13)
    for n, t in enumerate(KATER_K):
        u = f - t - 8
        if u >= 0 and n != 2:
            p = min(1, u / (22, 16, 0, 10)[n])
            zeichne_kater(bild, f, 34 + (ZIEL_K[n] - 34) * p, p, False)
    kopierer(bild, f)
    u = f - KATER_K[2] - 8
    if u >= 0:                                          # einer läuft vorn um das Gerät herum
        p = min(1, u / 24)
        zeichne_kater(bild, f, 41 + (ZIEL_K[2] - 41) * p, p, True)
    # das Original oder der Kater auf dem Glas
    wx = 6 - 12 * (1 - weich(f, 2, 20))
    if f < 24:
        geschenk(bild, wx + 6, 12)
    elif f < SPRUNG:
        x, y = bogen((f - 24) / 12, 12, 12, PLATZ, 7, 4)
        geschenk(bild, x, max(5, y))
    if f >= SPRUNG - 22:                                # der Kater kommt und springt hinauf
        p = weich(f, SPRUNG - 22, SPRUNG - 8)
        if p < 1:
            stell(bild, "kater", -7 + 20 * p, 13, "geht", (f // 4) % 2)
        elif f < SPRUNG + 6:
            x, y = bogen((f - SPRUNG + 8) / 14, 13, 13, PLATZ, 7, 4)
            stell(bild, "kater", x, max(6, y), "springt", 0)
        else:
            stell(bild, "kater", PLATZ, 7, "sitzt", (f // 9) % 2)
    if SPRUNG <= f < SPRUNG + 16:                       # das Geschenk fliegt vom Glas
        x, y = bogen((f - SPRUNG) / 16, PLATZ, 7, 72, 13, 6)
        geschenk(bild, x, max(5, y))
    # der Wichtel staunt und verschwindet zwischen den Katern
    staunt = f >= KATER_K[0] + 10
    y = 13 - (huepft(f, 2, 7) if any(t + 8 <= f < t + 18 for t in PAKET_K) else 0)
    wichtel(bild, wx, y, f, froh=not staunt and 50 < f < SPRUNG - 20)


def zeichne_kater(bild, f, x, p, links):
    if p < 1:
        stell(bild, "kater", x, 13, "geht", (f // 3) % 2, links=links)
    else:
        stell(bild, "kater", x, 13, "sitzt", (f // 9) % 2, links=x > 30)


bilder = gerafft(szene("kammer", [], [eff("ausruf", KATER_K[0] + 12, 14, 6, 0), eff("frage", KATER_K[1] + 12, 16, 6, 0)], ende=ENDE, hinten=hinten, extra=extra), 253)
