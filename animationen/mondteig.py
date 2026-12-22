"""Der kleine Engel sticht aus dem Vollmond Sterne aus wie Plätzchen aus einem Teig und hängt sie an den dunklen Himmel, die Krümel werden zu lauter winzigen Sternchen. Vom Mond bleibt nur die Sichel übrig, und darin schläft er zufrieden ein."""
import math

from szene import schnarchen, szene
from _pfad import pfad

NAME = "mondteig"
TITEL = "Der Mondteig"
MODELL = "Opus 5.6"

HIMMEL, MOND, FLECK, KERN, STERN = (5, 6, 32), (255, 226, 120), (232, 190, 78), (255, 250, 200), (255, 205, 20)
FORM = ["..s..", "sssss", ".sss.", ".s.s."]
AUSSTECHER = [".gg.gg.", "gg...gg", "g.....g", ".g...g.", ".gg.gg."]
SILBER = (170, 215, 255)
EF = {"y": (255, 220, 60), "g": (255, 140, 0), "h": (225, 180, 150), "k": (20, 10, 20), "m": (190, 0, 30), "w": (245, 245, 255), "f": (90, 160, 255)}
# Blick nach links zum Mond; gezeichnet mit Blick nach rechts und gespiegelt
KOPF = {"offen": ["..yyy...", "........", "..gggg..", ".gghhhh.", ".gghkhh.", "..ghhhh."],
        "froh": ["..yyy...", "........", "..gggg..", ".gghhhh.", ".gghkhk.", "..ghmmh."],
        "zu": ["..yyy...", "........", "..gggg..", ".gghhhh.", ".gghkkh.", "..ghhhh."]}
LEIB = (["f..www..", "ffwwwww.", ".ffwwwww", "..wwwww."], ["...www..", "f.wwwww.", "fffwwwww", ".fwwwww."])
CX, CY, RAD = 11.5, 7.5, 7.4                            # der Mond
# linke obere Ecke des Ausstechers im Mond, Mitte des Sterns am Himmel
STICHE = (((13, 1), (60, 1)), ((14, 6), (51, 3)), ((9, 4), (42, 1)), ((11, 10), (33, 3)))
START, JE = 26, 34                                      # erster Stich; so lange dauert ein Stern
KRUEMEL, SICHEL, LIEGT, ENDE = 168, 184, 204, 250


def im_mond(x, y):
    return (x - CX) ** 2 + (y - CY) ** 2 <= RAD * RAD


def in_sichel(x, y):
    return im_mond(x, y) and (x - CX - 4.6) ** 2 + (y - CY + 0.6) ** 2 > 6.4 ** 2


LOECHER = [{(x0 + i, y0 + j) for j, z in enumerate(FORM) for i, c in enumerate(z) if c == "s"} for (x0, y0), _z in STICHE]
REST = [(x, y) for y in range(16) for x in range(4, 20) if im_mond(x, y) and not in_sichel(x, y) and not any((x, y) in m for m in LOECHER)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for y in range(16):                             # der volle Mond in Streifen
            xs = [x for x in range(0, 24) if im_mond(x, y)]
            if xs:
                b.rechteck(xs[0], y, len(xs), 1, MOND)
        for x, y in ((7, 5), (8, 5), (6, 10), (7, 10), (7, 11)):
            b.setze(x, y, FLECK)


def stern(bild, x, y, f, k=0):
    bild.figur(x, y, FORM, {"s": STERN})
    bild.rechteck(x + 2, y + 1, 1, 2, KERN if (f // 9 + k) % 4 else STERN)


def engel(bild, x, y, f, kopf, links):
    bild.figur(x, y, KOPF[kopf] + LEIB[(f // 6) % 2], EF, spiegeln=links)


def ort(f):
    """(x, y) des Engels (linke obere Ecke) und ob er nach links schaut."""
    weg = [(0, 34, 3), (START - 14, 26, 3)]
    for k, ((x0, y0), (sx, sy)) in enumerate(STICHE):
        t = START + k * JE
        y = min(5, y0 + 1)
        weg += [(t - 5, x0 + 8, y), (t + 6, x0 + 8, y), (t + 18, sx - 11, sy + 2), (t + 22, sx - 11, sy + 2)]
    weg += [(KRUEMEL, 21, 4), (LIEGT - 10, 21, 4), (LIEGT, 11, 2), (ENDE, 11, 2)]
    return pfad(f, weg)


def extra(bild, f, leer):
    # die Löcher im Mond
    for k, loch in enumerate(LOECHER):
        if f >= START + k * JE + 6:
            for x, y in loch:
                bild.setze(x, y, HIMMEL)
    # der Rest zerbröselt und fliegt als Sternchen davon
    if f >= KRUEMEL:
        for n, (x, y) in enumerate(REST):
            t = KRUEMEL + (n * 7) % 14
            u = f - t
            if u < 0:
                continue
            bild.setze(x, y, HIMMEL)
            if n % 3 == 0:                              # jeder dritte Krümel wird ein winziger Stern
                p = min(1, u / 22)
                p = 1 - (1 - p) ** 2
                zx, zy = 24 + (n * 23 + n * n) % 39, 7 + (n * n * 5 + n * 3) % 8
                bild.setze(x + (zx - x) * p, y + (zy - y) * p - 5 * p * (1 - p), STERN if p < 1 or (f // 11 + n * n) % 4 else (120, 100, 50))
    # die fertigen Sterne am Himmel
    for k, ((x0, y0), (sx, sy)) in enumerate(STICHE):
        t = START + k * JE
        if f >= t + 20:
            stern(bild, sx - 2, sy - 1, f, k)
            u = f - t - 20
            if u < 8:                                   # er blitzt auf
                for i in range(4):
                    w = math.pi / 4 + i * math.pi / 2
                    bild.setze(sx + (3 + u // 3) * math.cos(w), sy + 0.5 + (3 + u // 3) * math.sin(w), (255, 255, 255))
    # der Engel
    x, y = ort(f)
    schwebt = round(0.6 * math.sin(f * 0.16)) if f < LIEGT - 8 else 0
    phase = (f - START) % JE if START - 8 <= f < START + len(STICHE) * JE else None
    k = (f - START) // JE
    if f >= LIEGT:                                      # er liegt in der Sichel und schläft
        bild.figur(round(x), round(y) + 1 + (f // 24) % 2, KOPF["zu"], EF)
        bild.rechteck(round(x), 9, 7, 1, EF["w"])
        bild.rechteck(round(x) - 1, 10, 8, 2, EF["w"])
        bild.rechteck(round(x) - 2, 8, 2, 2, EF["f"])
        if f >= LIEGT + 6:
            schnarchen(bild, f, 21, 4)
        return
    links = f < START + 7 or f >= KRUEMEL - 6 or phase is not None and (phase < 7 or phase >= 24)
    ex, ey = round(x), round(y) + schwebt
    engel(bild, ex, ey, f, "froh" if phase is not None and 20 <= phase < 28 or KRUEMEL + 6 <= f < LIEGT else "offen", links)
    # Arm mit Ausstecher oder Stern
    if START - 12 <= f < START + len(STICHE) * JE - 10:
        if f < START:
            k, phase = 0, f - START + JE
        if phase >= JE - 12:                            # unterwegs zum nächsten Stich
            k, phase = k + 1, phase - JE
        if phase < 7 and k < len(STICHE):
            (x0, y0), _z = STICHE[k]
            hx, hy = ex - 1, ey + 7
            zx, zy = (x0 - 1, y0) if phase >= -4 else (ex - 8, ey + 4)
            bild.linie(hx + 1, hy, zx + 6, zy + 3, EF["w"])
            bild.setze(zx + 6, zy + 3, EF["h"])
            if 0 <= phase < 6:
                zy += (0, 0, 1, 1, 0, 0)[phase]
            bild.figur(zx, zy, AUSSTECHER, {"g": SILBER})
        elif 7 <= phase < 20:                           # den Stern trägt er vor sich her
            stern(bild, ex + 8, ey + 3 if phase < 18 else ey + 2, f)
            bild.setze(ex + 8, ey + 7, EF["h"])


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
