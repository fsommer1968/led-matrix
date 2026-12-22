"""Der Bär trägt mühelos ein riesiges Paket auf einer Tatze, doch das winzige daneben bekommt er nicht vom Fleck, er zieht und schiebt, dass der Schweiß tropft. Da zupft die Maus an der Schleife, und mit einem Puff steht ein ganzer Elefant da."""
from szene import szene
from _beiwerk import baer, ausruf, frage, tropfen
from _buehne import huepft, weich
from _figurinen import paket
from _form import mal
from _gestalten import maus
from _manege import herzen, note
from _raffen import gerafft
from _stell import zimmer, zu
from _tiere import ELEFANT, ELEFANTF
from _zutaten import puff

NAME = "winzigpaket"
TITEL = "Das schwerste Päckchen der Welt"
MODELL = "Opus 5.6"

WAND = (40, 60, 136)
KX = 33                                                 # hier liegt das winzige Päckchen
ABSTELLEN, ZURUECK, ZIEHT, SCHIEBT, MATT, MAUS, ZUPFT, PUFF, ENDE = 44, 58, 70, 104, 134, 144, 160, 168, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 92, 80), (92, 54, 62), 14)
    for b in (bild, leer):
        b.rechteck(39, 2, 10, 1, (150, 92, 80))          # ein Regal mit zwei Kugeln
        b.rechteck(41, 0, 2, 2, (240, 80, 90))
        b.rechteck(45, 0, 2, 2, (250, 200, 80))


def gross(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 6, y - 9, 13, 10, (235, 60, 90))
    b.rechteck(x - 1, y - 9, 3, 10, (255, 220, 90))
    b.rechteck(x - 6, y - 5, 13, 2, (255, 220, 90))
    b.rechteck(x - 3, y - 11, 3, 2, (255, 220, 90))
    b.rechteck(x + 1, y - 11, 3, 2, (255, 220, 90))


def extra(bild, f, leer):
    gx = 14 + 42 * weich(f, 0, ABSTELLEN - 6) if f < ABSTELLEN else 56
    gy = 10 + (f // 6) % 2 if f < ABSTELLEN - 6 else 10 + 3 * weich(f, ABSTELLEN - 6, ABSTELLEN)
    gross(bild, gx, gy)
    da = f >= PUFF
    if not da:
        y = 13
        wackel = 1 if ZIEHT < f < MATT and (f // 2) % 9 == 0 else 0
        paket(bild, KX + wackel, y, 4, 3, (90, 230, 150), (255, 90, 160))
    # der Bär
    schreck = PUFF <= f < PUFF + 22
    froh = f >= PUFF + 26
    y = 13
    if f < ABSTELLEN:
        bx = gx - 14
        y -= (f // 6) % 2
        bild.rechteck(round(bx) + 4, y - 3 if f > ABSTELLEN - 6 else y - 2, 5, 2, (190, 114, 54))
        for k in range(2):                              # er pfeift vergnügt
            u = (f + 14 * k) % 28
            if f > 8 and u < 20:
                note(bild, bx - 7 - u // 5, 5 - u // 5, (255, 235, 130))
    elif f < ZIEHT:
        bx = 42 - (42 - KX + 9) * weich(f, ABSTELLEN, ZIEHT - 2)
    elif f < SCHIEBT:                                   # er zieht: hoch damit!
        bx = KX - 9 - (1 if (f // 4) % 2 else 0)
        bild.rechteck(bx + 4, 10 - (f // 4) % 2, 5, 2, (190, 114, 54))
    elif f < MATT:                                      # und nun schieben
        bx = KX - 8 + (1 if (f // 4) % 2 else 0)
        bild.rechteck(bx + 4, 11, 3, 2, (190, 114, 54))
    else:
        bx = KX - 8 - 14 * weich(f, MATT, MATT + 12)
    if froh:
        y -= huepft(f, 2, 8)
    baer(bild, bx, y, f, froh=froh, schreck=schreck, zu_=ZIEHT + 6 < f < MATT and (f // 10) % 3 > 0)
    if ZIEHT + 4 < f < MATT + 8:
        tropfen(bild, f, round(bx) + 6, 3)
        tropfen(bild, f + 4, round(bx) - 6, 4, weit=-1)
    if ZIEHT + 12 < f < SCHIEBT:
        ausruf(bild, KX + 6, 3)
    if MATT + 2 <= f < ZUPFT:
        frage(bild, KX - 10, 1)
    # die Maus zieht an der Schleife
    if f >= MAUS:
        x = 66 - (66 - KX - 7) * weich(f, MAUS, ZUPFT - 4) if f < ZUPFT else KX + 7 + 1.5 * weich(f, ZUPFT, PUFF)
        if da:
            x = KX + 9 + 3 * weich(f, PUFF, PUFF + 8)
            x = 47 if f > PUFF + 8 else x
        if not da:
            maus(bild, x, 13 - ((f // 4) % 2 if f < ZUPFT - 4 else 0), f, links=True)
            if f >= ZUPFT:
                bild.rechteck(KX + 2, 10, round(x) - KX - 4, 1, (255, 90, 160))
    if da:
        z = list(ELEFANT)
        if froh and (f // 9) % 2 or zu(f, 48):
            z[3] = z[3].replace("k", "b")
        h = 0
        if froh and (f // 14) % 2:                      # er trompetet
            z[4], z[5], z[6], z[7] = "bbbbbeeeeebbbbbb", "b.bbbeeeeebbb.bb", "b.bbbbeebbbzz...", "d.bbbbbbbbbzz..."
        if f > PUFF + 3:
            mal(bild, KX + 1, 13 - h, z, ELEFANTF)
        puff(bild, KX + 1, 8, f - PUFF, 14, (255, 250, 235), 12)
        # die Maus winkt vor dem großen Paket
        if f > PUFF + 10:
            maus(bild, 45.5, 13 - huepft(f + 4, 2, 7), f, links=True)
        if schreck and f > PUFF + 6:
            ausruf(bild, 19, 1)
    if froh:
        herzen(bild, f, PUFF + 28, ((20, 4),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
