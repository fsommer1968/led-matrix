"""Der Kater liegt im langen Zauberkasten, die Maus zieht ihn in der Mitte auseinander, da laufen die beiden Hälften in verschiedene Richtungen davon, vorn der Kopf und hinten die strampelnden Beine. Sie schiebt sie wieder zusammen, doch falsch herum, erst um Mitternacht macht es puff, und alles stimmt."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _form import glanz
from _gestalten import maus
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zimmer
from _strahlen import strahlen
from _truhe import kater
from _zutaten import puff

NAME = "zauberkasten"
TITEL = "Der geteilte Kater"
MODELL = "Opus 5.6"

WAND, VORHANG = (70, 20, 60), (150, 24, 60)
KASTEN, KASTEN_D, GOLD = (70, 90, 230), (44, 56, 160), (255, 210, 70)
FELL, PFOTE = (255, 140, 40), (255, 244, 226)
ZAUBERT, TEILT, OFFEN, LAUFEN, FORT, WIEDER, FALSCH, KITZELT, KNALL, GANZ, ENDE = 14, 30, 46, 66, 90, 96, 126, 134, 172, 182, 254
MITTE = 33


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 134, 74), (130, 74, 44))
    for b in (bild, leer):                              # roter Vorhang links und rechts
        for x0 in (0, 58):
            for k in range(6):
                b.rechteck(x0 + k, 0, 1, 14, VORHANG if k % 3 else (104, 14, 46))
        b.rechteck(0, 0, 64, 1, GOLD)
    for n, (t, x, y) in enumerate(((KNALL + 6, 13, 6), (KNALL + 18, 53, 4), (KNALL + 38, 13, 6), (KNALL + 50, 53, 4))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 120), (110, 230, 140), (110, 180, 255), (255, 200, 60))[n]), 5, WAND, 26)


def haelfte(b, x, f, kopf, rollt, augen="auf", kitzel=False, strampelt=False):
    """Kastenhälfte, 11 breit, Mitte bei x: kopf = True hat rechts den Kopf, sonst links die Hinterpfoten."""
    x = round(x)
    y = 6
    b.rechteck(x - 5, y, 11, 6, KASTEN)
    b.rechteck(x - 5, y, 11, 1, (150, 170, 255))
    b.rechteck(x - 5, y + 5, 11, 1, KASTEN_D)
    offen = -5 if kopf else 5                           # Schnittkante
    b.rechteck(x + offen, y, 1, 6, GOLD)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + 3 + dy, GOLD)
    for dx in (-3, 3):                                  # Rollen
        b.rechteck(x + dx - 1, 12, 2, 2, (220, 226, 250))
        b.setze(x + dx - (f // 3) % 2 if rollt else x + dx, 12, (120, 128, 180))
    if kopf:
        katerkopf(b, x + 9, 11, 1, zu_=augen == "zu", zunge=augen == "zunge")
        if augen == "weit":
            b.rechteck(x + 7, 7, 2, 1, (120, 255, 120))
            b.rechteck(x + 10, 7, 2, 1, (120, 255, 120))
    else:                                               # Pfoten und Schwanz
        s = (f // 3) % 2 if strampelt or kitzel else 0
        b.rechteck(x - 8, 8 - s, 3, 2, FELL)
        b.rechteck(x - 9, 7 - s, 1, 3, PFOTE)
        b.rechteck(x - 8, 11 - (1 - s if strampelt or kitzel else 0), 3, 1, FELL)
        b.rechteck(x - 9, 10 - (1 - s if strampelt or kitzel else 0), 1, 2, PFOTE)
        w = (f // 6) % 2
        for k in range(4):
            b.setze(x - 6 - k // 2 - (w if k > 1 else 0), 6 - k, FELL)


def hut(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 1, (190, 200, 240))
    b.rechteck(x - 1, y - 2, 3, 2, (90, 80, 150))
    b.rechteck(x - 1, y - 1, 3, 1, (240, 60, 90))


def extra(bild, f, leer):
    # wo die beiden Hälften sind
    if f < LAUFEN:
        ab = 9 * weich(f, TEILT, OFFEN)
        xl, xr = MITTE - 5 - ab, MITTE + 5 + ab
    elif f < WIEDER:
        p = (f - LAUFEN) / (FORT - LAUFEN)
        xl, xr = MITTE - 14 - 40 * p * p - 6 * p, MITTE + 14 + 40 * p * p + 6 * p
    else:                                               # sie kommen von der falschen Seite wieder
        p = weich(f, WIEDER, FALSCH)
        xl, xr = 80 - (80 - 49) * p, -16 + (25 + 16) * p
    # die Maus zaubert, verbeugt sich in der Lücke, rennt hinterher und schiebt von links
    hopp = verbeugt = links = False
    if f < OFFEN:
        mx = 12 + (MITTE - 12) * weich(f, TEILT + 4, OFFEN)
        hopp = f > TEILT + 4
    elif f < FORT - 10:
        mx = MITTE
        verbeugt = f < LAUFEN and (f // 8) % 2 == 0
        links = f >= LAUFEN and (f // 7) % 2 == 0
    elif f < WIEDER:
        mx, links, hopp = MITTE - 42 * (f - FORT + 10) / (WIEDER - FORT + 10), True, True
    elif f < KNALL + 8:
        mx, hopp = xr - 9, f < FALSCH
    else:
        mx, links = 44, True
    my = 13 - ((f // 3) % 2 if hopp else huepft(f, 2, 8) if f > GANZ + 10 else 0)
    maus(bild, mx, my, f, links=links, zu_=verbeugt or f > GANZ + 10 and (f // 9) % 2 == 1)
    hut(bild, round(mx) + (1 if links else -1), my - 5 + (1 if verbeugt else 0))
    if f < GANZ - 4:
        kitzel = KITZELT <= f < KNALL and (f // 14) % 2 == 0
        if TEILT <= f < OFFEN + 8:
            augen = "weit"
        elif f >= KITZELT:
            augen = "zunge" if kitzel else "zu"
        else:
            augen = "auf"
        rollt = TEILT <= f < OFFEN or LAUFEN <= f < FALSCH
        haelfte(bild, xl, f, False, rollt, kitzel=kitzel, strampelt=LAUFEN <= f < FALSCH)
        haelfte(bild, xr, f, True, rollt, augen)
    else:                                               # der ganze Kater, wieder richtig herum
        froh = f > GANZ + 10
        kater(bild, 31, 13 - (huepft(f, 2, 9) if froh else 0), f, augen="zu" if (f // 12) % 3 == 1 else "auf", maul="zunge" if froh else "zu")
    puff(bild, MITTE + 1, 8, f - KNALL, 18, (255, 240, 250), 16)
    puff(bild, MITTE + 1, 8, f - KNALL - 3, 16, (220, 190, 255), 10)
    if ZAUBERT <= f < TEILT:                            # der Zauberstab
        bild.linie(15, 9, 17, 7 - (f // 4) % 2, (255, 255, 255))
        glanz(bild, 0 if (f // 3) % 2 else 9, 19, 3, GOLD)
    if LAUFEN + 2 <= f < FORT - 8:
        ausruf(bild, MITTE, 0)
    if KITZELT <= f < KNALL:
        frage(bild, 9, 2)
    if f > GANZ + 14:
        herz(bild, 37, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
