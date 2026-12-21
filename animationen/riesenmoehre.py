"""Der Hase zieht an der Möhre im Schnee, doch sie rührt sich nicht, und auch zusammen mit dem Fuchs klappt es nicht. Erst als die kleine Maus mithilft, flutscht eine riesige Möhre heraus, und alle plumpsen auf den Rücken."""
from szene import gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "riesenmoehre"
TITEL = "Die Riesenmöhre"
MODELL = "Opus 5.6"

ORANGE, DUNKEL, KRAUT, KANTE = (255, 100, 0), (190, 55, 0), (0, 170, 40), (250, 252, 255)
GELB = (255, 210, 0)
HF, FF = gestalt("hase")[1], gestalt("fuchs")[1]
MF = dict(gestalt("maeuschen")[1], d=(255, 110, 150))
HSATZ = [gestalt("hase", "satz", k)[0] for k in range(2)]
HASE, _ = gestalt("hase", "steht")
HZIEHT, _ = gestalt("hase", "frisst")
HFRISST = [gestalt("hase", "frisst", k)[0] for k in range(2)]
FGEHT = [gestalt("fuchs", "geht", k)[0] for k in range(2)]
FUCHS, _ = gestalt("fuchs", "steht")
FSITZT, _ = gestalt("fuchs", "sitzt")
MGEHT = [gestalt("maeuschen", "geht", k)[0] for k in range(2)]
MAUS, _ = gestalt("maeuschen", "steht")
BUESCHEL = ["g...g...g", ".g.ggg.g.", "..ggggg..", "...ggg...", "..ooooo.."]
MOEHRE = ["g..gg....................",
          ".g..gooood...............",
          "..ggoooodoooo............",
          "gggggooodooooodoo........",
          "..gggoooooooodoooodo.....",
          ".gg.goooooooooooodooooo..",
          "g..g.oooooooooooooooooooo"]
OF = {"g": KRAUT, "o": ORANGE, "d": DUNKEL}
MX = 48                                             # hier schaut das Kraut aus dem Schnee
HASE_X, FUCHS_X, MAUS_X = 41, 28, 20
ZIEHT1, FUCHS_DA, ZIEHT2, MAUS_DA, ZIEHT3, FLUTSCH, AUFSTEHEN = 26, 76, 80, 126, 130, 156, 184


def zug(f, start, ende):
    """So weit lehnen sie sich beim Ziehen zurück: 0 bis 2 Pixel, in Rucken."""
    return (0, 1, 2, 2, 1, 0)[(f - start) // 3 % 6] if start <= f < ende else 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def frage(bild, x, y=0):
    for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
        bild.setze(x + dx, y + dy, GELB)


def auf_dem_ruecken(zeilen):
    return list(reversed(zeilen))


def extra(bild, f, leer):
    n = zug(f, ZIEHT1, 52) or zug(f, ZIEHT2, 104) or zug(f, ZIEHT3, FLUTSCH)
    if f < FLUTSCH:
        bild.figur(MX - n, 8, BUESCHEL, OF)
        # die Maus kommt zuletzt, der Fuchs als Zweiter
        if f >= 106:
            x = pfad(f, [(106, -9, 0), (MAUS_DA, MAUS_X, 0)])[0]
            bild.figur(round(x) - n, 7, MGEHT[(f // 3) % 2] if f < MAUS_DA else MAUS, MF)
        if f >= 54:
            x = pfad(f, [(54, -17, 0), (FUCHS_DA, FUCHS_X, 0)])[0]
            bild.figur(round(x) - n, 6, FGEHT[(f // 4) % 2] if f < FUCHS_DA else FUCHS, FF)
        if f < 22:
            bild.figur(round(-12 + 50 * f / 22), 8 - (f // 4) % 2, HSATZ[(f // 4) % 2], HF)
        else:
            bild.figur(HASE_X - n, 5, HZIEHT if n or ZIEHT1 <= f < 52 or f >= ZIEHT2 and f < 104 or f >= ZIEHT3 else HASE, HF)
        if 54 <= f < 72:
            frage(bild, 50, 1)
        elif 106 <= f < 122:
            frage(bild, 50, 1)
            frage(bild, 35)
        return
    u = f - FLUTSCH
    v = f - AUFSTEHEN
    if v >= 0:                                      # die Maus läuft hinter den anderen vorbei und hüpft auf die Möhre
        mx, my = pfad(v, [(0, 1, 7), (22, 34, 7), (27, 40, 0), (32, 46, 1), (60, 46, 1)])
        bild.figur(round(mx), round(my), MGEHT[(f // 3) % 2] if v < 22 else MAUS, MF)
    # die Möhre schießt aus dem Schnee und bleibt liegen
    y = 13 if u < 2 else 13 - 4 * (u - 1) if u < 5 else 1 + (u - 5) if u < 10 else 6
    y = max(1, min(13, y))
    mx = 39 + max(0, 6 - max(0, u - 2))
    for dy, z in enumerate(MOEHRE):
        if y + dy < 13:
            bild.figur(mx, y + dy, [z], OF)
    if u < 16:                                      # Schnee spritzt
        for k in range(9):
            sy = 12 - u * (1 + k % 3) * 0.7 + u * u * 0.09
            if sy < 13:
                bild.setze(51 + (k - 4) * (1 + u * 0.35), sy, KANTE)
    if v < 0:                                       # alle drei purzeln nach hinten
        w = min(1, u / 7)
        hoch = round(12 * w * (1 - w))
        zappelt = (f // 4) % 2
        bild.figur(round(41 - 14 * w), 8 - hoch, auf_dem_ruecken(HSATZ[zappelt]), HF)
        bild.figur(round(28 - 18 * w), 6 - hoch, auf_dem_ruecken(FGEHT[zappelt]), FF)
        bild.figur(round(20 - 19 * w), 7 - hoch, auf_dem_ruecken(MGEHT[0]), MF)
        for k, x in enumerate((6, 19, 33)):
            if u > 8 and (f // 4 + k) % 3:
                bild.figur(x, 1 + k % 2, [".x.", "xxx", ".x."], {"x": GELB})
    else:                                           # dann wird gefuttert, die Maus sitzt obenauf
        bild.figur(31, 5, HFRISST[(f // 4) % 2], HF)
        bild.figur(18, 5, FSITZT, FF)
        if v > 34 and (f // 8) % 3:
            bild.figur(34, 0, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
