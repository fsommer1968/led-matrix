"""Hinter dem großen Geschenk schauen zwei Hasenohren, eine Bommelmütze und ein Geweih hervor, und die Maus stellt für die drei Gäste drei Kekse hin. Da klappt das Geschenk auf, und dahinter sitzt nur der kleine Bär, mit der Mütze auf dem Kopf, den Hasenohren in der einen und dem Geweih in der anderen Tatze. Verlegen stellt er alles ab und isst alle drei Kekse auf."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import mal, strich
from _fundgrube import kleinkeks
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF, hut
from _setzkasten import herzchen
from _stell import zimmer, zu

NAME = "drei_gaeste"
TITEL = "Drei Gäste, ein Bär"
MODELL = "Opus 5.6"

WAND = (52, 40, 120)
KARTON, HELL, BAND = (30, 160, 150), (90, 216, 200), (255, 90, 120)
BX = 43                                                 # Mitte des Bären, links und rechts davon hält er die beiden Dinge
OHREN = ["ww.ww", "wp.pw", "wp.pw", "wp.pw", "wwwww"]
GEWEIH = ["g..g.g..g", "gg.g.g.gg", ".ggg.ggg.", "...g.g...", "..ggggg.."]
DF = {"w": (255, 255, 255), "p": (255, 140, 175), "g": (250, 214, 140), "b": (120, 200, 255)}
ZEIGT, HOLT, BRINGT, STEHT, KLAPPT, AUF, ISST, ENDE = (26, 40, 54), 68, 92, 114, 126, 140, (180, 200, 220), 278
KEKSE = (17, 21, 25)
LEGT, LIEGT = 160, 172                                  # verlegen stellt er alles neben sich


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 90, 60), (100, 56, 50))


def baerchen(b, y, f, isst, froh):
    z = list(BAERCHEN)
    if zu(f, 50, 14) or froh and (f // 9) % 2:
        z[2] = "bobbbob" if froh else "bbbbbbb"
    if AUF - 4 <= f < AUF + 14:
        z[3], z[4] = "bbnnnbb", ".bkkkb."
    if isst and (f // 3) % 2:
        z[4] = ".bbkbb."
    mal(b, BX + 0.5, y, z, BCF)


def extra(bild, f, leer):
    froh = f >= ISST[2] + 18
    offen = f >= KLAPPT
    # der Bär mit seinen drei Verkleidungen
    n = next((k for k, t in enumerate(ZEIGT) if t <= f < t + 10), None)
    def wackelt(k):
        return 1 if n == k and (f // 2) % 2 or k == 1 and froh and (f // 9) % 2 else 0
    ab = round(6 * weich(f, LEGT, LIEGT))
    if offen:                                           # die Arme sieht man erst, wenn der Karton aufklappt
        tief = weich(f, LEGT, LIEGT)
        if tief < 1:
            for s in (-1, 1):
                strich(bild, [(BX + s * 4 - (s < 0), 11), (BX + (10.5 if s > 0 else -10.5) * (1 - 0.3 * tief), 8 + 4 * tief)], (190, 114, 54), 2)
        baerchen(bild, 13, f, any(t + 12 <= f < t + 24 for t in ISST), froh)
    hut(bild, BX, 6 - wackelt(1), "pudel")
    mal(bild, BX - 9.5, 7 - wackelt(0) + ab, OHREN, DF)
    mal(bild, BX + 11.5, 7 - wackelt(2) + ab, GEWEIH, DF)
    # der große Karton; seine Vorderwand klappt nach vorn um
    hoch = 7 if f < KLAPPT else round(7 * (1 - ((f - KLAPPT) / (AUF - KLAPPT)) ** 2)) if f < AUF else 0
    if hoch:
        bild.rechteck(BX - 15, 14 - hoch, 33, hoch, KARTON)
        bild.rechteck(BX - 15, 14 - hoch, 33, 1, HELL)
        for x in (BX - 6, BX + 6):
            bild.rechteck(x, 14 - hoch, 2, hoch, BAND)
    else:
        bild.rechteck(BX - 15, 14, 33, 1, KARTON)
        for x in (BX - 6, BX + 6):
            bild.rechteck(x, 14, 2, 1, BAND)
    # die Maus zählt, holt den Teller und staunt
    teller = f >= BRINGT
    tx = wegpunkt(f, ((BRINGT, -8), (STEHT, 21)))
    if teller:
        bild.rechteck(round(tx) - 6, 13, 13, 1, (210, 222, 255))
        for k, x in enumerate(KEKSE):
            t = ISST[k]
            if f < t:
                kleinkeks(bild, x + round(tx) - 21, 11)
            elif f < t + 14:
                x, y = bogen((f - t) / 14, x, 11, BX - 4, 9, 4.6)
                kleinkeks(bild, x, y)
    mx = wegpunkt(f, ((0, -4), (18, 14), (60, 14), (HOLT + 14, -6), (BRINGT, -18), (STEHT, 11), (STEHT + 12, 9)))
    hop = 2 if n is not None else huepft(f, 3, 9) if AUF - 4 <= f < AUF + 14 else huepft(f, 2, 9) if froh else 0
    maus(bild, mx, 13 - hop, f, links=60 <= f < BRINGT - 4, schal=(255, 214, 60))
    if AUF - 4 <= f < AUF + 18:
        ausruf(bild, 16, 2)
    if froh:
        herzchen(bild, 9, 2 + (f // 10) % 2)
        herzchen(bild, 21, 4 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
