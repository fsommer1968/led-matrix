"""Der Schneepflug schiebt einen immer größeren Schneeberg vor sich her und hebt dabei einen Hasen hoch, der gerade im Weg sitzt. Der reitet oben auf dem Schnee wie ein Surfer auf der Welle und springt am Ende mit einem großen Satz ab."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "pflugsurfer"
TITEL = "Wellenreiter"
MODELL = "Opus 5.5"

SCHNEE, KAMM, STRASSE = (185, 200, 235), (240, 245, 255), (70, 80, 110)
HX = 16                                             # hier sitzt der Hase anfangs
STOPP, SPRUNG, LANDET, FORT = 182, 188, 202, 214
# Profil des Schneebergs vom Schild nach vorn (Anteil der Höhe): oben flach zum Reiten, vorn wie eine Welle abfallend
PROFIL = [0.7, 0.85, 0.95, 1, 1, 1, 1, 1, 1, 1, 0.75, 0.4]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def pflug_x(f):
    return -24 + 40 * min(f, STOPP) / STOPP


def hoehe(f):
    return 2 + min(4, f / 40)


def berg(f):
    """Höhe des Schneebergs je Spalte (Spalte → Zeilen über dem Boden)."""
    vorn = round(pflug_x(f)) + 21
    h = hoehe(f)
    return {vorn + i: max(1, round(h * p)) for i, p in enumerate(PROFIL)}


def extra(bild, f, leer):
    px = round(pflug_x(f))
    if px > 0:                                          # geräumte Straße hinter dem Pflug
        bild.rechteck(0, 13, px + 17, 3, STRASSE)
    zeilen, farben = gestalt("schneepflug", "geht", (f // 4) % 2 if f < STOPP else 0)
    bild.figur(px, 4, zeilen, farben)
    hoch = berg(f)
    for x, h in hoch.items():
        bild.rechteck(x, 13 - h, 1, h, SCHNEE)
        bild.setze(x, 13 - h, KAMM)
    if f < STOPP and f % 6 < 3:                         # Gischt vor der Welle
        vorn = max(hoch)
        bild.setze(vorn + 1 + f % 3, 13 - hoch[vorn] - 1 - f % 2, KAMM)
    # Hase: sitzt, wird hochgehoben, reitet oben mit, springt ab
    hinten_x = min(hoch)                                # hinterste Spalte des Schneebergs, direkt am Schild
    if f < SPRUNG:
        x = max(HX, hinten_x + 1)
        unten = 12 - max(hoch.get(c, 0) for c in range(x + 2, x + 9))
        if unten >= 11:
            zeilen, farben = gestalt("hase", "steht")
            spiegeln = f < 40                           # schaut erst dem Pflug entgegen
        else:
            zeilen, farben = gestalt("hase", "geht", 0)
            spiegeln = False
            x += round(math.sin(f / 7))                 # balanciert hin und her
    elif f < FORT:
        p = min(1, (f - SPRUNG) / (LANDET - SPRUNG))
        x0, y0 = hinten_x + 1, 12 - max(hoch.values())
        x, unten = x0 + (52 - x0) * p, y0 + (12 - y0) * p - 4 * math.sin(math.pi * p)
        zeilen, farben = gestalt("hase", "satz", 0 if f < LANDET else 1)
        spiegeln = False
    else:
        u = f - FORT
        x, unten = 52 + u * 1.2, 12 - 3 * math.sin(math.pi * min(1, u / 12))
        zeilen, farben = gestalt("hase", "satz", (u // 6) % 2)
        spiegeln = False
    bild.figur(round(x), round(unten) - len(zeilen) + 1, zeilen, farben, spiegeln=spiegeln)


bilder = szene("kammer", [],
    [eff("ausruf", 46, 14, 25, 1), eff("stern", LANDET, 10, 52, 6)],
    ende=240, extra=extra, hinten=hinten)
