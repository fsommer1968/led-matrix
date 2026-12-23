"""Beim Skispringen landet erst der Pinguin und dann die Robbe, und die Maus steckt jedes Mal ein Fähnchen in den Schnee, zuletzt springt die Gans, fliegt über alle Fähnchen hinweg und rechts zum Bild hinaus. Die Maus wartet und wartet, da kommt die Gans von links wieder herein, einmal um die ganze Erde, mit Sonnenbrille und Blumenkette."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _figurinen import PINGU, PINGUF
from _form import mal
from _gestalten import maus
from _manege import herzen
from _pfad import pfad
from _raffen import gerafft

NAME = "weltsprung"
TITEL = "Einmal um die Erde gesprungen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, HOLZ = (50, 108, 214), (246, 250, 255), (180, 200, 246), (190, 110, 70)
ROBBE = [".......rrr.", "......rkrrk", "..rrrrrrrr.", "rrrrrrrrr..", "r.rrrrrr..."]
RF = {"r": (150, 160, 200), "k": (24, 14, 40)}
GANS = [".......aa......", "......aaa......", ".....aaaw...ww.", "ww..aaaaww.wwko", "wwwwwwwwwwwwww.", ".wwwwwwwwwww...", "...wwwwww......"]
GANS2 = ["............ww.", "ww.........wwko", "wwwwwwwwwwwwww.", ".wwwaaaawwww...", "...waaaaw......", "....aaa........", "....aa........."]
STEHT = [".....ww.", ".....wko", ".....ww.", "....www.", "wwwwwww.", "wwwwwww.", ".wwwww..", "..o.o..."]
GF = {"w": (255, 255, 255), "a": (186, 202, 246), "k": (24, 14, 40), "o": (255, 150, 40)}
SKI = (255, 70, 90)
FAHNEN = ((29, (255, 210, 60)), (38, (255, 120, 60)))
P_AB, P_DA, P_WEG, R_AB, R_DA, R_WEG, G_AB, G_FORT, WARTET, KOMMT, G_DA, ENDE = 8, 32, 40, 56, 82, 90, 114, 156, 162, 192, 224, 254


def schanze(x):
    """Zeile der Schanzenoberfläche in Spalte x."""
    return 4 + round(x * 0.42) if x < 13 else 9


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)
        for x in range(0, 16):                          # die Schanze ragt von links herein
            y = schanze(x)
            b.rechteck(x, y, 1, 2, SCHNEE)
            b.rechteck(x, y + 2, 1, 13 - y - 2, HOLZ if x % 4 == 1 else HIMMEL)


def ski(b, x, y, lang=9):
    b.rechteck(round(x - lang / 2), round(y), lang, 1, SKI)
    b.setze(round(x - lang / 2) + lang, round(y) - 1, SKI)


def fahne(b, x, farbe):
    b.rechteck(x, 8, 1, 5, (90, 70, 110))
    b.rechteck(x + 1, 8, 3, 2, farbe)


def springt(f, ab, da, ziel, hoch):
    """Weg eines Springers: Anlauf auf der Schanze, dann im Bogen bis ziel."""
    absprung = ab + 10
    if f < absprung:
        x = -4 + 18 * (f - ab) / 10
        return x, schanze(max(0, round(x))) - 1
    p = min(1, (f - absprung) / (da - absprung))
    return 14 + (ziel - 14) * p, 8 + 4 * p - 4 * hoch * p * (1 - p)


def gans(b, x, y, f, reise=False):
    z = GANS if (f // 5) % 2 else GANS2
    y = round(y)
    mal(b, x, y, z, GF)
    if reise:
        kopf = 3 if z is GANS else 5                    # Zeile der Brille von unten gezählt
        brille(b, round(x + 5.5), y - kopf)
        kette(b, round(x + 2.5), y - kopf + 1)


def brille(b, x, y):
    b.rechteck(x - 1, y, 3, 1, (24, 14, 40))
    b.setze(x + 1, y + 1, (24, 14, 40))


def kette(b, x, y):
    for k, c in enumerate(((255, 70, 140), (255, 220, 60), (255, 70, 140))):
        b.setze(x + k, y + k // 2, c)


def extra(bild, f, leer):
    platz = 58                                          # die Maus geht vor den Landenden aus dem Weg
    # der Pinguin
    if P_AB <= f < P_WEG:
        x, y = springt(f, P_AB, P_DA, 25, 2)
        z = list(PINGU)
        mal(bild, x, y - (huepft(f, 2, 8) if f > P_DA + 4 else 0), z, PINGUF)
        ski(bild, x, y + 1 if f < P_DA else 13)
    elif P_WEG <= f < P_WEG + 24:
        x = 25 + 60 * ((f - P_WEG) / 24) ** 1.5
        platz = max(58, x + 9)
        mal(bild, x, 12, PINGU, PINGUF)
        ski(bild, x, 13)
    # die Robbe
    if R_AB <= f < R_WEG:
        x, y = springt(f, R_AB, R_DA, 34, 2.5)
        mal(bild, x, y - (huepft(f, 1, 8) if f > R_DA + 4 else 0), ROBBE, RF)
        ski(bild, x, y + 1 if f < R_DA else 13, 11)
    elif R_WEG <= f < R_WEG + 20:
        x = 34 + 50 * ((f - R_WEG) / 20) ** 1.5
        platz = max(58, x + 10)
        mal(bild, x, 12, ROBBE, RF)
        ski(bild, x, 13, 11)
    # die Fähnchen
    for (x, c), t in zip(FAHNEN, (P_WEG + 10, R_WEG + 9)):
        if f >= t:
            fahne(bild, x, c)
    # die Gans: hinaus und um die Erde
    if G_AB <= f < G_FORT + 6:
        if f < G_AB + 10:
            x, y = springt(f, G_AB, 999, 60, 0)
            mal(bild, x, y, STEHT, GF)
        else:
            p = (f - G_AB - 10) / (G_FORT - G_AB - 10)
            x, y = 14 + 60 * p, 8 - 2.5 * weich(f, G_AB + 10, G_AB + 24)
            gans(bild, x, y, f)
        ski(bild, x, y + 1, 9)
    elif KOMMT <= f < G_DA:
        x, y = pfad(f, [(KOMMT, -10, 6), (KOMMT + 18, 26, 6), (G_DA - 6, 40, 9), (G_DA, 44, 12)])
        gans(bild, x, y, f, True)
        ski(bild, x, y + 1, 9)
    elif f >= G_DA:
        y = 12 - (huepft(f, 2, 8) if f > G_DA + 6 else 0)
        mal(bild, 45, y, STEHT, GF)
        brille(bild, 47, y - 6)
        kette(bild, 45, y - 4)
        ski(bild, 45, y + 1, 10)
        herzen(bild, f, G_DA + 4, ((51, 4),))
    # die Maus schaut zu
    mx = platz
    for t in (P_WEG + 24, R_WEG + 20):                  # und kommt wieder zurück
        if t <= f < t + 12:
            mx = 70 - 12 * weich(f, t, t + 12)
    wartet = WARTET - 4 <= f < KOMMT
    links = f < G_FORT - 6 or f >= KOMMT + 4
    maus(bild, mx, 12 - (huepft(f, 2, 7) if f > G_DA + 4 else 0), f, links=links, versatz=20)
    if wartet:
        frage(bild, 51, 2)
    if KOMMT + 6 <= f < G_DA - 4:
        ausruf(bild, 58, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
