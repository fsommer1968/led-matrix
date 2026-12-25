"""Die Maus steht ganz allein im Schnee, und neben ihr erscheint eine goldene 3 und dann eine 2 und dann eine 1. Die Null wächst und wird ein großes Tor, und darin geht ein Licht an. Sie hüpft mitten hindurch, und auf der anderen Seite stehen alle ihre Freunde mit Hütchen, und es regnet Konfetti."""
import math

from basis import Bild
from szene import szene
from _form import anteil, mal
from _fundgrube import kueken
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft, maus
from _kramkiste import lichterreihe, winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _raritaeten import ring
from _setzkasten import pingu
from _spielkiste import haeschen
from _stoeberkiste import EINS, NULL
from _wunderbeutel import BUNT, konfettiregen
from _wunderkammer import schaubaer

NAME = "durch_die_null_hindurch"
TITEL = "Durch die Null ins neue Jahr"
MODELL = "Opus 5.6"

FEST = (44, 30, 116)
GOLD = (255, 214, 60)
ZX = 38                                                 # Mitte der Zahlen
D3, D2, D1, D0, TOR, GEHT, SPRUNG, DURCH, FROH, ENDE = 14, 46, 78, 110, 142, 156, 172, 182, 214, 300


def huetchen(b, x, y):
    """Spitzes Partyhütchen, 3 breit und 3 hoch, unterste Zeile y."""
    mal(b, x, y, [".p.", ".y.", "ppp"], {"p": (255, 80, 160), "y": (255, 225, 90)})


def fest(f):
    """Was hinter der Null liegt: alle Freunde unter der bunten Lichterkette."""
    b, leer = Bild(), Bild()
    winternacht(b, leer, (), FEST)
    lichterreihe(b, f)
    u = f - DURCH
    froh = f >= FROH
    h = [huepft(f + 4 * k, 1, 9) if froh else 0 for k in range(4)]
    schaubaer(b, 7, 13 - h[0], f, blick=1 if not froh else 0, froh=froh)
    huetchen(b, 7.5, 6 - h[0])
    haeschen(b, 18, 13 - h[1], f, froh=froh)
    huetchen(b, 18.5, 6 - h[1])
    pingu(b, 46, 13 - h[2], f, links=True, froh=froh)
    huetchen(b, 45.5, 5 - h[2])
    kueken(b, 57, 13 - h[3], f, links=True)
    huetchen(b, 57.5, 9 - h[3])
    konfettiregen(b, f - FROH, 34, 0, 64, 13, ((3, 23, 3, 15), (41, 61, 2, 15), (28, 37, 7, 15), (0, 63, 0, 1)))
    if u >= 4:                                          # die Maus fliegt mitten hinein und landet zwischen ihnen
        p = min(1, (u - 4) / 20)
        maus(b, ZX + (32 - ZX) * p, 8 + 5 * p * p if p < 1 else 13 - (huepft(f, 2, 9) if froh else 0), f, schal=(255, 80, 110))
    return b


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (18, 4), (58, 2), (26, 1), (50, 5)))
    # 3, 2, 1, 0 erscheinen nacheinander
    for t, bis, z in ((D3, D2 - 4, DREI), (D2, D1 - 4, ZWEI), (D1, D0 - 4, EINS), (D0, TOR, NULL)):
        if t <= f < bis:
            u = f - t
            y = 12 - round(3 * abs(math.sin(u * math.pi / 8)) * max(0, 1 - u / 16))
            mal(bild, ZX + 0.5, y, z, {"y": GOLD})
    # dann wächst die Null zu einem Tor, und darin geht das Licht an
    if f >= TOR:
        q = anteil(f, TOR, TOR + 14)
        rx, ry, cy = 3 + 2.4 * q, 5 + 1.6 * q, 7.4 - 0.4 * q
        if f >= DURCH:                                  # wir fliegen hindurch
            g = anteil(f, DURCH, DURCH + 16) ** 1.8
            rx, ry = 5.4 + 40 * g, 6.6 + 46 * g
        if f >= DURCH + 16:
            bild.px = fest(f).px
        else:
            innen = fest(f) if f >= DURCH else None
            for y in range(16):
                for x in range(64):
                    if ((x - ZX) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                        if innen:
                            bild.px[y][x] = innen.px[y][x]
                        elif q >= 1 and y < 14:
                            bild.px[y][x] = FEST
            if q >= 1 and f < DURCH:                    # oben schimmern schon die bunten Lämpchen
                for k, dx in enumerate((-2, 0, 2)):
                    bild.setze(ZX + dx, 3, BUNT[(k + f // 8) % 4])
            ring(bild, ZX, cy, rx + 0.6, ry + 0.4, GOLD, 1.7 + (0.12 * (rx - 5.4) if f >= DURCH else 0))
    # die Maus zählt mit und springt hinein
    if f < DURCH + 2:
        hop = 0
        for t in (D3, D2, D1, D0):
            if t <= f < t + 14:
                hop = huepft(f - t, 2, 14)
        x, y = wegpunkt(f, ((GEHT, 9), (SPRUNG, 25))), 13 - hop
        if GEHT <= f < SPRUNG:
            y = 13 - (f // 4) % 2
        if f >= SPRUNG:
            p = (f - SPRUNG) / (DURCH + 2 - SPRUNG)
            x, y = 25 + (ZX - 25) * p, 13 - 4 * p - 1.5 * math.sin(math.pi * p)
        maus(bild, x, y, f, schal=(255, 80, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
