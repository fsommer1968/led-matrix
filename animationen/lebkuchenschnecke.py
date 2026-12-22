"""Die Schnecke zieht stolz in ein Lebkuchenhaus um und trägt es auf dem Rücken davon, hinter ihr knabbern die Mäuse Stück für Stück davon weg. Als sie nackt dasteht, rollen sie ihr eine rote Christbaumkugel als neues Haus heran."""
from szene import eff, szene
from _buehne import scheibe, weich
from _stell import stell, zimmer, zu

NAME = "lebkuchenschnecke"
TITEL = "Die Lebkuchenschnecke"
MODELL = "Opus 5.6"

WAND = (16, 62, 104)
C = {"s": (255, 196, 120), "d": (214, 130, 70), "w": (255, 255, 255), "k": (10, 10, 20), "r": (255, 110, 120)}
H = {"b": (165, 76, 16), "w": (255, 255, 255), "g": (255, 220, 70), "r": (235, 30, 50), "t": (90, 34, 4), "u": (60, 200, 90), "p": (255, 110, 190)}
HAUS = [
    "...........ww.",
    "......ww...rr.",
    ".....wbbw..rr.",
    "....wbrbbw.rr.",
    "...wbbbbubwrr.",
    "..wbgbbpbbbw..",
    ".wbbbubbbbrbw.",
    "wwwwwwwwwwwwww",
    ".wggbwttwbggw.",
    ".bggbbttbbggb.",
    ".bubpbttbpbub.",
]
# was die Mäuse nach dem 1., 2., 3. Bissen übrig lassen
BISSE = [
    HAUS,
    ["...........ww.", "......ww...rr.", ".....wbbw..rr.", "....wbrbbw.rr.", "......bbubwrr.", ".....bbpbbbw..", "......bbbbrbw.", "....wwwwwwwwww", "...bbwttwbggw.", ".....bttbbggb.", "....pbttbpbub."],
    ["...........ww.", "...........rr.", "...........rr.", "........bw.rr.", ".........bwrr.", "........bbbw..", ".........brbw.", "........wwwwww", ".......twbggw.", "........bbggb.", ".......tbpbub."],
    ["..............", "..............", "..............", "..............", "..............", "..............", "..........rbw.", "...........www", "..........ggw.", "...........gb.", "..........bub."],
]
WEGLAUF = 172
DRIN, LOS, B1, B2, B3, WEG, MERKT, ROLLT, NEU, FREUT, ENDE = 26, 40, 78, 106, 132, 154, 162, 186, 210, 214, 248


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (240, 225, 200), (190, 160, 130), 14)


def kriecht(f):
    """Mitte der Schnecke."""
    if f < DRIN:
        return -2 + 30 * f / DRIN
    if f < LOS:
        return 28
    return min(42, 28 + 14 * (f - LOS) / (WEG - LOS))


def schnecke(bild, x, f, blick=1, froh=False, traurig=False):
    """x = Mitte des Fußes; blick 1 = nach rechts, -1 = sie schaut zurück."""
    welle = (f // 6) % 2 if LOS <= f < WEG or f < DRIN else 0
    x = round(x)
    bild.rechteck(x - 11, 13, 22, 1, C["s"])
    bild.rechteck(x - 9, 12, 19, 1, C["s"])
    for k in range(5):
        bild.setze(x - 9 + 4 * k + 2 * welle, 13, C["d"])
    # Hals und Kopf
    kx = x + 10
    bild.rechteck(kx - 3, 10, 4, 3, C["s"])
    if blick > 0:
        bild.rechteck(kx - 2, 7, 6, 4, C["s"])
        bild.setze(kx + 4, 8, C["s"])
        bild.setze(kx + 4, 9, C["s"])
        maul, wange, auge = (kx + 3, 9), (kx + 1, 9), 1
        hx = kx
    else:
        bild.rechteck(kx - 5, 7, 6, 4, C["s"])
        maul, wange, auge = (kx - 5, 9), (kx - 3, 9), 0
        hx = kx - 4
    bild.setze(*maul, (170, 40, 60))
    if froh:
        bild.setze(*wange, C["r"])
        bild.setze(maul[0] - blick, maul[1] + 1, (170, 40, 60))
    if traurig:
        bild.setze(maul[0], maul[1] + 1, (170, 40, 60))
        bild.setze(*maul, C["s"])
    hoch = 3 if traurig else 0                          # die Fühler hängen
    for dx in (0, 3):
        ax, ay = hx + dx, 4 + (hoch and 1)
        bild.rechteck(ax, ay + 1, 1, 3, C["s"])
        if zu(f) or froh and (f // 8) % 3 == 0:
            bild.rechteck(ax, ay, 2, 1, C["d"])
        else:
            bild.rechteck(ax, ay - 1, 2, 2, C["w"])
            bild.setze(ax + auge, ay, C["k"])


def mausorte(f):
    """Drei Mäuse hintereinander; jede beißt ein Stück ab und trollt sich."""
    orte = []
    for n, b in enumerate((B1, B2, B3)):
        ziel = kriecht(b) - 14 + 4 * n                  # hinten am Haus
        start = b - 24
        if f < start:
            continue
        if f < b:
            orte.append((n, -6 + (ziel + 6) * (f - start) / (b - start), False, True, 0))
        elif f < b + 6:
            orte.append((n, ziel, False, False, 1))
        else:                                           # mit dem Stück zurück nach links
            platz = (4, 12, 20)[n]
            u = min(1, (f - b - 6) / 14)
            orte.append((n, ziel + (platz - ziel) * u, u < 1, u < 1, 2))
    return orte


def maeuse(bild, f):
    for n, x, links, laeuft, stueck in mausorte(f):
        if f >= WEGLAUF:                                # alle drei laufen los und holen etwas
            x, links, laeuft, stueck = x - 2.2 * (f - WEGLAUF), True, True, 0
            if x < -6 or f >= ROLLT:
                continue
        y = 13
        if laeuft and not stueck and f < WEGLAUF:       # über die sitzenden Mäuse springt sie hinweg
            y -= round(max([0] + [min(7, 11 - abs(x - 4 - 8 * m)) for m in range(n) if abs(x - 4 - 8 * m) < 11]))
        if f >= FREUT and (f // 6 + n) % 2:
            y = 12
        satt = f >= WEG
        stell(bild, "maeuschen", x, y, "geht" if laeuft else "steht", f // 4, links)
        if stueck and f < MERKT + 6:                    # das Stück Lebkuchen in den Pfoten
            sx = round(x) + (-5 if links else 3)
            bild.rechteck(sx, y - 2, 3, 2, H["r"] if n == 0 else H["b"])
            bild.rechteck(sx, y - 3, 3, 1, H["w"])
        if satt and stueck and f >= MERKT + 6:          # dicke Bäuche
            bild.rechteck(round(x) - 2, y - 1, 4, 1, (190, 190, 205))


def kugel(bild, x, y, f):
    scheibe(bild, x, y, 4.3, (235, 25, 45))
    bild.rechteck(round(x) - 2, round(y) - 2, 2, 2, (255, 170, 170))
    bild.rechteck(round(x) - 4, round(y) + 1, 9, 1, (255, 215, 90))
    bild.rechteck(round(x) - 1, round(y) - 6, 3, 2, (255, 200, 60))
    bild.setze(round(x), round(y) - 7, (255, 200, 60))


def extra(bild, f, leer):
    x = kriecht(f)
    n = sum(f >= b for b in (B1, B2, B3))
    if f < DRIN + 4:                                    # das Haus wartet schon
        bild.figur(20, 14 - 11, HAUS, H)
    zurueck = MERKT <= f < NEU
    schnecke(bild, x, f, -1 if zurueck else 1, froh=DRIN + 4 <= f < WEG or f >= NEU, traurig=MERKT + 8 <= f < NEU)
    if f >= DRIN + 4 and f < WEG:
        hopp = 1 if f < LOS or (f // 6) % 2 else 0
        bild.figur(round(x) - 8, 12 - 11 + (1 - hopp), BISSE[n], H)
        for b in (B1, B2, B3):                          # Krümel
            if 0 <= f - b < 8:
                for k in range(4):
                    bild.setze(x - 9 + 3 * n + k * 2 - 4, 5 + (f - b) + k % 2, H["b"] if k % 2 else H["w"])
    maeuse(bild, f)
    if f >= ROLLT:
        if f < NEU:                                     # die Mäuse rollen die Kugel heran
            p = weich(f, ROLLT, NEU - 8)
            kx = -6 + 34 * p
            if f >= NEU - 8:
                q = (f - NEU + 8) / 8
                kx, ky = 28 + 12 * q, 9 - 1 * q - 12 * q * (1 - q)
            else:
                ky = 9
            kugel(bild, kx, ky, f)
            for n in range(3):
                stell(bild, "maeuschen", min(kx, 28) - 9 - 7.5 * n, 13, "geht" if f < NEU - 8 else "steht", f // 4 + n)
        else:
            ky = 8 - (1 if (f // 8) % 2 else 0)
            kugel(bild, x - 2, ky, f)
            for n in range(3):
                stell(bild, "maeuschen", 19 - 7.5 * n, 13 - (f // 6 + n) % 2, "steht", 0)


bilder = szene("kammer", [], [eff("herz", DRIN + 6, 16, 44, 4), eff("frage", MERKT + 2, 18, 57, 1), eff("herz", FREUT + 4, 28, 28, 3)], ende=ENDE, hinten=hinten, extra=extra)
