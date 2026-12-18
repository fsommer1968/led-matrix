"""Der kleine Pinguin hüpft aus dem Wasser vergeblich an der hohen Eisscholle hoch und plumpst jedes Mal zurück, während oben die anderen zuschauen. Da taucht die Robbe genau unter ihm auf und hebt ihn wie ein Aufzug hinauf zu seinen Freunden."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "robbenaufzug"
TITEL = "Der Robbenaufzug"
MODELL = "Opus 5.5"

HIMMEL, WASSER, WELLE = (110, 160, 220), (0, 35, 110), (60, 120, 210)
EIS, KANTE, SPALT = (170, 205, 245), (240, 248, 255), (110, 150, 210)
SCHOLLE, OBEN, SPIEGEL = 30, 7, 12                  # linke Kante und Oberkante der Scholle, Wasserlinie
PF = {"s": (40, 70, 190), "w": (255, 255, 255), "o": (255, 140, 0), "f": (255, 110, 0)}
PINGUIN = ([".sss.", "ssswo", "swws.", "swws.", "swws.", ".ff.."], PF)
JUBEL = (["s.s.s", ".sssw", "swwso", "swws.", "swws.", ".ff.."], PF)
RF = {"a": (132, 140, 164), "b": (0, 0, 0), "c": (62, 68, 92)}
ROBBE = ([".aaa.", "abab.", "aaaac", ".aaa.", "aaaaa", "caaac", "aaaaa", "aaaaa", "aaaaa", "aaaa."], RF)
TAUCHT, HEBT, OBEN_AN, HUEPFT, DRUEBEN = 150, 158, 180, 184, 194
SPRUENGE = (36, 78)
FREUNDE = (44, 52)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(SCHOLLE, OBEN, 64 - SCHOLLE, 16 - OBEN, EIS)
        b.rechteck(SCHOLLE, OBEN, 64 - SCHOLLE, 1, KANTE)
        b.rechteck(SCHOLLE, OBEN, 1, 16 - OBEN, KANTE)
        for x, y in ((38, 9), (50, 11), (58, 8)):
            b.rechteck(x, y, 3, 1, SPALT)
        b.rechteck(0, SPIEGEL, SCHOLLE, 16 - SPIEGEL, WASSER)


def pinguin(f):
    """Linke Kante und unterste Zeile des kleinen Pinguins."""
    for t in SPRUENGE:
        u = f - t
        if 0 <= u < 22:
            if u < 8:                                   # Sprung, knapp zu kurz
                p = u / 8
                return 22 + 3 * p, 12 - 4 * math.sin(math.pi * p / 2)
            return 25, 8 + min(4, (u - 8) * 0.5)        # rutscht an der Wand hinunter
    return pfad(f, [(0, 14, 12), (30, 22, 12), (36, 22, 12), (58, 25, 12), (70, 20, 12), (78, 22, 12),
                    (100, 25, 12), (120, 23, 12), (TAUCHT, 23, 12), (HEBT, 23, 11), (OBEN_AN, 23, 6),
                    (HUEPFT, 23, 6), (DRUEBEN, 36, 6)])


def extra(bild, f, leer):
    # Robbe als Aufzug
    if f >= TAUCHT:
        oben = pfad(f, [(TAUCHT, 0, 14), (HEBT, 0, 12), (OBEN_AN, 0, OBEN), (DRUEBEN + 6, 0, OBEN),
                        (214, 0, 10), (240, 0, 10)])[1]
        bild.figur(22, round(oben), *ROBBE)
    # der kleine Pinguin
    x, y = pinguin(f)
    if f < TAUCHT:
        y += (f // 10) % 2 if y >= 12 else 0           # schaukelt auf den Wellen
    zeilen, farben = JUBEL if f >= DRUEBEN + 4 and (f // 8) % 2 else PINGUIN
    if HUEPFT <= f < DRUEBEN:
        y -= round(math.sin(math.pi * (f - HUEPFT) / (DRUEBEN - HUEPFT)))
    bild.figur(round(x), round(y) - 5, zeilen, farben)
    # Wasser vor allem, was eintaucht
    bild.rechteck(0, SPIEGEL, SCHOLLE, 16 - SPIEGEL, WASSER)
    for wx in range(0, SCHOLLE, 6):
        bild.rechteck(wx + (f // 8) % 3, SPIEGEL, 3, 1, WELLE)
    if 112 <= f < TAUCHT:                               # dunkler Schatten unter Wasser kommt näher
        x = round(-8 + 30 * (f - 112) / (TAUCHT - 112))
        bild.rechteck(x, 14, 8, 1, (70, 85, 130))
        bild.rechteck(x + 5, 13, 3, 1, (70, 85, 130))
    for t in SPRUENGE:                                  # Platsch
        u = f - t - 22
        if 0 <= u < 10:
            for k in range(6):
                w = math.pi * (k + 0.5) / 6
                bild.setze(round(27 - (2 + u / 3) * math.cos(w)), round(SPIEGEL - (1 + u / 4) * math.sin(w) * 2), (255, 255, 255))
    # die Freunde oben auf der Scholle
    for i, fx in enumerate(FREUNDE):
        jubelt = f >= DRUEBEN + 4 and (f // 8 + i) % 2
        bild.figur(fx, OBEN - 6 - (1 if jubelt else 0), *(JUBEL if jubelt else PINGUIN), spiegeln=True)


bilder = szene("kammer", [],
    [eff("frage", 104, 18, 25, 0), eff("ausruf", 152, 12, 19, 1), eff("herz", 204, 24, 25, 1)],
    ende=240, extra=extra, hinten=hinten)
