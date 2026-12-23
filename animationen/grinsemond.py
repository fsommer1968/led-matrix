"""Der geringelte Kater sitzt auf der Mauer und grinst breit, da wird er vom Schwanz her durchsichtig, bis nur noch das Grinsen in der Luft hängt, es steigt höher und höher und bleibt am Himmel als Mondsichel stehen. Die Maus staunt hinauf, und um Mitternacht gehen darüber zwei grüne Augen auf und zwinkern ihr zu."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "grinsemond"
TITEL = "Das Grinsen am Himmel"
MODELL = "Opus 5.6"

NACHT, STEIN, STEIN_H, FUGE = (22, 26, 96), (120, 116, 160), (236, 242, 255), (86, 82, 128)
# Kater von vorn, rosa und lila geringelt, 13 breit und 11 hoch
KATER = ["l...........l", "ll.........ll", "lpl.lllll.lpl", "ppppppppppppp", "lggglllllgggl", "lgkglllllgkgl", "ppppppppppppp", "lwlllllllllwl", "lwwwwwwwwwwwl", ".pwwwwwwwwwp.", "..lllllllll.."]
KF = {"l": (150, 70, 220), "p": (255, 110, 200), "g": (120, 255, 110), "k": (18, 10, 40), "w": (255, 250, 215)}
SICHEL = (["w.........w", "wwwwwwwwwww", ".wwwwwwwww."], ["w.........w", "ww.......ww", ".wwwwwwwww.", "..wwwwwww.."],
          ["w.........w", "ww.......ww", ".www...www.", "..wwwwwww..", "....www...."])
KX, KU = 22, 11                                         # Mitte und unterste Zeile des Katers
SCHWINDET, NUR_GRINSEN, STEIGT, OBEN, STAUNT, KNALL, AUGEN, ENDE = 34, 78, 92, 134, 140, 166, 186, 254
ZX, ZY = 39, 3                                          # Platz am Himmel


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, NACHT)
        b.rechteck(0, 12, 64, 1, STEIN_H)
        b.rechteck(0, 13, 64, 3, STEIN)
        for x in range(4, 64, 12):
            b.rechteck(x, 13, 1, 1, FUGE)
            b.rechteck(x + 6, 15, 1, 1, FUGE)
        b.rechteck(0, 14, 64, 1, FUGE)
    if f >= KNALL:
        for n in range(6):
            strahlen(bild, f, KNALL + (0, 8, 22, 36, 48, 60)[n], (8, 22, 59, 10, 24, 6)[n], (5, 6, 3, 4, 5, 6)[n],
                     ((255, 250, 210), ((255, 215, 70), (255, 90, 150), (110, 200, 255))[n % 3]), 3 if n == 2 else 5, NACHT, 30)


def sichel(b, x, y, p):
    """Vom Grinsen zur liegenden Mondsichel in drei Stufen, Mitte x, oberste Zeile y; p von 0 bis 1."""
    c = tuple(round(v + (n - v) * p) for v, n in zip(KF["w"], (255, 232, 130)))
    mal(b, x + 0.5, y + len(SICHEL[min(2, int(p * 3))]) - 1, SICHEL[min(2, int(p * 3))], {"w": c})


def auge(b, x, y, offen=True):
    if offen:
        b.rechteck(x - 1, y, 3, 2, KF["g"])
        b.rechteck(x, y, 1, 2, KF["k"])
    else:
        b.rechteck(x - 1, y + 1, 3, 1, KF["g"])


def extra(bild, f, leer):
    # der Kater verschwindet von links her Spalte um Spalte
    if f < STEIGT:
        weg = -1 + 24 * weich(f, SCHWINDET, NUR_GRINSEN)
        x0 = KX - 6
        blinkt = (f % 40) in (20, 21, 22)
        s = (f // 8) % 2                                # der geringelte Schwanz
        schwanz = ((x0 - 2, 11), (x0 - 3, 11), (x0 - 4, 10), (x0 - 5, 9), (x0 - 5, 8), (x0 - 4 - s, 7), (x0 - 4 - s, 6))
        for k, (x, y) in enumerate(schwanz):
            if len(schwanz) - k > weg * 1.2:
                bild.rechteck(x, y - 1, 2, 2, KF["p"] if k % 2 else KF["l"])
        for r, z in enumerate(KATER):
            for c, q in enumerate(z):
                if q == "." or q == "w":
                    continue
                spur = 6 + c * 1.2 + (r % 3) * 0.8      # erst der Schwanz, dann der Leib
                if q in "gk":
                    spur = 21.5                         # die Augen bleiben am längsten
                if spur < weg:
                    continue
                if blinkt and q in "gk":
                    q = "l" if r == 4 else "k"
                bild.setze(x0 + c, KU - 10 + r, KF[q])
        for r in (7, 8, 9):
            for c, q in enumerate(KATER[r]):
                if q == "w":
                    bild.setze(x0 + c, KU - 10 + r, KF["w"])
    else:                                               # nur das Grinsen steigt auf
        p = weich(f, STEIGT, OBEN)
        x = KX + (ZX - KX) * p
        y = KU - 3 + (ZY - KU + 3) * p + (0.6 * math.sin(f * 0.2) if p < 1 else 0)
        sichel(bild, round(x), round(y), p)
    # um Mitternacht gehen die Augen auf
    if f >= AUGEN:
        u = f - AUGEN
        for s in (-1, 1):
            offen = u > 6 and not (s > 0 and u % 34 in range(22, 30))
            auge(bild, ZX + 3 * s, 0, offen)
    # die Maus auf der Mauer
    froh = f > AUGEN + 8
    maus(bild, 53, 11 - (huepft(f, 2, 8) if froh else 0), f, links=True)
    if NUR_GRINSEN - 10 <= f < STEIGT + 8:
        ausruf(bild, 48, 3)
    elif STEIGT + 14 <= f < OBEN - 8:
        frage(bild, 55, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
