"""Der Wichtel fegt das Konfetti zusammen, da packt ihn die Musik, er setzt die Sonnenbrille auf und spielt auf dem Besen Gitarre, er springt und wirbelt. Als er die Brille abnimmt, stehen lauter Mäuse vor ihm, schwenken ihre Lichter und jubeln, und er wird rot."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz, note
from _buehne import huepft, weich
from _figurinen import WICHTELF
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "besengitarre"
TITEL = "Gitarre auf dem Besen"
MODELL = "Opus 5.6"

WAND, LICHT = (44, 30, 92), (112, 78, 160)
WICHTEL = ["...r...", "..rrr..", ".rrrrr.", ".hkhkh.", ".hhhhh.", ".wwwww.", "ggwwwgg", "hgggggh", ".gyyyg.", ".d...d."]
BRETT = ["...r...", "..rrr..", ".rrrrr.", ".kkkkk.", ".hhhhh.", ".wmmmw.", "ggwwwgg", ".gggggh", ".gyyyg.", "d.....d"]
WF = {**WICHTELF, "y": (255, 210, 70), "m": (190, 50, 70), "k": (16, 12, 40)}
STIEL, BORSTE, BORSTE_D = (226, 150, 80), (255, 220, 90), (220, 160, 50)
BUNT = ((255, 80, 100), (255, 215, 60), (100, 220, 120), (110, 180, 255), (240, 120, 240))
CX = 31                                                 # hier steht er
FEGT, HOERT, BRILLE, SPIELT, SPRINGT, WIRBELT, MAEUSE, NIMMT, ROT, ENDE = 8, 50, 64, 74, 100, 128, 112, 168, 178, 254
PLATZ = (5, 12, 19, 45, 52, 59)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    p = weich(f, BRILLE + 4, SPIELT + 6)
    if p:                                               # der Scheinwerfer geht an
        c = mischen(WAND, LICHT, p)
        for y in range(14):
            h = 4 + y // 2
            bild.rechteck(CX - h, y, 2 * h + 1, 1, c)
        bild.rechteck(CX - 9, 14, 19, 1, mischen((120, 60, 14), (255, 210, 120), p))


def konfetti(b, f):
    """Bunte Schnipsel am Boden, die er vor sich herfegt."""
    schieb = 14 * weich(f, FEGT, HOERT)
    for k in range(9):
        x = max(CX - 26 + 4 * k, 8 + schieb + (k * 5) % 9)
        b.setze(x, 13 - (k % 3 == 0 and schieb > 9), BUNT[k % 5])


def besen(b, x0, y0, x1, y1):
    """Stiel von (x0, y0) nach (x1, y1), dort die Borsten."""
    b.linie(round(x0), round(y0), round(x1), round(y1), STIEL)
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy) or 1
    for k in range(4):
        for q in range(-1 - k // 2, 2 + k // 2):
            b.setze(x1 + dx / n * k - dy / n * q, y1 + dy / n * k + dx / n * q, BORSTE if q % 2 == 0 else BORSTE_D)


def extra(bild, f, leer):
    if f < BRILLE + 12:
        konfetti(bild, f)
    spielt = SPIELT <= f < NIMMT
    x, y = CX, 13
    # der Wichtel
    if f < HOERT:                                       # er fegt
        x = CX - 16 + 16 * weich(f, FEGT, HOERT)
        w = math.sin(f * 0.35)
        z = list(WICHTEL)
        if zu(f, 40, 20):
            z[3] = ".hhhhh."
        mal(bild, x - 4 + 0.5, y, z, WF)
        besen(bild, x - 2, 5, x + 2 + 2 * w, 10)
    elif f < SPIELT:                                    # Musik! der Fuß wippt, die Brille kommt
        z = list(WICHTEL)
        if f >= BRILLE:
            z[3] = ".kkkkk."
        if (f // 5) % 2:
            z[9] = ".d..d.."
        mal(bild, x - 4 * (1 - weich(f, HOERT, BRILLE)) + 0.5, y - ((f // 5) % 2), z, WF)
        if f < BRILLE + 4:
            besen(bild, x + 1, 4, x + 4, 10)
        else:
            gitarre(bild, x, y - ((f // 5) % 2), 0)
        for k, c in enumerate(BUNT[:3]):
            note(bild, f + 7 * k, (12, 44, 53)[k], (3, 2, 5)[k], c, 10)
    elif spielt:
        z = list(BRETT)
        t = (f // 4) % 2
        kippt = 0
        if SPRINGT <= f < WIRBELT:                      # hohe Sprünge
            y = 13 - round(3 * abs(math.sin((f - SPRINGT) * math.pi / 14)))
            if y < 12:
                z[9] = "d.....d" if t else ".d...d."
        elif f >= WIRBELT and f < NIMMT - 8:            # er rutscht hin und her und lehnt sich zurück
            x = CX + round(3 * math.sin((f - WIRBELT) * 0.2))
            kippt = 1
            z[8] = "dd.yydd"
            z = z[:9]
        else:
            y = 13 - t
        if t:
            z[7] = "hggggg."
        if kippt:                                       # Kopf weit nach hinten
            for k, zeile in enumerate(z):
                mal(bild, x + 0.5 - (2 if k < 3 else 1 if k < 5 else 0), y - len(z) + 1 + k, [zeile], WF)
        else:
            mal(bild, x + 0.5, y, z, WF)
        gitarre(bild, x, y + (1 if kippt else 0), t)
        for k, c in enumerate(BUNT):
            u = (f + 9 * k) % 45
            if u < 30:
                s = 1 if k % 2 else -1
                nx, ny = CX + s * (10 + u * 0.5), 6 - u // 6
                bild.rechteck(round(nx) + 1, ny, 1, 4, c)
                bild.setze(nx + 2, ny, c)
                bild.setze(nx, ny + 3, c)
    else:                                               # Brille ab – und da stehen sie alle
        rot = weich(f, ROT, ROT + 10)
        z = list(WICHTEL)
        froh = f >= ROT + 20
        if f < NIMMT + 5:
            z[3] = ".kkkkk."
        elif zu(f, 30, 8) or froh and (f // 9) % 2:
            z[3] = ".hhhhh."
        verbeugt = froh and (f // 14) % 2
        farben = {**WF, "h": mischen(WF["h"], (255, 96, 90), rot)}
        if verbeugt:
            z = z[:5] + z[6:]
        mal(bild, x + 0.5, y, z, farben)
        besen(bild, x + 6, 3, x + 6, 10)
        if NIMMT + 5 <= f < NIMMT + 22:
            ausruf(bild, x - 6, 2)
    # die Mäuse schleichen sich heran und schwenken ihre Lichter
    if f >= MAEUSE:
        for n, mx in enumerate(PLATZ):
            links = n >= 3
            weg = (1 - weich(f, MAEUSE + 5 * (n % 3), MAEUSE + 26 + 5 * (n % 3))) * 26
            xx = mx + (weg if links else -weg)
            jubelt = f >= NIMMT
            yy = 13 - (huepft(f + 4 * n, 3 if jubelt else 1, 8))
            maus(bild, xx, yy, f, links=links, versatz=7 * n, zu_=jubelt and (f // 9 + n) % 2 == 1)
            s = -1 if links else 1
            w = round(1.4 * math.sin(f * 0.25))
            bild.linie(round(xx) - s, yy - 4, round(xx) - s + w, yy - 7, BUNT[n % 5])
            bild.setze(round(xx) - s + w, yy - 8, (255, 255, 230))
    if f >= ROT + 14:
        herz(bild, CX - 7, 1 + (f // 10) % 2)


def gitarre(b, x, y, t):
    """Der Besen quer vor dem Bauch, die Borsten sind der Klangkörper."""
    besen(b, x + 8, y - 7 - t, x - 2, y - 3)
    b.rechteck(x + (1 if t else -1), y - 3 - (1 if t else 0), 2, 1, WF["h"])
    b.rechteck(x + 5, y - 6, 2, 1, WF["h"])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 222)
