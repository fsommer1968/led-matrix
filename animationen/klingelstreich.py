"""Drei Mäuse klingeln beim Bären und verstecken sich kichernd hinter dem Schneehügel, der Bär in der Schlafmütze macht auf und sieht niemanden, noch einmal, und wieder ist keiner da. Beim dritten Mal bleibt die Tür zu, sie wundern sich, da steht der Bär riesengroß hinter ihnen, lacht und hält ihnen einen Teller Kekse hin."""
from szene import szene
from _beiwerk import BAER, BAERF, ausruf, frage, herz
from _buehne import SCHATTEN, draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "klingelstreich"
TITEL = "Klingelstreich beim Bären"
MODELL = "Opus 5.6"

HIMMEL = (30, 44, 124)
SCHNEE = (226, 234, 250)
WAND, WAND_D, TUER = (196, 92, 74), (150, 62, 66), (70, 160, 90)
TX = 13                                                 # Mitte der Tür
HX = 47                                                 # Mitte des Schneehügels
# (Klingeln, Weglaufen, Tür auf, Tür zu, wieder los)
RUNDEN = ((18, 24, 44, 66, 72), (86, 92, 108, 130, 136))
KLINGEL3, WARTEN, BAER_DA, BUH, KEKSE, ENDE = 150, 160, 178, 192, 210, 254
MUETZE = ["......ww", ".vvvvvww", ".vvvvvv.", "wwwwwwww"]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, schnee=SCHNEE)
    for b in (bild, leer):
        for x, y in ((36, 1), (45, 3), (61, 1)):
            b.setze(x, y, (190, 205, 250))
        b.rechteck(2, 2, 26, 12, WAND)                  # das Haus
        b.rechteck(0, 0, 30, 2, SCHNEE)
        for y in (5, 8, 11):
            b.rechteck(2, y, 26, 1, WAND_D)
        b.rechteck(22, 4, 5, 4, (255, 210, 100))        # Fenster
        b.rechteck(24, 4, 1, 4, WAND_D)
        b.rechteck(TX - 6, 2, 13, 12, (236, 206, 160))   # Türrahmen
        b.rechteck(TX - 5, 3, 11, 11, TUER)
        b.setze(TX + 4, 9, (255, 220, 90))
        b.rechteck(TX + 7, 7, 1, 2, (255, 230, 120))    # Klingelknopf


def baer(b, x, y, f, blick=0, froh=False, muetze=True):
    z = list(BAER)
    if blick:
        z[2] = "bkbbbbkbbb" if blick < 0 else "bbbkbbbbkb"
    if froh and (f // 9) % 2 or zu(f, 50, 16) and not blick:
        z[2] = "bbnbbbbnbb"
    if froh:
        z[5] = ".bbbkkbbb."
    if muetze:
        z = z[1:]
    mal(b, x, y, z, BAERF)
    if muetze:
        mal(b, x, y - 9, MUETZE[1:] if y < 13 else MUETZE, {"v": (90, 130, 255), "w": (255, 255, 255)})


def huegel(b):
    for k, br in enumerate((25, 23, 19, 13)):
        b.rechteck(HX - br // 2, 13 - k, br, 1, SCHNEE)
    b.rechteck(30, 14, 34, 1, SCHNEE)                   # was unter dem Boden wäre, verschwindet
    b.rechteck(30, 15, 34, 1, SCHATTEN)


def klingelt(b, f, t):
    if t <= f < t + 12 and (f // 2) % 2:
        for dx, dy in ((9, -3), (10, -4), (9, 2), (10, 3), (10, 0), (11, 0)):
            b.setze(TX + dx, 7 + dy, (255, 235, 120))


def extra(bild, f, leer):
    # die Tür und der Bär
    offen = None
    for k, (kl, _, auf, zu_, _) in enumerate(RUNDEN):
        klingelt(bild, f, kl)
        if auf <= f < zu_:
            offen = k
    klingelt(bild, f, KLINGEL3)
    if offen is not None:
        auf, zu_ = RUNDEN[offen][2:4]
        bild.rechteck(TX - 5, 3, 11, 11, (255, 214, 120))
        u = f - auf
        blick = -1 if u < 7 else 1 if u < 15 else 0
        y = 13
        baer(bild, TX + 0.5, y, f, blick=blick)
        if u > 8:
            frage(bild, 31, 3) if offen == 0 else ausruf(bild, 31, 3)
    # die drei Mäuse laufen hin und her
    def platz(k):
        """Ort der Maus k: (x, y, links, läuft)."""
        nah, fern = 24 + 6 * k, HX - 7 + 7 * k
        if f < RUNDEN[0][0] - 4:
            return nah + 44 * (1 - weich(f, 0, 14)), 13, True, True
        folge = [(RUNDEN[0][1], RUNDEN[0][4]), (RUNDEN[1][1], RUNDEN[1][4]), (KLINGEL3 + 6, None)]
        x, links = nah, True
        for hin, zurueck in folge:
            if f >= hin:
                p = weich(f, hin, hin + 16)
                x, links = nah + (fern - nah) * p, False
                if zurueck and f >= zurueck:
                    q = weich(f, zurueck, zurueck + 12)
                    x, links = fern + (nah - fern) * q, True
        return x, 13, links, True

    versteckt = any(h + 14 <= f < z for h, z in ((RUNDEN[0][1], RUNDEN[0][4] + 2), (RUNDEN[1][1], RUNDEN[1][4] + 2))) or f >= KLINGEL3 + 20
    schon = f >= BUH
    if f >= BAER_DA:                                    # riesengroß steht er hinter ihnen
        y = 24 - 12 * weich(f, BAER_DA, BUH - 2)
        baer(bild, HX + 0.5, y, f, froh=f > BUH + 6)
    for k in range(3):
        x, y, links, _ = platz(k)
        if versteckt:
            if schon:                                   # sie springen hoch und drehen sich um
                x = (HX - 9, HX - 16, HX + 13)[k] if f > BUH + 12 else x + ((HX - 9, HX - 16, HX + 13)[k] - x) * weich(f, BUH, BUH + 12)
                y = 13 - (huepft(f - BUH, 5, 12) if f < BUH + 12 else huepft(f + 5 * k, 2, 8) if f > KEKSE + 8 else 0)
                links = k == 2
            else:
                y = 10 + (1 if (f // 5 + k) % 2 else 0)  # die Köpfe über dem Hügel, sie kichern
                links = True
        else:
            y = 13 - huepft(f + 3 * k, 1, 4)
        maus(bild, x, y, f, links=links, versatz=9 * k)
    huegel(bild)
    if schon:
        for k in range(3):                              # vor dem Hügel stehen sie jetzt
            x = (HX - 9, HX - 16, HX + 13)[k]
            if f > BUH + 12:
                y = 13 - (huepft(f + 5 * k, 2, 8) if f > KEKSE + 8 else 0)
                maus(bild, x, y, f, links=k == 2, versatz=9 * k)
    if WARTEN + 8 < f < BAER_DA + 6:
        frage(bild, 33, 3)
    if BUH <= f < BUH + 14:
        ausruf(bild, 38, 0)
        ausruf(bild, 56, 0)
    if f >= KEKSE:                                      # der Teller mit den Keksen
        p = weich(f, KEKSE, KEKSE + 8)
        y = 13 - round(p)
        bild.rechteck(HX - 6, y, 13, 1, (120, 180, 255))
        for k in range(3):
            bild.rechteck(HX - 5 + 4 * k, y - 2, 3, 2, (250, 190, 90))
            bild.setze(HX - 4 + 4 * k, y - 2, (140, 76, 40))
        if f > KEKSE + 12:
            herz(bild, 34, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
