"""Die dünne Maus schlüpft in das erste Türchen des großen Adventskalenders, und eines nach dem anderen klappt auf und ist im Nu leer gefuttert. Aus dem letzten kommt sie kugelrund wieder heraus."""
from basis import klein_text
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "kalendermaus"
TITEL = "Die Kalendermaus"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (45, 20, 55), (120, 60, 14), (70, 32, 6)
KASTEN, SCHNEE, INNEN = (0, 95, 40), (235, 240, 255), (6, 4, 26)
ZAHL, KRUEMEL = (255, 255, 255), (230, 150, 40)
TUEREN = ((200, 0, 25), (0, 70, 200), (150, 0, 170), (200, 0, 25))
SUESSES = ((255, 200, 0), (255, 60, 140), (0, 220, 120), (255, 200, 0))
KX, TB = 10, 9                                      # linke Kante des Kalenders, Breite eines Türchens
MF = dict(gestalt("maeuschen")[1], d=(255, 110, 150), e=(205, 205, 220))
DUENN = [gestalt("maeuschen", "geht", k)[0] for k in range(2)]
# von Türchen zu Türchen runder (die Füße stehen immer auf Zeile 12)
RUNDER = (
    ["..aa.aa..", ".baabaab.", ".bbbbcbba", "bbbbbbbb.", "bbbbbbbd.", "abbbbbb.."],
    ["..aa.aa..", ".baabaab.", "bbbbbcbba", "bbbbbbbb.", "bbeeebbd.", "bbeeebbb.", "abbbbbb.."],
    ["..aa.aa..", ".baabaab.", "bbbbbcbba", "bbbbbbbb.", "bbeeebbd.", "bbeeebbb.", "bbeeebbb.", ".bbbbbb.."])
KUGELRUND = ["...aa..aa...", "..baabbaab..", ".bbbbbbbcbba", ".bbbbbbbbbb.", ".bbbeeeebbd.", ".bbeeeeeebb.", "abbeeeeeebb.",
             "a.bbeeeebb..", ".a.aa..aa..."]


def tuer(k):
    return KX + 1 + k * (TB + 1)


# Weg der Maus (linke Kante): vor jedem Türchen kurz stehen und futtern
AUF = (36, 74, 108, 142)                            # so klappen die Türchen auf
WEG = [(0, -9, 0), (28, 1, 0), (40, 1, 0), (48, tuer(0) - 3, 0), (62, tuer(0) - 3, 0), (68, tuer(0), 0), (78, tuer(1) - 4, 0),
       (98, tuer(1) - 4, 0), (112, tuer(2) - 4, 0), (132, tuer(2) - 4, 0), (146, tuer(3) - 4, 0), (166, tuer(3) - 4, 0), (172, tuer(3), 0)]
WEG_FUTTERT = (55, 88, 122, 156)                    # so ist das Süße weg
RAUS, DA = 178, 200


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        b.rechteck(KX, 2, 4 * (TB + 1) + 1, 11, KASTEN)
        b.rechteck(KX - 1, 1, 4 * (TB + 1) + 3, 2, SCHNEE)
        for k in range(4):
            b.rechteck(tuer(k), 4, TB, 9, TUEREN[k])
            klein_text(b, tuer(k) + 1, 6, str(21 + k), ZAHL)


def ausschnitt(bild, f, x, zeilen):
    """Die Maus im Kalender: nur dort zu sehen, wo ein Türchen offen steht."""
    y0 = 13 - len(zeilen)
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            if c != "." and any(f >= AUF[k] + 3 and tuer(k) + 1 <= x + dx < tuer(k) + TB for k in range(4)):
                bild.setze(x + dx, y0 + dy, MF[c])


def extra(bild, f, leer):
    for k in range(4):
        x0, u = tuer(k), f - AUF[k]
        if u < 0:
            continue
        bild.rechteck(x0, 4, TB, 9, INNEN)
        blatt = 5 if u < 3 else 1                   # das Türblatt klappt nach links weg
        bild.rechteck(x0, 4, blatt, 9, TUEREN[k])
        if f < WEG_FUTTERT[k]:
            bild.rechteck(x0 + 6, 10, 3, 3, SUESSES[k])
            bild.setze(x0 + 7, 11, (255, 255, 255))
        elif f < WEG_FUTTERT[k] + 9:                # es krümelt
            for i in range(4):
                bild.setze(x0 + 4 + (i * 3 + f // 3) % 5, 9 + (i + f // 2) % 4, KRUEMEL)
        else:
            bild.setze(x0 + 5, 12, KRUEMEL)
            bild.setze(x0 + 7, 12, KRUEMEL)
    x = round(pfad(f, WEG)[0])
    stufe = sum(f >= t + 6 for t in WEG_FUTTERT)
    laeuft = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
    if f < 68:                                      # noch dünn, draußen vor dem Kalender
        zeilen = DUENN[(f // 3) % 2 if laeuft else 0]
        bild.figur(x, 7, zeilen, MF)
    elif f < RAUS:
        ausschnitt(bild, f, x, DUENN[0] if stufe < 1 else RUNDER[min(2, stufe - 1)])
    else:                                           # mit einem Plopp heraus
        p = min(1, (f - RAUS) / (DA - RAUS))
        x = round(tuer(3) + (51 - tuer(3)) * p)
        huepf = 1 if f < DA and (f // 4) % 2 else 0
        bild.figur(x, 4 - huepf, KUGELRUND, MF)
        if f >= DA + 6 and (f // 8) % 3:            # satt und glücklich
            bild.figur(56, 0, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})


bilder = szene("kammer", [],
    [eff("stern", RAUS, 8, 56, 6)],
    ende=240, hinten=hinten, extra=extra)
