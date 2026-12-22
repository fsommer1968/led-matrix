"""Das Schaf schaut zu einer kleinen Wolke hinauf, da bekommt die Wolke Kopf und Beine und macht ihm am Himmel alles nach: hüpfen, fressen, sich umdrehen. Als sie weiterzieht, winkt sie mit ein paar Schneeflocken."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "wolkenschaf"
TITEL = "Das Wolkenschaf"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D, ZAUN = (38, 86, 170), (228, 236, 252), (130, 150, 205), (120, 62, 24)
SCHAF = {"w": (252, 248, 236), "s": (205, 200, 190), "k": (28, 22, 40), "a": (255, 255, 255), "r": (255, 120, 140)}
WOLKE = {"w": (186, 214, 250), "s": (140, 178, 232), "k": (92, 128, 200), "a": (240, 248, 255), "r": (186, 214, 250)}
# das Schaf von der Seite, Blick nach rechts
STEHT = ["...ww.ww.....", ".wwwwwwwwwww.", "wwwwwwwwwkkk.", "wwwwwwwwkkakk", "wwwwwwwwwkkkk", ".ssssssss....", "..k.k.k.k...."]
FRISST = ["...ww.ww.....", ".wwwwwwwww...", "wwwwwwwwwww..", "wwwwwwwwwkkk.", "wwwwwwwwkkakk", ".sssssssskkkk", "..k.k.k.k...."]
SCHAUT = ["...ww.ww.kk..", ".wwwwwwwkakk.", "wwwwwwwwkkkk.", "wwwwwwwwwkk..", "wwwwwwwwww...", ".ssssssss....", "..k.k.k.k...."]
WINKT = ["...ww.ww.....", ".wwwwwwwwwww.", "wwwwwwwwwkkk.", "wwwwwwwwkkakk", "wwwwwwwwwkkkk", ".ssssssss..kk", "..k.k.k......"]
BAUSCH = ["...www.ww....", ".wwwwwwwwwww.", "wwwwwwwwwwwww", "wwwwwwwwwwwww", ".sssssssssss."]
WIRD = 44                                               # die Wolke wird zum Schaf
# was das Schaf vormacht: Anfang, Ende, Haltung; die Wolke folgt NACH Bilder später
TUT = ((62, 82, "huepft"), (100, 122, "frisst"), (142, 164, "dreht"), (206, 236, "huepft"))
NACH, ZIEHT, ENDE = 11, 184, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, WIESE)
        b.rechteck(0, 14, 64, 2, WIESE_D)
        for y in (8, 11):
            b.rechteck(0, y, 7, 1, ZAUN)
        for x in (1, 5):
            b.rechteck(x, 7, 1, 6, ZAUN)


def tier(bild, x, unten, art, f, farben, sprung=3):
    """Schaf oder Wolkenschaf in der Haltung art; f läuft ab Beginn der Haltung."""
    zeilen, links, hoch = STEHT, False, 0
    if art == "huepft":
        hoch = round(sprung * abs(math.sin(f * math.pi / 10)))
    elif art == "frisst":
        zeilen = FRISST
    elif art == "dreht":
        links = True
    elif art == "schaut":
        zeilen = SCHAUT
    elif art == "winkt":
        zeilen, links = WINKT if (f // 6) % 2 else STEHT, True      # sie schaut noch einmal zurück
    y0 = unten - hoch - len(zeilen) + 1
    bild.figur(x, y0, zeilen, farben, spiegeln=links)
    return y0, links


def haltung(f):
    for a, e, art in TUT:
        if a <= f < e:
            return art, f - a
    return None, 0


def extra(bild, f, leer):
    # das Schaf unten
    art, u = haltung(f)
    if art is None:
        art = "schaut" if 14 <= f < 60 or 82 <= f < 98 or 124 <= f < 140 or f >= 166 else "steht"
    tier(bild, 15, 12, art, u, SCHAF)
    # die Wolke oben
    wx = round(pfad(f, [(0, 45, 0), (26, 36, 0), (ZIEHT, 36, 0), (ENDE - 8, 66, 0)])[0])
    schwebt = round(0.6 * math.sin(f * 0.13))
    if f < WIRD:
        wackelt = (f // 2) % 2 if f >= WIRD - 10 else 0
        bild.figur(wx + wackelt, 2 + schwebt, BAUSCH, WOLKE)
        return
    art, u = haltung(f - NACH)
    if f < WIRD + 10:
        art = "steht"
    if f >= ZIEHT:                                      # zum Abschied
        art = "winkt"
    tier(bild, wx, 8 + (min(0, schwebt) if art != "huepft" else 0), art or "steht", u if f < ZIEHT else f, WOLKE, 2)
    if f >= ZIEHT + 4:                                  # ein paar Schneeflocken als Gruß
        for k in range(12):
            start = ZIEHT + 4 + k * 3
            if f >= start:
                x0 = pfad(start, [(ZIEHT, 36, 0), (ENDE - 8, 66, 0)])[0] + 2 + (k * 5) % 10
                y = 9 + (f - start) * 0.2
                if y < 13:
                    bild.setze(x0 + round(math.sin((f + k * 9) * 0.2)), y, (255, 255, 255))


bilder = szene("kammer", [], [eff("frage", 18, 22, 30, 5), eff("ausruf", WIRD + 2, 14, 31, 5), eff("herz", 204, 28, 33, 6)], ende=ENDE, hinten=hinten, extra=extra)
