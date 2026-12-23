"""Auf dem Festtisch liegt eine lange Reihe Plätzchen neben einem großen runden Käse, und die Maus schneidet sich ein Stück heraus. Jetzt hat der Käse ein Maul und ein Auge, er rollt los und schnappt sich ein Plätzchen nach dem anderen, bis die Maus ihm schnell das Stück wieder in den Mund steckt."""
import math

from szene import szene
from _beiwerk import herz, tropfen
from _buehne import weich
from _figurinen import zittern
from _gestalten import huepft, maus
from _raffen import gerafft
from _truhe import Ausschnitt
from _wunderkiste import keks

NAME = "kaese_mit_hunger"
TITEL = "Der Käse bekommt Hunger"
MODELL = "Opus 5.6"

WAND = (44, 60, 140)
GELB, LOCH = (255, 214, 60), (226, 140, 40)
KX, KY, R = 6, 4, 4.3                                   # Käse auf dem Tisch
KEKSE = tuple(range(24, 49, 6))                         # fünf Plätzchen
ZIEHT, ZU_BODEN, UNTEN, WACH, ROLLT, DA, STOPFT, ENDE = 24, 40, 52, 58, 84, 172, 186, 254
STOPP = 47


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)
        b.rechteck(0, 9, 64, 1, (255, 250, 250))        # Tischtuch
        b.rechteck(0, 10, 64, 1, (235, 60, 80))
        for x in range(0, 64, 4):
            b.setze(x + 1, 10, (255, 250, 250))
        b.rechteck(0, 15, 64, 1, (206, 128, 76))


def kaese(b, x, maul, auge, dreh=0.0):
    """Runder Käse; maul = halber Öffnungswinkel (0 = ganz)."""
    for py in range(KY - 5, KY + 6):
        for px in range(round(x) - 6, round(x) + 7):
            dx, dy = px - round(x), py - KY
            if math.hypot(dx, dy) <= R + 0.2:
                if maul > 0.05 and dx >= 0 and abs(math.atan2(dy, dx + 0.01)) < maul and dx > 0:
                    continue
                b.setze(px, py, GELB)
    for w, q in ((2.4, 2.8), (3.7, 2.6), (1.7, 3.0)):
        b.setze(round(x) + q * math.cos(w + dreh), KY + q * math.sin(w + dreh), LOCH)
    if auge:
        if auge == "zu":
            b.rechteck(round(x) - 1, KY - 2, 2, 1, (60, 30, 50))
        else:
            b.setze(round(x), KY - 3, (255, 255, 255))
            b.setze(round(x), KY - 2, (30, 16, 40))


def ecke(b, x, y, links=False):
    """Käseecke, Spitze nach links (gespiegelt nach rechts), 5 breit und 5 hoch."""
    z = ["....y", "..yyy", "yyyoy", "..yyy", "....y"]
    b.figur(round(x) - 2, round(y) - 2, z, {"y": GELB, "o": LOCH}, spiegeln=links)


def kaeseort(f):
    return KX + (STOPP - KX) * min(1, max(0, (f - ROLLT) / (DA - ROLLT)))


def extra(bild, f, leer):
    x = kaeseort(f)
    voll = f >= STOPFT + 6
    # Maul: geht im Takt auf und zu
    if f < ZIEHT:
        maul = 0
    elif voll:
        maul = 0
    elif ROLLT <= f < DA:
        maul = 0.12 + 0.62 * abs(math.cos((f - ROLLT) * math.pi / 14))
    else:
        maul = 0.66
    auge = None if f < WACH else "zu" if WACH <= f < WACH + 4 or WACH + 10 <= f < WACH + 13 or voll and (f // 12) % 2 else "auf"
    ruck = zittern(f) if WACH + 6 <= f < WACH + 16 else 0
    for kx in KEKSE:                                    # was im Maul ist, verschwindet nach und nach
        if kx + 2 > x + 1 and f < DA:
            keks(bild if f < ROLLT else Ausschnitt(bild, round(x) + 1, 0, 63, 15), kx, 6)
        elif f < DA and kx + 2 > x - 3:                 # Krümel
            for q in range(3):
                bild.setze(round(x) + 5 + q, 7 - (q * 5 + f) % 4, (255, 214, 150))
    kaese(bild, x + ruck, maul, auge)
    # die Maus: schneidet, springt vom Tisch, läuft darunter durch und klettert drüben wieder hinauf
    if f < ZIEHT:
        mx, my, links = 16 + (f > 4), 8, True
    elif f < ZU_BODEN:
        mx, my, links = 17 + weich(f, ZIEHT, ZIEHT + 6), 8, True
    elif f < UNTEN:
        p = (f - ZU_BODEN) / (UNTEN - ZU_BODEN)
        mx, my, links = 18, 8 + 6 * p, True
    elif f < 118:
        mx, my, links = 18 + 39 * (f - UNTEN) / (118 - UNTEN), 14 - (f // 3) % 2, False
    elif f < 128:
        mx, my, links = 57 + 3 * (f - 118) / 10, 14 - 6 * (f - 118) / 10, True
    else:
        mx, my, links = 60, 8, True
    froh = f >= STOPFT + 18
    angst = 150 <= f < DA + 4
    stopf = weich(f, STOPFT - 8, STOPFT)
    if f < STOPFT + 6:
        vor = -5 * stopf
    else:
        vor = -5 * (1 - weich(f, STOPFT + 6, STOPFT + 16))
    maus(bild, mx + (zittern(f) if angst else 0) + vor, my - (huepft(f, 1, 10) if froh else 0), f, links=links)
    # das Stück Käse
    if f < ZIEHT:
        pass
    elif f < STOPFT - 8:
        if f < ZU_BODEN:
            ex, ey = KX + 3 + 3 * weich(f, ZIEHT, ZIEHT + 10), 4 + 1 * weich(f, ZIEHT, ZU_BODEN)
        elif links:
            ex, ey = mx - 6, my - 2.6
        else:
            ex, ey = mx + 6, my - 2.4
        ecke(bild, ex, ey, links=not links)
    elif f < STOPFT + 6:
        ecke(bild, 54 - 2 * stopf - 3 * weich(f, STOPFT, STOPFT + 5), 5 - stopf)
    if 146 <= f < DA + 6:                               # Angstschweiß
        tropfen(bild, f, 61, 2)
    if f >= STOPFT + 20:
        herz(bild, STOPP + 7, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
