"""Zwei Weihnachtsmänner stehen sich gegenüber, einer sieht aus wie der andere, da zupft die Maus den ersten am Bart, und der ist echt. Sie zupft den zweiten, der Bart schnellt am Gummi zurück, das ganze Kostüm fällt herunter, und da sitzt verlegen der Fuchs und bekommt die Mütze wieder aufgesetzt."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, weich
from _figurinen import bogen, paket
from _form import mal
from _gestalten import maus
from _manege import FUCHSF, FUCHSSITZT, herzen
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _stell import zu
from _zutaten import puff

NAME = "falscher_bart"
TITEL = "Welcher ist der echte Weihnachtsmann?"
MODELL = "Opus 5.6"

HIMMEL = (34, 62, 168)
AX, BX = 12, 51                                         # die beiden Weihnachtsmänner
BART = ["wwwww", "wwwww", ".wwww", "..ww."]
MUETZE = ["...ww.", ".rrrw.", "rrrrr.", "wwwwww"]
ZUM_A, ZIEHT_A, LOS_A, ZUM_B, ZIEHT_B, SCHNELLT, FAELLT, MUETZE_, AUF, WURF, ENDE = 44, 60, 88, 100, 126, 156, 164, 194, 208, 216, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def santa(b, x, f, links, winkt=False, au=False, zu_=False, froh=False):
    z = list(SANTA)
    if zu_ or au or zu(f, 50, 20) or froh and (f // 9) % 2:
        z[4] = z[4].replace("k", "h")
    fb = dict(SANTAF)
    if au:
        fb["h"] = (255, 130, 110)
    mal(b, x, 13, z, fb, links)
    if winkt:                                           # beide winken genau gleich
        s = -1 if links else 1
        hx = round(x) + (4 if s > 0 else -5)
        b.rechteck(hx, 5 + (f // 6) % 2, 1, 4, SANTAF["r"])
        b.setze(hx, 4 + (f // 6) % 2, SANTAF["h"])


def extra(bild, f, leer):
    paket(bild, 29, 13, 8, 4, (60, 190, 110), (255, 230, 120))
    # der echte
    zieht = ZIEHT_A + 4 <= f < LOS_A
    santa(bild, AX + (1 if zieht and (f // 3) % 2 else 0), f, False, winkt=f < ZUM_A, au=zieht, froh=f >= FAELLT + 12)
    # der falsche
    if f < FAELLT:
        zieht_b = ZIEHT_B + 4 <= f < SCHNELLT
        santa(bild, BX, f, True, winkt=f < ZUM_A, zu_=False)
        if zieht_b or SCHNELLT <= f < SCHNELLT + 5:     # Haut unter dem Bart: eine Fuchsschnauze schaut heraus
            bild.rechteck(BX - 4, 7, 6, 3, FUCHSF["f"])
            bild.setze(BX - 5, 8, FUCHSF["k"])
            bild.rechteck(BX - 4, 9, 4, 1, FUCHSF["w"])
    else:
        z = list(FUCHSSITZT)
        if zu(f, 44, 12) or FAELLT + 10 <= f < MUETZE_ and (f // 10) % 2:
            z = [r.replace("k", "f") for r in z]
        rot = FAELLT <= f < AUF
        if rot:                                         # rote Backe vor Verlegenheit
            z[3] = "....fffrfn"
        y = 13 - (huepft(f, 2, 8) if f > WURF + 14 else 0)
        mal(bild, BX + 1, y, z, {**FUCHSF, "r": (255, 60, 90)}, True)
        if f < MUETZE_:                                 # Mütze und Mantel liegen im Schnee
            mal(bild, 43, 13, MUETZE, SANTAF)
        elif f < AUF:
            mx, my = bogen((f - MUETZE_) / (AUF - MUETZE_), 43, 13, BX, 6, 5)
            mal(bild, mx, my, MUETZE, SANTAF, True)
        else:
            mal(bild, BX, y - 8, MUETZE, SANTAF, True)
        bild.rechteck(58, 12, 6, 2, SANTAF["r"])
        bild.rechteck(59, 11, 4, 1, SANTAF["r"])
        bild.rechteck(58, 13, 3, 1, SANTAF["w"])
        puff(bild, BX, 8, f - FAELLT, 14, (240, 235, 255), 9)
    # die Maus und die Bärte
    if f < ZUM_A:
        maus(bild, 29, 8, f, links=(f // 12) % 2 == 1)
        if 12 <= f:
            frage(bild, 34, 0)
    elif f < ZIEHT_A:
        p = (f - ZUM_A) / (ZIEHT_A - ZUM_A)
        x, y = bogen(min(1, p / 0.6), 29, 8, 23, 13, 3)
        maus(bild, x - 1 * max(0, p - 0.6) / 0.4, y, f, links=True)
    elif f < LOS_A:
        r = (f // 3) % 2 if f > ZIEHT_A + 4 else 0
        maus(bild, 22 + r, 13, f, links=True)
        bild.rechteck(17, 9, 3 + r, 2, SANTAF["w"])
        if f > ZIEHT_A + 6:
            ausruf(bild, 20, 1)
    elif f < ZIEHT_B:
        p = min(1, max(0, (f - ZUM_B) / (ZIEHT_B - ZUM_B - 2)))
        if p < 0.75:
            x, y = 23 + 18 * p / 0.75, 13
            if 23.5 < x < 36:                           # über das Paket
                y = 8 - (1 if 27 < x < 32 else 0)
        else:
            x, y = 41, 13
        maus(bild, x, y - (f // 4) % 2 * (0 if p in (0, 1) else 1), f, links=False)
    elif f < SCHNELLT:
        weg = 5 * weich(f, ZIEHT_B + 4, SCHNELLT - 4)
        mx = 41 - weg * 0.6
        bx = 45 - weg
        bild.linie(round(bx) + 1, 9, 46, 8, (255, 220, 120))   # das Gummiband
        bild.linie(round(bx) + 1, 10, 46, 9, (255, 220, 120))
        mal(bild, round(bx) + 1, 11, BART, SANTAF)
        maus(bild, mx - 1, 13 if weg < 4.5 else 13, f, links=False)
    elif f < SCHNELLT + 4:
        mal(bild, 43 + (f - SCHNELLT) * 1.5, 11, BART, SANTAF)
        maus(bild, 37, 13, f)
    else:
        froh = f > WURF + 14
        maus(bild, 36, 13 - (huepft(f, 2, 7) if froh else 0), f)
        if FAELLT + 2 <= f < FAELLT + 26:
            ausruf(bild, 38, 2)
            ausruf(bild, 20, 2)
    # und ein Päckchen für den Neuen
    if WURF <= f < WURF + 14:
        px, py = bogen((f - WURF) / 14, 17, 9, 44, 13, 7)
        paket(bild, px, py, 5, 3, (255, 110, 180), (255, 240, 150))
    elif f >= WURF + 14:
        paket(bild, 44, 13, 5, 3, (255, 110, 180), (255, 240, 150))
        herzen(bild, f, WURF + 16, ((58, 3), (20, 5)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
