"""Beim Neujahrsfrühstück schaut das kleine Ei stolz in den Spiegel, doch heraus schaut ein Spiegelei und streckt ihm die Zunge heraus. Es erschrickt und läuft, so schnell die Beinchen tragen, zur Henne und schlüpft unter ihr Gefieder, da knackt es, und nun ist es ein Küken, und als es noch einmal in den Spiegel schaut, winkt ein Küken zurück."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _form import mal
from _fundgrube import KUEKENF, kueken
from _raffen import gerafft
from _requisiten import rahmen
from _stell import zimmer, zu
from _truhe import Ausschnitt

NAME = "spiegelei"
TITEL = "Das Ei vor dem Spiegel"
MODELL = "Opus 5.6"

WAND = (60, 116, 150)
STOLZ, WIRD, ZUNGE, RENNT, DRUNTER, KNACKT, SCHLUEPFT, GEHT, SCHAUT, ENDE = 14, 40, 54, 78, 108, 124, 146, 160, 192, 254
SX, HX = 9, 54                                          # Spiegel und Henne
EI = ["..eee..", ".eeeee.", ".ekeke.", "eeeeeee", "eemmmee", "eeeeeee", ".eeeee.", "..eee.."]
EIF = {"e": (255, 246, 226), "k": (30, 20, 50), "m": (220, 70, 90), "r": (255, 170, 160)}
HENNE = [".....rr...", "....wwww..", "....wwkoo.", "w...wwwr..", "ww.wwwww..", "wwwwwwwww.", "wwwwwwwww.", ".wwwwwwww.", "nnnnnnnnnn", ".nnnnnnnn."]
HENNEF = {"w": (255, 250, 240), "r": (240, 45, 60), "k": (24, 16, 40), "o": (255, 175, 40), "n": (240, 190, 90)}


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (255, 120, 130), (200, 70, 90))
    for b in (bild, leer):                              # karierte Tischdecke
        for x in range(0, 64, 4):
            b.rechteck(x, 14, 2, 1, (255, 240, 240))
            b.rechteck(x + 2, 15, 2, 1, (255, 200, 200))


def ei(b, x, y, f, links=False, mund="froh", laeuft=False, versatz=0):
    """Ei mit Gesicht und Beinchen, 7 breit und 9 hoch."""
    z = list(EI)
    if zu(f, 46, 12 + versatz):
        z[2] = ".eeeee."
    if mund == "schreck":
        z[4], z[5] = "eeemmee", "eeemmee"
    x, y = round(x), round(y)
    mal(b, x + (0.5 if not links else -0.5) + 0.5, y - 1, z, EIF, links)
    s = (f // 3) % 2 if laeuft else 0
    b.setze(x - 1 - s, y, (255, 150, 50))
    b.setze(x + 1 + s, y, (255, 150, 50))


def spiegelbild(b, x, y, f, p, zunge):
    """Das Spiegelei: weißer Fleck mit dottergelbem Gesicht."""
    for dy, (l, r) in enumerate(((-2, 1), (-4, 3), (-4, 4), (-5, 4), (-4, 4), (-4, 3), (-1, 3))):
        if abs(dy - 3) <= 3 * p:
            b.rechteck(x + round(l * p), y - 3 + dy, round((r - l) * p) + 1, 1, (255, 255, 255))
    for dy, w in ((-2, 1), (-1, 2), (0, 2), (1, 2), (2, 1)):
        b.rechteck(x - w, y + dy, 2 * w + 1, 1, (255, 200, 40))
    if p > 0.8:
        b.setze(x - 1, y - 1, (30, 20, 50))
        b.setze(x + 1, y - 1, (30, 20, 50))
        b.rechteck(x - 1, y + 1, 3, 1, (170, 60, 30))
        if zunge:
            b.rechteck(x, y + 2, 1, 1 + (f // 6) % 2, (255, 60, 110))


def extra(bild, f, leer):
    # der Spiegel auf seinem Fuß
    rahmen(bild, SX - 7, 0, 15, 13, (255, 210, 80), (170, 220, 240))
    bild.rechteck(SX - 4, 13, 9, 1, (214, 150, 50))
    glas = Ausschnitt(bild, SX - 6, 1, SX + 6, 11)
    glas.linie(SX - 5, 4, SX - 2, 1, (220, 244, 255))
    if f < WIRD:
        ei(glas, SX + 6 - 5 * weich(f, 0, STOLZ), 11, f, laeuft=f < STOLZ)
    elif f < RENNT + 16:
        spiegelbild(glas, SX, 6, f, weich(f, WIRD, WIRD + 8), f >= ZUNGE)
    elif f >= GEHT + 6:
        x = SX + 9 - 8 * weich(f, GEHT, SCHAUT)
        hebt = round(1.6 * abs(math.sin((f - SCHAUT) * 0.28))) if f >= SCHAUT else 0
        kueken(glas, x, 10 - hebt, f, geht=f < SCHAUT)
        if f >= SCHAUT and (f // 6) % 2:
            glas.setze(x - 2, 6 - hebt, KUEKENF["y"])
    # das Ei
    if f < DRUNTER:
        if f < RENNT:
            x = 30 - 5 * weich(f, 0, STOLZ)
            y = 13 - (1 if STOLZ <= f < WIRD and (f // 7) % 2 else 0)
            ei(bild, x + (f % 2 if ZUNGE <= f else 0), y, f, links=True, mund="schreck" if f >= ZUNGE else "froh", laeuft=f < STOLZ)
        else:
            x = 25 + 28 * weich(f, RENNT, DRUNTER)
            ei(Ausschnitt(bild, 0, 0, HX - 5, 15), x, 13 - (f // 3) % 2, f, mund="schreck", laeuft=True)
        if ZUNGE <= f < RENNT:
            ausruf(bild, 32, 1)
    # die Henne plustert sich auf ihrem Nest auf
    wackelt = 1 if KNACKT <= f < SCHLUEPFT and (f // 3) % 2 else 0
    hebt = 1 if DRUNTER - 10 <= f < DRUNTER + 4 or KNACKT <= f < GEHT else 0
    z = list(HENNE)
    if zu(f, 50, 17) or DRUNTER + 2 <= f < KNACKT:
        z[2] = "....wwwoo."
    mal(bild, HX + wackelt, 13 - hebt, z, HENNEF, True)
    if KNACKT <= f < SCHLUEPFT:                         # knack, knack
        for k in range(4):
            if (f // 4 + k) % 2:
                w = math.pi + (k - 1.5) * 0.5
                bild.rechteck(round(HX + 9 * math.cos(w)) - 1, round(10 + 5 * math.sin(w)), 2, 1, (255, 235, 120))
    # das Küken
    if SCHLUEPFT <= f:
        if f < GEHT:
            x, y = HX - 7 - 2 * weich(f, SCHLUEPFT, GEHT), 13
        else:
            x, y = HX - 9 - 23 * weich(f, GEHT, SCHAUT), 13
        hebt = round(1.6 * abs(math.sin((f - SCHAUT) * 0.28))) if f >= SCHAUT else 0
        kueken(bild, x, y - hebt, f, links=True, geht=GEHT <= f < SCHAUT)
        if f >= SCHAUT and (f // 6) % 2:                # es winkt
            bild.setze(x + 2, y - 4 - hebt, KUEKENF["y"])
        if f < GEHT + 14:                               # Schalenstücke
            bild.rechteck(HX - 8, 13, 2, 1, EIF["e"])
            bild.rechteck(HX - 12, 13, 1, 1, EIF["e"])
            if f < GEHT - 4:
                bild.rechteck(round(x) - 1, y - 4, 3, 1, EIF["e"])
        if f >= SCHAUT + 8:
            herz(bild, 31, 3 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
