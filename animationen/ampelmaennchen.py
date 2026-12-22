"""In der Fußgängerampel wohnen ein rotes und ein grünes Männchen, immer ist nur eines wach. Um Mitternacht leuchten auf einmal beide zugleich, sie sehen sich zum ersten Mal, steigen heraus und tanzen zusammen durch den Schnee."""
import math

from szene import eff, szene
from _buehne import rakete
from _form import mal
from _gestalten import wurf

NAME = "ampelmaennchen"
TITEL = "Die Ampelmännchen"
MODELL = "Opus 5.6"

HIMMEL = (20, 28, 100)
KASTEN, DUNKEL, MAST = (74, 80, 112), (10, 10, 24), (120, 126, 158)
ROT, GRUEN = (255, 45, 40), (40, 240, 100)
STEHT = ["..xx..", "..xx..", "xxxxxx", "x.xx.x", "..xx..", ".xxxx.", ".x..x."]
GEHT = [["..xx..", "..xx..", ".xxxx.", "x.xx.x", "..xx..", ".x..x.", "x....x"], ["..xx..", "..xx..", ".xxxx.", ".xxxx.", "..xx..", "..xx..", ".xx.x."]]
TANZT = [["x.xx..", "x.xx..", ".xxxxx", "..xx.x", "..xx..", ".x..x.", "x...x."], ["..xx.x", "..xx.x", "xxxxx.", "x.xx..", "..xx..", ".x..x.", ".x...x"]]
AX = 13                                                 # Mitte der Ampel
TAKT = 24
MITTE, SEHEN, HERAUS, UNTEN, TANZ, ENDE = 96, 102, 126, 146, 152, 244
RAKETEN = [(MITTE, 36, 4, (255, 210, 70)), (MITTE + 16, 54, 4, (120, 200, 255)), (158, 32, 4, (255, 110, 190)), (184, 56, 4, (255, 210, 70)), (208, 42, 4, (190, 130, 255))]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, (228, 234, 250))
        b.rechteck(0, 15, 64, 1, (120, 136, 192))
    for t, x, y, c in RAKETEN:
        rakete(bild, f, t - 12, x, y, c, 4)


def wach(f):
    """Welches Männchen leuchtet? (rot, grün)"""
    if f >= MITTE:
        return True, True
    rot = (f // TAKT) % 2 == 0
    return rot, not rot


def ampel(bild, f):
    raus = f >= HERAUS
    bild.rechteck(AX - 1, 11, 3, 3, MAST)
    bild.rechteck(AX - 11, 1, 23, 10, KASTEN)
    bild.rechteck(AX - 11, 0, 23, 1, (240, 246, 255))   # Schneehaube
    rot, gruen = wach(f)
    for s, an, c in ((-1, rot, ROT), (1, gruen, GRUEN)):
        x0 = AX - 9 if s < 0 else AX + 2
        bild.rechteck(x0, 2, 8, 8, DUNKEL if not (an and not raus) else tuple(v // 6 for v in c))
    if raus:
        return
    hopst = 1 if SEHEN <= f < SEHEN + 6 else 0
    winkt = f >= SEHEN + 8
    if rot:
        mal(bild, AX - 5, 9 - hopst, TANZT[(f // 6) % 2] if winkt else STEHT, {"x": ROT})
    else:
        mal(bild, AX - 5, 9, STEHT, {"x": (64, 18, 28)})
    if gruen:
        z = GEHT[(f // 6) % 2] if f < MITTE else GEHT[0] if not winkt else TANZT[(f // 6 + 1) % 2]
        mal(bild, AX + 6, 9 - hopst, z, {"x": GRUEN}, links=f >= SEHEN)
    else:
        mal(bild, AX + 6, 9, GEHT[1], {"x": (12, 56, 32)})


def maennchen(bild, f):
    if f < HERAUS:
        return
    for s, c, zx in ((-1, ROT, 40), (1, GRUEN, 48)):
        t = HERAUS + (8 if s < 0 else 0)
        von = AX - 5 if s < 0 else AX + 6
        if f < t:
            mal(bild, von, 9, TANZT[(f // 6) % 2], {"x": c})
        elif f < t + 14:                                # hopp, hinunter in den Schnee
            x, y = wurf((f - t) / 14, von, 9, zx, 13, 3)
            mal(bild, x, max(6, y), TANZT[(f // 4) % 2], {"x": c})
        else:                                           # Hand in Hand hin und her, hopp und hopp
            u = max(0, f - TANZ)
            x = zx + 11 * math.sin(u * 0.068)
            hoch = round(2.2 * abs(math.sin(u * math.pi / 13)))
            z = list(TANZT[(u // 13) % 2])
            mal(bild, x, 13 - hoch, z, {"x": c}, links=s > 0)


def extra(bild, f, leer):
    ampel(bild, f)
    maennchen(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SEHEN, 18, 28, 2), eff("herz", UNTEN + 14, 28, 46, 4), eff("herz", UNTEN + 56, 28, 46, 4)], ende=ENDE, hinten=hinten, extra=extra)
