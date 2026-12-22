"""Der große Pinguin mit der dicken roten und das Küken mit der winzigen blauen Mütze rutschen aufeinander zu und stoßen zusammen, die Mützen fliegen hoch und landen vertauscht. Beide schauen verdutzt, lachen und watscheln mit der fremden Mütze weiter."""
from szene import eff, szene
from _pfad import pfad

NAME = "muetzentausch"
TITEL = "Der Mützentausch"
MODELL = "Opus 5.6"

HIMMEL, BERG, EIS, EIS_D = (5, 9, 44), (28, 52, 116), (228, 238, 255), (110, 160, 225)
F = {"p": (40, 62, 170), "w": (245, 248, 255), "k": (8, 8, 18), "o": (255, 125, 0), "g": (150, 158, 185), "l": (205, 212, 230), "r": (235, 15, 30), "y": (255, 215, 0),
     "b": (0, 170, 255), "m": (150, 10, 30)}
GROSS = [["..pppppp..", ".pppppppp.", ".pwwppwwp.", ".pwwppwwp.", ".pppoopppp"[:10], ".pwwwwwwp.", "ppwwwwwwpp", "p.wwwwww.p", ".pwwwwwwp.", "..oo..oo.."],
         ["..pppppp..", ".pppppppp.", ".pwwppwwp.", ".pwwppwwp.", ".pppooppp.", "ppwwwwwwpp", "p.wwwwww.p", "..wwwwww..", ".pwwwwwwp.", ".oo...oo.."]]
KLEIN = [[".gggggg.", "gwwggwwg", "gwwggwwg", "gggooggg", ".gggggg.", "ggllllgg", ".gllllg.", "..o..o.."],
         [".gggggg.", "gwwggwwg", "gwwggwwg", "gggooggg", ".gggggg.", "ggllllgg", ".gllllg.", ".o...o.."]]
RUTSCH_G = [".........pppp..", "..ppppppppwkpp.", "p.pppppppppppoo", "pppppppppppwwo.", ".ppwwwwwwwwww..", "oo..wwwwwwww..."]
RUTSCH_K = ["......ggg..", ".gggggwkgg.", "g.gggggggoo", "ggglllllgg.", "o..lllll..."]
DICK = ["....y....", "...rrr...", "..rrrrr..", ".rrrrrrr.", ".wwwwwww."]
WINZIG = ["..y..", ".bbb.", "bbbbb"]
WIRFT, BUMM, SITZT, LUGT, LACHT, GEHT, ENDE = 18, 58, 96, 122, 142, 180, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((15, 1), (49, 1), (62, 4)):
            b.setze(x, y, (150, 150, 190))
        for x, breit, oben in ((0, 9, 11), (52, 12, 11), (55, 6, 9)):
            b.rechteck(x, oben, breit, 14 - oben, BERG)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)


def augen(bild, x1, x2, y, blick, zu=False):
    """Zwei Pupillen im weißen Auge 2×2, blick 0 = links, 1 = rechts im Auge."""
    for x in (x1, x2):
        if zu:
            bild.rechteck(x, y, 2, 1, F["k"])
        else:
            bild.rechteck(x + blick, y, 1, 2, F["k"])


def steht(bild, f, wer, x, y, blick, zu=False, geht=False):
    zeilen = (GROSS if wer == "g" else KLEIN)[(f // 5) % 2 if geht else 0]
    x0, y0 = round(x) - len(zeilen[0]) // 2, y - len(zeilen) + 1
    bild.figur(x0, y0, zeilen, F)
    if wer == "g":
        augen(bild, x0 + 2, x0 + 6, y0 + 2, blick, zu)
    else:
        augen(bild, x0 + 1, x0 + 5, y0 + 1, blick, zu)
    return x0, y0


def muetze(bild, art, mitte, unten):
    z = DICK if art == "dick" else WINZIG
    bild.figur(round(mitte) - len(z[0]) // 2, round(unten) - len(z) + 1, z, F)


def extra(bild, f, leer):
    if f < WIRFT:                                       # sie entdecken einander
        hopp = (f // 6) % 2 if f > 8 else 0
        steht(bild, f, "g", 9, 13 - hopp, 1)
        steht(bild, f, "k", 55, 13 - (1 - hopp if f > 8 else 0), 0)
        muetze(bild, "dick", 9, 4 - hopp)
        muetze(bild, "winzig", 55, 6 - (1 - hopp if f > 8 else 0))
    elif f < SITZT:                                     # auf dem Bauch aufeinander zu, dann liegen sie benommen da
        gx = pfad(f, [(WIRFT, 9, 0), (BUMM, 23, 0), (BUMM + 8, 20, 0)])[0]
        kx = pfad(f, [(WIRFT, 55, 0), (BUMM, 36, 0), (BUMM + 8, 41, 0)])[0]
        gx, kx = round(gx), round(kx)
        bild.figur(gx - 7, 8, RUTSCH_G, F)
        bild.figur(kx - 5, 9, RUTSCH_K, F, spiegeln=True)
        if f < BUMM:
            muetze(bild, "dick", gx + 3, 8)
            muetze(bild, "winzig", kx - 2, 9)
            for k in range(2):                          # Eisspäne hinter ihnen
                if (f // 2 + k) % 2:
                    bild.setze(gx - 9 - 2 * k, 13 - k, EIS)
                    bild.setze(kx + 7 + 2 * k, 13 - k, EIS)
        else:
            p = min(1, (f - BUMM) / (SITZT - 8 - BUMM))
            hoch = 4 * p * (1 - p)
            muetze(bild, "winzig", 34 + (23 - 34) * p, 9 + (8 - 9) * p - 1.5 * hoch)
            muetze(bild, "dick", 26 + (39 - 26) * p, 8 + (10 - 8) * p - 5 * hoch)
            if f < BUMM + 10:                           # bumm!
                r = 2 + (f - BUMM) // 2
                for dx, dy in ((0, -1), (0.8, -0.6), (-0.8, -0.6), (1, 0.2), (-1, 0.2)):
                    bild.setze(31 + dx * r, 10 + dy * r, F["y"])
    else:
        geht = f >= GEHT
        lacht = LACHT <= f < GEHT
        hopp = (f // 5) % 2 if lacht else 0
        gx = pfad(f, [(SITZT, 20, 0), (GEHT, 20, 0), (ENDE - 6, 72, 0)])[0]
        kx = gx + 21 - max(0, min(7, (f - GEHT) * 0.2))
        blinzelt = f % 40 < 4 or lacht
        steht(bild, f, "g", gx, 13 - hopp, 1, blinzelt, geht)
        muetze(bild, "winzig", gx, 4 - hopp)
        hoch = 0 if f < LUGT else 2                     # die dicke Mütze rutscht dem Küken über die Augen, dann schiebt es sie hoch
        x0, y0 = steht(bild, f, "k", kx, 13 - (1 - hopp if lacht else 0), 1 if geht else 0, blinzelt, geht)
        muetze(bild, "dick", kx, y0 + 2 - hoch)


bilder = szene("kammer", [], [eff("frage", SITZT + 6, 20, 30, 2), eff("ausruf", LUGT + 2, 14, 31, 2), eff("herz", LACHT + 6, 28, 31, 5)], ende=ENDE, hinten=hinten, extra=extra)
