"""Maus und Bär reden beide zugleich, in ihrer Blase ist ein Käse und in seiner ein Fisch. Die Blasen werden größer und größer und drücken gegeneinander, bis beide platzen, und es ist ganz still. Da haben beide auf einmal dasselbe in der Blase, zwei halbe Herzen, und die schieben sich zu einem zusammen."""
import math

from szene import szene
from _buehne import weich
from _figurinen import zittern
from _form import mal, oval
from _gestalten import huepft, maus
from _raffen import gerafft
from _requisiten import KAESEF
from _sammelsurium import baerchen
from _setzkasten import nacht
from _stell import platzer
from _truhe import gross

NAME = "sprechblasen"
TITEL = "Beide reden zugleich"
MODELL = "Opus 5.6"

WEISS, HERZ = (255, 255, 255), (255, 60, 110)
STERNE = ((3, 1), (17, 0), (47, 0), (61, 2))
REDET, DRUECKT, PLATZT, STILL, WIEDER, ZUEINANDER, GANZ, NAH, ENDE = 14, 62, 104, 114, 142, 160, 178, 186, 254
KAESE = ["...yyy", ".yyyoy", "yyyyyy", "yoyyyy", "yyyyoy"]
FISCH = ["...bbb....", ".bbbbbb.bb", "bkbbbbbbb.", "bbbbbbbbb.", ".bbbbbb.bb", "...bbb...."]
FF = {"b": (50, 130, 240), "k": (255, 255, 255)}
HAELFTE = [".rr", "rrr", "rrr", ".rr", "..r"]           # linke Hälfte, rechts die Bruchkante


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def blase(b, x, y, rx, ry, zeiger):
    """Sprechblase um (x, y) mit einem Zipfel hinunter zum Sprecher (zeiger = +1 rechts, -1 links)."""
    oval(b, x, y, rx, ry, WEISS)
    for k in range(3):
        b.setze(x + zeiger * (rx - 2 + k * 0.7), y + ry * 0.6 + k, WEISS)
        b.setze(x + zeiger * (rx - 3 + k * 0.7), y + ry * 0.6 + k, WEISS)


def extra(bild, f, leer):
    froh = f >= GANZ + 4
    redet = REDET <= f < PLATZT
    # Maus links, Bär rechts; am Ende gehen sie aufeinander zu
    nah = weich(f, NAH, NAH + 20)
    mx, bx = 4 + 21 * nah, 59 - 21 * nah
    maus(bild, mx, 13 - (huepft(f, 1, 5) if redet else huepft(f, 1, 10) if froh else 0), f, schal=(90, 200, 255), zu_=froh and (f // 10) % 2 == 0)
    baerchen(bild, bx, 13 - (huepft(f + 3, 1, 5) if redet else huepft(f + 5, 1, 10) if froh else 0), f, froh=froh, staunt=redet and (f // 5) % 2 == 0, geht=NAH < f < NAH + 20)
    # die Blasen wachsen und drücken
    if redet:
        for n in (0, 1):
            g = weich(f, REDET + 8 * n, DRUECKT)
            if g <= 0:
                continue
            t = min(1, max(0, (f - DRUECKT) / (PLATZT - DRUECKT)))
            schub = round(1.4 * math.sin(f / 5)) * (t > 0)  # mal gewinnt sie, mal er
            rx, ry = 3 + 7 * g, 2 + 4 * g
            mitte = 31.5 + schub
            s = -1 if n == 0 else 1
            x = mitte + s * (rx + 1.2) if g > 0.95 else 31.5 + s * 11
            zitt = zittern(f) if t > 0.6 else 0
            y = 6 + (zitt if n else -zitt) * 0.6
            blase(bild, x, y, rx, ry, s)
            p = 0.6 + 0.9 * g
            if g < 0.3:
                continue
            if n == 0:
                gross(bild, x + 0.5, y + 2.6 * p, KAESE, KAESEF, p)
            else:
                gross(bild, x + 0.5, y + 2.8 * p * 0.85, FISCH, FF, p * 0.85)
    for n, (x, c) in enumerate(((21, (255, 255, 255)), (42, (255, 255, 255)))):
        platzer(bild, f, PLATZT, x, 6, c, 10, 12)
        platzer(bild, f, PLATZT + 1, x, 6, ((255, 215, 60), (90, 170, 255))[n], 6, 12)
    # Stille: drei Punkte in der Mitte
    if STILL + 4 <= f < WIEDER - 4:
        for k in range(3):
            if f >= STILL + 4 + 5 * k:
                bild.rechteck(28 + 3 * k, 7, 2, 2, (150, 168, 226))
    # zwei halbe Herzen finden zusammen
    if WIEDER <= f < GANZ:
        g = weich(f, WIEDER, WIEDER + 10)
        q = weich(f, ZUEINANDER, GANZ)
        for n, s in enumerate((-1, 1)):
            x = 31.5 + s * (13 - 10 * q)
            if q < 0.7:
                blase(bild, x, 6, 2 + 4 * g, 1.5 + 3 * g, s)
            if g > 0.8:
                x0 = round(x - 1) - (1 if n == 0 else 0) if q < 0.7 else (29 if n == 0 else 32) + round(s * 5 * (1 - q))
                bild.figur(x0, 4, HAELFTE, {"r": HERZ}, spiegeln=n == 1)
    elif f >= GANZ:
        d = (f // 8) % 2                                # das ganze Herz pocht
        z = [".rr..rr.", "rrrrrrrr", "rrrrrrrr", ".rrrrrr.", "..rrrr..", "...rr..."] if d else [".rr.rr.", "rrrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."]
        mal(bild, 32, 6, z, {"r": HERZ})


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
