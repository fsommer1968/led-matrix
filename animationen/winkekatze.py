"""Der Kater sitzt vor der goldenen Winkekatze und winkt zurück, erst zaghaft, dann im gleichen Takt. Um Mitternacht klatschen beide die Pfoten aneinander, dass es Glückstaler regnet, und die Winkekatze zwinkert ihm zu."""
import math

from szene import blume, eff, szene
from _pfad import pfad

NAME = "winkekatze"
TITEL = "Die Winkekatze"
MODELL = "Opus 5.6"

HIMMEL, SIMS, KANTE, ROT = (5, 7, 38), (70, 32, 6), (120, 60, 14), (230, 20, 40)
KF = {"o": (255, 96, 0), "s": (160, 46, 0), "k": (8, 10, 20), "w": (255, 235, 210), "n": (255, 110, 140)}
KATER = ["..o.......o..", "..oo.....oo..", "..ooosssooo..", "..ooooooooo..", "..ooooooooo..", "..owwwnwwwo..", "...owwwwwo...", "....ooooo....", "...oowwwoo...", "...oowwwoo...", "s..oowwwoo...",
         "s.ooowwwooo..", "sooooooooooo."]
WF = {"g": (255, 200, 20), "h": (255, 244, 170), "r": ROT, "k": (30, 12, 0), "d": (196, 116, 0), "w": (255, 255, 255)}
KATZE = [".g.......g.", ".gg.....gg.", ".grgggggrg.", ".ggggggggg.", ".ggggggggg.", ".gghhkhhgg.", "..ghhhhhg..", "..rrrwrrr..", "..ggggggg..", ".ggghhhggg.", ".ggghdhggg.", ".ggghdhggg.", ".ggghhhggg.", "rrrrrrrrrrr"]
TALER = ([".ggg.", "ghhhg", "ghdhg", "ghhhg", ".ggg."], [".g.", "ghg", "gdg", "ghg", ".g."], ["h", "h", "h", "h", "h"], [".g.", "ghg", "gdg", "ghg", ".g."])
KX, WX = 13, 37                                         # linke Kanten der beiden
TAKT = 16                                               # so lange dauert ein Winken der Winkekatze
SIEHT, ZAGHAFT, SCHIEF, GLEICH, ZWOELF, ZWINKERT, ENDE = 12, 30, 54, 80, 116, 186, 218
REGEN = ((128, 30, 12), (136, 55, 12), (143, 8, 12), (153, 31, 10), (160, 60, 12), (166, 3, 12), (178, 30, 8))      # (Bild, Spalte, Zeile, auf der der Taler liegen bleibt)
KLATSCH = (124, 149, 174)                               # hier treffen sich die Pfoten
FEUERWERK = ((ZWOELF - 2, 6, 5, (255, 60, 60)), (ZWOELF + 4, 57, 5, (60, 220, 255)), (ZWOELF + 38, 6, 5, (80, 255, 90)), (ZWOELF + 60, 57, 5, (255, 80, 220)))


def hinten(bild, f, leer):
    for b in (bild, leer):                              # die Fensterbank vor dem Nachthimmel
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, SIMS)
    for t, x, y, farbe in FEUERWERK:
        blume(bild, f, t, x, y, farbe, 4)


def arm(bild, schulter, pfote, farbe, ballen):
    """Ein Arm, zwei Pixel dick, mit runder Pfote 3×3."""
    (sx, sy), (px, py) = schulter, pfote
    n = max(abs(px - sx), abs(py + 1 - sy), 1)
    for i in range(n + 1):
        x, y = int(sx + (px - sx) * i / n + 0.5), int(sy + (py + 1 - sy) * i / n + 0.5)
        bild.rechteck(x, y, 1, 2, farbe)
        bild.rechteck(x - (1 if px < sx else 0), y, 2, 1, farbe)
    bild.rechteck(px - 1, py - 1, 3, 3, farbe)
    bild.setze(px, py, ballen)


def klatscht(f):
    """0 = Pfoten auseinander, 1 = sie treffen sich."""
    return max([0] + [max(0, 1 - abs(f - t) / 5) for t in KLATSCH])


def winken(f, t0, takt):
    """0 = Pfote oben, 1 = nach unten gewinkt; wie bei der Winkekatze: runter und wieder rauf."""
    return (1 - math.cos((f - t0) * 2 * math.pi / takt)) / 2


def extra(bild, f, leer):
    k = klatscht(f)
    # die goldene Winkekatze winkt unermüdlich
    n = winken(f, 0, TAKT)
    wx, wy = pfad(k, [(0, 34, round(3 + 4 * n)), (1, 32, 4)])
    arm(bild, (WX + 1, 9), (round(wx), round(wy)), WF["g"], WF["h"])
    bild.figur(WX, 1, KATZE, WF)
    zwinkert = ZWINKERT <= f < ZWINKERT + 20 and (f // 5) % 4 != 3
    for n_, ax in enumerate((WX + 3, WX + 7)):
        if zwinkert and n_ == 0:
            bild.rechteck(ax - 1, 5, 3, 1, WF["k"])
        elif f >= KLATSCH[0] - 4 and f < ZWINKERT - 6:
            bild.rechteck(ax - 1, 5, 2, 1, WF["k"])
        else:
            bild.rechteck(ax, 4, 1, 2, WF["k"])
    # der Kater
    if f < SIEHT:
        blick = 0
    elif f < SIEHT + 12:
        blick = 1
    elif f < ZAGHAFT + 24:
        blick = 1 if (f // 8) % 3 else -1               # schaut sich verlegen um
    else:
        blick = 1
    pfote = None
    if ZAGHAFT <= f < SCHIEF - 4:                       # nur ein kleines bisschen
        u = f - ZAGHAFT
        hoch = pfad(u, [(0, 0, 0), (6, 2, 0), (10, 1, 0), (14, 2, 0), (18, 2, 0), (22, 0, 0)])[0]
        pfote = (KX + 11, round(10 - hoch))
    elif SCHIEF <= f < GLEICH:                          # mutiger, aber noch gegen den Takt
        hoch = min(1, (f - SCHIEF) / 6)
        pfote = (KX + 12, round(9 - hoch * (4 - 3 * winken(f, SCHIEF, 11))))
    elif f >= GLEICH:                                   # im gleichen Takt
        pfote = (KX + 13, round(3 + 4 * winken(f, 0, TAKT)))
    froh = f >= GLEICH + 16
    bild.figur(KX, 1, KATER, KF)
    for ax in (KX + 4, KX + 8):
        if froh and f < ZWINKERT - 6 or f >= ZWINKERT + 12 or f % 70 < 3:
            bild.rechteck(ax - (1 if ax < KX + 6 else 0), 5, 2, 1, KF["k"])
        else:
            bild.rechteck(ax + blick, 4, 1, 2, KF["k"])
    if pfote:
        px, py = pfad(k, [(0, *pfote), (1, 29, 4)])
        arm(bild, (KX + 8, 9), (round(px), round(py)), KF["o"], KF["w"])
    for t in KLATSCH:                                   # patsch!
        u = f - t
        if 0 <= u < 9:
            for dx, dy in ((-5, 1), (-2, 0), (3, 0), (6, 1)) if u < 4 else ((-6, 0), (7, 0)):
                bild.setze(30 + dx, dy, (255, 255, 230) if u % 4 < 2 else (255, 210, 60))
    taler(bild, f)


def taler(bild, f):
    for i, (t, x, unten) in enumerate(REGEN):           # Glückstaler regnen und bleiben liegen
        if f < t:
            continue
        y = -3 + (f - t) * 0.8
        if y < unten - 1:
            form = TALER[((f - t) // 3 + i) % 4]
            bild.figur(x - len(form[0]) // 2, round(y) - 2, form, WF)
        else:
            bild.rechteck(x - 2, unten + 1, 5, 1, WF["g"])
            bild.rechteck(x - 1, unten, 3, 1, WF["w"] if (f // 8 + i) % 6 == 0 else WF["h"])


bilder = szene("kammer", [], [eff("frage", SIEHT + 2, 14, 30, 0), eff("herz", ZWINKERT + 7, 26, 30, 4)], ende=ENDE, hinten=hinten, extra=extra)
