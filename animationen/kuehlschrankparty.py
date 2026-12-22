"""Das Kind öffnet den Kühlschrank, darin sitzt ein Pinguin und winkt, und es macht schnell wieder zu. Beim nächsten Mal sind es drei, dann schaut auch noch der Eisbär heraus, und das Kind steigt einfach zu ihnen hinein."""
from szene import eff, szene
from _stell import zimmer, zu

NAME = "kuehlschrankparty"
TITEL = "Die Kühlschrankparty"
MODELL = "Opus 5.6"

WAND = (150, 60, 40)
WEISS, GRAU, GRAU_D, INNEN, FACH = (240, 244, 250), (190, 200, 220), (120, 130, 160), (120, 205, 245), (225, 245, 255)
K = {"h": (120, 60, 20), "s": (245, 200, 165), "k": (16, 10, 20), "p": (255, 200, 40), "q": (40, 80, 200), "m": (180, 30, 50), "w": (255, 255, 255)}
KIND = {
    "steht": ["..hhhhh..", ".hhhhhhh.", ".hhhssss.", ".hhsskss.", ".hhssssss", "..hssmm..", "...ssss..", ".pppppp..", "ppppppp..", "ppppppp..", "spppppp..", "..qqqqq..", "..qq.qq..", "..kk.kk.."],
    "greift": ["..hhhhh..", ".hhhhhhh.", ".hhhssss.", ".hhsskss.", ".hhssssss", "..hssmm..", "...ssss..", ".pppppp..", "pppppppps", "pppppp...", ".ppppp...", "..qqqqq..", "..qq.qq..", "..kk.kk.."],
    "staunt": ["..hhhhh..", ".hhhhhhh.", ".hhhswws.", ".hhsswk..", ".hhssssss", "..hssmm..", "...ssmm..", ".pppppp..", "ppppppp..", "ppppppp..", "spppppps.", "..qqqqq..", "..qq.qq..", "..kk.kk.."],
}
PINGU = [".kkk.", ".kwko", "kwwwk", "kwwwk", ".www.", ".o.o."]
WINKT = [".kkk.", ".kwko", "kwwwkk", "kwwwk.", ".www.", ".o.o."]
PC = {"k": (24, 34, 90), "w": (255, 255, 255), "o": (255, 150, 0)}
KAPPEN = [(235, 40, 50), (255, 205, 40), (60, 200, 100)]
KX, FX, BREIT = 12, 28, 22                              # Kind, Kühlschrank links, seine Breite
# (geht auf, geht zu) für die drei Male
MALE = [(26, 58), (76, 112), (130, 999)]
STEIGT, DRIN, ZUTUER, ENDE = 172, 186, 196, 238


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (225, 200, 160), (170, 130, 90))
    kuehlschrank_zu(leer, 0)


def kuehlschrank_zu(b, dx):
    x = FX + dx
    b.rechteck(x, 0, BREIT, 14, WEISS)
    b.rechteck(x + BREIT - 1, 0, 1, 14, GRAU)
    b.rechteck(x, 4, BREIT, 1, GRAU)
    b.rechteck(x + 2, 1, 1, 3, GRAU_D)
    b.rechteck(x + 2, 6, 1, 4, GRAU_D)


def offen(f):
    if f >= ZUTUER:
        return max(0, 1 - (f - ZUTUER) / 6)
    for a, b in MALE:
        if a <= f < b + 5:
            return min(1, (f - a) / 5) if f < b else 1 - (f - b) / 5
    return 0


def pinguin(bild, x, y, n, f, winkt=True):
    z = WINKT if winkt and (f // 5 + n) % 2 else PINGU
    bild.figur(x - 2, y - 5, z, PC, spiegeln=True)
    bild.rechteck(x - 1, y - 6, 3, 1, KAPPEN[n])


def eisbaer(bild, x, f):
    """Groß hinter allen, von vorn."""
    bild.rechteck(x - 6, 2, 13, 12, (255, 250, 232))
    bild.rechteck(x - 6, 1, 3, 2, (255, 250, 232))
    bild.rechteck(x + 4, 1, 3, 2, (255, 250, 232))
    bild.setze(x - 5, 2, (255, 170, 170))
    bild.setze(x + 5, 2, (255, 170, 170))
    if zu(f, 40, 5):
        bild.rechteck(x - 3, 4, 2, 1, (10, 10, 20))
        bild.rechteck(x + 2, 4, 2, 1, (10, 10, 20))
    else:
        bild.rechteck(x - 3, 3, 2, 2, (10, 10, 20))
        bild.rechteck(x + 2, 3, 2, 2, (10, 10, 20))
    bild.rechteck(x - 1, 5, 3, 1, (10, 10, 20))
    bild.rechteck(x - 1, 7, 3, 1, (180, 40, 60))


def extra(bild, f, leer):
    o = offen(f)
    kind_drin = f >= DRIN
    if o <= 0:
        ruettelt = 0
        if f >= ZUTUER + 6:                             # drinnen wird gefeiert, der Kühlschrank hüpft
            ruettelt = (f // 4) % 2
        kuehlschrank_zu(bild, 0)
        if ruettelt:
            bild.rechteck(FX, 0, BREIT + 1, 14, WAND)
            kuehlschrank_zu(bild, 1)
        if f >= ZUTUER + 6 and (f // 8) % 2:            # Licht blitzt durch den Türspalt
            bild.rechteck(FX + BREIT + ruettelt, 1, 1, 12, (255, 240, 130))
    else:
        bild.rechteck(FX, 0, BREIT, 14, WEISS)
        bild.rechteck(FX + 1, 1, BREIT - 2, 12, INNEN)
        n = sum(f >= a for a, _b in MALE)
        if n == 1:
            bild.rechteck(FX + 1, 4, BREIT - 2, 1, FACH)
            bild.rechteck(FX + 4, 2, 3, 2, (255, 210, 60))   # Käse und Marmelade
            bild.rechteck(FX + 13, 1, 3, 3, (220, 40, 60))
            pinguin(bild, FX + 11, 12, 0, f)
        elif n == 2:
            for k, dx in enumerate((4, 10, 17)):
                pinguin(bild, FX + dx, 12 - (1 if (f // 5 + k) % 2 else 0), k, f)
        else:
            eisbaer(bild, FX + 11, f)
            for k, dx in enumerate((3, 18)):
                pinguin(bild, FX + dx, 12 - (1 if (f // 5 + k) % 2 else 0), k, f)
            if kind_drin:
                bild.figur(FX + 7, 7, KIND["staunt" if (f // 6) % 2 else "steht"][:6], K)
        bild.rechteck(FX, 13, BREIT, 1, GRAU)
        # die Tür schwingt nach rechts auf
        w = round(9 * o)
        bild.rechteck(FX + BREIT, 0, w, 14, GRAU)
        bild.rechteck(FX + BREIT, 1, max(0, w - 1), 12, WEISS)
        for y in (4, 9):
            bild.rechteck(FX + BREIT, y, max(0, w - 1), 1, GRAU_D)
        if o < 1:                                       # noch ist die Klappe halb davor
            v = round((BREIT - 2) * (1 - o))
            bild.rechteck(FX + BREIT - v, 0, v, 14, WEISS)
    kind(bild, f)


def kind(bild, f):
    if f >= DRIN:
        return
    x, y, art = KX, 0, "steht"
    if f < 14:
        x = -5 + (KX + 5) * f / 14
        y = (f // 4) % 2
    for a, b in MALE:
        if a - 8 <= f < a + 3 or b - 3 <= f < b + 5:
            art, x = "greift", KX + 6
        elif a + 3 <= f < b - 3:
            art = "staunt"
            if f < a + 11:
                y = -1 if (f // 3) % 2 else 0
        elif b + 5 <= f < b + 13:                       # hat es das wirklich gesehen?
            x += (f // 3) % 2
    if STEIGT <= f:                                     # hopp, hinein
        p = (f - STEIGT) / (DRIN - STEIGT)
        x, y, art = KX + (FX + 11 - KX) * p, -5 * p * (1 - p), "steht"
    elif f >= MALE[2][0] + 28:
        art = "steht"
    for k, z in enumerate(KIND[art]):
        bild.figur(round(x) - 4, round(y) + k, [z], K)


bilder = szene("kammer", [], [eff("ausruf", MALE[0][0] + 5, 14, 21, 1), eff("frage", MALE[0][1] + 6, 12, 21, 1), eff("ausruf", MALE[1][0] + 5, 14, 21, 1), eff("frage", MALE[1][1] + 6, 12, 21, 1), eff("ausruf", MALE[2][0] + 5, 14, 21, 1), eff("herz", STEIGT - 14, 14, 21, 3), eff("note", ZUTUER + 10, 26, 10, 6), eff("note", ZUTUER + 16, 24, 58, 6)], ende=ENDE, hinten=hinten, extra=extra)
