"""Am großen Christbaum leuchten lauter bunte Lampen, und die Maus drückt auf den Schalter und macht sie aus. Alle gehen aus, nur zwei grüne leuchten einfach weiter. Sie drückt noch einmal, an und aus, und wieder bleiben die zwei an, da blinzeln sie, denn es sind die Augen vom großen Kater, der im Baum sitzt."""
from szene import szene
from _beiwerk import ausruf, frage
from _form import oval
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import DUNKEL, grosskater
from _setzkasten import herzchen
from _stell import zimmer
from _zettelkasten import gedimmt

NAME = "zwei_bleiben_an"
TITEL = "Zwei Lichter gehen nicht aus"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (96, 52, 128), (206, 128, 76), (134, 80, 60)
TANNE, TANNE_H = (0, 128, 62), (36, 176, 92)
GRUEN = (190, 255, 150)
CX = 21                                                 # Mitte des Katers im Baum
LAMPEN = ((3, 3, (255, 80, 90)), (CX, 2, (255, 170, 50)), (3, 11, (90, 170, 255)), (CX, 11, (255, 226, 80)), (37, 11, (255, 120, 220)))
AUS1, AN, AUS2, BLINZELT, SCHAUT, HELL, ENDE = 48, 92, 122, 146, 158, 184, 262


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def baum(b, dunkel=False):
    """Der große Christbaum ganz aus der Nähe: Zweige in Stufen, die nach rechts abfallen; dunkel = nur ein Schatten."""
    if dunkel:
        for k in range(4):
            b.rechteck(0, 4 * k - 2, 26 + 5 * k, 4, TANNE)
        return
    for y in range(14):
        rand = (25, 27, 29, 26, 29, 32, 35, 30, 33, 37, 41, 36, 40, 44)[y]
        b.rechteck(0, y, rand, 1, TANNE)
        b.rechteck(rand - 2, y, 3, 1, TANNE_H)


def lampe(b, x, y, c, an):
    oval(b, x, y, 2.4, 2.2, c if an else tuple(v // 3 + 14 for v in c))
    if an:
        b.setze(x - 1, y - 1, (255, 255, 255))


def extra(bild, f, leer):
    an = f < AUS1 or AN <= f < AUS2 or f >= HELL
    baum(bild, not an)
    for x, y, c in LAMPEN:
        if an and (f < HELL or x != CX):
            lampe(bild, x, y, c, an)
    # der Knopf am Boden mit Kabel
    bild.rechteck(41, 13, 6, 1, (60, 40, 80))
    gedrueckt = any(t - 2 <= f < t + 10 for t in (AUS1, AN, AUS2, HELL))
    bild.rechteck(46, 12, 7, 2, (226, 230, 250))
    bild.rechteck(47, 11 if not gedrueckt else 12, 5, 1, (255, 70, 90))
    # die Maus hüpft auf den Knopf
    x = wegpunkt(f, ((0, 69), (26, 59), (AUS1 - 12, 59), (AUS1 - 2, 49), (AUS1 + 10, 49), (AUS1 + 22, 59), (AN - 12, 59), (AN - 2, 49),
                     (AUS2 + 10, 49), (AUS2 + 20, 59), (HELL - 12, 59), (HELL - 2, 49), (HELL + 10, 49), (HELL + 20, 57)))
    y = 13
    for t in (AUS1, AN, AUS2, HELL):
        if t - 12 <= f < t - 2:
            q = (f - t + 12) / 10
            y = 13 - (2 * q if t != AUS2 else 0) - 12 * q * (1 - q)
        elif t - 2 <= f < t + 10:
            y = 11
    if AN + 10 <= f < AUS2 - 12:
        y = 11
    if f >= HELL + 24:
        y = 13 - huepft(f, 2, 9)
    if any(t + 10 <= f < t + 16 for t in (AUS1, AUS2, HELL)):
        y = 12
    maus(bild, x, y, f, links=True, schal=(90, 210, 255))
    if not an:
        gedimmt(bild, 0.75, (12, 8, 36))
    elif f < HELL:
        for s in (-1, 1):
            lampe(bild, CX + 6 * s, 7, GRUEN, True)
    if AUS1 <= f < AN or AUS2 <= f < HELL:              # im Dunkeln leuchten nur noch die beiden
        zu_ = f >= BLINZELT and (BLINZELT <= f < BLINZELT + 4 or BLINZELT + 8 <= f < BLINZELT + 11)
        for s in (-1, 1):
            ex = CX + 6 * s
            if zu_:
                bild.rechteck(ex - 2, 7, 5, 1, GRUEN)
            else:
                oval(bild, ex, 7, 2.4, 2.2, GRUEN)
                if f < BLINZELT:
                    bild.setze(ex - 1, 6, (255, 255, 255))
                elif f >= SCHAUT:
                    bild.rechteck(ex + 1, 6, 2, 3, DUNKEL)
        bild.setze(round(x) - 2, round(y) - 2, (255, 255, 255))
    if f >= HELL:
        froh = f >= HELL + 24
        grosskater(bild, CX, 8, augen="froh" if froh and (f // 14) % 3 == 1 else "auf", mund="lacht" if f >= HELL + 10 else "zu", blick=1)
        for x0, y0 in ((9, 13), (33, 13)):  # ein paar Zweige liegen vor ihm
            for k in range(4):
                bild.setze(x0 + k - 1, y0 - (k in (1, 2)), TANNE_H if k in (0, 3) else TANNE)
        bild.rechteck(0, 14, 64, 1, BODEN)
        bild.rechteck(0, 15, 64, 1, BODEN_D)
    if AUS1 + 24 <= f < AN - 10:
        frage(bild, 58, 3)
    if SCHAUT <= f < SCHAUT + 18:
        ausruf(bild, 59, 3)
    if f >= HELL + 28:
        herzchen(bild, 54, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
