"""Die Maus bläst in ihre Papiertröte, die sich lang ausrollt, da rollt der Frosch gegenüber seine noch längere Zunge aus, sie bläst mit aller Kraft, bis sich die Spitzen berühren. Da schnappt er die Tröte und verschluckt sie, und nun rollt sie sich bei jedem Quaken bunt aus seinem Maul."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft
from _form import mal
from _manege import note
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "zungentroete"
TITEL = "Zunge gegen Tröte"
MODELL = "Opus 5.6"

NACHT = (24, 38, 130)
FROSCH = [".ggg...ggg..", ".gwkg..gwkg.", "gggggggggggg", "gggggggggggg", "krrrrrrgggg.", ".gggggggggg.", ".geeeeegggg.", "gggeeeegg.gg", "ggg.ggggg.gg"]
OFFEN = FROSCH[:4] + ["ggkkkkkgggg.", "rrrrrkkgggg.", "gggggggggggg", "gggeeeegg.gg", "ggg.ggggg.gg"]
DICK = FROSCH[:3] + ["GGGGgggggggg", "krrrrrrggggg", "GGGGGgggggg.", "GGGGGeegggg.", "gGGGeeegg.gg", "ggg.ggggg.gg"]
FF = {"g": (70, 200, 80), "G": (150, 240, 130), "w": (255, 255, 255), "k": (16, 20, 44), "r": (255, 70, 110), "e": (220, 250, 170)}
MAUS = ["..aa....", ".abba...", ".bbbbb..", ".bbkbba.", ".bbbbbb.", ".bbbbb..", "abbbb...", ".b..b..."]
MF = {"a": (255, 120, 160), "b": (190, 194, 220), "k": (20, 12, 40), "R": (255, 110, 130)}
STREIFEN = ((255, 80, 100), (255, 220, 70), (80, 190, 255))
ZUNGE, ZUNGE_H = (255, 70, 110), (255, 150, 170)
MX, FX, Y = 7, 55, 9                                    # Maus, Frosch, Zeile von Tröte und Zunge
# (Beginn, Ende, Länge) der Tröte und der Zunge
TROETE = ((14, 34, 12), (62, 82, 18), (112, 150, 26))
ZUNGEN = ((38, 58, 16), (86, 108, 23))
SCHNAPP, WEG, SCHLUCKT, QUAKT, ENDE = 140, 150, 164, 176, 254
BUNT_ = ((255, 215, 70), (255, 100, 160), (110, 200, 255))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    if f >= QUAKT:
        for n in range(4):
            strahlen(bild, f, QUAKT + 2 + 18 * n, (20, 33, 14, 27)[n], 3, ((255, 250, 210), BUNT_[n % 3]), 3, NACHT, 26)


def laenge(f, zeiten):
    """Länge zur Zeit f: rollt schnell aus, bleibt kurz, schnellt zurück."""
    for t0, t1, lang in zeiten:
        if t0 <= f < t1:
            u = f - t0
            return round(lang * min(1, u / 7, max(0, (t1 - f) / 4)))
    return 0


def troete(b, x, n, links=False):
    """Papiertröte ab Spalte x, n Spalten lang, am Ende eingerollt."""
    s = -1 if links else 1
    b.rechteck(min(x, x + s), Y, 2, 1, (255, 255, 255))
    for k in range(n):
        c = STREIFEN[(k // 2) % 3]
        b.rechteck(x + s * (2 + k), Y - 1, 1, 2, c)
    ex = x + s * (2 + n)
    b.rechteck(min(ex, ex + s), Y - 2, 2, 3, STREIFEN[(n // 2) % 3])
    b.setze(ex, Y - 1, (255, 255, 255))


def zunge(b, x, n):
    """Froschzunge von Spalte x nach links."""
    if n:
        b.rechteck(x - n, Y, n, 1, ZUNGE)
        b.rechteck(x - n - 1, Y - 1, 3, 3, ZUNGE)
        b.setze(x - n, Y - 1, ZUNGE_H)


def maus(b, f, blaest=False, y=13, traurig=False):
    z = list(MAUS)
    if zu(f, 50, 9) or blaest and (f // 6) % 2:
        z[3] = ".bbbbba."
    if blaest:                                          # dicke rote Backen
        z[4] = ".bbbRRb."
    mal(b, MX, y, z, MF)


def frosch(b, f, z, y=13):
    z = list(z)
    if zu(f, 46, 24):
        z[1] = ".gggg..gggg."
    mal(b, FX, y, z, FF)


def extra(bild, f, leer):
    lt, lz = laenge(f, TROETE), laenge(f, ZUNGEN)
    froh = f >= QUAKT + 8
    # der Frosch
    if f < SCHNAPP:
        frosch(bild, f, OFFEN if lz else FROSCH)
        zunge(bild, 49, lz)
    elif f < WEG:                                       # er packt die Tröte
        frosch(bild, f, OFFEN)
        zunge(bild, 49, 11)
    elif f < SCHLUCKT:                                  # und zieht sie samt Mundstück hinüber
        frosch(bild, f, OFFEN)
    elif f < QUAKT:
        frosch(bild, f, DICK)
    else:
        u = (f - QUAKT) % 24
        n = round(20 * min(1, u / 5, max(0, (17 - u) / 4))) if u < 17 else 0
        y = 13
        frosch(bild, f, OFFEN if n else DICK, y)
        if n:
            troete(bild, 48, n, links=True)
            note(bild, 58, 0 if (u // 4) % 2 else 1, BUNT_[(f // 24) % 3])
    # die Maus und ihre Tröte
    maus(bild, f, blaest=lt > 0 and f < WEG, y=13 - (huepft(f, 2, 8) if froh else 0))
    if f < WEG:
        troete(bild, MX + 3, lt)
    elif f < SCHLUCKT:
        p = (f - WEG) / (SCHLUCKT - WEG)
        x0 = round(MX + 4 + 34 * p)
        rest = max(0, min(20, 46 - x0 - 2))
        troete(bild, x0, rest)
    if WEG <= f < SCHLUCKT + 8:
        ausruf(bild, 13, 1)
    if 88 <= f < 108:
        ausruf(bild, 13, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
