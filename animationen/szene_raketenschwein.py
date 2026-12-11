"""Ein Schwein hat sich eine Silvesterrakete umgeschnallt. Es saust kreuz und quer, und am Himmel leuchtet ein Schweinekopf."""
from basis import GELB, ORANGE, ROT, WEISS
import baukasten as bk
from szene import L, P, R, eff, fig, szene

NAME = "szene_raketenschwein"
TITEL = "Das Schwein mit der Rakete"
MODELL = "Opus 5.5"

SCHWEIN = fig("schwein", P(0, -10, **R), P(34, 18, **R), P(62, 18, bewegung="wackeln", **R), P(74, 18, **R), P(88, 78, y=12),
              P(96, 78, y=11, **L), P(116, -12, y=11), P(124, -12, y=12, **R), P(142, 34, y=11, **R), P(150, 40, y=-4))
LANDUNG = fig("schwein", P(212, 32, y=-1, **R), P(230, 32, y=13, **R), P(254, 32))
KOPF = ["pp...........pp",
        "ppp.........ppp",
        ".ppppppppppppp.",
        ".ppppppppppppp.",
        ".ppwwpppppwwpp.",
        ".ppwwpppppwwpp.",
        ".ppppppppppppp.",
        ".pppdddddddppp.",
        ".pppdkdddkdppp.",
        ".pppdddddddppp.",
        "..ppppppppppp..",
        "....ppppppp...."]
FARBEN = {"p": (255, 50, 130), "w": WEISS, "d": (255, 170, 200), "k": (130, 0, 50)}


def rakete(bild, f, figur):
    z = bk.zustand(figur, f, 13)
    if z is None:
        return
    x, y, ri = round(z[0]), round(z[1]), -1 if z[4] else 1
    bild.rechteck(x - 4, y - 10, 8, 2, ROT)
    bild.rechteck(x + 4 * ri - (ri < 0), y - 10, 1, 2, GELB)
    if 40 <= f < 74:
        for k in range(3):
            if (f + k) % 2:
                bild.setze(x - ri * (5 + k), y - 9 - (f + k) % 3, (GELB, ORANGE, WEISS)[k])
    elif 74 <= f < 150:
        for k in range(8):
            bild.setze(x - ri * (6 + k * 2), y - 9 + (f * 3 + k * 5) % 5 - 2, (WEISS, GELB, ORANGE, ROT)[k // 2])


def extra(bild, f, leer):
    rakete(bild, f, SCHWEIN)
    if 152 <= f < 212:
        u = f - 152
        for j, zeile in enumerate(KOPF):
            for i, c in enumerate(zeile):
                weit = min(1, 0.2 + u / 14)         # die Funken fliegen auseinander, später verlöschen sie einzeln
                if c != "." and (u < 40 or (i * 3 + j * 5) % 7 > (u - 40) // 3):
                    bild.setze(32 + (i - 7) * weit, 6 + (j - 6) * weit, FARBEN[c])


bilder = szene("schneefeld", [SCHWEIN, LANDUNG],
               [eff("ausruf", 60, 14, 30, 1), eff("konfetti", 186, 60, 12, 1), eff("konfetti", 186, 60, 52, 1)], extra=extra)
