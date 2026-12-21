"""Ein Pinguin brütet sein Ei aus, der andere findet eine rote Christbaumkugel, hält sie auch für ein Ei und setzt sich darauf. Als nebenan ein Küken schlüpft und aus der Kugel nichts kommt, schiebt die Robbe ein Bäumchen heran, und er hängt sie stolz daran auf."""
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "kugelbrueter"
TITEL = "Das rote Ei"
MODELL = "Opus 5.6"

EI, EISCHATTEN, KUGEL, GLANZ, GOLD = (255, 245, 215), (190, 175, 140), (230, 0, 20), (255, 150, 150), (255, 200, 0)
TANNE, STAMM, SCHNEE = (0, 120, 45), (100, 60, 30), (240, 245, 255)
ROT, RF = gestalt("pinguin", "steht")
GEHT = [gestalt("pinguin", "geht", k)[0] for k in range(2)]
JUBELT = [gestalt("pinguin", "jubelt", k)[0] for k in range(2)]
BLAU, BF = gestalt("pinguin_blau", "steht")
ROBBE = [gestalt("robbe", "geht", k)[0] for k in range(2)]
ROBBE_STEHT, OF = gestalt("robbe", "steht")
KUEKEN = [".kkk.", ".kwko", "ggggg", "ggggg", ".o.o."]
KF = {"k": (70, 75, 105), "w": (255, 255, 255), "g": (165, 170, 190), "o": (255, 150, 0)}
NEST, HALM = (120, 75, 30), (175, 120, 50)
N1, N2 = 1, 19                                      # linke Kanten der beiden Nester, je 9 breit
SETZT1, TRAEGT, SETZT2, SCHLUEPFT, PRUEFT, KOMMT, DA, HOLT, HAENGT = 18, 26, 44, 98, 116, 126, 168, 174, 196
BAUM_X = 42                                         # hier bleibt das Bäumchen stehen (Mitte)
# Wege (linke Kante, Hüpfhöhe steckt in y)
BLAU_WEG = [(0, 10, 3), (SETZT1, 10, 3), (SETZT1 + 5, 6, 0), (SETZT1 + 10, 2, 2), (SCHLUEPFT, 2, 2), (SCHLUEPFT + 5, 6, 0), (SCHLUEPFT + 10, 10, 3), (240, 10, 3)]
ROT_WEG = [(0, 40, 3), (12, 34, 3), (TRAEGT, 34, 3), (SETZT2, 26, 3), (SETZT2 + 5, 23, 0), (SETZT2 + 10, 20, 2), (PRUEFT, 20, 2),
           (PRUEFT + 5, 24, 0), (PRUEFT + 10, 28, 3), (HOLT, 28, 3), (HOLT + 8, 19, 2), (HAENGT - 4, 28, 3), (240, 28, 3)]


def kugel(bild, x, y):
    """Kugel 5×5, oben mit goldener Kappe; (x, y) linke obere Ecke."""
    bild.rechteck(x + 1, y, 3, 5, KUGEL)
    bild.rechteck(x, y + 1, 5, 3, KUGEL)
    bild.setze(x + 1, y + 1, GLANZ)
    bild.setze(x + 2, y - 1, GOLD)


def ei(bild, x):
    bild.rechteck(x + 1, 6, 2, 6, EI)
    bild.rechteck(x, 7, 4, 4, EI)
    bild.setze(x + 3, 10, EISCHATTEN)


def nest(bild, x):
    bild.rechteck(x, 11, 9, 1, HALM)
    bild.rechteck(x + 1, 12, 7, 1, NEST)
    bild.setze(x, 10, HALM)
    bild.setze(x + 8, 10, HALM)


def baum(b, x):
    for k, halb in enumerate((0, 1, 2, 3, 2, 3, 4, 4, 5)):
        b.rechteck(x - halb, 3 + k, 2 * halb + 1, 1, TANNE)
    b.rechteck(x - 1, 12, 3, 1, STAMM)
    b.rechteck(x, 2, 1, 2, GOLD)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, (200, 215, 240))
        for x, y in ((14, 1), (53, 3)):
            b.setze(x, y, (150, 150, 190))


def extra(bild, f, leer):
    # das Bäumchen, von der Robbe geschoben
    if f >= KOMMT:
        bx = round(pfad(f, [(KOMMT, 72, 0), (DA, BAUM_X, 0)])[0])
        baum(bild, bx)
        r = ROBBE[(f // 5) % 2] if f < DA else ROBBE_STEHT
        bild.figur(bx + 6, 13 - len(r), r, OF, spiegeln=True)
    # links: Ei, blauer Pinguin, dann das Küken
    if f < SCHLUEPFT:
        ei(bild, N1 + 2)
    elif f < SCHLUEPFT + 200:
        hupf = (f // 5) % 2 if f < PRUEFT or f >= HAENGT else 0
        bild.figur(N1 + 2, 6 - hupf, KUEKEN, KF)
    x, y = pfad(f, BLAU_WEG)
    sitzt = SETZT1 + 10 <= f < SCHLUEPFT
    wackelt = 1 if SCHLUEPFT - 14 <= f < SCHLUEPFT and (f // 3) % 2 else 0
    bild.figur(round(x) + wackelt, round(y), BLAU[:9] if sitzt else BLAU, BF, spiegeln=f < SETZT1 or f >= SCHLUEPFT + 10)
    nest(bild, N1)
    # rechts: die Kugel und der rote Pinguin
    x, y = pfad(f, ROT_WEG)
    x, y = round(x), round(y)
    if f < TRAEGT:
        kugel(bild, 28, 8)
    elif f < SETZT2:
        kugel(bild, x - 6, 7)
    elif f < HOLT + 8:
        kugel(bild, N2 + 2, 6)
    elif f < HAENGT:
        kugel(bild, x + 8, 5)
    laeuft = f < 12 or TRAEGT <= f < SETZT2 or HOLT + 8 <= f < HAENGT - 4
    sitzt = SETZT2 + 10 <= f < PRUEFT
    links = f < SETZT2 or PRUEFT + 10 <= f < HOLT
    if f >= HAENGT:
        bild.figur(x, 3 - (f // 6) % 2, JUBELT[(f // 4) % 2], RF)
        kugel(bild, BAUM_X - 2, 7)
        if (f // 5) % 3 == 0:                       # die Kugel glitzert
            bild.setze(BAUM_X - 1, 8, (255, 255, 255))
    else:
        bild.figur(x, y, GEHT[(f // 4) % 2] if laeuft else ROT[:9] if sitzt else ROT, RF, spiegeln=links)
    nest(bild, N2)


bilder = szene("kammer", [],
    [eff("frage", 12, 14, 45, 2), eff("note", 62, 22, 30, 4), eff("stern", SCHLUEPFT, 8, 5, 4),
     eff("frage", PRUEFT + 12, 24, 38, 1), eff("stern", HAENGT, 8, 42, 9)],
    ende=240, hinten=hinten, extra=extra)
