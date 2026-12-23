"""Der Hase klaut dem Schneemann immer wieder die Möhrennase und frisst sie auf, da steckt sich der Schneemann heimlich eine rote Chilischote ins Gesicht. Der Hase beißt hinein, wird feuerrot bis in die Ohrenspitzen, springt kopfüber in den Schnee, und der Schneemann schüttelt sich vor Lachen."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _figurinen import HASE, HASEF, bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "chilinase"
TITEL = "Die scharfe Nase"
MODELL = "Opus 5.6"

HIMMEL = (40, 84, 190)
MANN = ["....hhhhh....", "....hhhhh....", "...hhhhhhh...", "...wwwwwww...", "..wwkwwwkww..", "..wwwwwwwww..", "..wwwwwwwww..", "...wwwwwww...", "...ggggggg...", "..wwwwwwggw..", ".wwwwwkwwwww.", ".wwwwwwwwwww.", ".wwwwwkwwwww.", "..wwwwwwwww.."]
MF = {"h": (90, 60, 160), "w": (255, 255, 255), "k": (24, 18, 50), "g": (60, 190, 110), "m": (90, 60, 120)}
MOEHRE = ["oooo..", ".ooooo"]
CHILI = ["grrr..", ".rrrrr", "....rr"]
NF = {"o": (255, 130, 30), "r": (240, 20, 40), "g": (60, 200, 80)}
MX, HX = 17, 45                                         # Schneemann und Hase
KLAUT1, FRISST1, NEU1, KLAUT2, FRISST2, NEU2, KLAUT3, BEISST, ROT_, SPRINGT, KOPF, HERAUS, ENDE = 22, 42, 62, 70, 90, 112, 136, 156, 164, 184, 194, 226, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def mann(b, f, laune="froh", nase=None, blick=0, lacht=False):
    z = list(MANN)
    if laune == "zu" or zu(f, 54, 8):
        z[4] = "..wwwwwwwww.."
    elif laune == "zwinkert":
        z[4] = "..wwkwwwwww.."
    x = MX + ((f // 3) % 2 if lacht else 0)
    mal(b, x, 13, z, MF)
    if laune == "traurig":
        b.rechteck(x - 2, 7, 3, 1, MF["m"])
        b.setze(x - 3, 8, MF["m"])
        b.setze(x + 1, 8, MF["m"])
    elif lacht:
        b.rechteck(x - 3, 6, 5, 2 - (f // 5) % 2, (150, 30, 70))
    else:
        b.setze(x - 4, 6, MF["m"])
        b.rechteck(x - 3, 7, 3, 1, MF["m"])
        b.setze(x, 6, MF["m"])
    if nase:
        nasenstueck(b, x + 3, 6, nase)


def nasenstueck(b, x, y, art):
    mal(b, x, y + (1 if art == "chili" else 0), CHILI if art == "chili" else MOEHRE, NF)


def hase(b, x, y, f, links=True, rot=0.0, kopfueber=False, geht=False, kaut=False):
    z = list(HASE)
    if zu(f, 52, 14):
        z[3] = ".pwwp."
    if geht and (f // 4) % 2:
        z[-1] = "w..w.."
    if kaut and (f // 3) % 2:
        z[4] = ".wwpp."
    fb = dict(HASEF)
    if rot:                                             # die Röte steigt von unten bis in die Ohren
        neu = []
        for k, r in enumerate(z):
            neu.append(r.replace("w", "R").replace("p", "S") if k >= 8 - round(8 * rot) else r)
        z = neu
        fb.update({"R": (240, 40, 40), "S": (255, 150, 60)})
    if kopfueber:
        z = z[::-1]
    mal(b, x, y, z, fb, links)


def extra(bild, f, leer):
    # der Schneemann
    if f < KLAUT1:
        mann(bild, f, nase="moehre")
    elif f < NEU1:
        mann(bild, f, "traurig")
    elif f < KLAUT2:
        mann(bild, f, nase="moehre" if f >= NEU1 + 4 else None)
    elif f < NEU2:
        mann(bild, f, "traurig")
    elif f < KLAUT3:                                    # diesmal zwinkert er
        mann(bild, f, "zwinkert" if NEU2 + 10 <= f < KLAUT3 - 2 else "froh", nase="chili" if f >= NEU2 + 4 else None)
    else:
        mann(bild, f, "zu" if f >= SPRINGT and (f // 7) % 2 else "froh", lacht=f >= ROT_ + 6)
    # der Hase holt sich eine Nase nach der anderen
    for start, isst, ende, art in ((KLAUT1, FRISST1, NEU1 + 6, "moehre"), (KLAUT2, FRISST2, KLAUT3 - 14, "moehre"), (KLAUT3, BEISST, SPRINGT, "chili")):
        vor = 14
        if start - vor <= f < start:                    # ein Satz hinüber
            x, y = bogen((f - start + vor) / vor, HX, 13, 28, 13, 4)
            hase(bild, x, y, f)
            return
        if start <= f < isst:                           # und mit der Beute zurück
            x, y = bogen((f - start - 3) / (isst - start - 3), 28, 13, HX, 13, 4)
            hase(bild, x, y, f, links=f < start + 3)
            nasenstueck(bild, x + (-5 if f < start + 3 else 6), y - 3, art)
            return
        if isst <= f < ende:
            if art == "moehre":
                n = (f - isst) // 6
                hase(bild, HX, 13, f, links=False, kaut=n < 4)
                if n < 4:
                    mal(bild, HX + 6 - n / 2, 11, [r[: 6 - n - (n > 2)] for r in MOEHRE], NF)
            else:
                p = weich(f, ROT_, ROT_ + 14)
                zittert = (f // 2) % 2 if f > ROT_ else 0
                hase(bild, HX + zittert, 13 - (1 if f > ROT_ + 10 and (f // 3) % 2 else 0), f, links=False, rot=p, kaut=f < ROT_)
                if f < ROT_:
                    mal(bild, HX + 5, 12, [r[:4] for r in CHILI], NF)
                if f > ROT_ + 8:                        # es dampft aus den Ohren und zischt aus dem Maul
                    for s in (-1, 1):
                        for k in range(3):
                            u = (f + 4 * k) % 12
                            bild.rechteck(HX + s * (4 + u // 3) - (1 if s < 0 else 0), 5 - u // 3, 2, 1, (235, 240, 255))
                    n = 3 + (f // 3) % 3
                    bild.rechteck(HX + 4, 9, n, 2, (255, 150, 30))
                    bild.rechteck(HX + 4, 9 + (f // 2) % 2, max(1, n - 2), 1, (255, 230, 90))
                    ausruf(bild, HX + 9, 1)
            return
    if f < KLAUT3:
        hase(bild, HX, 13, f, links=True)
    elif f < KOPF:                                      # kopfüber in den Schnee
        x, y = bogen((f - SPRINGT) / (KOPF - SPRINGT), HX, 13, 50, 14, 6)
        hase(bild, x, y, f, rot=1.0, kopfueber=f > SPRINGT + 5)
    elif f >= HERAUS:                                   # wieder weiß, die Zunge hängt noch heraus
        p = min(1, (f - HERAUS) / 6)
        hase(bild, 50 - 5 * p, 13 - round(5 * 4 * p * (1 - p)), f, links=True)
        if p == 1:
            bild.rechteck(HX, 10, 2, 2, (255, 60, 110))
        for q, (a, w) in enumerate(((2, 4), (4, 9))):
            bild.rechteck(53 - a, 12 + q, w, 1, (240, 246, 255))
    else:
        kuehl = weich(f, KOPF + 8, HERAUS)
        rot = 1 - 0.8 * kuehl
        fb = {k: tuple(round(v + (w - v) * rot) for v, w in zip(HASEF[k], (240, 40, 40))) if k != "k" else HASEF[k] for k in HASEF}
        zappelt = (f // 4) % 2
        z = list(HASE)[::-1]
        if zappelt:
            z[0] = "w..w.."
        h = 5
        mal(bild, 50, 13, z[:h], fb)
        for q, (a, w) in enumerate(((3, 6), (5, 10))):  # der aufgewühlte Schnee
            bild.rechteck(50 - a, 12 + q, w, 1, (240, 246, 255))
        if f < KOPF + 40:                               # Zisch!
            for k in range(4):
                u = (f + 6 * k) % 24
                bild.rechteck(43 + 5 * k + (u // 5) % 2, 9 - u // 3, 1, 2, (225, 236, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
