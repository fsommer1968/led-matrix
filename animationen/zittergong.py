"""Um Mitternacht schlägt der Bär mit voller Wucht auf den großen Gong, da zittert er selbst am ganzen Leib und kann nicht mehr aufhören. Das Zittern wandert in die Maus, dann hinauf in den Mond, bis die Sterne vom Himmel purzeln und alle lachen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import stern
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft

NAME = "zittergong"
TITEL = "Der große Gong"
MODELL = "Opus 5.6"

NACHT = (18, 24, 92)
GOLD, GOLD_D, HOLZ, ROT = (255, 190, 50), (200, 120, 30), (200, 80, 70), (240, 50, 70)
# Bär von der Seite, schaut nach rechts
BAER = ["..bb....", ".bbbbb..", ".bbbkbnn", ".bbbbbnk", "..bbbnn.", ".bbbbbb.", "bbbbbbbb", "bbbbbbbb", "bbbbbbb.", ".bbbbbb.", ".bb..bb."]
BF = {"b": (190, 114, 54), "n": (245, 208, 155), "k": (24, 14, 34), "w": (255, 255, 255)}
BX, GX, MX, SX = 6, 25, 41, 57                          # Bär, Gong, Maus, Mond
SCHLAG, IN_MAUS, IN_MOND, STERNE, RUHE, ENDE = 48, 78, 106, 126, 200, 254
HIMMELSSTERNE = ((37, 4, 35), (43, 1, 47), (49, 5, 52))   # Spalte, Zeile, wohin er fällt


def z(f, von, bis=RUHE, stark=1):
    """Zittern: jedes zweite Bild ein Stück zur Seite."""
    return stark * (1 if (f // 2) % 2 else -1) if von <= f < bis else 0


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def gong(bild, f):
    dx = z(f, SCHLAG) if f < SCHLAG + 60 else 0
    for x in (GX - 6, GX + 6):                          # Gestell
        bild.rechteck(x, 1, 1, 13, HOLZ)
    bild.rechteck(GX - 7, 0, 15, 1, HOLZ)
    for x in (GX - 2, GX + 2):
        bild.rechteck(x, 1, 1, 2, (220, 220, 250))
    scheibe(bild, GX + dx, 7, 4.4, GOLD_D)
    scheibe(bild, GX + dx, 7, 3.4, GOLD)
    if SCHLAG <= f < SCHLAG + 40:                       # Schallringe
        for k in range(3):
            r = (f - SCHLAG + 9 * k) % 27
            if r < f - SCHLAG + 1:
                for w in range(-2, 3):
                    for s in (-1, 1):
                        x = GX + s * (6 + r) * math.cos(w * 0.22)
                        y = 7.5 + (6 + r) * math.sin(w * 0.22)
                        if y < 14:
                            bild.setze(x, y, (255, 240, 170) if r < 14 else (150, 140, 170))


def mond(bild, f):
    dx = z(f, IN_MOND)
    scheibe(bild, SX + dx, 4, 3.4, (255, 230, 120))
    k = (100, 60, 60)
    x = SX + dx
    if f < IN_MOND:                                     # schläft
        bild.rechteck(x - 2, 3, 2, 1, k)
        bild.rechteck(x + 1, 3, 2, 1, k)
    else:
        bild.setze(x - 1, 3, k)
        bild.setze(x + 2, 3, k)
        if f < RUHE:
            bild.rechteck(x, 5, 2, 2, k)
        else:
            bild.setze(x - 1, 5, k)
            bild.rechteck(x, 6, 2, 1, k)
            bild.setze(x + 2, 5, k)


def extra(bild, f, leer):
    for n, (x, y, weg) in enumerate(HIMMELSSTERNE):     # Sterne am Himmel, dann purzeln sie
        t = STERNE + 12 * n
        u = f - t
        if u < 0:
            stern(bild, x + z(f, IN_MOND + 8), y, gross=False)
            continue
        dauer = math.sqrt((12 - y) / 0.05)
        yy = y + 0.05 * u * u
        if yy < 12:
            stern(bild, x + (weg - x) * u / dauer, yy, gross=False)
        else:                                           # hüpfen noch einmal und bleiben im Schnee liegen
            v = u - dauer
            stern(bild, weg, 12 - (3 * math.sin(math.pi * v / 10) if v < 10 else 0), gross=False)
    mond(bild, f)
    gong(bild, f)
    lacht = f >= RUHE
    # der Bär holt weit aus und schlägt zu
    bx = BX + z(f, SCHLAG + 2)
    b = [list(r) for r in BAER]
    if SCHLAG <= f < RUHE:                              # aufgerissenes Auge
        b[1][4] = b[2][3] = "w"
    if lacht and (f // 9) % 2 or f % 60 in (20, 21, 22) and f < SCHLAG:
        b[2][4] = "b"
    y = 13 - (huepft(f, 1, 8) if lacht else 0)
    mal(bild, bx, y, ["".join(r) for r in b], BF)
    if f < SCHLAG:                                      # der Schlägel: erst ausholen
        p = weich(f, 18, 40)
        q = max(0, (f - SCHLAG + 5) / 5)
        w = 0.5 - 2.6 * p + 2.3 * q
    else:
        w = 0.2 + 0.1 * z(f, SCHLAG) + 0.7 * weich(f, SCHLAG + 6, SCHLAG + 20)
    hx, hy = bx + 3, y - 5
    ex, ey = hx + 6 * math.cos(w), hy + 6 * math.sin(w)
    ey = min(12, ey)
    strich(bild, [(hx, hy), (ex, ey)], (235, 205, 150))
    bild.rechteck(round(ex) - 1, max(0, round(ey) - 1), 3, 3, ROT)
    bild.rechteck(round(hx) - 1, round(hy), 2, 2, (214, 140, 74))
    if SCHLAG <= f < SCHLAG + 5:                        # rums
        for dx, dy in ((-5, -4), (-5, 4), (-4, 0)):
            bild.setze(GX + dx, 7 + dy, (255, 255, 255))
    # die Maus
    mx = MX + z(f, IN_MAUS)
    my = 13 - (huepft(f + 3, 2, 8) if lacht else 0)
    if SCHLAG <= f < SCHLAG + 8:
        my -= round(2 * math.sin(math.pi * (f - SCHLAG) / 8))
    maus(bild, mx, my, f, links=f < IN_MOND or lacht, schal=(255, 80, 110), zu_=lacht and (f // 9) % 2 == 1)
    if (f // 2) % 2:                                    # Zitterstriche neben allem, was gerade bebt
        for von, xs, y0 in ((SCHLAG + 6, (BX - 5, BX + 6), 6), (IN_MAUS, (MX - 5, MX + 5), 8), (IN_MOND, (SX - 6, SX + 5), 6)):
            if von <= f < RUHE:
                for x in xs:
                    bild.rechteck(x, y0, 1, 2, (150, 215, 255))
    if IN_MAUS <= f < IN_MAUS + 14:
        ausruf(bild, MX, 2)
    if f >= RUHE + 6:
        herz(bild, 41, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
