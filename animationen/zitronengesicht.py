"""Der Kater beißt übermütig in eine Zitrone, da ziehen sich ihm die Augen zu, der Mund wird winzig, und der ganze Kopf schrumpft zusammen. Die Maus lacht und isst die restliche Zitrone seelenruhig auf wie einen Apfel, und vom bloßen Zuschauen zieht es dem Kater das Gesicht gleich noch einmal zusammen."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "zitronengesicht"
TITEL = "Sauer macht lustig"
MODELL = "Opus 5.6"

WAND = (40, 96, 150)
KATER = ["oo.........oo", "ooo.......ooo", "opooooooooopo", "ooooooooooooo", "ooggkoookggoo", "ooggkoookggoo", "ooooooooooooo", "owwwwwnwwwwwo", "owwwwwwwwwwwo", ".wwkwwwwwkww.", "..wwkkkkkww..", "...wwwwwww..."]
KAUT = KATER[:9] + [".wwwwkkkwwww.", "..wwwrrrwww..", "...wwwwwww..."]
# alles zieht sich zusammen: schmaler Kopf, die Augen zugekniffen, der Mund ein Punkt
SAUER = ["..o.....o..", "..oo...oo..", "..ooooooo..", ".okoooooko.", ".ookoookoo.", ".okoooooko.", "..owwnwwo..", "..wwwkwww..", "..wwkrkww..", "...wwkww..."]
SAUER2 = ["..o...o..", "..ooooo..", ".okoooko.", ".ookokoo.", "..wwnww..", "..wkrkw..", "...wkw..."]
KF = {"o": (255, 140, 40), "p": (255, 170, 180), "g": (120, 255, 120), "k": (24, 14, 36), "w": (255, 246, 232), "n": (255, 90, 130), "r": (190, 40, 70)}
SF = {**KF, "o": (236, 190, 50)}                        # sauer: er läuft gelblich an
MAUS = ["aaaa.....aaaa", "aAAab.b.baAAa", "aAAabbbbbaAAa", "aaabbbbbbbaaa", "..bbbbbbbbb..", "..bkkbbbkkb..", "..bkkbbbkkb..", "..bbbbabbbb..", "..bbbkkkbbb..", "...bbbbbbb..."]
MKAUT = MAUS[:8] + ["..bkkkkkkkb..", "..bbkrrrkbb..", "...bbbbbbb..."]
MLACHT = MAUS[:5] + ["..bbkbbbkbb..", "..bkbkbkbkb..", "..bbbbabbbb..", "..bkkkkkkkb..", "..bbkrrrkbb..", "...bbbbbbb..."]
MF = {"a": (255, 120, 160), "A": (255, 180, 200), "b": (190, 194, 220), "k": (20, 14, 36), "r": (240, 70, 100)}
ZITRONE = ["...yyyyy...", ".yyyyyyyyY.", "yyyyyyyyyyY", "Yyyyyyyyyyy", ".yyyyyyyyY.", "...yyyyy..."]
ZF = {"y": (255, 236, 60), "Y": (240, 190, 30), "e": (255, 252, 200)}
KX, MX = 14, 51
BEISST, SAUER_, LACHT, ERHOLT, ROLLT, MAUS_, ISST, NOCHMAL, ENDE = 24, 40, 62, 100, 106, 124, 132, 156, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (230, 150, 90))
        b.rechteck(0, 15, 64, 1, (150, 90, 60))


def zitrone(b, x, y, bisse=0, links=False):
    """Zitrone, 11 breit; jeder Biss nimmt ein Stück und zeigt das helle Fruchtfleisch."""
    z = [list(r) for r in ZITRONE]
    for r in z:
        for c in range(11):
            if c < 2.6 * bisse:
                r[c] = "."
            elif c < 2.6 * bisse + 1.5 and bisse and r[c] != ".":
                r[c] = "e"
    mal(b, x, y, ["".join(r) for r in z], ZF, links)


def sauergesicht(b, x, f, stufe):
    """stufe 1 = zusammengezogen, 2 = ganz eingeschrumpelt; der Kopf schüttelt sich."""
    x += (f // 2) % 2
    if stufe == 1:
        mal(b, x, 13, SAUER, SF)
    else:
        mal(b, x, 13, SAUER2, SF)


def extra(bild, f, leer):
    # der Kater
    if f < BEISST:
        mal(bild, KX, 13, KATER if not zu(f, 60, 14) else KATER[:4] + ["ooooooooooooo", "ookkkoookkkoo"] + KATER[6:], KF)
    elif f < SAUER_:
        mal(bild, KX, 13, KAUT if (f // 4) % 2 else KATER, KF)
    elif f < ERHOLT:
        u = f - SAUER_
        if u < 8:
            sauergesicht(bild, KX, f, 1)
        elif u < 44:
            sauergesicht(bild, KX, f, 2 if u > 14 else 1)
        else:
            sauergesicht(bild, KX, f, 1)
    elif f < NOCHMAL:
        weit = KATER[:3] + ["oogggooogggoo", "oogkgooogkgoo"] + KATER[5:9] + [".wwwwkkkwwww.", "..wwwkkkwww..", "...wwwwwww..."]
        mal(bild, KX, 13, weit if f > MAUS_ + 6 else KATER, KF)
    else:
        u = (f - NOCHMAL) % 60
        sauergesicht(bild, KX, f, 2 if 14 < u < 50 else 1)
    # die Zitrone
    if f < BEISST:
        zitrone(bild, 32 - 5 * weich(f, 12, BEISST), 13)
    elif f < ERHOLT + 6:
        n = 1 if f >= BEISST + 6 else 0
        zitrone(bild, 27 + 2 * weich(f, SAUER_, SAUER_ + 10), 13, n)
    elif f < ISST:
        zitrone(bild, 29 + 6 * weich(f, ROLLT, MAUS_), 13, 1)
    else:                                               # die Maus isst sie von rechts her auf
        n = min(4, 1 + (f - ISST) // 14)
        if n == 3:                                      # nur noch ein Happen
            mal(bild, 41, 12, [".yy.", "eyyy", "eyyy", ".yy."], ZF)
        elif n < 4:
            z = [list(r) for r in ZITRONE]
            for r in z:
                for c in range(11):
                    rechts = 11 - 2.6 * (n - 1) if n > 1 else 99
                    if c < 2.6 or c >= rechts:
                        r[c] = "."
                    elif c < 4 or c >= rechts - 1.2:
                        r[c] = "e" if r[c] != "." else "."
            mal(bild, 35 + 2.4 * (n - 1), 13, ["".join(r) for r in z], ZF)
    # die Maus
    if f < SAUER_ + 14:
        z = MAUS if not zu(f, 48, 30) else MAUS[:5] + ["..bbbbbbbbb..", "..bkkbbbkkb.."] + MAUS[7:]
        mal(bild, MX, 13, z, MF)
        if SAUER_ + 2 <= f:
            ausruf(bild, 41, 1)
    elif f < ROLLT:                                     # sie lacht sich krumm
        mal(bild, MX, 13 - (f // 4) % 2, MLACHT, MF)
    elif f < ISST:
        mal(bild, MX - 2 * weich(f, ROLLT, MAUS_), 13, MAUS, MF)
    elif f < ISST + 50:
        mal(bild, MX - 2, 13, MKAUT if (f // 5) % 2 else MAUS, MF)
    else:
        mal(bild, MX - 2, 13 - (f // 5) % 2, MLACHT, MF)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
