"""Kurz vor Mitternacht dampft die kleine Lok ganz verschneit durch die stille Nacht in den Tunnel. Während sie im Berg verschwunden ist, beginnt das neue Jahr, und auf der anderen Seite kommt sie mit bunten Lichtern und einem Fähnchen geschmückt unter dem Feuerwerk wieder heraus."""
from szene import blume, szene
from _pfad import pfad
from basis import WEISS, Bild, mischen

NAME = "tunnel_neujahr"
TITEL = "Durch den Tunnel ins neue Jahr"
MODELL = "Opus 5.5"

HIMMEL, FUNKEL, BODEN, KANTE = (4, 6, 30), (150, 150, 190), (200, 215, 240), (240, 245, 255)
BERG, STEIN, LOCH, SCHIENE = (60, 72, 128), (120, 120, 140), (6, 6, 12), (110, 110, 130)
TANNE, REIF = (0, 100, 40), (200, 210, 240)
EIN, AUS = 25, 38                                   # im Berg verborgen: Spalten EIN…AUS
PORTALE = (19, 39)                                  # linke Kanten der Tunnelöffnungen
LOK_F = {"r": (255, 0, 0), "w": (255, 210, 0), "g": (0, 165, 55), "y": (255, 150, 0), "k": (130, 130, 150),
         "l": (255, 245, 170), "o": (115, 115, 140), "x": (235, 235, 255), "S": WEISS, "q": (150, 150, 170),
         "P": (255, 0, 160)}
KALT = ["SSSSS....SS..",
        "rrrrr....kk..",
        "rwwrrSSSSkkSS",
        "rwwrrgggggggl",
        "rrrrrgggggggg",
        "rrrrryyyyyyy.",
        "rrrrrrrrrrrrr"]
BUNT = [".qPP.....kk..",
        "rrrrr....kk..",
        "rwwrrABCDkkAB",
        "rwwrrgggggggl",
        "rrrrrgggggggg",
        "rrrrrCDABCDA.",
        "rrrrrrrrrrrrr"]
RAEDER = (".ox..ox..ox..", ".xo..xo..xo..")
LICHTER = [(255, 0, 60), (0, 220, 90), (0, 120, 255), (255, 210, 0)]
FLOCKEN = ((3, 0), (9, 6), (14, 10))
WEG = [(8, -13, 0), (100, 25, 0), (122, 25, 0), (230, 64, 0)]   # linke Kante der Lok; im Berg kurz verborgen
RAKETEN = ((106, 7, 4, (255, 210, 60), 3), (116, 58, 4, (255, 0, 160), 3), (150, 60, 7, (0, 220, 90), 3),
           (170, 5, 5, (255, 0, 160), 3), (186, 57, 3, (255, 210, 60), 3), (210, 61, 6, (0, 200, 255), 3))


def oben(x):
    """Oberkante des Bergs (None: kein Berg)."""
    if not 6 <= x <= 58:
        return None
    return round(min(13, max(13 - (x - 6) * 0.85, 13 - (58 - x) * 0.85, abs(x - 32) * 0.12)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for sx, sy in ((3, 1), (60, 2)):
            b.setze(sx, sy, FUNKEL)
        b.rechteck(0, 13, 64, 3, BODEN)
        b.rechteck(0, 13, 64, 1, SCHIENE)
        for x in range(64):
            y = oben(x)
            if y is not None and y < 13:
                b.rechteck(x, y, 1, 13 - y, BERG)
                b.setze(x, y, KANTE)
        for tx in (12, 52):                         # zwei Tannen am Hang
            ty = oben(tx)
            for i in range(3):
                b.rechteck(tx - i, ty - 3 + i, 2 * i + 1, 1, TANNE)
        for x0 in PORTALE:                          # Tunnelportal: Steinbogen um die dunkle Öffnung
            b.rechteck(x0 + 1, 3, 4, 1, STEIN)
            b.setze(x0, 4, STEIN)
            b.setze(x0 + 5, 4, STEIN)
            b.rechteck(x0 + 1, 4, 4, 1, LOCH)
            b.rechteck(x0, 5, 6, 8, LOCH)


def feuerwerk(bild, f, leer):
    """Feuerwerk nur am freien Himmel, also hinter dem Berg."""
    himmel = Bild(None)
    for t, x, y, farbe, r in RAKETEN:
        blume(himmel, f, t, x, y, farbe, r)
    for y in range(16):
        for x in range(64):
            if himmel.px[y][x] is not None and leer.px[y][x] in (HIMMEL, FUNKEL):
                bild.px[y][x] = himmel.px[y][x]


def extra(bild, f, leer):
    feuerwerk(bild, f, leer)
    if f < 110:                                     # leiser Schneefall bis Mitternacht
        for i, (fx, fy) in enumerate(FLOCKEN):
            y = (fy + f // 3) % 14
            bild.setze(fx + (y // 4 + i) % 2, y, KANTE)
    x0 = round(pfad(f, WEG)[0])
    reif = {c: mischen(v, REIF, 0.6) for c, v in LOK_F.items()}
    reif["S"] = WEISS
    bunt = dict(LOK_F)
    for i, c in enumerate("ABCD"):
        bunt[c] = LICHTER[(i + f // 8) % 4]
    rad = RAEDER[(f // 4) % 2]
    for dx in range(13):
        x = x0 + dx
        if EIN <= x <= AUS or not 0 <= x < 64:      # im Berg nicht zu sehen
            continue
        zeilen, farben = (KALT, reif) if x < EIN else (BUNT, bunt)
        for dy, z in enumerate(zeilen + [rad]):
            if z[dx] != ".":
                bild.setze(x, 5 + dy, farben[z[dx]])
    if x0 + 9 < EIN:                               # Dampfwölkchen hinter dem Schornstein
        for k in range(3):
            if (f // 3 + k) % 3:
                bild.setze(x0 + 8 - 2 * k - (f // 4) % 2, 4 - k // 2, (120, 120, 140))


bilder = szene("kammer", [], [], ende=240, hinten=hinten, extra=extra)
