"""Der Kater nimmt sich aus der großen Schachtel eine Praline nach der anderen, die rosa, die braune und die gelbe. Die letzte hat zwei runde Ohren und blinzelt, verdutzt hält er sie sich vor die Nase, da gibt sie ihm einen Kuss, denn es ist die Maus in einem Papierförmchen."""
from szene import szene
from _beiwerk import frage, herz
from _buehne import weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt, mausvorn

NAME = "pralinenmaus"
TITEL = "Die letzte Praline"
MODELL = "Opus 5.6"

WAND = (88, 34, 92)
KX, NAH, ABSTAND = 55, 42, 9
RUNDE, STAUNT, HEBT, OBEN, KUSS, ENDE = 46, 150, 162, 176, 192, 254
SORTEN = ((".ppp.", "pwpwp", "ppppp"), (".bbb.", "bhhbb", "bbbbb"), (".yyy.", "yryry", "yyyyy"))
SF = {"p": (255, 110, 170), "w": (255, 240, 250), "b": (176, 92, 60), "h": (255, 200, 140), "y": (255, 214, 80), "r": (255, 90, 90)}
FELL, GOLD, GOLD_D, ROT = (255, 140, 40), (255, 206, 90), (206, 140, 50), (232, 40, 70)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 92, 70), (92, 52, 60))


def foermchen(b, x, y):
    """Gezacktes Papierförmchen, 7 breit und 2 hoch; y = unterste Zeile."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 1, (255, 255, 255))
    for dx in range(-3, 4):
        if dx % 2:
            b.setze(x + dx, y - 1, (255, 255, 255))
    b.setze(x, y, (214, 220, 250))


def praline(b, x, y, k):
    mal(b, x + 0.5, y, SORTEN[k], SF)


def extra(bild, f, leer):
    n = min(3, f // RUNDE)
    u = f - n * RUNDE
    zug = ABSTAND * (n + (weich(u, 36, RUNDE - 2) if n < 3 else 0))     # so weit hat er die Schachtel schon herangezogen
    rechts = NAH + 4 + zug
    links = NAH - 3 * ABSTAND - 5 + zug
    for k in range(4):                                  # die Förmchen und was darin liegt
        x = NAH - k * ABSTAND + zug
        weg = k < n or k == n and n < 3 and u >= 14
        if k < 3 and not weg:
            praline(bild, x, 10, k)
        if k == 3 and f < HEBT:
            offen = f >= STAUNT - 4 or f % 60 in range(30, 36)
            mausvorn(bild, x, 11, f, zu_=not offen)
        if not (k == 3 and f >= HEBT):
            foermchen(bild, x, 11)
    bild.rechteck(round(links), 12, round(rechts - links) + 1, 2, GOLD)
    bild.rechteck(round(links), 13, round(rechts - links) + 1, 1, GOLD_D)
    bild.rechteck(round(links) + 3, 12, 2, 2, ROT)
    # der Kater
    kaut = n < 3 and 24 <= u < 36
    augen = "zu" if kaut or f >= KUSS and (f // 14) % 3 == 0 else "weit" if STAUNT <= f < KUSS - 4 else "links"
    maul = "zunge" if n < 3 and u < 14 else "auf" if n < 3 and 20 <= u < 25 else "zu"
    katersitzt(bild, KX, 13, f, augen=augen, maul=maul, nickt=(f // 3) % 2 if kaut else 0)
    if kaut:
        for k in range(2):
            bild.setze(KX - 5 + k, 9 + (u - 24 + 5 * k) % 9 // 3, (255, 200, 140))
    pfote = None
    if n < 3:
        if 6 <= u < 14:                                 # er greift zu
            p = weich(u, 6, 13)
            pfote = (KX - 4 - 5 * p, 10 - p)
        elif 14 <= u < 24:                              # und schiebt sie ins Maul
            p = weich(u, 14, 23)
            pfote = (KX - 9 + 4 * p, 9)
            if u < 22:
                praline(bild, NAH + 6 * p, 10 - 1.4 * p, n)
        elif 34 <= u < RUNDE:                           # die Schachtel ein Stück näher heran
            pfote = (KX - 6 + 2 * weich(u, 36, RUNDE - 2), 12)
    if f >= HEBT - 6:
        p = weich(f, HEBT, OBEN)
        kuss = weich(f, KUSS - 6, KUSS) - weich(f, KUSS + 10, KUSS + 18)
        mx, my = NAH + 2 * p + 4 * kuss, 11 - 3 * p
        if f >= HEBT:
            mausvorn(bild, mx, my, f, froh=f > KUSS + 20, zu_=KUSS - 4 <= f < KUSS + 10)
            foermchen(bild, mx, my)
        pfote = (mx + 3, my + 1)
    if pfote:
        strich(bild, [(KX - 3, 11), pfote], FELL, 2 if f >= HEBT - 6 or u < 24 else 1)
        if f >= HEBT:
            bild.rechteck(round(pfote[0]) - 5, round(pfote[1]), 6, 1, FELL)
    if STAUNT + 2 <= f < OBEN + 6:
        frage(bild, 30, 1)
    if f >= KUSS:                                       # rote Backen und Herzen
        bild.setze(KX - 3, 7, (255, 110, 130))
        bild.setze(KX + 3, 7, (255, 110, 130))
        for k in range(2):
            v = (f - KUSS + 16 * k) % 34
            if v < 28:
                herz(bild, 31 + 5 * k, 7 - v // 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
