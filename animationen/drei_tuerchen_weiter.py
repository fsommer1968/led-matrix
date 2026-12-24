"""Die Maus klopft am ersten Türchen, da sitzt der Bär in der Badewanne, und sie wird nass gespritzt. Hinter dem zweiten ist es stockdunkel, und zwei grüne Augen schauen sie an, schnell wirft sie es wieder zu. Hinter dem dritten steht ein Christbaum mit lauter Geschenken, und sie hüpft hinein."""
from szene import szene
from _beiwerk import ausruf
from _form import tannenbaum
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import lampen
from _schatulle import tafel
from _setzkasten import herzchen
from _stell import zimmer
from _truhe import Ausschnitt
from _wunderkammer import schaubaer
from _zettelkasten import klopfstriche, paeckchen

NAME = "drei_tuerchen_weiter"
TITEL = "Welches Türchen ist das richtige?"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (92, 54, 130), (206, 128, 76), (134, 80, 60)
T = (0, 23, 46)                                         # linke Spalten der drei Türchen, je 17 breit
FARBEN = ((214, 44, 66), (40, 110, 220), (30, 150, 84))
K1, AUF1, ZU1, K2, AUF2, ZU2, K3, AUF3, REIN, ENDE = 18, 30, 72, 88, 100, 126, 154, 166, 186, 262


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)
    for b in (bild, leer):
        for x, c in zip(T, FARBEN):
            tuer(b, x, c)


def tuer(b, x, c):
    tafel(b, x, x + 16, 0, 13, c)
    b.rechteck(x + 13, 7, 2, 2, (255, 214, 60))


def offen(b, x, innen):
    """Türrahmen mit Einblick; das Türblatt klebt schmal am linken Rand."""
    b.rechteck(x, 0, 17, 14, (255, 190, 80))
    b.rechteck(x + 1, 1, 15, 13, innen)


def extra(bild, f, leer):
    # erstes Türchen: der Bär in der Wanne
    if AUF1 <= f < ZU1:
        offen(bild, T[0], (120, 206, 236))
        spritzt = AUF1 + 12 <= f < ZU1 - 8
        schaubaer(bild, 8, 10 - (1 if spritzt and (f // 4) % 2 else 0), f, blick=1, staunt=f < AUF1 + 12, froh=spritzt)
        bild.rechteck(2, 9, 13, 4, (255, 120, 160))
        bild.rechteck(3, 13, 2, 1, (255, 190, 80))
        bild.rechteck(12, 13, 2, 1, (255, 190, 80))
        bild.rechteck(1, 9, 15, 1, (255, 190, 210))
        for k, x in enumerate((2, 5, 11, 14)):          # Schaum
            bild.rechteck(x - 1, 7 + (f // 9 + k) % 2, 3, 2, (250, 252, 255))
        if spritzt:                                     # dicke Tropfen fliegen zur Maus
            for k in range(4):
                u = (f + 6 * k) % 24 / 24
                bild.rechteck(round(13 + 9 * u), round(6 + 5 * u - 14 * u * (1 - u)), 2, 2, (214, 242, 255))
    # zweites Türchen: zwei Augen im Dunkeln
    if AUF2 <= f < ZU2:
        offen(bild, T[1], (16, 12, 40))
        if f > AUF2 + 7:
            weit = f > AUF2 + 12
            for x in (25, 33):                          # riesige Katzenaugen mit schmaler Pupille
                bild.rechteck(x, 4 if weit else 6, 5, 5 if weit else 1, (130, 255, 110))
                if weit:
                    for ex in (x, x + 4):
                        bild.setze(ex, 4, (16, 12, 40))
                        bild.setze(ex, 8, (16, 12, 40))
                    bild.rechteck(x + 2 - (f // 9 % 3 == 1), 5, 1, 3, (16, 12, 40))
    # drittes Türchen: der Christbaum
    if f >= AUF3:
        offen(bild, T[2], (110, 40, 60))
        tannenbaum(Ausschnitt(bild, 47, 1, 61, 13), 54, 1, 11)
        lampen(bild, ((53, 4), (56, 5), (52, 7), (55, 8), (50, 10), (53, 11), (57, 10), (58, 8)), f)
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1)):
            bild.setze(54 + dx, 1 + dy, (255, 226, 80))
        paeckchen(bild, 57, 13, 5, 3, (90, 170, 255), (255, 214, 60), False)
    # die Maus
    nass = AUF1 + 18 <= f < ZU1 + 10
    if f < ZU1 + 6:
        mx = wegpunkt(f, ((0, 34), (K1, 20)))
        links = True
    elif f < ZU2 + 12:
        mx, links = 19.6, False
    else:
        mx, links = wegpunkt(f, ((ZU2 + 12, 20), (K3 - 2, 43), (AUF3 + 8, 43), (REIN, 49))), False
    hop = 0
    if f < K1 or ZU2 + 12 < f < K3 - 2:
        hop = (f // 3) % 2
    elif AUF2 + 12 <= f < AUF2 + 22 or AUF1 + 2 <= f < AUF1 + 12:
        hop = huepft(f, 3, 5)
    elif f >= REIN:
        hop = huepft(f, 2, 9)
    elif f > AUF3:
        hop = huepft(f, 3, 7)
    maus(bild, mx, 13 - hop, f, links=links, schal=(90, 210, 255) if not nass else (60, 120, 230))
    if nass:                                            # sie tropft
        for k in range(3):
            bild.setze(round(mx) - 3 + 3 * k, 9 + (f // 2 + 3 * k) % 5, (110, 190, 255))
    for t, seite, x in ((K1, 1, 17), (K2, -1, 23), (K3, -1, 46)):
        if t <= f < t + 11:
            klopfstriche(bild, x, 8, seite * -1, (f // 3) % 2 == 0)
    if AUF2 + 12 <= f < ZU2:
        ausruf(bild, 20, 1)
    if f > REIN + 8:
        herzchen(bild, 42, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
