"""Der Weihnachtsmann hat keinen Bart mehr, da dreht ihm der Wichtel einen neuen aus rosa Zuckerwatte, prächtig und flauschig. Doch das Rentier schleckt daran, einmal, zweimal, dreimal, bis nur noch ein winziger Schnurrbart übrig ist."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import wichtel
from _form import mal, oval
from _gesichter import muetze
from _stell import zimmer, zu

NAME = "zuckerbart"
TITEL = "Der Zuckerwattebart"
MODELL = "Opus 5.6"

WAND = (28, 60, 110)
HAUT, WATTE, WATTE_D = (246, 204, 170), (255, 140, 200), (225, 90, 165)
KAHL = ["....hhhhhhhhh....", "...hhhhhhhhhhh...", "..hhhwwhhhwwhhh..", "..hhhkkhhhkkhhh..", "..hrrhhnnnhhrrh..",
        "..hhhhhnnnhhhhh..", "..hhhhhhhhhhhhh..", "..hhhhmmmmmhhhh..", "...hhhhhhhhhhh...", "....hhhhhhhhh...."]
KF = {"h": HAUT, "w": (250, 250, 255), "k": (25, 18, 45), "r": (255, 130, 125), "n": (240, 120, 110), "m": (200, 50, 70)}
# Rentierkopf von der Seite, schaut nach rechts
RENTIER = ["a..a...a..a..", ".a.a...a.a...", ".aaa...aaa...", "...a..a......", "bb.bbbbbb....", ".bbbbbbbbb...", "...bbbbkbbb..", "...bbbbbbbbrr", "...bbbbbbbbrr", "...bbbbbbbbb.", "...bbbbbb....", "...bbbbb.....", "...bbbbb.....", "...bbbbb....."]
RF = {"a": (236, 200, 140), "b": (178, 104, 48), "k": (15, 10, 20), "r": (255, 40, 50)}
CX = 33
DREHT, DRAN, KOMMT, SCHLECKT, TAKT, ENDE = 20, 74, 100, 118, 26, 248


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(140, 80, 40), dunkel=(90, 48, 24))


def bart(f):
    """Größe des Bartes von 0 bis 1."""
    if f < DRAN + 10:
        return 0
    n = sum(f >= SCHLECKT + TAKT * k + 10 for k in range(3))
    return (1, 0.68, 0.36, 0)[n]


def gesicht(bild, f):
    froh = DRAN + 10 <= f < KOMMT + 6 or f >= SCHLECKT + 3 * TAKT + 20
    hoch = huepft(f, 1, 9) if froh else 0
    traurig = f < DRAN - 8
    gekitzelt = SCHLECKT <= f < SCHLECKT + 3 * TAKT
    dx = (1 if (f // 3) % 2 else 0) if gekitzelt and (f - SCHLECKT) % TAKT in range(6, 16) else 0
    oben = 6 - hoch
    z = list(KAHL)
    if froh or gekitzelt and (f - SCHLECKT) % TAKT in range(6, 18):
        z[2], z[3] = "..hhhkhhhhhkhhh..", "..hhkhkhhhkhkhh.."
        z[7] = "..hhhmmmmmmmhhh.."
        z[8] = "...hhhmmmmmhhh..."
    elif traurig:
        z[7], z[8] = "..hhhhhmmmhhhhh..", "...hhhmhhhmhhh..."
    if zu(f, 58, 30) and not froh:
        z[3] = "..hhkkkhhhkkkhh.."
        z[2] = "..hhhhhhhhhhhhh.."
    mal(bild, CX + 0.5 + dx, oben + 9, z, KF)
    g = bart(f)
    if g:                                               # der rosa Bart, flauschig aus lauter Tupfern
        for k in range(9):
            w = math.pi * k / 8
            x, y = CX + dx + (7 + g) * math.cos(w), oben + 5.5 + (3.6 * g + 0.4) * math.sin(w)
            oval(bild, x, y, 1 + g, 0.6 + g, WATTE)
        bild.rechteck(CX + dx - 6, oben + 6, 13, max(1, round(4 * g)), WATTE)
        for k in range(-5, 6, 3):
            bild.setze(CX + dx + k, oben + 7 + round(2 * g) - abs(k) // 3, WATTE_D)
        bild.rechteck(CX + dx - 2, oben + 7, 5, 1, KF["m"])
        bild.rechteck(CX + dx - 1, oben + 4, 3, 2, KF["n"])
    if g or f >= SCHLECKT:                              # Schnurrbart
        y = oben + 6
        for s in (-1, 1):
            bild.rechteck(CX + dx + (1 if s > 0 else -3), y, 3, 1, WATTE)
            bild.setze(CX + dx + s * 4, y - 1, WATTE)
    muetze(bild, CX + dx, oben, 13, 6, (225, 30, 45))


def extra(bild, f, leer):
    gesicht(bild, f)
    # der Wichtel mit der Zuckerwatte
    wx = 55 - 3 * weich(f, DRAN - 14, DRAN)
    y = 13 - (huepft(f, 2, 7) if DRAN + 10 <= f < KOMMT else 0)
    wichtel(bild, wx, y, f, links=True, froh=DRAN + 10 <= f < KOMMT)
    if f < DRAN + 10:
        r = 0.6 + 3.2 * weich(f, DREHT, DRAN - 14)
        p = weich(f, DRAN - 4, DRAN + 10)
        x0, y0 = wx - 7, 6
        x, yy = x0 + (CX + 4 - x0) * p, y0 + 5 * p
        if p < 0.05:
            for k in range(6):                          # das Stäbchen
                bild.setze(x0 + 1 + k * 0.6, 7 + k, (240, 220, 180))
        oval(bild, x, yy, r + 0.5, r - 0.3, WATTE)
        if DREHT <= f < DRAN - 10:                      # die Fäden wirbeln
            for k in range(3):
                w = f * 0.45 + k * 2.1
                q = r + 1.6
                bild.setze(x0 + q * math.cos(w), y0 + q * 0.8 * math.sin(w), (255, 200, 230))
        if r > 2:
            w = f * 0.45 if f < DRAN - 10 else 0.6
            bild.setze(x + 1.8 * math.cos(w), yy + 1.4 * math.sin(w), WATTE_D)
            bild.setze(x - 1.8 * math.cos(w), yy - 1.4 * math.sin(w), WATTE_D)
    # das Rentier
    if f >= KOMMT:
        x = 6 - 16 * (1 - weich(f, KOMMT, SCHLECKT))
        u = (f - SCHLECKT) % TAKT if SCHLECKT <= f < SCHLECKT + 3 * TAKT else 99
        if u < 18:
            x += round(4 * math.sin(math.pi * u / 18))
        satt = f >= SCHLECKT + 3 * TAKT + 4
        z = list(RENTIER)
        if satt or zu(f, 48):
            z[6] = z[6].replace("k", "a")
        yy = 14 - (huepft(f, 1, 8) if satt else 0)
        if 4 <= u < 16:                                 # die lange Zunge
            lang = round((11 + 2 * ((f - SCHLECKT) // TAKT)) * math.sin(math.pi * (u - 4) / 12))
            bild.rechteck(round(x) + 5, 10, lang + 1, 2, (255, 90, 110))
        mal(bild, x, yy, z, RF)
        if satt and (f // 12) % 3 == 0:
            bild.rechteck(round(x) + 5, yy - 5, 2, 1, (255, 90, 110))


bilder = szene("kammer", [], [eff("stern", DRAN + 10, 14, 18, 3), eff("ausruf", KOMMT + 6, 12, 50, 0), eff("herz", SCHLECKT + 3 * TAKT + 24, 24, 44, 4)], ende=ENDE, hinten=hinten, extra=extra)
