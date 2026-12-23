"""Figuren der dreiundvierzigsten Welle in hellen Farben: Schweinchen, Frosch, Wolke und Sonne mit Gesicht."""
import math

from _buehne import scheibe
from _form import mal
from _stell import zu


SCHWEIN = ["..........e..", "..pppppppeee.", "t.ppppppppkpn", ".tppppppppppn", "..pppppppppp.", "..ppppppppp..", "..pp...pp...."]
SCHWEINF = {"p": (255, 150, 190), "e": (240, 90, 140), "k": (30, 14, 34), "n": (255, 100, 150), "t": (240, 90, 140)}


FROSCH = [".ggg...ggg..", ".gwkg..gwkg.", "gggggggggggg", "gggggggggggg", "grrrrrrrrggg", ".gggggggggg.", ".geeeeegggg.", "gggeeeegg.gg", "ggg.ggggg.gg"]
FROSCHF = {"g": (70, 200, 80), "w": (255, 255, 255), "k": (16, 20, 44), "r": (230, 60, 100), "e": (220, 250, 170)}


def schwein(b, x, y, f, links=False, geht=False, zu_=False, farben=None):
    """Kleines Schwein, 13 breit und 7 hoch."""
    z = list(SCHWEIN)
    if zu_ or zu(f, 50, 15):
        z[2] = z[2].replace("k", "e")
    if geht and (f // 4) % 2:
        z[-1] = "...pp.pp....."
    mal(b, x, y, z, {**SCHWEINF, **(farben or {})}, links)


def wolke(b, x, y, f, farbe=(236, 242, 255), dunkel=(176, 192, 232), laune="froh", blaest=False, links=False):
    """Dicke Wolke mit Gesicht um (x, y), rund 15 breit und 7 hoch; laune: froh, traurig, wuetend, zu."""
    x, y = round(x), round(y)
    s = -1 if links else 1
    b.rechteck(x - 6, y, 13, 3, farbe)
    for dx, dy, r in ((-5, 1, 2), (5, 1, 2), (-2, -1, 2.5), (2, -1, 2.5)):
        scheibe(b, x + dx, y + dy, r, farbe)
    b.rechteck(x - 6, y + 3, 13, 1, dunkel)
    b.rechteck(x - 7, y + 2, 1, 1, dunkel)
    b.rechteck(x + 7, y + 2, 1, 1, dunkel)
    k = (40, 44, 96)
    a = x + (s if laune != "zu" else 0)                 # Augen, blicken zur Seite
    if laune == "zu" or zu(f, 58, 21):
        b.rechteck(a - 3, y, 2, 1, k)
        b.rechteck(a + 2, y, 2, 1, k)
    else:
        b.rechteck(a - 2, y - 1, 1, 2, k)
        b.rechteck(a + 2, y - 1, 1, 2, k)
        if laune == "wuetend":
            b.rechteck(a - 3, y - 2, 2, 1, k)
            b.rechteck(a + 2, y - 2, 2, 1, k)
    if blaest:                                          # gespitzter Mund am Rand, dicke Backe
        b.rechteck(x + s * 7 - (s < 0), y, 2, 3, k)
        b.rechteck(x + s * 5 - (s < 0), y + 1, 2, 2, (255, 170, 190))
    elif laune == "traurig":
        b.rechteck(a - 1, y + 1, 3, 1, k)
        b.setze(a - 2, y + 2, k)
        b.setze(a + 2, y + 2, k)
    elif laune == "froh":
        b.setze(a - 2, y + 1, k)
        b.setze(a + 2, y + 1, k)
        b.rechteck(a - 1, y + 2, 3, 1, k)


def sonne(b, x, y, f, froh=True, r=3, strahlt=True):
    """Sonne mit Gesicht und kurzen Strahlen."""
    x, y, d = round(x), round(y), (170, 60, 10)
    if strahlt:
        for k in range(8):
            w = k * math.pi / 4 + (f // 8 % 2) * 0.4
            b.setze(x + (r + 1.5) * math.cos(w), y + (r + 1.5) * math.sin(w), (255, 150, 20))
    scheibe(b, x, y, r, (255, 208, 40))
    if zu(f, 50, 12) or froh and (f // 14) % 3 == 0:
        b.rechteck(x - 2, y - 1, 2, 1, d)
        b.rechteck(x + 1, y - 1, 2, 1, d)
    else:
        b.setze(x - 1, y - 1, d)
        b.setze(x + 1, y - 1, d)
    b.setze(x - 1, y + 1, d)
    b.setze(x + 1, y + 1, d)
    b.setze(x, y + (2 if froh else 1), d)
