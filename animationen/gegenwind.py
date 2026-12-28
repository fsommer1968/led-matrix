"""Ein Kind will nach Hause, doch die dicke Wolke bläst ihm so kräftig entgegen, dass es keinen Schritt vorankommt. Als sie merkt, wie traurig es ist, schwebt sie auf die andere Seite und pustet von hinten, und das Kind fliegt nur so über den Schnee bis durch die eigene Haustür."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krabbelkiste import dach, hauswand
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, KIND, WEISS, tag, windstriche
from _setzkasten import herzchen
from _stell import zu
from _wunderkammer import pustewolke

NAME = "gegenwind"
TITEL = "Rückenwind"
MODELL = "Opus 5.6"

HIMMEL = (64, 116, 206)
FARBEN = {"w": WEISS, "m": (255, 200, 50), "h": HAUT, "k": DUNKEL, "s": (236, 40, 66), "j": (40, 160, 90), "p": (100, 70, 170), "b": (150, 84, 60), "g": (150, 90, 80)}
KOMMT, BLAEST, MUEDE, MERKT, WANDERT, DRUEBEN, PUSTET, DAHEIM, WINKT, ENDE = 6, 30, 82, 96, 106, 132, 140, 166, 176, 212
HX = 55


def wanderer(b, x, y, f, lehnt=0, geht=False, schal=0, traurig=False, froh=False, arme=False):
    """Das Kind; lehnt = so viele Spalten beugt es sich oben nach vorn (oder zurück), schal = Windrichtung, in der der Schal weht."""
    z = list(KIND)
    if zu(f, 54, 12) or traurig or froh and (f // 9) % 2:
        z[4], z[5] = ".hhhhhh..", ".hhghghh."
    if geht and (f // 3) % 2:
        z[10], z[11] = "...ppp...", "..bb.bb.."
    x, y = round(x), round(y)
    for r, zeile in enumerate(z):
        dx = round(lehnt * (1 - r / 11))
        for q, c in enumerate(zeile):
            if c != ".":
                b.setze(x - 4 + q + dx, y - 11 + r, FARBEN[c])
    if schal:                                           # langer roter Schal flattert im Wind
        sx = x + (4 if schal > 0 else -4) + round(lehnt * 0.4)
        for k in range(8):
            b.rechteck(sx + schal * k, y - 4 + round(1.2 * math.sin(k * 0.9 - f * 0.9)), 1, 2, FARBEN["s"])
    if arme:
        for d in (-5, 5):
            b.rechteck(x + d, y - 8, 1, 4, FARBEN["j"])
            b.setze(x + d, y - 9, HAUT)


def haus(b, offen, an):
    hauswand(b, HX, 13, 17, 8, an=an, offen=offen, fenster=(3, 3), wand=(226, 110, 90))
    dach(b, HX, 5, 19, 4, schornstein=5)


def extra(bild, f, leer):
    tag(bild, leer, HIMMEL)
    offen = PUSTET <= f
    haus(bild, offen, f >= DAHEIM - 6)
    haus(leer, False, False)
    # die Wolke: erst vor dem Haus, dann links hinter dem Kind
    if f < WANDERT:
        wx, wy = 37, 5
    else:
        wx = wegpunkt(f, ((WANDERT, 37), (DRUEBEN, 8)))
        wy = 5 - 1 * math.sin(math.pi * min(1, (f - WANDERT) / (DRUEBEN - WANDERT)))
    pustet1, pustet2 = BLAEST <= f < MUEDE, PUSTET <= f < DAHEIM + 4
    if f >= 4:
        pustewolke(bild, wx, wy, f, pustet=pustet1 or pustet2, augen="weit" if MERKT <= f < WANDERT else "auf", rechts=f >= DRUEBEN, froh=f >= DAHEIM + 4)
    if pustet1:                                         # Wind von rechts: das Kind stemmt sich dagegen
        windstriche(bild, f, 0, 28, (2, 5, 9, 12), rechts=False)
    if pustet2:                                         # Wind von links: ab nach Hause
        windstriche(bild, f, 17, 50, (3, 6, 9, 12), rechts=True)
    # das Kind
    if f < BLAEST:
        x = wegpunkt(f, ((KOMMT, -8), (BLAEST, 13)))
        wanderer(bild, x, 13, f, geht=True)
    elif f < MUEDE:                                     # es läuft und läuft und kommt nicht vom Fleck
        x = 13 + round(1.2 * math.sin(f * 0.13)) - (f - BLAEST) * 0.05
        wanderer(bild, x, 13, f, lehnt=3, geht=True, schal=-1)
    elif f < PUSTET:
        wanderer(bild, 11 if f < WANDERT + 6 else wegpunkt(f, ((WANDERT + 6, 11), (PUSTET - 6, 23))), 13, f, traurig=f < MERKT + 4, geht=WANDERT + 6 <= f < PUSTET - 6)
        if MUEDE + 4 <= f < MERKT + 2:                  # eine dicke Träne
            u = (f - MUEDE) % 8
            bild.rechteck(15, 8 + u // 2, 1, 2, (170, 226, 255))
    elif f < DAHEIM:
        p = (f - PUSTET) / (DAHEIM - PUSTET)
        x = 23 + (HX - 23) * p ** 1.3
        wanderer(bild, x, 13 - round(2 * abs(math.sin(p * 7))), f, lehnt=-2, geht=True, schal=1, arme=False, froh=True)
    else:                                               # in der offenen Tür steht es und winkt
        wanderer(bild, HX, 13, f, froh=True, arme=f >= WINKT and (f // 5) % 2)
        if f >= WINKT:
            herzchen(bild, 40, 1 + (f // 10) % 2)
    zeichen(bild, f, "ausruf", MERKT, 12, 48, 0, (255, 236, 90))


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
