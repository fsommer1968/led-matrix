"""Der Pinguin angelt gemütlich, da kommt der dicke Eisbär und will das Eisloch für sich. Der Pinguin klemmt sich das Loch einfach unter den Flügel, legt es ein Stück weiter wieder hin, springt hinein und zieht es hinter sich zu."""
from szene import eff, szene
from _buehne import weich
from _figurinen import bogen, pinguin
from _form import mal
from _stell import zu

NAME = "wanderloch"
TITEL = "Das Loch zum Mitnehmen"
MODELL = "Opus 5.6"

HIMMEL, KANTE, EIS, EIS_D = (18, 28, 100), (235, 243, 255), (150, 190, 238), (120, 164, 222)
WASSER, RAND = (12, 34, 104), (250, 252, 255)
BAER = ["...........ww.ww.", "..wwwwww..wwwwww.", ".wwwwwwwwwwwwwkww", "wwwwwwwwwwwwwwwnn", "wwwwwwwwwwwwwwwnn", "wwwwwwwwwwwwwww..", "wwwwwwwwwwwwww...", ".wwwwwwwwwwwww...", ".wwww.www.wwww...", ".wwww.www.wwww..."]
BC = {"w": (255, 252, 240), "k": (20, 20, 40), "n": (40, 34, 60), "s": (214, 216, 230)}
KOMMT, BRUMMT, HEBT, TRAEGT, LEGT, SPRINGT, WEG, ZIEHT, KLOPFT, OBEN, ENDE = 34, 70, 86, 98, 124, 136, 148, 154, 186, 210, 252
L1, L2, L3 = 25, 11, 54                                 # die Orte des Lochs
Y = 13                                                  # Zeile des Lochs


def loch(bild, x, breite, mitte=Y):
    """Loch im Eis, von schräg oben: halbe Breite und drei Zeilen."""
    b = round(breite)
    if b < 1:
        return
    x = round(x)
    bild.rechteck(x - b, mitte - 1, 2 * b + 1, 3, RAND)
    bild.rechteck(x - b + 1, mitte - 2, max(1, 2 * b - 1), 1, RAND)
    if b > 1:
        bild.rechteck(x - b + 1, mitte - 1, 2 * b - 1, 3, WASSER)
        bild.rechteck(x - b + 2, mitte + 1, max(1, 2 * b - 3), 1, (30, 70, 160))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 8, HIMMEL)
        b.rechteck(0, 8, 64, 1, KANTE)
        b.rechteck(0, 9, 64, 7, EIS)
        b.rechteck(36, 11, 7, 1, EIS_D)
        b.rechteck(2, 15, 5, 1, EIS_D)
        for x, y in ((7, 2), (30, 1), (58, 3)):
            b.setze(x, y, (170, 180, 230))


def baer(bild, x, f, links, geht=False, schnauft=False):
    z = list(BAER)
    if geht and (f // 5) % 2:
        z[8] = z[9] = "wwww.wwww.wwww..."
    if zu(f, 50, 20) or schnauft and (f // 5) % 2:
        z[2] = z[2].replace("k", "w")
    mal(bild, x, 12, z, BC, links)


def extra(bild, f, leer):
    # das Loch: liegt, wird hochkant getragen, liegt wieder, wird zugezogen
    if f < HEBT:
        loch(bild, L1, 5)
    elif f < TRAEGT:
        q = weich(f, HEBT, TRAEGT)
        loch(bild, L1 - 3 * q, 5 - 3 * q, round(Y - 3 * q))
    elif LEGT <= f < ZIEHT:
        loch(bild, L2, 1 + 4 * weich(f, LEGT, LEGT + 8))
    elif ZIEHT <= f < ZIEHT + 14:
        loch(bild, L2, 5 * (1 - weich(f, ZIEHT, ZIEHT + 14)))
    if f >= OBEN - 8:                                   # hinter dem Bären geht es wieder auf
        loch(bild, L3, 5 * weich(f, OBEN - 8, OBEN + 2))
    # der Bär
    if KOMMT <= f < BRUMMT:
        baer(bild, 76 - 34 * weich(f, KOMMT, BRUMMT - 4), f, True, f < BRUMMT - 4)
    elif BRUMMT <= f < LEGT + 6:
        baer(bild, 42 - 4 * weich(f, HEBT + 4, HEBT + 16), f, True, HEBT + 4 < f < HEBT + 16, f < HEBT)
    elif f >= LEGT + 6:
        t0, t1 = LEGT + 10, ZIEHT + 18
        x = 38 - 13 * weich(f, t0, t1)
        baer(bild, x, f, f < OBEN + 14, t0 < f < t1)
        if KLOPFT - 6 <= f < KLOPFT + 14 and (f // 4) % 2:  # tock, tock auf dem Eis
            bild.rechteck(round(x) - 12, 13, 2, 1, (255, 255, 255))
            bild.setze(round(x) - 13, 11, (255, 255, 255))
    # der Pinguin
    if f < HEBT:
        pinguin(bild, 14, 12, f)
        bild.linie(18, 8, 23, 5, (200, 140, 80))        # die Angel
        wackelt = (f // 6) % 2
        bild.linie(23, 5, 24, 12 + wackelt, (230, 236, 255))
        bild.setze(24, 12 + wackelt, (255, 70, 70))
    elif f < TRAEGT:
        pinguin(bild, 14 + 4 * weich(f, HEBT, HEBT + 6), 12, f)
    elif f < LEGT + 8:                                  # klemmt es sich unter den Flügel
        x = 18 - 14 * weich(f, TRAEGT, LEGT - 2)
        hoch = (f // 3) % 2 if f < LEGT - 2 else 0
        pinguin(bild, x, 12 - hoch, f, True, f < LEGT - 2)
        if f < LEGT:
            xx = round(x)
            bild.rechteck(xx, 5 - hoch, 3, 7, RAND)
            bild.rechteck(xx + 1, 5 - hoch, 2, 7, WASSER)
            bild.rechteck(xx + 1, 4 - hoch, 1, 9, RAND)
            bild.rechteck(xx + 1, 5 - hoch, 1, 7, WASSER)
            bild.rechteck(xx + 3, 6 - hoch, 1, 5, RAND)
    elif f < SPRINGT:
        pinguin(bild, 4, 12, f)
    elif f < WEG + 6:                                   # hinein
        p = (f - SPRINGT) / (WEG - SPRINGT)
        x, y = bogen(p, 4, 12, L2, 12, 3)
        tief = max(0, f - WEG) * 1.6
        eintauchen(bild, x, y + tief, f, p >= 1)
    if WEG + 4 <= f < ZIEHT + 12:                       # ein Flügel zieht das Loch hinter sich zu
        dx = 3 - round(3 * weich(f, ZIEHT, ZIEHT + 12))
        bild.rechteck(L2 + dx - 1, Y - 2, 2, 2, (52, 62, 122))
        bild.setze(L2 + dx - 2, Y - 2, (52, 62, 122))
    if f >= OBEN + 2:                                   # und winkt vergnügt mit einem Fisch
        auf = weich(f, OBEN + 2, OBEN + 12)
        y = 15 + round(6 * (1 - auf))
        eintauchen(bild, L3, y, f, True, True)
        if auf > 0.8:
            fy = 7 + (f // 8) % 2
            bild.rechteck(L3 - 7, fy, 4, 2, (255, 170, 60))
            bild.setze(L3 - 8, fy - 1, (255, 170, 60))
            bild.setze(L3 - 8, fy + 2, (255, 170, 60))
            bild.setze(L3 - 4, fy, (20, 20, 40))


def eintauchen(bild, x, y, f, im_loch, links=False):
    """Pinguin, der im Loch steckt: unter der Vorderkante ist nichts mehr von ihm zu sehen."""
    vorher = [list(z) for z in bild.px]
    pinguin(bild, x, y, f, links, froh=links)
    if im_loch:
        for yy in range(Y + 1, 16):
            bild.px[yy] = vorher[yy]


bilder = szene("kammer", [], [eff("ausruf", KOMMT + 22, 14, 12, -1), eff("ausruf", BRUMMT, 14, 32, 0), eff("frage", KLOPFT + 4, 18, 9, 2), eff("herz", OBEN + 18, 22, 60, 2)], ende=ENDE, hinten=hinten, extra=extra)
