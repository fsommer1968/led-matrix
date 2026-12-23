"""Ein großer Stern ist in den Schnee gefallen, und dabei ist ihm eine Zacke abgebrochen. Die Maus probiert es mit einer Möhre und dann mit einem Tannenzweig, doch er schüttelt sich nur, da holt sie ihre Käseecke, und die passt genau, und er steigt strahlend wieder an den Himmel."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, weich
from _figurinen import bogen, stern, zittern
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _schmuckkasten import fuenfstern, gesichtstern
from _spielkiste import vieleck
from _stell import weg
from _truhe import Ausschnitt

NAME = "fuenfte_zacke"
TITEL = "Die fünfte Zacke"
MODELL = "Opus 5.6"

SX, SY, R = 27, 8, 7.4
GOLD, MATT = (255, 214, 60), (222, 170, 60)
MOEHRE, ZWEIG, KAESE = (255, 110, 30), (40, 190, 90), (255, 240, 110)
# (Maus bringt sie, setzt sie an, sie fliegt weg)
VERSUCHE = ((14, 40, 54, MOEHRE), (74, 100, 114, ZWEIG), (136, 164, 999, KAESE))
STEIGT, OBEN, ENDE = 182, 206, 254


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((5, 2), (14, 5), (46, 2), (60, 4)):
            b.setze(x, y, (150, 160, 210))


def spitze(b, x, y, farbe, r=R, dreh=0.0):
    """Eine einzelne Zacke, so gedreht, wie sie an den Stern gehört; (x, y) ist die Mitte des Sterns."""
    p = fuenfstern(x, y, r, dreh)
    vieleck(b, [p[1], p[2], p[3]], farbe)
    if farbe == MOEHRE:                                 # Rillen
        for q in (0.35, 0.62):
            b.setze(p[1][0] * (1 - q) + p[2][0] * q + 0.2, p[1][1] * (1 - q) + p[2][1] * q + 1, (200, 70, 20))
    elif farbe == ZWEIG:                                # Nadeln
        for dx, dy in ((4, -3), (6, -4), (4, 0), (6, -1)):
            b.setze(x + dx, y + dy, (130, 240, 130))
    elif farbe == KAESE:                                # Löcher
        b.setze(x + 0.62 * r, y - 0.2 * r, (226, 140, 40))


DINGE = {MOEHRE: (["..oooo.", "ooooogg", "..oooo."], {"o": MOEHRE, "g": (60, 200, 80)}),
         ZWEIG: (["..g..", ".ggg.", ".hgh.", "ggggg", "..s.."], {"g": ZWEIG, "h": (130, 240, 130), "s": (206, 128, 76)}),
         KAESE: (["....y", "..yyy", "yyyoy", "yyyyy"], {"y": KAESE, "o": (226, 140, 40)})}


def ding(b, x, y, c):
    """Möhre, Zweig oder Käseecke, wie die Maus sie trägt; Mitte bei x, unterste Zeile y."""
    mal(b, x, y, *DINGE[c])


def extra(bild, f, leer):
    p = weich(f, STEIGT, OBEN)
    x, y, r = SX - 2 * p, SY - 1.6 * p - 4 * math.sin(math.pi * p) * 0.3, R - 1.1 * p
    x, y = round(x), round(y)
    ruck = 0
    augen, mund = "auf", "bang"
    farbe = MATT
    dran = None
    for t, setzt, weg_, c in VERSUCHE:
        if setzt <= f < weg_:
            dran = c
            if c != KAESE:
                if f >= setzt + 6:
                    augen, mund = "fest", "bang"
                    ruck = zittern(f) if f >= setzt + 8 else 0
                else:
                    mund = "o"
    if dran == KAESE:
        augen, mund, farbe = "froh" if f < STEIGT + 4 or (f // 16) % 3 == 0 else "auf", "froh", GOLD
    if dran != KAESE:                                   # ein Pflaster ist nicht genug: hier fehlt etwas
        gesichtstern(bild, x + ruck, y, r, f, augen, mund, farbe, ohne=1)
    else:
        gesichtstern(bild, x, y, r, f, augen, mund, farbe, ohne=1)
    if dran:
        spitze(bild, x + ruck, y, dran, r)
    if f < 14 or VERSUCHE[0][2] + 4 <= f < VERSUCHE[1][0] + 4 or VERSUCHE[1][2] + 4 <= f < VERSUCHE[2][0] + 4:
        u = f % 16                                      # eine Träne
        if u < 11:
            bild.setze(x + 3, y + 1 + u // 3, (140, 210, 255))
    # abgeschüttelte Zacken fliegen im Bogen in den Schnee
    for t, setzt, weg_, c in VERSUCHE[:2]:
        u = f - weg_
        if 0 <= u < 12:
            ding(bild, *bogen(u / 12, 35, 7, 38, 13, 1.5), c)
        elif 12 <= u:
            tief = 8 * weich(u, 16, 30)                 # und versinken langsam im Schnee
            if tief < 6:
                ding(Ausschnitt(bild, 0, 0, 63, 13), 38, 13 + tief, c)
    # die Maus holt immer wieder etwas Neues
    wege = [(0, 49)]
    for t, setzt, weg_, c in VERSUCHE:
        wege += [(t - 8, 49), (t, 68), (t + 4, 68), (setzt - 8, 47), (setzt + 2, 47), (setzt + 10, 49)]
    mx, laeuft, links = weg(f, wege)
    if f >= VERSUCHE[2][1] + 10:
        mx, laeuft, links = 49, False, True
    traegt = None
    for t, setzt, weg_, c in VERSUCHE:
        if t + 4 <= f < setzt - 6:
            traegt = c
        elif setzt - 6 <= f < setzt:                    # sie wirft es ihm zu
            ding(bild, *bogen((f - setzt + 6) / 6, 41, 12, 34, 7, 2), c)
    froh = f >= OBEN - 6
    maus(bild, mx, 13 - (huepft(f, 2, 12) if froh else (f // 3) % 2 if laeuft else 0), f, links=links or not laeuft or bool(traegt))
    if traegt:
        ding(bild, mx - 6.5, 12, traegt)
    if f >= OBEN:                                       # Funkeln und Herz
        for k, (a, q) in enumerate(((12, 4), (19, 10), (57, 3), (42, 2))):
            if (f // 7 + k) % 3 == 0:
                stern(bild, a, q, (255, 240, 170), gross=False)
        herz(bild, 49, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
