"""Der Bär angelt am Eisloch erst einen Stiefel, dann noch einen, dann einen Hut und einen langen Schal und freut sich über die schönen Sachen. Da taucht zornig das Walross im geringelten Badeanzug auf, denn es wollte nur kurz schwimmen gehen, und der Bär gibt ihm alles mit rotem Kopf zurück."""
from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _truhe import Ausschnitt

NAME = "anzug_am_haken"
TITEL = "Wem gehören die Sachen?"
MODELL = "Opus 5.6"

HIMMEL, EIS, WASSER, WASSER_H = (70, 128, 224), (240, 248, 255), (24, 70, 176), (90, 160, 240)
WALROSS = ["...nnnnnnn...", "..nnnnnnnnn..", "..nknnnnnkn..", ".nnneekeenn..", ".neeeeeeeeen.", "..eewweewwe..", "..rrwrrrwrr..", ".wwwwwwwwwww.", ".rrrrrrrrrrr.", ".wwwwwwwwwww.", ".rrrrrrrrrrr."]
WF = {"n": (190, 120, 90), "k": (24, 14, 36), "e": (245, 205, 170), "w": (255, 255, 255), "r": (240, 60, 90)}
STIEFEL = ["yyy..", "bbb..", "bbbb.", "bbbbb"]
HUT = ["..hhhh..", "..hhhh..", "..gggg..", "hhhhhhhh"]
SCHAL = ["ggww", "ggww", "wwgg", "ggww", "ggww", "g.g."]
DF = {"y": (255, 230, 120), "b": (60, 60, 130), "h": (110, 60, 170), "g": (255, 206, 60), "w": (60, 190, 110)}
LX, BX = 51, 27                                         # Loch und Bär
SACHEN = ((STIEFEL, 5), (STIEFEL, 11), (HUT, 8), (SCHAL, 0))
BISSE = (18, 48, 78, 108)                               # hier ruckt es an der Angel
BLUB, TAUCHT, OBEN, ROT_, GIBT, HAT, TANZ, ENDE = 138, 150, 162, 172, 186, 210, 216, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 3, EIS)
        b.rechteck(LX - 8, 13, 16, 3, WASSER)
        b.rechteck(LX - 6, 13, 5, 1, WASSER_H)


def baer(b, x, y, f, laune="auf", schal=False, hut=False):
    z = list(BAER)
    if laune == "froh" and (f // 8) % 2 or zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    if laune == "froh":
        z[5] = ".bbbkkbbb."
    if laune == "schreck":
        z[1], z[2], z[5] = "bbwbbbbwbb", "bbkbbbbkbb", ".bbbkkbbb."
    if laune == "rot":
        z[3], z[4] = "brrbnnbrrb", ".rrnkknrr."
    mal(b, x, y, z, {**BAERF, "w": (255, 255, 255), "r": (255, 80, 90)})
    if schal:
        mal(b, x, y - 4, ["gwgwgwgw"], DF)
        b.rechteck(round(x) + 2, y - 3, 2, 3, DF["g"])
    if hut:
        mal(b, x, y - 9, HUT, DF)


def extra(bild, f, leer):
    unter = Ausschnitt(bild, 0, 0, 63, 12)
    zurueck = f >= GIBT
    # was schon an Land liegt
    for k, (z, ziel) in enumerate(SACHEN):
        t = BISSE[k]
        if f < t + 6 or k == 3 and f >= t + 24:
            continue
        if f < t + 22:                                  # am Haken heraus, dann im Bogen hinter dem Bären ab auf den Haufen
            p = (f - t - 6) / 16
            if p < 0.45:
                x, y = 46 + 3 * (1 - p / 0.45), 18 - 9 * weich(p, 0, 0.45)
                bild.linie(round(x), 3, round(x), max(3, round(y) - len(z)), (230, 240, 255))
            else:
                x, y = bogen((p - 0.45) / 0.55, 46, 9, ziel if k < 3 else BX, 12 if k < 2 else 8, 2)
            mal(unter, x, y, z, DF)
        elif not zurueck:
            mal(bild, ziel, 12 if k < 2 else 8, z, DF)
        elif f < HAT:                                   # alles fliegt zurück
            p = min(1, max(0, (f - GIBT - 4 * k) / 12))
            x, y = bogen(p, ziel, 12 if k < 2 else 8, LX - 3 + 6 * k if k < 2 else LX, 11 if k < 2 else 3, 3)
            if p < 1 or k < 2:
                mal(bild, x, y, z, DF)
    # der Bär
    if f < BLUB:
        froh = any(t + 20 <= f < t + 30 for t in BISSE)
        zieht = any(t <= f < t + 12 for t in BISSE)
        baer(bild, BX - (1 if zieht and (f // 2) % 2 else 0), 12 - (huepft(f, 1, 8) if froh else 0), f, "froh" if froh else "auf", schal=f >= BISSE[3] + 22)
    elif f < ROT_:
        baer(bild, BX, 12, f, "schreck" if f >= TAUCHT else "auf", schal=True)
    else:
        baer(bild, BX, 12, f, "rot" if f < TANZ + 10 else "froh", schal=f < GIBT + 8)
    # die Angel
    if f < TAUCHT:
        zieht = 0
        for t in BISSE:
            if t <= f < t + 22:
                zieht = weich(f, t, t + 10) * (1 - weich(f, t + 14, t + 22))
        tx, ty = 46, round(4 - 2 * zieht)
        bild.linie(32, 9, tx, ty, (240, 190, 110))
        haengt = next((t for t in BISSE if t + 6 <= f < t + 22), None)
        if haengt is None:
            zuckt = any(t <= f < t + 6 for t in BISSE)
            bild.linie(tx, ty, LX - 2, 12, (230, 240, 255))
            bild.rechteck(LX - 3, 12 + (f // 2) % 2 if zuckt else 12, 2, 2, (255, 60, 70))
    # das Walross im Badeanzug
    if BLUB <= f < OBEN:
        for k in range(4):
            u = (f + 5 * k) % 16
            bild.setze(LX - 5 + 3 * k, 13 - u // 3, (220, 240, 255))
    if f >= TAUCHT:
        y = 12 + 12 * (1 - weich(f, TAUCHT, OBEN))
        z = list(WALROSS)
        boese = f < GIBT + 10
        if boese:                                       # zornige Brauen, es bebt
            z[1] = "..nkknnnkkn.."
            wx = LX + ((f // 2) % 2 if f > OBEN else 0)
        else:
            wx = LX
            if zu(f, 44, 10) or f > TANZ and (f // 8) % 2:
                z[2] = "..nnnnnnnnn.."
        if f > TANZ:
            y = 12 - huepft(f, 1, 8)
        mal(unter, wx, y, z, WF)
        if boese and f > OBEN:
            for q in range(3):                          # Dampf aus den Ohren
                u = (f + 4 * q) % 12
                bild.setze(LX - 7 - u // 3, 4 - u // 4, (255, 255, 255))
                bild.setze(LX + 7 + u // 3, 4 - u // 4, (255, 255, 255))
        if f >= HAT - 8:                                # wieder angezogen
            mal(bild, wx, round(y) - 8, HUT, DF)
            mal(bild, wx, round(y) - 4, ["gwgwgwgwg"], DF)
            bild.rechteck(wx + 3, round(y) - 3, 2, 4, DF["g"])
    if TAUCHT + 2 <= f < TAUCHT + 22:
        ausruf(bild, 37, 1)
    if f >= TANZ + 6:
        herzen(bild, f, TANZ + 6, ((39, 5),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
