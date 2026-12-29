"""Das Kind packt ein großes Paket aus, und ein blinkender Roboter springt heraus, doch es schaut ihn kaum an und klettert lieber in den leeren Karton. Der wird zur Rakete und saust mit ihm an Sternen und Planeten vorbei, der Roboter fliegt hinterher und darf einsteigen, und zu Hause sitzen beide glücklich im Karton."""
from szene import szene
from basis import mischen
from _buehne import scheibe
from _form import mal, tannenbaum, zeichen
from _gestalten import huepft, wurf
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "karton_spiel"
TITEL = "Der Karton wird zur Rakete"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (120, 84, 190), (240, 214, 170), (190, 150, 120)
ALL = (16, 22, 84)
KARTON, KARTON_D, INNEN, BAND = (222, 160, 96), (176, 116, 64), (110, 62, 44), (236, 40, 66)
ZIEHT, AUF, RAUS, DA, SCHAUT, SPRINGT, DRIN, HEBT, FLUG, HINTERHER, HOLTEIN, LANDET, HEIM, ENDE = 14, 24, 28, 44, 62, 74, 84, 98, 112, 134, 156, 178, 192, 232
KX, BX, RX = 18, 36, 56                                 # Kind, Karton, Roboter
HAAR, ANZUG, ANZUG_D = (255, 214, 70), (40, 180, 90), (24, 120, 70)
KIND = ["...y.....", ".yyyyyy..", "yyyyyyyy.", "yyhhhhhh.", "yhhkhkh..", ".hhkhkhh.", ".hhhhhh..", "..ggggg..", ".gggggg..", ".gggggg..", "..dd.dd..", "..ww.www."]
KF = {"y": HAAR, "h": HAUT, "k": DUNKEL, "g": ANZUG, "d": ANZUG_D, "w": WEISS, "l": (190, 120, 90), "m": (210, 50, 80)}
ROBO = ["....r....", ".ccccccc.", ".cwwcwwc.", ".cwkcwkc.", ".ccccccc.", "...sss...", "ttttttttt", "t.tytyt.t", "s.ttttt.s", "..ss.ss.."]
RF = {"r": (255, 60, 80), "c": (60, 214, 226), "w": WEISS, "k": DUNKEL, "s": (214, 222, 240), "t": (40, 110, 236), "y": (255, 220, 60), "m": (30, 90, 130)}
STERNE = ((6, 3), (19, 12), (30, 1), (43, 9), (55, 4), (70, 13), (82, 2))


def kind(b, x, y, f, links=False, geht=False, froh=False, arme="", mund="", nur=12):
    """Blondes Kind im grünen Schlafanzug, 9 breit und 12 hoch, schaut nach rechts; nur = so viele Zeilen von oben; arme: '', hoch, vor."""
    z = list(KIND)
    if froh and (f // 9) % 2 or zu(f, 54, 12):
        z[4], z[5] = "yhhhhhh..", ".hhlhlhh."
    if mund:
        z[6] = ".hhhmmh.."
    if geht and (f // 4) % 2:
        z[-2], z[-1] = "...ddd...", "..ww.ww.."
    x, y = round(x), round(y)
    mal(b, x + 0.5, y - 12 + nur, z[:nur], KF, links)
    s = -1 if links else 1
    if arme == "hoch":
        for d in (-1, 1):
            for k in range(6):                          # schräg nach oben gestreckt
                b.setze(x + (4 + min(k, 3 + k // 5)) * d, y - 4 - k, ANZUG if k < 4 else HAUT)
    elif arme == "vor":
        b.rechteck(min(x + 3 * s, x + 4 * s), y - 3, 2, 1, ANZUG)
        b.setze(x + 5 * s, y - 3, HAUT)


def roboter(b, x, y, f, arme=False, traurig=False, froh=False, nur=10, feuer=False):
    """Roboter mit Lämpchen, 9 breit und 10 hoch; arme = er winkt; nur = so viele Zeilen von oben; feuer = er fliegt."""
    z = list(ROBO)
    if (f // 6) % 2 and not traurig:
        z[0] = "....w...."
        z[7] = "t.ytyty.t"
    if traurig:
        z[0], z[2], z[3], z[4] = "....s....", ".ccccccc.", ".ckwckwc.", ".ccmmmcc."
    elif froh:
        z[4] = ".ccmmmcc."
        if (f // 9) % 2:
            z[2], z[3] = ".ccccccc.", ".cmmcmmc."
    if arme and (f // 5) % 2:
        z[5], z[6], z[7], z[8] = "s..sss..s", "ttttttttt", "..ytyty..", "..ttttt.."
    x, y = round(x), round(y)
    mal(b, x + 0.5, y - 10 + nur, z[:nur], RF)
    if feuer:
        for d in (-2, 1):
            b.rechteck(x + d, y + 1, 2, 1, (255, 206, 60))
            if (f // 2) % 2:
                b.rechteck(x + d, y + 2, 2, 1, (255, 110, 30))


def karton_hinten(b, x, y):
    """Der dunkle Rand der hinteren Wand, 21 breit."""
    b.rechteck(round(x) - 10, round(y) - 6, 21, 1, INNEN)


def karton_vorn(b, x, y, laschen=(-1, 1)):
    """Vorderwand, 21 breit und 6 hoch, mit offenen Laschen links (-1) und rechts (1); Boden auf Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 10, y - 5, 21, 6, KARTON)
    b.rechteck(x - 10, y, 21, 1, KARTON_D)
    b.rechteck(x - 1, y - 5, 3, 5, KARTON_D)            # das Klebeband
    for s in laschen:
        b.rechteck(min(x + 11 * s, x + 13 * s), y - 6, 3, 1, KARTON_D)


def paket(b, x, y):
    """Zugebundener Karton mit rotem Band und Schleife."""
    x, y = round(x), round(y)
    b.rechteck(x - 10, y - 5, 21, 6, KARTON)
    b.rechteck(x - 1, y - 5, 3, 6, BAND)
    b.rechteck(x - 11, y - 7, 23, 2, KARTON_D)
    b.rechteck(x - 1, y - 7, 3, 2, BAND)
    mal(b, x + 0.5, y - 8, ["rr...rr", "r.r.r.r", ".rrrrr."], {"r": BAND})


def rakete(b, x, y, f, p, feuer=True):
    """Was die Fantasie dazumalt: rote Spitze vorn und ein Feuerschweif hinten; p von 0 bis 1; ohne feuer wartet sie."""
    x, y = round(x), round(y)
    for r, lang in enumerate((1, 3, 5, 5, 3, 1)):
        b.rechteck(x + 11, y - 5 + r, round(lang * p), 1, BAND)
    if p > 0.6 and feuer:
        for r, lang in enumerate((2, 5, 7, 5, 2)):
            n = lang + (f // 2 + r) % 2
            b.rechteck(x - 10 - n, y - 5 + r, n, 1, (255, 120, 30))
            b.rechteck(x - 10 - n // 2, y - 5 + r, n // 2, 1, (255, 226, 80))


def extra(bild, f, leer):
    # weit = 0 im Zimmer, 1 im All
    weit = wegpunkt(f, ((HEBT, 0), (FLUG, 1), (LANDET, 1), (HEIM, 0)))
    tief = round(18 * weit)
    himmel = mischen(WAND, ALL, round(weit * 6) / 6)
    for e, t, h in ((bild, tief, himmel), (leer, 0, WAND)):
        e.rechteck(0, 0, 64, 16, h)
        e.rechteck(0, 14 + t, 64, 1, BODEN)
        e.rechteck(0, 15 + t, 64, 1, BODEN_D)
        if t < 16:
            tannenbaum(e, 6, 4 + t, 12 + t)
            for q, (x, y) in enumerate(((6, 4), (5, 7), (8, 9), (3, 11), (10, 11), (6, 12))):
                e.setze(x, y + t, ((255, 226, 80), (255, 80, 110), (150, 210, 255))[q % 3])
    b = bild
    if weit > 0.5:                                      # Sterne und Planeten ziehen vorbei
        for x, y in STERNE:
            sx = (x - 1.4 * (f - HEBT)) % 90 - 10
            b.rechteck(round(sx), y, 2, 1, (210, 220, 255))
        x = round(70 - 0.22 * (f - FLUG))               # ein Planet mit Ring zieht langsam rechts oben vorbei
        scheibe(b, x, 4, 3, (255, 150, 60))
        b.rechteck(x - 5, 4, 11, 1, (255, 230, 150))
    by = 13 + (round(weit) if f < LANDET + 6 else 0) - ((f // 7) % 2 if FLUG <= f < LANDET else 0)
    ruckelt = (0, 1, 0, -1)[(f // 2) % 4] if HEBT - 8 <= f < FLUG else 0
    x = BX + ruckelt
    offen = f >= AUF
    if offen:
        karton_hinten(b, x, by)
    # der Roboter: springt heraus, zeigt sich, bleibt zurück, fliegt hinterher und steigt ein
    if RAUS <= f < RAUS + 6:
        roboter(b, BX, 12 - (f - RAUS) // 2, f)
    elif RAUS + 6 <= f < DA:
        rx, ry = wurf((f - RAUS - 6) / (DA - RAUS - 6), BX, 10, RX, 13, 0.6)
        if rx < 49:
            roboter(b, rx, ry, f)
    elif DA <= f < FLUG:
        roboter(b, RX, 13 + tief, f, arme=f < SPRINGT, traurig=f >= DRIN)
    elif HINTERHER <= f < HOLTEIN:
        roboter(b, wegpunkt(f, ((HINTERHER, -7), (HOLTEIN - 6, 14), (HOLTEIN, BX - 5))), wegpunkt(f, ((HINTERHER, 11), (HOLTEIN - 6, 10), (HOLTEIN, 11))), f, feuer=True)
    elif f >= HOLTEIN:
        roboter(b, x - 5, by - 2 - (huepft(f, 1, 8, 4) if f >= HEIM else 0), f, froh=True)
    # das Kind: zieht den Deckel ab, schaut, klettert in den Karton
    if f < SPRINGT:
        kind(b, KX, 13 - (huepft(f, 1, 7) if RAUS + 4 <= f < DA + 8 else 0), f, arme="vor" if ZIEHT <= f < AUF + 4 else "", mund="mm" if RAUS <= f < SCHAUT else "")
    elif f < DRIN:
        p = (f - SPRINGT) / (DRIN - SPRINGT)
        kind(b, KX + (BX + 5 - KX) * p, 13 - 2 * min(1, 3 * p) + (p > 0.8), f, geht=True)
    else:
        jubelt = FLUG - 6 <= f < HOLTEIN - 5 or f < HEBT and (f // 6) % 2
        ky = 12 - (f // 7) % 2 if FLUG <= f < LANDET else 11
        kind(b, x + 5, ky, f, arme="hoch" if jubelt else "", mund="mm", froh=f >= HEIM, links=HINTERHER <= f < HOLTEIN + 6)
    if offen:
        # wo der Roboter gerade über die Wand steigt, ist die Lasche umgeklappt
        karton_vorn(b, x, by, (-1,) if RAUS + 6 <= f < DA else (1,) if HOLTEIN - 7 <= f < HOLTEIN else (-1, 1))
        if weit > 0.3:
            rakete(b, x, by, f, min(1, 1.6 * weit - 0.4), not HINTERHER + 6 <= f < HOLTEIN + 6)
    else:
        paket(b, BX, 13)
    if RAUS + 6 <= f < DA and rx >= 49:                 # über die Wand hinweg: nun davor
        roboter(b, rx, ry, f)
    if AUF <= f < AUF + 8:                              # der Deckel fliegt davon
        d = 2 * (f - AUF)
        b.rechteck(BX - 11, 6 - d, 23, 2, KARTON_D)
        b.rechteck(BX - 1, 6 - d, 3, 2, BAND)
        mal(b, BX + 0.5, 5 - d, ["rr...rr", "r.r.r.r", ".rrrrr."], {"r": BAND})
    zeichen(b, f, "ausruf", SCHAUT + 2, SPRINGT - SCHAUT - 2, 25, 0, (255, 236, 90))
    if f >= HEIM + 6:
        herzchen(b, 53, 1 + (f // 10) % 2, (255, 110, 150))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 210)
