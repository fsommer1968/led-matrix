"""Der Wichtel will den Stern auf die Spitze des Christbaums setzen, springt aber vergeblich, denn die Spitze ist viel zu hoch. Da kommt das Rentier, der Wichtel hüpft ihm auf den Rücken, reitet zum Baum und setzt den Stern ganz oben auf."""
import math

from szene import P, R, L, eff, fig, gestalt, sternchen, szene
from _winterbild import winterhimmel
from _baum_klein import baum, kugeln
from _pfad import pfad

NAME = "sternhebe"
TITEL = "Hilfe von unten"
MODELL = "Opus 5.5"

X, OBEN, UNTEN = 10, 4, 10
AUF, REITET, DA, SETZT, SITZT = 100, 112, 150, 158, 172
WICHTEL = gestalt("wichtel")
JUBEL = gestalt("wichtel", "jubelt")
WEG = [(0, 22, 6), (AUF, 22, 6), (REITET, 38, 1), (128, 38, 1), (DA, 28, 1), (240, 28, 1)]
STERN = [(SETZT, 25, 4), (165, 17, 0), (SITZT, X, 2)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        baum(b, X, OBEN, UNTEN)
        kugeln(b, X, OBEN, UNTEN)


def extra(bild, f, leer):
    x, y = pfad(f, WEG)
    if f < AUF:                                         # vergebliche Sprünge am Boden
        u = f % 24
        if 4 <= u < 16 and f < 80:
            y -= round(3 * math.sin(math.pi * (u - 4) / 12))
    elif f < REITET:                                    # Satz auf den Rücken
        y -= round(4 * math.sin(math.pi * (f - AUF) / (REITET - AUF)))
    x, y = round(x), round(y)
    zeilen, farben = JUBEL if f >= SITZT + 6 and (f // 8) % 2 else WICHTEL
    bild.figur(x - 2, y, zeilen, farben, spiegeln=True)
    if f < SETZT:                                       # Stern in der Hand
        sternchen(bild, x - 3, y + 3)
    else:
        sx, sy = pfad(f, STERN)
        sternchen(bild, round(sx), round(sy))
        if f >= SITZT and f % 30 < 4:
            for dx, dy in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
                bild.setze(X + dx, 2 + dy, (255, 255, 200))


bilder = szene("kammer", [
    fig("rentier", P(0, 76, **L), P(50, 46, **L), P(84, 46, **L), P(AUF - 2, 34, **L), P(128, 34, **L), P(DA, 24, **L),
        P(240, 24, **L))],
    [eff("frage", 82, 18, 22, 1), eff("ausruf", 62, 14, 46, 0), eff("herz", SITZT + 10, 40, 30, 0)],
    ende=240, hinten=hinten, extra=extra)
