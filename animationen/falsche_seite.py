"""Das Kind starrt erwartungsvoll in die falsche Richtung des Himmels, während hinter ihm Rakete um Rakete platzt. Der Hund zupft es am Schal, es dreht sich um, gerade rechtzeitig zur allergrößten."""
import math

from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad
from basis import WEISS, mischen

NAME = "falsche_seite"
TITEL = "Die falsche Seite"
MODELL = "Opus 5.5"

KX = 12                                             # linke Kante des Kindes
KIND, KF = gestalt("kind_rot", "steht")
JUBEL, _ = gestalt("kind_rot", "jubelt")
HSITZ, HF = gestalt("husky", "sitzt")
HGEHT = [gestalt("husky", "geht", k)[0] for k in range(2)]
HSTEHT, _ = gestalt("husky", "steht")
# kleine Raketen hinter dem Rücken des Kindes: (Bild des Knalls, x, y, Farbe)
RAKETEN = ((26, 40, 4, (255, 0, 160)), (58, 49, 3, (0, 200, 255)), (90, 30, 3, (255, 200, 0)),
           (122, 45, 4, (0, 230, 80)))
GROSS = 186                                         # die allergrößte
HWEG = [(0, 56, 0), (126, 56, 0), (150, 20, 0), (240, 20, 0)]
FARBEN = ((255, 0, 0), (255, 200, 0), (0, 200, 255), (255, 0, 160), (0, 230, 80), (190, 90, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def aufstieg(bild, f, t, x, y):
    """Leuchtspur der Rakete, die 12 Bilder vor dem Knall vom Boden aufsteigt."""
    u = f - (t - 12)
    if 0 <= u < 12:
        yy = 12 - (12 - y) * u / 12
        bild.setze(x, yy, (255, 220, 150))
        bild.setze(x, yy + 1, (120, 60, 0))


def riesig(bild, f):
    """Die allergrößte: ein großer bunter Ring mit innerem Stern."""
    u = f - GROSS
    if not 0 <= u < 44:
        return
    hell = 1 if u < 26 else 0.5 if u < 36 else 0.25
    r = min(7, 1 + u * 0.4)
    for k in range(16):
        w = k * math.pi / 8
        bild.setze(42 + r * math.cos(w), 6 + r * math.sin(w) * 0.85, mischen((0, 0, 0), FARBEN[k % 6], hell))
    if u > 6:
        for k in range(8):
            w = k * math.pi / 4 + 0.4
            bild.setze(42 + r * 0.5 * math.cos(w), 6 + r * 0.45 * math.sin(w), mischen((0, 0, 0), WEISS, hell * 0.8))


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:
        aufstieg(bild, f, t, x, y)
        blume(bild, f, t, x, y, farbe, 4)
    aufstieg(bild, f, GROSS, 42, 6)
    riesig(bild, f)
    # der Hund: sitzt und schaut zu, läuft zum Kind und zupft am Schal
    hx = round(pfad(f, HWEG)[0])
    if 126 <= f < 150:
        bild.figur(hx, 7 - (f // 4) % 2, HGEHT[(f // 4) % 2], HF, spiegeln=True)
    elif 150 <= f < 176:
        zupf = (f // 5) % 2                         # zieht ruckweise am Schalende
        bild.figur(hx + zupf, 7, HSTEHT, HF, spiegeln=True)
        bild.linie(KX + 5, 10, hx + zupf, 9, (255, 0, 0))
    elif f >= 150:
        bild.figur(hx, 7, HSITZ, HF, spiegeln=True)
    else:
        bild.figur(hx, 7, HSITZ, HF, spiegeln=(f // 30) % 2 == 1)
    # das Kind: schaut nach links, dreht sich um und jubelt
    um = f >= 176
    if f >= GROSS + 4 and (f // 6) % 2:
        bild.figur(KX, 5, JUBEL, KF)
    else:
        bild.figur(KX, 5, KIND, KF, spiegeln=not um)


bilder = szene("kammer", [],
    [eff("frage", 70, 22, KX, 0), eff("ausruf", 166, 12, KX + 1, 0), eff("herz", 214, 24, KX + 1, 0)],
    ende=240, hinten=hinten, extra=extra)
