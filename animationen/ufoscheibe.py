"""Das Kind wirft die gelbe Wurfscheibe, und der Hund bringt sie jedes Mal stolz zurück. Beim dritten Mal kommt er mit einer silbernen, die blinkt, und oben schaut ein kleiner grüner Kerl heraus, das Kind winkt ihm zu und wirft die Scheibe ganz hoch, und sie saust zwischen den Sternen davon."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, weich
from _figurinen import kind
from _form import mal
from _pfad import pfad
from _raffen import gerafft
from _stell import zu
from _truhe import hund

NAME = "ufoscheibe"
TITEL = "Die falsche Wurfscheibe"
MODELL = "Opus 5.6"

HIMMEL = (22, 26, 96)
# (Wurf, Hund rennt los, ist aus dem Bild, kommt zurück, ist da)
RUNDEN = ((14, 18, 36, 42, 62), (70, 74, 90, 96, 114), (122, 126, 142, 156, 176))
KERL, WIRFT, WEG, ENDE = 182, 206, 240, 256
HX = 21                                                 # hier steht der Hund beim Kind
KERLCHEN = ["g...g", ".ggg.", "gkgkg", ".ggg."]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((16, 2), (30, 1), (44, 3), (57, 1), (37, 6)):
            b.setze(x, y, (160, 170, 236))


def scheibe_gelb(b, x, y):
    b.rechteck(round(x) - 1, round(y), 3, 1, (255, 246, 170))
    b.rechteck(round(x) - 2, round(y) + 1, 5, 1, (255, 200, 40))


def ufo(b, x, y, f, kerl=0.0):
    """Silberne Scheibe, 9 breit, blinkt am Rand; kerl = wie weit er herausschaut."""
    x, y = round(x), round(y)
    if kerl > 0.13:
        n = round(4 * kerl)
        z = KERLCHEN[:n]
        if zu(f, 30, 5):
            z = [r.replace("k", "g") for r in z]
        mal(b, x + 0.5, y - 1, z, {"g": (120, 255, 120), "k": (20, 30, 50)})
    else:
        b.rechteck(x - 1, y - 1, 3, 1, (150, 230, 255))
    b.rechteck(x - 3, y, 7, 1, (236, 240, 255))
    b.rechteck(x - 4, y + 1, 9, 1, (176, 186, 220))
    for k in range(3):
        b.setze(x - 3 + 3 * k, y + 1, ((255, 80, 100), (255, 225, 90), (110, 240, 255))[(k + f // 5) % 3])


def extra(bild, f, leer):
    runde = next((k for k in (2, 1, 0) if f >= RUNDEN[k][0]), -1)
    # das Kind
    wirft = any(t - 2 <= f < t + 6 for t, *_ in RUNDEN) or WIRFT - 2 <= f < WIRFT + 8
    kind(bild, 5, 13, f, froh=f > KERL + 6 and f < WIRFT)
    # der Hund rennt hinaus und bringt die Scheibe zurück
    hx, links, rennt, traegt = HX, True, False, False
    if runde >= 0:
        t, los, fort, kommt, da = RUNDEN[runde]
        if los <= f < fort:
            hx, links, rennt = HX + 52 * ((f - los) / (fort - los)) ** 1.3, False, True
        elif fort <= f < kommt:
            hx = 90
        elif kommt <= f < da:
            hx, rennt, traegt = 74 - (74 - HX) * weich(f, kommt, da), True, True
        elif f >= da:
            traegt = f < da + 5 or runde == 2 and f < KERL
        if f < los:
            links = f < t
    if f >= WIRFT:
        links = f < WIRFT + 6
    if hx < 74:
        hund(bild, hx, 13 - (1 if rennt and (f // 3) % 2 else 0), f, links=links, geht=rennt, froh=f > KERL + 4 and f < WIRFT)
    # die Scheiben
    maul = (hx - 8, 7)
    in_der_hand = (10, 7)
    if runde < 2 or f < RUNDEN[2][2]:
        if runde < 0:
            scheibe_gelb(bild, *in_der_hand)
        else:
            t, los, fort, kommt, da = RUNDEN[runde]
            if f < t + 24 and f >= t:
                scheibe_gelb(bild, *pfad((f - t) / 20, [(0, 10, 7), (0.16, 13, 2), (0.6, 40, 1), (1, 68, 3)]))
            elif traegt:
                scheibe_gelb(bild, *maul)
            elif f >= da:
                q = weich(f, da + 5, da + 7)
                scheibe_gelb(bild, maul[0] + (10 - maul[0]) * q, 7)
    if runde == 2 and f >= RUNDEN[2][3]:
        kerl = weich(f, KERL, KERL + 8)
        if f < WIRFT:
            ufo(bild, hx - 9 if f < KERL else 12, 8, f, kerl * (1 - weich(f, WIRFT - 5, WIRFT)))
        elif f < WEG:
            u = (f - WIRFT) / (WEG - WIRFT)             # steil hinauf, über den Hund hinweg, dann zu den Sternen
            x, y = pfad(u, [(0, 12, 8), (0.2, 13, 2), (0.45, 32, 2), (0.62, 42, 6), (0.8, 50, 6), (1, 59, 2)])
            if u < 0.9:
                ufo(bild, x, y, f, weich(u, 0.5, 0.6) - weich(u, 0.8, 0.86))
            else:
                bild.rechteck(round(x) - 1, round(y), 3, 1, (236, 240, 255))
        elif f < WEG + 8:                               # ein letztes Aufblitzen zwischen den Sternen
            r = 2 if f < WEG + 5 else 1
            for q in range(-r, r + 1):
                bild.setze(58 + q, 3, (255, 250, 200))
                bild.setze(58, 3 + q, (255, 250, 200))
    # die Arme des Kindes: werfen und winken
    if wirft:
        bild.setze(8, 9, (245, 200, 165))
        bild.setze(9, 8, (245, 200, 165))
    elif KERL + 6 <= f < WIRFT - 2 or f >= WIRFT + 10:
        h = (f // 4) % 2
        bild.setze(8, 10, (50, 130, 245))
        bild.setze(9, 9 - h, (245, 200, 165)) if f >= WIRFT + 10 else bild.setze(1, 8 - h, (245, 200, 165))
    if RUNDEN[2][4] <= f < KERL + 4:
        frage(bild, 4, 0)
    if KERL + 6 <= f < KERL + 22:
        ausruf(bild, 26, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)
