"""Der Schornstein ist viel zu eng, der dicke Weihnachtsmann zwängt sich trotzdem hinein, und unten in der Stube steht er dünn wie eine Bohnenstange. Da reicht ihm die Maus einen Keks nach dem anderen, und mit jedem macht es plopp, bis er wieder kugelrund ist."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal, tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "schmalhans"
TITEL = "Der dünne Weihnachtsmann"
MODELL = "Opus 5.6"

NACHT, DACH, DACH_D, SCHNEE = (22, 30, 100), (170, 60, 60), (110, 34, 40), (232, 238, 255)
ZIEGEL, ZIEGEL_D = (214, 92, 70), (150, 56, 48)
WAND, BODEN, BODEN_D = (70, 40, 92), (190, 112, 60), (112, 62, 34)
DICK = [".......ww....", ".....rrrw....", "....rrrrr....", "...wwwwwww...", "...hhkhkhh...", "..wwwwwwwww..", ".rrwwwwwwwrr.", "rrrrwwwwwrrrr", "hrrrrrrrrrrrh", ".yyyyyyyyyyy.", ".rrrrrrrrrrr.", "..kkk...kkk.."]
MITTEL = ["....ww...", "..rrrw...", "..rrrr...", ".wwwwwww.", ".hhkhkhh.", ".wwwwwww.", ".wwwwwww.", "rrwwwwwrr", "hrrwwwrrh", ".rrrrrrr.", ".yyyyyyy.", ".rrrrrrr.", ".kk...kk."]
SCHMAL = ["...ww..", "..rr...", ".rrrr..", ".wwwww.", ".hkhkh.", ".hhhhh.", ".wwwww.", ".wwwww.", "rrwwwrr", "hrrwrrh", ".rrrrr.", ".yyyyy.", ".rrrrr.", "..k.k.."]
DUENN = ["..ww.", "..r..", ".rrr.", ".www.", ".khk.", ".hhh.", ".www.", ".www.", "rrwrr", "r.r.r", "h.y.h", "..r..", "..r..", ".k.k."]
SF = {"w": (255, 255, 255), "r": (230, 35, 50), "h": (245, 200, 165), "k": (40, 28, 56), "y": (255, 205, 50)}
STUFEN = (DUENN, SCHMAL, MITTEL, DICK)
CX = 34                                                 # Schornstein
AN, SPRINGT, STECKT, RUTSCHT, WEG, DRIN = 22, 40, 50, 74, 84, 90
KEKSE, FLUG, ENDE = (128, 152, 176), 10, 252
SX, MX = 27, 44                                         # Weihnachtsmann und Maus in der Stube


def draussen_(b):
    b.rechteck(0, 0, 64, 12, NACHT)
    for x, y in ((6, 3), (17, 1), (47, 2), (58, 5)):
        b.setze(x, y, (230, 230, 190))
    b.rechteck(0, 12, 64, 1, SCHNEE)
    b.rechteck(0, 13, 64, 3, DACH)
    for x in range(0, 64, 8):
        b.rechteck(x, 13, 1, 1, DACH_D)
        b.rechteck(x + 4, 14, 1, 1, DACH_D)
        b.rechteck(x, 15, 1, 1, DACH_D)


def hinten(bild, f, leer):
    draussen_(leer)
    if f < DRIN:
        draussen_(bild)
        return
    bild.rechteck(0, 0, 64, 14, WAND)
    bild.rechteck(0, 14, 64, 1, BODEN)
    bild.rechteck(0, 15, 64, 1, BODEN_D)
    bild.rechteck(2, 0, 14, 14, ZIEGEL)                 # Kamin, oben der enge Schornstein
    for y in range(1, 6, 2):
        bild.rechteck(2 + y % 4 * 2, y, 1, 1, ZIEGEL_D)
        bild.rechteck(9 + y % 4, y, 1, 1, ZIEGEL_D)
    bild.rechteck(1, 6, 16, 1, SCHNEE)
    bild.rechteck(5, 8, 8, 6, (16, 8, 20))
    tannenbaum(bild, 56, 3, 12)
    for x, y, c in ((55, 6, (255, 60, 70)), (58, 8, (255, 210, 60)), (53, 10, (90, 170, 255)), (59, 11, (255, 110, 200))):
        bild.rechteck(x, y, 2, 2, c)


def schornstein(bild, f):
    o = 7
    bild.rechteck(CX - 3, o, 7, 6, ZIEGEL)
    bild.rechteck(CX - 4, o, 9, 1, SCHNEE)
    bild.setze(CX - 1, o + 2, ZIEGEL_D)
    bild.setze(CX + 1, o + 4, ZIEGEL_D)


def aufdach(bild, f):
    """Außen: Er watschelt heran, springt auf den Schornstein und zwängt sich hinein."""
    if f < AN:
        x, y = -8 + 30 * weich(f, 0, AN), 12
        y -= (f // 4) % 2
    elif f < SPRINGT:
        x, y = 22, 12
    elif f < STECKT:
        x, y = bogen((f - SPRINGT) / (STECKT - SPRINGT), 22, 12, CX + 0.5, 9, 2)
    else:
        x = CX + 0.5 + ((f // 2) % 2 if f < RUTSCHT else 0)
        y = 9 + 3 * weich(f, STECKT, RUTSCHT) + 12 * weich(f, RUTSCHT, WEG)
    z = list(DICK)
    if STECKT <= f < RUTSCHT:                           # presst die Augen zu, die Backen werden rot
        z[4] = "...hkkhkkh..." if (f // 6) % 2 else "...hhhhhhh..."
    if f >= STECKT:
        # nur was über dem Schornsteinrand liegt, ist zu sehen
        z = z[:max(0, 6 - (round(y) - 11))] if y > 6 else z
        if not z:
            schornstein(bild, f)
            return
        mal(bild, x, 6, z, SF)
        schornstein(bild, f)
    else:
        mal(bild, x, y, z, SF)
        schornstein(bild, f)


def extra(bild, f, leer):
    if f < DRIN:
        aufdach(bild, f)
        if RUTSCHT <= f < DRIN:                         # Schneestaub
            for k in range(5):
                bild.setze(CX - 5 + 3 * k, 5 - (f - RUTSCHT + 2 * k) % 6, SCHNEE)
        return
    stufe = sum(f >= t + FLUG for t in KEKSE)
    letzte = max([t + FLUG for t in KEKSE if f >= t + FLUG], default=-99)
    # er kommt aus dem Kamin
    p = weich(f, DRIN + 4, DRIN + 24)
    x = 9 + (SX - 9) * p
    z = list(STUFEN[stufe])
    augen = 4
    if zu(f, 44, 30) or f > KEKSE[2] + 30 and (f // 10) % 2:
        z[augen] = z[augen].replace("k", "h")
    if f < DRIN + 24:
        z = list(DUENN)
        if (f // 4) % 2:
            z[-1] = "..k.."
        if p < 0.45:                                    # noch im Kamin: gebückt unter dem Sims
            z = z[:6] if p < 0.2 else z[:7]
            mal(bild, x, 13, z, SF)
            return
    wackelt = (f // 2) % 2 if 0 <= f - letzte < 8 else 0
    mal(bild, x + wackelt, 13 - (huepft(f, 1, 8) if stufe == 3 and f > KEKSE[2] + 30 else 0), z, SF)
    if 0 <= f - letzte < 7:                             # plopp
        halb = len(z[7]) // 2 + 2 + (f - letzte) // 2
        for s in (-1, 1):
            for dy in (5, 8, 11):
                bild.setze(SX + s * halb, dy, (255, 235, 120))
    # die Maus mit dem Keksteller
    froh = stufe == 3
    maus(bild, MX, 13 - (huepft(f, 2, 8) if froh else 0), f, links=True)
    rest = sum(f < t for t in KEKSE)
    bild.rechteck(MX - 9, 13, 5, 1, (245, 245, 255))
    for k in range(rest):
        bild.rechteck(MX - 9 + 2 * (k % 2) + (k == 2), 12 - (k == 2), 2, 1, (255, 190, 90))
    for t in KEKSE:                                     # ein Keks fliegt in den Mund
        if t <= f < t + FLUG:
            kx, ky = bogen((f - t) / FLUG, MX - 7, 11, SX + 1, 5, 3)
            bild.rechteck(round(kx) - 1, round(ky) - 1, 3, 3, (255, 190, 90))
            bild.setze(kx, ky, (150, 80, 40))


bilder = gerafft(szene("kammer", [], [eff("frage", 26, 14, 28, 2), eff("ausruf", DRIN + 26, 14, 36, 1), eff("herz", KEKSE[2] + 34, 26, 37, 4)], ende=ENDE, hinten=hinten, extra=extra), 232)
