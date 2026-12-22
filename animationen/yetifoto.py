"""Das Kind sucht mit der Kamera den Yeti, doch der duckt sich jedes Mal hinter den Schneehaufen, sobald es sich umdreht. Enttäuscht knipst es sich selbst, und erst auf dem fertigen Bild sieht es den Yeti, der ihm mit zwei Fingern Hasenohren macht."""
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _form import mal, oval

NAME = "yetifoto"
TITEL = "Das Yetifoto"
MODELL = "Opus 5.6"

HIMMEL = (22, 36, 118)
FELL, FELL_D, HAUT = (236, 242, 255), (168, 188, 236), (110, 150, 235)
YETI = ["...wwwwwww...", "..wwwwwwwww..", ".wwhhhhhhhww.", ".whkkhhhkkhw.", ".whkkhhhkkhw.", ".wwhhhhhhhww.", ".wwhmmmmmhww.", "wwwwhtttwwwww", "wwwwwwwwwwwww", "wwdwwwwwwwdww", "wwdwwwwwwwdww", ".wwwwdwwwwww.", ".wwwd.dwwww.."]
YF = {"w": FELL, "d": FELL_D, "h": HAUT, "k": (255, 255, 255), "m": (30, 24, 70), "t": (255, 90, 120)}
KX, YX = 33, 12
# das Kind schaut nach rechts, dreht sich zweimal um, dann knipst es sich selbst
BLITZ = (28, 78)
DREHT = ((40, 58), (90, 108))
SELBST, KNIPS, BILD, ZURUECK, ENDE = 120, 146, 154, 214, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 2), (24, 1), (46, 3), (60, 1)):
            b.setze(x, y, (185, 198, 245))


def yeti(bild, x, y, f, zunge=True, blick=1, zwinkert=False):
    z = list(YETI)
    if not zunge:
        z[7] = "wwwwhhhhwwwww"
    if zwinkert or f % 47 < 3:
        z[3] = ".whhhhhhhhhw."
        z[4] = ".whmmhhhmmhw."
    mal(bild, x, y, z, YF)
    if not (zwinkert or f % 47 < 3):
        for ex in (-3, 2):
            yy = round(y) - 9 + (0)
            if yy < 14:
                bild.setze(round(x - 0.5) + ex + (1 if blick > 0 else 0), yy + 1, (20, 16, 50))


def haufen(bild):
    for y, h in ((9, 4), (10, 6), (11, 7), (12, 8), (13, 9)):
        bild.rechteck(YX - h, y, 2 * h + 1, 1, (250, 252, 255))
    bild.rechteck(YX - 8, 13, 17, 1, (196, 210, 246))
    bild.rechteck(YX - 9, 14, 19, 1, (225, 232, 250))
    bild.rechteck(YX - 9, 15, 19, 1, (120, 136, 192))


def kamera(bild, x, y, links=False):
    bild.rechteck(x, y, 4, 3, (60, 50, 90))
    bild.setze(x + (0 if links else 3), y + 1, (120, 230, 255))
    bild.setze(x + 1, y - 1, (240, 60, 80))


def foto(bild, f):
    """Das fertige Bild, groß: vorn das Kind, dahinter der Yeti mit Hasenohren-Fingern."""
    p = weich(f, BILD, BILD + 8) - weich(f, ZURUECK - 8, ZURUECK)
    halb = round(23 * p)
    if halb < 1:
        return
    bild.rechteck(32 - halb, 0, 2 * halb + 1, 16, (255, 255, 255))
    if halb < 20:
        return
    x0, x1 = 32 - halb + 2, 32 + halb - 2
    bild.rechteck(x0, 1, x1 - x0 + 1, 13, (70, 120, 220))
    # Yeti rechts dahinter, riesig
    oval(bild, 42, 8, 9, 7, FELL)
    bild.rechteck(33, 14, 20, 2, (255, 255, 255))
    oval(bild, 42, 7, 6, 4, HAUT)
    for ex in (38, 44):
        bild.rechteck(ex, 4, 3, 3, (255, 255, 255))
        bild.rechteck(ex, 5, 2, 2, (20, 16, 50))
    bild.rechteck(38, 9, 9, 1, (30, 24, 70))
    bild.rechteck(41, 10, 3, 3, (255, 90, 120))
    # das Kind links vorn: Mütze, Gesicht, Schulter
    bild.rechteck(17, 5, 11, 3, (235, 45, 60))
    bild.rechteck(18, 4, 9, 1, (235, 45, 60))
    bild.rechteck(17, 7, 11, 1, (255, 255, 255))
    bild.rechteck(17, 8, 11, 5, (245, 200, 165))
    for ex in (19, 24):
        bild.rechteck(ex, 9, 2, 2, (20, 15, 40))
    bild.rechteck(20, 12, 5, 1, (200, 80, 80))
    bild.rechteck(15, 13, 15, 1, (50, 130, 245))
    # zwei Finger hinter der Mütze
    for fx in (20, 24):
        bild.rechteck(fx, 1, 2, 4, FELL)
        bild.rechteck(fx, 1, 2, 1, FELL_D)
    # Arm des Yetis
    bild.rechteck(28, 9, 5, 3, FELL)
    bild.rechteck(12, 14, 41, 2, (255, 255, 255))


def extra(bild, f, leer):
    # der Yeti schaut hinter dem Haufen hervor, sobald niemand hinsieht
    da = weich(f, 14, 22)
    for a, b in DREHT:
        da -= weich(f, a - 5, a) - weich(f, b + 2, b + 9)
    zieht = 0
    if f < SELBST:
        if da > 0:
            yeti(bild, YX, 13 + 8 * (1 - da), f, zunge=True, blick=1)
        haufen(bild)
    else:
        zieht = weich(f, SELBST, SELBST + 16)
        haufen(bild)
        yx = YX + 11 * zieht
        hopst = 0
        if f >= ZURUECK + 6:
            hopst = huepft(f, 1, 8)
        yeti(bild, yx, 13 - hopst, f, zunge=f < ZURUECK or (f // 10) % 2 == 0, blick=1, zwinkert=f > ZURUECK + 16 and (f // 12) % 2)
        if SELBST + 14 <= f < ZURUECK:                  # zwei Finger über der Mütze
            for x in (KX - 2, KX + 1):
                bild.rechteck(x, 2, 1, 4, FELL)
            bild.rechteck(KX - 4, 5, 3, 2, FELL)
    links = any(a <= f < b for a, b in DREHT)
    kx, ky = KX, 13
    if f >= ZURUECK + 6:
        ky -= huepft(f + 4, 2)
        links = True
    kind(bild, kx, ky, f, links)
    if f < SELBST:
        kamera(bild, kx - 7 if links else kx + 3, 8, links)
    elif f < ZURUECK:                                   # hält die Kamera von vorn auf sich
        kamera(bild, kx + 8, 7, True)
        bild.rechteck(kx + 3, 10, 5, 1, (50, 130, 245))
    for t, x in ((BLITZ[0], KX + 10), (BLITZ[1], KX + 10), (KNIPS, KX + 5)):
        if t <= f < t + 5:                              # Blitz
            bild.rechteck(x - 2, 8, 5, 1, (255, 255, 200))
            bild.rechteck(x, 6, 1, 5, (255, 255, 200))
    if KNIPS + 2 <= f < BILD:
        for y in range(16):
            for x in range(64):
                bild.setze(x, y, (255, 255, 255))
    if BILD <= f < ZURUECK:
        foto(bild, f)


bilder = szene("kammer", [], [eff("frage", 44, 14, 41, 1), eff("frage", 94, 14, 41, 1), eff("ausruf", ZURUECK + 2, 12, 42, 1), eff("herz", ZURUECK + 14, 22, 44, 5)], ende=ENDE, hinten=hinten, extra=extra)
