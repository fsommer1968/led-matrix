"""Die Maus schießt den gestreiften Ball aufs Tor, doch der Kater hält jedes Mal, da rollt der Ball beim dritten Schuss langsam aus, streckt vier Beine und eine lange Nase heraus und ist ein Gürteltier. Es spaziert gemütlich an dem verdutzten Kater vorbei, kugelt sich hinter der Linie wieder zusammen, und das Tor zählt."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus, wurf
from _raffen import gerafft
from _stell import platzer
from _truhe import katersitzt

NAME = "guertelball"
TITEL = "Der Ball spaziert ins Tor"
MODELL = "Opus 5.6"

HIMMEL = (36, 76, 166)
HELL, DUNKEL_, HAUT = (240, 170, 120), (170, 92, 80), (255, 210, 180)
TIER = ["....hdhdh....", "..hdhdhdhd.p.", ".hdhdhdhdhfff.", ".hdhdhdhdhfkff", "hdhdhdhdhdffff", "f.ff...ff....."]
TF = {"h": HELL, "d": DUNKEL_, "f": HAUT, "p": (255, 130, 150), "k": (24, 16, 44)}
MX, KX, TOR = 7, 44, 51                                 # Maus, Kater, vorderer Pfosten
SCHUSS1, HAELT1, SCHUSS2, HAELT2, SCHUSS3, STOPPT, ROLLT_AUF, GEHT, DRIN, ENDE = 14, 32, 54, 72, 96, 122, 132, 144, 190, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x in range(TOR + 2, 63, 3):                 # das Netz
            b.rechteck(x, 4, 1, 10, (96, 130, 206))
        for y in (6, 9, 12):
            b.rechteck(TOR + 1, y, 12, 1, (96, 130, 206))
        b.rechteck(TOR, 3, 13, 1, (255, 255, 255))
        b.rechteck(TOR, 3, 1, 11, (255, 255, 255))
        b.rechteck(63, 3, 1, 11, (255, 255, 255))


def ball(b, x, y, w):
    """Gestreifte Kugel, 7 breit; Mitte bei (x, y), um w gedreht."""
    for yy in range(round(y) - 3, round(y) + 4):
        for xx in range(round(x) - 3, round(x) + 4):
            u, v = xx - round(x), yy - round(y)
            if math.hypot(u, v) <= 3.3:
                q = u * math.cos(w) + v * math.sin(w)
                b.setze(xx, yy, DUNKEL_ if int(q + 30.5) % 2 else HELL)


def extra(bild, f, leer):
    jubel = f >= DRIN + 6
    # die Maus nimmt Anlauf und schießt
    x = MX
    for t in (SCHUSS1, SCHUSS2, SCHUSS3):
        x += 2 * weich(f, t - 5, t) - 2 * weich(f, t + 4, t + 14)
    maus(bild, x, 13 - (huepft(f, 3, 9) if jubel else 0), f, schal=(255, 90, 90))
    # der Kater im Tor
    kx, ky, augen = KX, 13, "auf"
    if HAELT1 - 4 <= f < HAELT1 + 8 or HAELT2 - 5 <= f < HAELT2 + 7:
        ky -= round((2 if f < SCHUSS2 else 2) * math.sin(((f - HAELT1 + 4) if f < SCHUSS2 else (f - HAELT2 + 5)) / 12 * math.pi))
    if ROLLT_AUF <= f < DRIN + 20:
        augen = "weit"
    katersitzt(bild, kx, ky, f, augen=augen, nickt=0)
    # der Ball
    if f < SCHUSS1:
        ball(bild, 15, 10, 0)
    elif f < SCHUSS3:
        for t, h, hoch in ((SCHUSS1, HAELT1, 2), (SCHUSS2, HAELT2, 3)):
            if t <= f < h:
                p = (f - t) / (h - t)
                bx, by = wurf(p, 15, 10, 37, 9 if hoch < 3 else 7, hoch)
                ball(bild, bx, max(4, by), p * 5)
            elif h <= f < h + 20:                       # abgewehrt, er rollt zurück
                p = (f - h) / 20
                bx, by = wurf(min(1, p * 2), 37, 9 if hoch < 3 else 7, 27, 10, 1) if p < 0.5 else (27 - 12 * (p - 0.5) * 2, 10)
                ball(bild, bx, by, 5 - p * 6)
                if f < h + 6:
                    bild.rechteck(39, round(by) - 1, 3, 3, (255, 140, 40))
            elif h + 20 <= f < (SCHUSS2 if t == SCHUSS1 else SCHUSS3):
                ball(bild, 15, 10, 0)
    elif f < STOPPT + 6:
        p = weich(f, SCHUSS3 - 14, STOPPT) * 2 - 1
        ball(bild, 15 + 13 * max(0, p), 10, max(0, p) * 4)
    elif f < ROLLT_AUF + 4:                             # er ruckelt, etwas regt sich darin
        ball(bild, 28 + (f // 2) % 2, 10, 4)
    elif f < DRIN:
        p = weich(f, GEHT - 8, DRIN - 2)
        bx = 28 + 27 * p
        z = list(TIER)
        if (f // 4) % 2 and f > GEHT:
            z[-1] = ".ff...ff......"
        if (f // 11) % 4 == 1:
            z[3] = z[3].replace("k", "f")
        mal(bild, bx, 13, z, TF)
    else:                                               # drin: wieder eine Kugel
        ball(bild, 57, 10 - (huepft(f, 2, 8) if f < DRIN + 16 else 0), (f - DRIN) * 0.3 if f < DRIN + 16 else 0)
        if DRIN + 26 < f and (f // 16) % 2:             # und lugt vergnügt heraus
            bild.rechteck(53, 9, 2, 2, HAUT)
            bild.setze(54, 9, TF["k"])
    for k, t in enumerate((DRIN + 4, DRIN + 14)):
        platzer(bild, f, t, (22, 32)[k], (4, 6)[k], ((255, 220, 70), (255, 110, 160))[k], r=4, dauer=14)
    if STOPPT + 6 <= f < GEHT:
        frage(bild, 36, 0)
    if GEHT + 14 <= f < DRIN:
        ausruf(bild, 36, 0)
    if f > DRIN + 30:
        herz(bild, 26, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
