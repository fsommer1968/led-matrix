"""Ein kleiner Schneehügel wandert über das Feld, und der Hund läuft ihm bellend nach. Der Hügel hält an, der Hund schnuppert daran, und heraus schaut ein Maulwurf und setzt ihm ein Schneehäubchen auf die Nase."""
from szene import eff, szene
from _pfad import pfad

NAME = "wanderhuegel"
TITEL = "Der wandernde Hügel"
MODELL = "Opus 5.6"

HIMMEL, KANTE, SCHNEE, SPUR = (110, 160, 220), (250, 252, 255), (190, 205, 235), (140, 165, 215)
FELL, FLECK = (150, 70, 10), (60, 25, 5)
HF = {"b": FELL, "s": FELL, "o": FLECK, "k": (0, 0, 0), "n": (0, 0, 0), "w": (235, 225, 205), "z": (255, 60, 110)}
# der Hund, 13 breit, Blick nach rechts
STEHT = [".........oo..", "s.......obbo.", "s.......obkbn", ".bbbbbbbbbbb.", ".bbbbbbbbb...", ".bwwwwwwb....", ".b.b..b.b...."]
LAEUFT = [".........oo..", "........obbo.", "ss......obkbn", ".bbbbbbbbbbb.", ".bbbbbbbbb...", ".bwwwwwwb....", "b...bb...b..."]
BELLT = [".........oo..", "s.......obbbn", "s.......obk..", ".bbbbbbbbbbb.", ".bbbbbbbbb...", ".bwwwwwwb....", ".b.b..b.b...."]
SCHNUPPERT = [".............", "s............", "s........oo..", ".bbbbbbbobbo.", ".bbbbbbbobkbn", ".bwwwwwwbbbb.", ".b.b..b.b...."]
MAULWURF = ["..fffff..", ".fffffff.", ".fkfffkf.", ".fffpfff.", ".ffpppff.", "ppfffffpp", "ppfffffpp", ".fffffff."]
MF = {"f": (80, 62, 120), "k": (0, 0, 0), "p": (255, 120, 140)}
# Weg des Hügels (Mitte) und des Hundes (linke Kante)
HUEGEL = [(0, 8, 0), (12, 8, 0), (50, 30, 0), (60, 30, 0), (94, 50, 0), (240, 50, 0)]
HUND = [(0, -15, 0), (26, -15, 0), (56, 10, 0), (66, 10, 0), (98, 27, 0), (120, 27, 0), (128, 31, 0), (148, 31, 0), (156, 29, 0), (240, 29, 0)]
SCHNUPPER, KOMMT, OBEN, SETZT, SITZT = 120, 146, 158, 176, 188


def huegel(bild, x, wippt=0):
    for k, halb in enumerate((2, 4, 5, 6)):
        if k == 0 and wippt:
            halb = 3
        bild.rechteck(x - halb, 9 + k, 2 * halb + 1, 1, KANTE)
    bild.rechteck(x - 5, 12, 11, 1, SCHNEE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, SCHNEE)


def extra(bild, f, leer):
    hx = round(pfad(f, HUEGEL)[0])
    x = round(pfad(f, HUND)[0])
    laeuft = pfad(f, HUND)[0] != pfad(f + 1, HUND)[0]
    wandert = pfad(f, HUEGEL)[0] != pfad(f + 1, HUEGEL)[0]
    if hx > 9:                                      # hinter dem Hügel bleibt eine Spur
        bild.rechteck(4, 13, hx - 8, 1, SPUR)
    # der Maulwurf kommt oben aus dem Hügel
    if f >= KOMMT:
        hoch = min(8, round(8 * (f - KOMMT) / (OBEN - KOMMT)))
        for k in range(hoch):
            zeile = MAULWURF[k] if f < OBEN + 8 else MAULWURF[k].replace("pp", "..", 1) if MAULWURF[k][0] == "p" else MAULWURF[k]
            bild.figur(hx - 4, 11 - hoch + k, [zeile], MF)
        huegel(bild, hx)
        if f >= OBEN + 8:                           # der Arm mit dem Schnee auf der Pfote
            p = min(1, max(0, (f - SETZT) / (SITZT - SETZT)))
            if f < SITZT:
                px, py = pfad(p, [(0, hx - 7, 6), (0.5, hx - 7, 4), (1, x + 13, 6)])
            else:
                px, py = pfad(f, [(SITZT, x + 13, 6), (SITZT + 6, hx - 6, 5), (240, hx - 6, 5)])
                py -= 2 * ((f // 5) % 2) if f >= SITZT + 8 else 0
            px, py = round(px), round(py)
            bild.linie(hx - 4, 7, px + 1, py + 1, MF["f"])
            bild.rechteck(px, py, 2, 2, MF["p"])
            if f < SITZT:
                bild.rechteck(px - 1, py - 1, 3, 1, KANTE)
                bild.setze(px, py - 2, KANTE)
    else:
        huegel(bild, hx, wippt=wandert and (f // 3) % 2)
    if wandert:                                     # vorn stiebt der Schnee
        for k in range(3):
            if (f // 2 + k) % 3:
                bild.setze(hx + 7 + k, 12 - (f // 2 + k * 2) % 3, KANTE)
    # der Hund
    form = LAEUFT if laeuft and (f // 3) % 2 else STEHT
    if 98 <= f < SCHNUPPER or 58 <= f < 66:
        form = BELLT if (f // 4) % 2 else STEHT
    elif SCHNUPPER <= f < KOMMT + 2:
        form = SCHNUPPERT
    hopst = 0
    if f >= SITZT:
        hopst = 1 if f >= SITZT + 20 and (f // 4) % 2 else 0
        form = LAEUFT[:6] + [STEHT[6]] if (f // 4) % 2 else STEHT
    wippt = (f // 3) % 2 if SCHNUPPER + 8 <= f < KOMMT else 0
    bild.figur(x + wippt, 6 - hopst, form, HF)
    if f >= SITZT:                                  # das Häubchen auf der Nase
        bild.rechteck(x + 11, 7 - hopst, 3, 1, KANTE)
        bild.setze(x + 12, 6 - hopst, KANTE)
    if 98 <= f < SCHNUPPER - 4 and (f // 4) % 2 or 58 <= f < 66:    # wau
        for dx, dy in ((0, 0), (1, 0), (0, -2), (1, -3), (0, 2), (1, 3)):
            bild.setze(x + 15 + dx, 7 + dy, (255, 210, 0))


bilder = szene("kammer", [],
    [eff("frage", SCHNUPPER + 4, 20, 36, 0), eff("ausruf", KOMMT + 6, 14, 36, 0), eff("herz", SITZT + 14, 34, 33, 3)],
    ende=240, hinten=hinten, extra=extra)
