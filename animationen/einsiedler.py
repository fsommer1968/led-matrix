"""Der kleine Krebs sucht ein neues Haus für seinen nackten Rücken, die Nussschale ist ihm zu klein, der Stiefel viel zu groß, da findet er eine glänzende Christbaumkugel, die passt genau. Stolz hängt er sich damit an den Zweig, und die Maus erschrickt, als die Kugel ihr zuwinkt."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _stell import zu

NAME = "einsiedler"
TITEL = "Der Krebs sucht ein Haus"
MODELL = "Opus 5.6"

HIMMEL = (40, 82, 190)
KREBS = ["...w.w......", "...k.k......", "qq.q.q..ss..", "q.qqqqqssss.", "qqqqqqqsssss", ".qqkkqqqsss.", "..qqqqqqqs..", ".q.q.q.q...."]
KREBS2 = KREBS[:-1] + ["q.q.q.q....."]
WINKT = ["qq.w.w......", "q..k.k......", "qq.q.q..ss..", ".qqqqqqssss."] + KREBS[4:]
KF = {"q": (255, 112, 50), "w": (255, 255, 255), "k": (24, 14, 40), "s": (255, 200, 170)}
STIEFEL = ["wwwww..", "rrrrr..", "rrrrr..", "rrrrr..", "rrrrrr.", "rrrrrrr", "kkkkkkk"]
NUSS = ["..d..", ".nnn.", "nnnnn", "nnenn"]
KUGEL = ["...y...", "..mmm..", ".mtmmm.", "mtmmmmm", "ttttttt", "mmmmmmM", ".mmmmM.", "..MMM.."]
DF = {"r": (240, 40, 60), "R": (170, 20, 50), "w": (255, 255, 255), "k": (40, 30, 60), "d": (130, 80, 60), "n": (214, 140, 80), "e": (255, 220, 170), "y": (255, 215, 70), "m": (206, 66, 236), "M": (136, 38, 176), "t": (255, 232, 255)}
AST, AST_H = (0, 130, 60), (50, 190, 100)
NUSS_AN, NUSS_AB, ZUM_STIEFEL, STIEFEL_AN, STIEFEL_AB, ZUR_KUGEL, KUGEL_AN, SPRUNG, HAENGT, MAUS_, WINKEN, ENDE = 32, 54, 62, 78, 106, 116, 134, 160, 172, 176, 202, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):                              # ein Tannenzweig ragt von rechts herein
        b.rechteck(36, 0, 28, 1, AST)
        for x in range(37, 64, 3):
            b.rechteck(x, 1, 2, 1, AST_H)
        for x, c in ((57, (255, 205, 60)),):
            b.rechteck(x - 1, 3, 4, 3, c)
            b.rechteck(x, 2, 2, 5, c)
            b.setze(x, 3, (255, 250, 210))


def krebs(b, x, y, f, geht=False, links=False, augen=True, winkt=False):
    z = list(WINKT if winkt and (f // 6) % 2 else KREBS2 if geht and (f // 3) % 2 else KREBS)
    if zu(f, 50, 20):                                   # die Stielaugen ziehen sich ein
        z[0], z[1] = "............", "...w.w......"
    mal(b, x, y, z, KF, links)


def extra(bild, f, leer):
    geht, y, x = False, 13, 0
    if f < 18:
        x, geht = -4 + 14 * f / 18, True
    elif f < NUSS_AB:
        x = 10
    elif f < STIEFEL_AN:
        x = 10 + 18 * weich(f, ZUM_STIEFEL, STIEFEL_AN)
        geht = f > ZUM_STIEFEL
    elif f < ZUR_KUGEL:
        x = 28 + (1 if f < STIEFEL_AB and (f // 5) % 2 else 0)
    elif f < KUGEL_AN:
        x, geht = 28 + 12 * (f - ZUR_KUGEL) / (KUGEL_AN - ZUR_KUGEL), True
    elif f < SPRUNG:
        x, y = 40, 13 - (huepft(f, 2, 7) if f > KUGEL_AN + 6 else 0)
    elif f < HAENGT:
        p = (f - SPRUNG) / (HAENGT - SPRUNG)
        x, y = 40, 13 - 4 * p
    else:
        x, y = 40, 9
    # Nuss und Stiefel liegen noch da
    if f < NUSS_AN - 8:
        mal(bild, 20, 13, NUSS, DF)
    elif f < NUSS_AN:
        p = (f - NUSS_AN + 8) / 8
        mal(bild, 20 - 7 * p, 13 - 6 * p, NUSS, DF)
    if f < STIEFEL_AN - 6:
        mal(bild, 37, 13, STIEFEL, DF, False)
    if f >= STIEFEL_AB:                                 # umgekippt
        p = min(1, (f - STIEFEL_AB) / 7)
        for r, z in enumerate(STIEFEL):
            for c, q in enumerate(z):
                if q != ".":
                    bild.setze(24 - 8 * p - r, 7 + 6 * p - c + (6 - 6 * p) * 0 if p >= 1 else 7 + r * 0.6 - c * 0.6 + 4 * p, DF[q])
    if f < KUGEL_AN - 6 and f > 0:
        mal(bild, 49, 13, KUGEL, DF)
    # der Krebs, mal mit diesem, mal mit jenem Haus
    if STIEFEL_AN <= f < STIEFEL_AB:
        krebs(bild, x, 13, f, True)
        mal(bild, x + 3.5, 11, STIEFEL, DF, True)
    else:
        krebs(bild, x, y, f, geht or HAENGT <= f < HAENGT + 20, winkt=f >= WINKEN)
        if NUSS_AN <= f < NUSS_AB:
            mal(bild, x + 3.5, 10 + (f // 5) % 2, NUSS, DF)
        elif NUSS_AB <= f < NUSS_AB + 12:               # schüttelt sie ab
            p = (f - NUSS_AB) / 12
            mal(bild, x + 4 + 8 * p, 10 + 3 * p - 16 * p * (1 - p), NUSS, DF)
        elif f >= KUGEL_AN - 6:
            p = min(1, (f - KUGEL_AN + 6) / 6)
            mal(bild, x + 9 - 4 * p, y - (0 if p < 1 else 0), KUGEL, DF)
            if f >= HAENGT:
                bild.rechteck(round(x) + 4, 1, 1, 1, DF["y"])
    if f >= NUSS_AB + 12:
        mal(bild, 22 if f < STIEFEL_AN else 22, 13, NUSS, DF) if f < STIEFEL_AN - 8 else None
    if NUSS_AN + 8 <= f < NUSS_AB or STIEFEL_AN + 12 <= f < STIEFEL_AB:
        frage(bild, round(x) - 7, 1)
    if KUGEL_AN + 4 <= f < SPRUNG:
        funkeln(bild, f, x + 5, 9, (255, 245, 190), 7)
    # die Maus
    if f >= MAUS_:
        mx = 66 - 11 * weich(f, MAUS_, MAUS_ + 18)
        schreck = WINKEN + 4 <= f < WINKEN + 18
        maus(bild, mx + (2 if f >= WINKEN + 4 else 0), 13 - (huepft(f, 2, 7) if schreck else 0), f, links=True)
        if schreck:
            ausruf(bild, 52, 4)
        if f >= WINKEN + 22:
            herzen(bild, f, WINKEN + 22, ((51, 8),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
