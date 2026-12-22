"""Die Maus baut ihr Zelt auf der weiten Schneefläche auf, neben einem kleinen goldenen Hahn, der aus dem Schnee schaut, und über Nacht taut es. Als sie am Morgen herauskommt, steht ihr Zelt hoch oben auf dem Kirchendach, und unten ist das ganze Dorf aufgetaucht."""
from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz, zzz
from _buehne import huepft, scheibe, weich
from _figurinen import kind
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick

NAME = "turmzelt"
TITEL = "Das Zelt auf dem Kirchendach"
MODELL = "Opus 5.6"

ABEND, NACHT, TAG = (70, 60, 150), (12, 16, 66), (110, 190, 250)
SCHNEE, SCH_D, WIESE, WIESE_D = (232, 240, 255), (180, 198, 240), (90, 190, 90), (56, 140, 70)
DACH, DACH_H, MAUER, FENSTER = (200, 66, 66), (236, 110, 96), (250, 232, 200), (255, 200, 60)
ZELT, ZELT_H = (255, 140, 30), (255, 196, 90)
HAHN = ["r...g", "gg.gg", "oggg.", ".gg.."]
HF = {"g": (255, 215, 60), "r": (255, 70, 70), "o": (255, 140, 40)}
ZX, TX = 27, 50                                         # Zelt, Kirchturm
OBEN = 8                                                # Zeile der hohen Schneedecke
BAUT, STEHT, SCHLAEFT, TAUT, MORGEN, HERAUS, SCHAUT, HINAB, HINAUF, ENDE = 20, 40, 54, 76, 122, 138, 156, 166, 214, 254
GRUND = 30                                              # Bühnenzeile der Wiese: die Bühne ist zwei Bilder hoch


def himmel(f):
    if f < SCHLAEFT:
        return mischen(ABEND, NACHT, round(6 * weich(f, STEHT - 10, SCHLAEFT + 6)) / 6)
    return mischen(NACHT, TAG, round(8 * weich(f, TAUT + 20, MORGEN)) / 8)


def blick_y(f):
    return round(16 * (weich(f, HINAB, HINAB + 20) - weich(f, HINAUF, HINAUF + 18)))


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, OBEN, ABEND)
    leer.rechteck(0, OBEN, 64, 16 - OBEN, SCHNEE)
    leer.rechteck(0, 15, 64, 1, SCH_D)
    mal(leer, TX + 0.5, OBEN - 1, HAHN, HF)
    bild.rechteck(0, 0, 64, 16, himmel(f))
    b = Blick(bild, 0, blick_y(f))
    if SCHLAEFT - 4 <= f < MORGEN - 6:                  # der Mond zieht über den Himmel
        x = 4 + 60 * (f - SCHLAEFT) / (MORGEN - SCHLAEFT)
        scheibe(b, x, 2, 1.8, (255, 245, 190))
        for sx, sy in ((8, 4), (60, 5), (18, 1)):
            b.setze(sx, sy, (190, 200, 240))
    if f >= MORGEN - 10:                                # die Sonne geht auf
        scheibe(b, 6, round(11 - 8 * weich(f, MORGEN - 10, MORGEN + 14)), 2.6, (255, 230, 80))
    kirche(b)
    s = OBEN + round(22 * weich(f, TAUT, MORGEN + 6))   # der Schnee sinkt und sinkt
    if s < GRUND:
        b.rechteck(0, s, 64, 32 - s, SCHNEE)
        if s < 16:
            bild.rechteck(0, 15, 64, 1, SCH_D)
    if TAUT <= f < MORGEN and (f // 4) % 2:             # es tropft
        for x in (12, 39, 60):
            b.setze(x, 9 + (f // 4) % 5, (120, 200, 255))


def kirche(b):
    b.rechteck(0, GRUND, 64, 1, WIESE)
    b.rechteck(0, GRUND + 1, 64, 1, WIESE_D)
    b.rechteck(-6, 20, 13, 1, DACH_H)                   # ein Nachbarhaus
    b.rechteck(-6, 21, 14, 2, DACH)
    b.rechteck(-6, 23, 13, 7, MAUER)
    b.rechteck(1, 25, 3, 3, FENSTER)
    for k in range(9):                                  # Kirchenschiff mit langem Dach
        halb = 13 + k // 2
        b.rechteck(ZX - halb, OBEN + k, 2 * halb + 1, 1, DACH_H if k == 0 or k == 8 else DACH)
    b.rechteck(ZX - 15, OBEN + 9, 31, 13, MAUER)
    for x in (16, 24, 32):
        b.rechteck(x, 19, 3, 6, FENSTER)
        b.setze(x + 1, 18, FENSTER)
    for k in range(9):                                  # Turm, oben der Hahn
        halb = k * 2 // 3
        b.rechteck(TX - halb, OBEN + k, 2 * halb + 1, 1, DACH_H if k == 0 else DACH)
    b.rechteck(TX - 5, OBEN + 9, 11, 13, (232, 208, 170))
    b.rechteck(TX - 2, 18, 5, 5, (250, 250, 255))       # Turmuhr
    b.rechteck(TX, 19, 1, 2, (40, 40, 90))
    b.rechteck(TX, 20, 2, 1, (40, 40, 90))
    b.rechteck(TX - 2, 25, 5, 5, (150, 90, 60))


def zelt(b, hoch, licht):
    """Dreieckiges Zelt, unterste Zeile 7; hoch = so viele Zeilen stehen schon."""
    for k in range(hoch):
        halb = 6 - k - (1 if k > 2 else 0)
        if halb < 0:
            break
        b.rechteck(ZX - halb, 7 - k, 2 * halb + 1, 1, ZELT_H if licht else ZELT)
        b.setze(ZX - halb, 7 - k, (255, 240, 200))
        b.setze(ZX + halb, 7 - k, (255, 240, 200))
    if hoch >= 5:
        for k in range(3):
            b.rechteck(ZX - (1 if k < 2 else 0), 7 - k, 3 if k < 2 else 1, 1, (110, 40, 60) if not licht else (255, 250, 190))


def extra(bild, f, leer):
    b = Blick(bild, 0, blick_y(f))
    mal(b, TX + 0.5, OBEN - 1, HAHN, HF)
    if f >= BAUT:
        zelt(b, min(6, 1 + (f - BAUT) // 4), STEHT + 4 <= f < SCHLAEFT + 12)
    # die Maus
    if f < SCHLAEFT:
        if f < BAUT:
            x, y = -6 + 22 * f / BAUT, 7 - (f // 4) % 2
            b.rechteck(round(x) - 4, y - 5, 3, 4, ZELT)         # das Zelt im Rucksack
        elif f < STEHT:
            x, y = 16, 7 - (f // 3) % 2
        else:                                           # hinein ins Zelt
            x, y = 16 + 11 * weich(f, STEHT + 2, SCHLAEFT), 7
        if f < SCHLAEFT - 2:
            maus(b, x, y, f, schal=(255, 60, 90))
    elif f < HERAUS - 12:
        zzz(b, f, 34, 3)
    else:
        x = ZX + 10 * weich(f, HERAUS - 12, HERAUS)
        froh = f >= HINAUF
        y = 7 - (huepft(f, 2, 8) if froh else 0)
        maus(b, x, y, f, schal=(255, 60, 90), links=HERAUS + 6 <= f < SCHAUT - 4, zu_=froh and (f // 9) % 2 == 1)
        if HERAUS + 2 <= f < HINAB + 6:
            ausruf(b, 42, 0, (230, 40, 70))
    # unten stehen die Leute und winken herauf
    if f >= HINAB:
        for n, (x, c) in enumerate(((11, {"r": (80, 110, 240), "b": (255, 190, 50)}), (58, {"b": (190, 80, 220)}))):
            kind(b, x, GRUND - 1 - huepft(f + 4 * n, 2, 8), f, links=n == 1, froh=True, farben=c)
        herz(b, 32, 26 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
