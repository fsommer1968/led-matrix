"""Auf dem Teller liegt ein rosa Schwein aus Marzipan, der Kater sperrt schon das Maul auf, da schaut es ihn mit großen Augen an, und er bringt es nicht übers Herz, und dem Bären geht es genauso. Am Ende liegt das Schwein mit Mütze und Decke auf dem Teller im Bett, und beide singen es in den Schlaf."""
from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import weich
from _form import mal
from _manege import note
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import mischen, zimmer, zu
from _zutaten import zett

NAME = "marzipanschwein"
TITEL = "Zu süß zum Aufessen"
MODELL = "Opus 5.6"

TAG, NACHT = (60, 120, 190), (28, 40, 116)
SCHWEIN = ["...e....e...", "...ee..ee...", "..pppppppp..", ".pwkppppwkp.", ".pkkppppkkp.", "pppprrrrpppp", "pppprkkrpppp", ".pppprrpppp.", "..pp.pp.pp.."]
SF = {"p": (255, 168, 200), "e": (244, 104, 150), "w": (255, 255, 255), "k": (40, 14, 44), "r": (244, 110, 156)}
SX, KX, BX = 32, 9, 55
K_NAH, K_MAUL, K_BLICK, K_WEG = 20, 34, 48, 74
B_NAH, B_MAUL, B_BLICK, B_WEG = 82, 96, 110, 136
MUETZE_, DECKE, NACHT_, SINGT, ENDE = 146, 164, 182, 196, 254


def hinten(bild, f, leer):
    p = round(5 * weich(f, NACHT_, NACHT_ + 14)) / 5
    zimmer(bild, leer, TAG, (214, 142, 84), (140, 84, 54), 13)
    bild.rechteck(0, 0, 64, 13, mischen(TAG, NACHT, p))
    for b in (bild, leer):
        b.rechteck(SX - 12, 12, 24, 1, (250, 252, 255))  # der Teller
        b.rechteck(SX - 9, 13, 18, 1, (196, 206, 236))


def schwein(b, f, blick=0, gross=False, schlaeft=False):
    z = list(SCHWEIN)
    if schlaeft:
        z[3], z[4] = ".pppppppppp.", ".pkkppppkkp."
    elif gross:                                         # große Kulleraugen
        a = (".pwwkpwwkppp"[:12], ".wwkkpwwkkp.") if blick > 0 else (".pkwwppkwwp.", ".pkkwwpkkww.")
        z[3], z[4] = (".wwkppwwkpp.", ".wkkppwkkpp.") if blick < 0 else (".ppkwwppkww.", ".ppkkwppkkw.")
    elif zu(f, 44, 8):
        z[3], z[4] = ".pppppppppp.", ".pkkppppkkp."
    mal(b, SX, 11, z, SF)


def kater(b, x, f, maul=0, rot=False, singt=False, zu_=False):
    """Kater hinter der Tischkante, nur Kopf und Schultern."""
    b.rechteck(round(x) - 3, 10, 7, 3, KATERF["o"])
    b.rechteck(round(x) - 1, 10, 3, 3, KATERF["w"])
    z = list(KATER)
    if zu(f, 52, 20) or zu_:
        z[3] = "ooooooo"
    fb = dict(KATERF)
    if rot:
        fb["w"] = (255, 170, 170)
    if singt:
        z[5] = "wwwkwww"
    mal(b, x + 0.5, 9, z, fb)
    if maul:
        b.rechteck(round(x) - 2, 7, 5, maul, (130, 16, 50))
        b.rechteck(round(x) - 1, 6 + maul, 3, 1, (255, 110, 140))
        b.setze(round(x) - 2, 7, (255, 255, 255))
        b.setze(round(x) + 2, 7, (255, 255, 255))


def baer(b, x, f, maul=0, rot=False, singt=False, zu_=False):
    z = list(BAER)
    if zu(f, 50, 30) or zu_:
        z[2] = "bbnbbbbnbb"
    if rot:
        z[3], z[4] = "brrbnnbrrb", ".rrnkknrr."
    if singt:
        z[5] = ".bbbkkbbb."
    mal(b, x, 12, z[:10], {**BAERF, "r": (255, 110, 110)})
    if maul:
        x = round(x)
        b.rechteck(x - 2, 7, 5, maul, (130, 16, 50))
        b.rechteck(x - 1, 6 + maul, 3, 1, (255, 110, 140))


def extra(bild, f, leer):
    # der Kater
    nah = weich(f, 8, K_NAH) - weich(f, K_BLICK + 12, K_WEG)
    kx = KX + 7 * nah
    k_maul = 4 if K_MAUL <= f < K_BLICK + 4 else 0
    singt = f >= SINGT
    if MUETZE_ - 6 <= f < MUETZE_ + 10:
        kx = KX + 6 * weich(f, MUETZE_ - 6, MUETZE_) - 6 * weich(f, MUETZE_ + 2, MUETZE_ + 10)
    kater(bild, kx, f, k_maul, rot=K_BLICK + 4 <= f < K_WEG + 10, singt=singt and (f // 10) % 2 == 0, zu_=singt and (f // 20) % 2 == 0)
    # der Bär
    nah = weich(f, B_NAH - 12, B_NAH) - weich(f, B_BLICK + 12, B_WEG)
    bx = BX - 6 * nah
    b_maul = 4 if B_MAUL <= f < B_BLICK + 4 else 0
    if DECKE - 6 <= f < DECKE + 12:
        bx = BX - 5 * weich(f, DECKE - 6, DECKE) + 5 * weich(f, DECKE + 4, DECKE + 12)
    baer(bild, bx, f, b_maul, rot=B_BLICK + 4 <= f < B_WEG + 10, singt=singt and (f // 10) % 2 == 1, zu_=singt and (f // 20) % 2 == 1)
    # das Schwein schaut erst den einen, dann den anderen an
    blick, gross = 0, False
    if K_MAUL + 6 <= f < K_WEG:
        blick, gross = -1, True
    elif B_MAUL + 6 <= f < B_WEG:
        blick, gross = 1, True
    schlaeft = f >= NACHT_
    schwein(bild, f, blick, gross, schlaeft)
    if K_BLICK <= f < K_WEG:
        _herz(bild, 25 - (f - K_BLICK) // 7, 0 + (f // 8) % 2)
    if B_BLICK <= f < B_WEG:
        _herz(bild, 37 + (f - B_BLICK) // 7, 0 + (f // 8) % 2)
    # Mütze und Decke
    if f >= MUETZE_:
        y = -3 + 5 * weich(f, MUETZE_, MUETZE_ + 10)
        mal(bild, SX, y + 2, [".......ww", "..bbbbbww", ".bbbbbb..", "wwwwwwww."], {"b": (70, 110, 240), "w": (255, 255, 255)})
    if f >= DECKE:
        n = round(17 * weich(f, DECKE, DECKE + 12))
        for q in range(n):                              # die Decke wird von rechts darübergezogen
            x = SX + 8 - q
            for y in (11, 12):
                bild.setze(x, y, (255, 215, 80) if (x + y) % 4 == 0 else (110, 90, 230))
            bild.setze(x, 10, (255, 255, 255))
    if singt:
        k = (f - SINGT) // 10
        if k % 2 == 0:
            note(bild, 14, 0 + (f // 5) % 2, (255, 230, 120))
        else:
            note(bild, 46, 0 + (f // 5) % 2, (150, 230, 255))
        zett(bild, f, 21, 3, (220, 226, 255))


def _herz(b, x, y):
    for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
        b.setze(x + dx, y + dy, (255, 60, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
