"""Die Eule sieht vom Feuerwerk nur bunte Klötze, da reicht ihr die Maus eine Neujahrsbrezel, sie setzt sie auf die Nase, und auf einmal ist alles scharf. Doch sie duftet so gut, dass die Eule die eine Hälfte isst, und schon ist der halbe Himmel wieder verschwommen, da bringt die Maus gleich eine ganze Stange voller Brezeln."""
from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import bogen
from _form import mal, tannenbaum
from _gestalten import maus
from _kabinett import wenig_farben
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "brezelbrille"
TITEL = "Die Brezelbrille"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (36, 36, 108), (216, 216, 252), (108, 144, 216)
EULE = ["e.......e", "eeeeeeeee", "ewwwewwwe", "ewkwewkwe", "ewwwowwwe", "eeeeoeeee", "feefffeef", "eefffffee", "eeefffeee", "..o...o.."]
EF = {"e": (156, 110, 224), "f": (226, 200, 255), "w": (255, 255, 255), "k": (20, 14, 40), "o": (255, 180, 50), "m": (150, 40, 80)}
BREZEL = [".bbb.bbb.", "b...b...b", "b...b...b", "b...b...b", ".bbb.bbb."]
BRAUN, SALZ = (236, 136, 40), (255, 250, 230)
EX, AB = 16, 22                                         # Eule, linke Spalte der Aussicht
BRINGT, SETZT, SCHARF, RIECHT, BEISST, GEHT, STANGE, NEU, KLAR, ENDE = 38, 58, 68, 112, 124, 142, 164, 176, 186, 254
FARBEN = (((255, 230, 120), (255, 70, 90)), ((255, 255, 220), (90, 200, 255)), ((255, 200, 255), (255, 90, 220)), ((255, 255, 200), (110, 240, 120)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    # die Aussicht: Tanne, Haus und Feuerwerk
    tannenbaum(bild, 45, 6, 12)
    for x, y, c in ((44, 9, (255, 80, 90)), (46, 10, (255, 220, 70)), (43, 12, (100, 190, 255)), (47, 12, (255, 120, 220))):
        bild.setze(x, y, c)
    for k in range(20):
        t = 4 + 15 * k
        ort = ((29, 5), (57, 5), (36, 4), (52, 4))[k % 4]
        strahlen(bild, f, t, ort[0], ort[1], FARBEN[k % 4], 5, HIMMEL, 24)


def unscharf(b, von, bis):
    """Ersetzt die Spalten von bis bis durch Klötze aus 4×4 Bildpunkten."""
    for x in range(von, bis, 4):
        for y in range(0, 16, 4):
            p = [b.px[yy][xx] for yy in range(y, min(16, y + 4)) for xx in range(x, min(64, x + 4))]
            hell = [c for c in p if c != HIMMEL]
            if y < 12:
                n = len(hell)
                if not n:
                    c = HIMMEL
                else:
                    q = min(1, n / 8)
                    c = tuple(round((sum(v[i] for v in hell) / n * q + HIMMEL[i] * (1 - q)) / 40) * 40 for i in range(3))
            else:
                c = (150, 168, 216) if len(hell) < 11 else (120, 150, 160)
            b.rechteck(x, y, min(4, bis - x), 4, c)


def brezel(b, x, y, links=True, rechts=True):
    """Brezel als Brille, 9 breit und 5 hoch, Mitte unten bei (x, y)."""
    z = [r if links and rechts else r[:5] + "...." if links else "...." + r[4:] for r in BREZEL]
    if not rechts:
        z = [r[:5] + "." * 4 for r in BREZEL]
    mal(b, x + 0.5, y, z, {"b": BRAUN})
    x0 = round(x) - 4
    for dx, dy in ((2, -4), (0, -2)) + (((6, -4), (8, -2)) if rechts else ()):
        b.setze(x0 + dx, round(y) + dy, SALZ)


def extra(bild, f, leer):
    if f < SCHARF or NEU + 6 <= f < KLAR - 4:
        unscharf(bild, AB, 64)
    elif BEISST <= f < KLAR - 4:
        unscharf(bild, AB + 20, 64)
    # die Eule
    z = list(EULE)
    kaut = BEISST <= f < BEISST + 22 or f > KLAR + 26
    if zu(f, 52, 20) or RIECHT <= f < BEISST:
        z[2], z[3] = "ewwwewwwe", "ekkkekkke"
    elif f < BRINGT and (f // 14) % 2:
        z[3], z[4] = "ekwwekwwe", "ewwwowwwe"
    if kaut and (f // 4) % 2:
        z[5] = "eeemmmeee"
    mal(bild, EX + 0.5, 13, z, EF)
    if 12 <= f < BRINGT:
        frage(bild, EX - 9, 1, (255, 230, 100))
    # Brille auf der Nase
    if SCHARF <= f < BEISST:
        brezel(bild, EX, 9)
    elif BEISST <= f < NEU + 8:
        brezel(bild, EX, 9, rechts=False)
        for k in range(3):                              # Krümel
            u = f - BEISST - 3 * k
            if 0 <= u < 12:
                bild.setze(EX + 5 + k, 8 + u // 2, BRAUN)
    elif f >= KLAR - 4:
        brezel(bild, EX, 9)
    # die Maus bringt eine Brezel, später eine ganze Stange
    if BRINGT <= f < GEHT + 14:
        x = -9 + 15 * weich(f, BRINGT, SETZT - 4) - 17 * weich(f, GEHT, GEHT + 12)
        maus(bild, x, 13, f, links=f >= GEHT)
        if f < SETZT:
            brezel(bild, x, 7)
        elif f < SCHARF:
            bx, by = bogen((f - SETZT) / (SCHARF - SETZT), x, 7, EX, 9, 1)
            brezel(bild, bx, by)
    if f >= STANGE - 10:
        x = -12 + 16 * weich(f, STANGE - 10, STANGE + 8)
        maus(bild, x, 13, f, zu_=f > KLAR + 20 and (f // 10) % 2 == 0)
        bild.rechteck(round(x) + 1, 0, 1, 11, (214, 220, 250))
        for k in range(2):                              # lauter Brezeln am Stab
            y = 1 + 4 * k
            for dx, dy in ((-2, 0), (-1, -1), (-1, 1), (0, 0), (1, 0), (2, -1), (2, 1), (3, 0)):
                bild.setze(round(x) + 1 + dx - (1 if dx > 0 else 0), y + dy, BRAUN)
        if NEU <= f < KLAR - 4:
            bx, by = bogen((f - NEU) / (KLAR - 4 - NEU), x, 6, EX, 9, 2)
            brezel(bild, bx, by)


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208), 18)
