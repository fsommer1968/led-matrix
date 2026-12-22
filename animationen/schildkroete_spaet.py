"""Die Schildkröte geht als Erste zum Feuerwerk los, doch alle überholen sie, und als sie endlich ankommt, ist es vorbei. Da zieht der Hase etwas hinter dem Rücken hervor: Er hat ihr die allerschönste Rakete aufgehoben."""
import math

from szene import blume, eff, gestalt, szene
from _buehne import draussen, weich
from _pfad import pfad

NAME = "schildkroete_spaet"
TITEL = "Die Schildkröte kommt zu spät"
MODELL = "Opus 5.6"

HIMMEL, BERG = (8, 12, 56), (24, 34, 104)
F = {"p": (0, 150, 70), "q": (0, 96, 50), "g": (255, 200, 60), "h": (150, 215, 90), "k": (10, 10, 16), "w": (255, 255, 255), "r": (230, 30, 60)}
# die Schildkröte, Blick nach rechts; der Kopf einzeln
PANZER = ["...ppppppp...", "..ppgppgppp..", ".pgpppgpppgp.", "ppppgppppgppp", "qqqqqqqqqqqqq"]
KOPF = {"da": [".hhh.", "hhwkh", "hhhhh", "hhh.."], "traurig": [".....", ".hhh.", "hhkkh", "hhhhh"], "staunt": [".hww.", "hhwkh", "hhhrh", "hhh.."], "froh": [".hhh.", "hkkhh", "hhhrh", "hhh.."]}
HASE, HF = {h: gestalt("hase", h)[0] for h in ("maennchen", "satz")}, {**gestalt("hase")[1], "a": (255, 150, 170)}
SATZ = gestalt("hase", "geht", 0)[0]
MAUS, MF = [gestalt("maeuschen", "geht", k)[0] for k in range(2)], gestalt("maeuschen")[1]
HUND, DF = [gestalt("husky", "geht", k)[0] for k in range(len(gestalt.__globals__["bk"].FIGUREN["husky"]["haltungen"]["geht"]))], gestalt("husky")[1]
START, UEBERHOLT, FEUER, VORBEI, HEIM, AN, TRAURIG, ZIEHT, ZUENDET, STEIGT, PLATZT, ENDE = 0, (16, 30, 44), 66, 112, 104, 140, 144, 158, 170, 190, 204, 254
HX = 47                                                 # hier sitzt zuletzt der Hase


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for k in range(5):                              # der Aussichtshügel in der Ferne
            b.rechteck(40 - 3 * k, 9 + k, 24 + 3 * k, 1, BERG)
    for k, (x, y, farbe) in enumerate(((54, 4, (255, 60, 80)), (44, 4, (90, 210, 255)), (58, 5, (255, 210, 0)), (49, 3, (110, 240, 120)))):
        blume(bild, f, FEUER + 8 * k, x, y, farbe, 4)
    if f >= PLATZT:                                     # die allerschönste
        prachtrakete(bild, f - PLATZT)


def prachtrakete(bild, u):
    """Ein Feuerwerk in drei bunten Ringen, das lange stehen bleibt."""
    for ring, (farbe, r, n, t) in enumerate((((255, 60, 120), 6.5, 14, 0), ((255, 210, 0), 4.4, 10, 5), ((90, 220, 255), 2.4, 6, 10))):
        v = u - t
        if v < 0:
            continue
        rr = min(r, 1 + v * 0.7)
        for k in range(n):
            if u > 40 and (u // 4 + k) % 5 == 0:
                continue
            w = k * 2 * math.pi / n + (0.02 * u if ring % 2 else -0.02 * u)
            x, y = 36 + rr * 1.3 * math.cos(w), 6.5 + rr * math.sin(w)
            bild.setze(x, y, farbe if (k + u // 6) % 4 else (255, 255, 255))


def schildkroete(bild, f):
    x = pfad(f, [(0, 4, 0), (UEBERHOLT[0], 6, 0), (AN, 22, 0), (ENDE, 22, 0)])[0]
    if ZUENDET - 2 <= f < STEIGT:                       # beide gehen weit genug weg, erst dann wird gezündet
        x = 22 - 16 * weich(f, ZUENDET - 2, STEIGT - 4)
    if f >= STEIGT:
        x = 6
    geht = f < AN
    art = "da"
    if TRAURIG <= f < ZIEHT + 4:
        art = "traurig"
    elif ZIEHT + 4 <= f < PLATZT + 8:
        art = "staunt"
    elif f >= PLATZT + 8:
        art = "froh"
    k = (f // (7 if geht else 3)) % 2 if geht or ZUENDET - 2 <= f < STEIGT - 4 else 0
    froh = f >= PLATZT + 14
    hopp = 1 if froh and (f // 6) % 2 else 0
    x = round(x)
    y = 8 - hopp
    for bx in (2, 9):                                   # die Beine
        bild.rechteck(x + bx + (k if bx == 2 else -k), 13 - hopp, 3, 1, F["h"])
    bild.setze(x - 1, 12 - hopp, F["h"])
    bild.figur(x, y, PANZER, F)
    if f >= AN and not froh and f < PLATZT or geht:
        gx, gy = x + 12, 6 + (1 if art == "traurig" else 0)
    else:
        gx, gy = x + 12, 5
    bild.rechteck(x + 11, gy + 3, 3, 3 if gy < 6 else 2, F["h"])
    bild.figur(gx, gy - hopp, KOPF[art], F)
    if art == "traurig" and (f // 4) % 5 < 3:
        bild.setze(gx + 4, gy + 4, (120, 210, 255))


def andere(bild, f):
    """Hase, Maus und Welpe überholen in großen Sätzen; Maus und Welpe sind später schon wieder auf dem Heimweg."""
    for k, t in enumerate(UEBERHOLT):
        if t <= f < t + 40:
            x = -12 + 88 * (f - t) / 40
            y = 13 - round((4, 2, 3)[k] * abs(math.sin((f - t) * math.pi / 8)))
            if -6 < x < 28:                             # im Bogen über die Schildkröte
                y = min(y, 13 - round(6.6 * math.sin(math.pi * (x + 6) / 34)))
            z, farben = ((SATZ, HF), (MAUS[(f // 2) % 2], MF), (HUND[(f // 3) % len(HUND)], DF))[k]
            bild.figur(round(x), max(0, y - len(z) + 1), z, farben)
    if f >= HEIM - 8:                                   # der Hase wartet noch
        x = HX + 20 * (1 - weich(f, HEIM - 8, HEIM + 8))
        if f < ZUENDET + 6:
            z = HASE["maennchen"]
            bild.figur(round(x), 14 - len(z), z, HF, spiegeln=True)
        else:
            hopp = round(2.4 * abs(math.sin((f - PLATZT) * 0.27))) if f >= PLATZT + 8 else 0
            x = HX + 8 * weich(f, ZUENDET + 6, STEIGT - 4)
            z = HASE["maennchen"]
            bild.figur(round(x), 14 - len(z) - hopp, z, HF, spiegeln=True)


def rakete(bild, f):
    if not ZIEHT <= f < PLATZT:
        return
    if f < ZUENDET:                                     # er zieht sie hinter dem Rücken hervor
        p = weich(f, ZIEHT, ZIEHT + 8)
        x, y = HX + 6 - 8 * p, 5
    elif f < STEIGT:
        p = weich(f, ZUENDET, ZUENDET + 6)
        x, y = HX - 2 - 6 * p, 5 + 1 * p
    else:
        p = (f - STEIGT) / (PLATZT - STEIGT)
        x, y = 41 - 5 * p, 6 - 5 * p * p
    x, y = round(x), round(y)
    bild.setze(x, y - 1, (255, 255, 255))
    bild.rechteck(x - 1, y, 3, 4, (255, 40, 110))
    bild.rechteck(x - 1, y + 1, 3, 1, (255, 210, 0))
    bild.rechteck(x, y + 4, 1, 3 if y + 6 < 14 else 14 - y - 4, (200, 150, 90))
    if f >= STEIGT - 3:
        for k in range(3):
            if (f + k) % 3 and y + 5 + k < 14:
                bild.setze(x - 1 + (f + 2 * k) % 3, y + 5 + k, (255, 200, 60))


def extra(bild, f, leer):
    schildkroete(bild, f)
    andere(bild, f)
    rakete(bild, f)


bilder = szene("kammer", [], [eff("ausruf", ZIEHT + 2, 12, 34, 1), eff("herz", PLATZT + 16, 26, 50, 5)], ende=ENDE, hinten=hinten, extra=extra)
