"""Das Schwein spaziert vergnügt durch die Silvesternacht und merkt gar nicht, was es für ein Glück hat. Hinter ihm plumpst ein Berg Schnee vom Ast, und als es sich nach einem Kleeblatt bückt, saust ein Schneeball über seinen Kopf hinweg, und am Ende steht es genau richtig, als es um Mitternacht Goldstücke regnet."""
import math

from szene import szene
from _allerlei import SCHWEINF, schwein
from _buehne import NACHT, draussen
from _flohmarkt import tanne
from _form import mal
from _gestalten import huepft
from _manege import note
from _raffen import gerafft
from _strahlen import strahlen

NAME = "schwein_gehabt"
TITEL = "Schwein gehabt!"
MODELL = "Opus 5.6"

SX = 24                                                 # hier läuft das Schwein auf dem Bildschirm
V = 0.8
BUECKT, WEITER, HALT, REGNET, ENDE = 104, 134, 176, 182, 254
BAUM = 66
STAMM, STAMM_H = (134, 86, 90), (180, 124, 110)
KRONE, KRONE_H = (24, 110, 80), (60, 160, 110)
BUECKEN = ["..ppppppp.....", "t.ppppppppe...", ".tpppppppeee..", "..pppppppkppn.", "..ppppppppppn.", "..pp...pp.pp.."]
GOLD = (255, 200, 40)


def hinten(bild, f, leer):
    draussen(bild, leer)


def fahrt(f):
    if f < BUECKT:
        return V * f
    if f < WEITER:
        return V * BUECKT
    return V * (BUECKT + min(f, HALT) - WEITER)


KLEE = round(SX + 9 + V * BUECKT)                       # genau vor seiner Nase, wenn es stehen bleibt
FALL = 66                                               # dann rutscht der Schnee vom Ast


def muenze(b, x, y):
    """Rundes Goldstück, 4×4, Mitte bei (x, y)."""
    mal(b, round(x), round(y) + 1, [".gg.", "gwgg", "ggdg", ".gg."], {"g": GOLD, "w": (255, 252, 210), "d": (206, 120, 20)})


def kleeblatt(b, x, y):
    g = (80, 230, 100)
    for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
        b.setze(x + dx, y - 2 + dy, g)
    b.setze(x, y - 2, (200, 255, 170))
    b.setze(x, y, (40, 160, 70))


def extra(bild, f, leer):
    s = fahrt(f)
    for k in range(7):                                  # Spuren im Schnee
        bild.rechteck(round((k * 11 - s) % 77) - 6, 15, 4, 1, (170, 186, 230))
    for x in (8, 96):
        if -4 < x - s < 68:
            tanne(bild, round(x - s), 13, (24, 104, 110), (90, 70, 110))
    # der kahle Baum mit dem schweren Ast
    bx = round(BAUM - s)
    if -14 < bx < 90:
        # dicker Laubbaum: runder Stamm mit Wurzeln, darüber die verschneite Krone
        for k, (a, w) in enumerate(((-8, 34), (-9, 37), (-9, 38), (-7, 35), (-4, 12), (9, 15), (14, 6))):
            bild.rechteck(bx + a, k, w, 1, KRONE_H if k == 0 or k == 3 else KRONE)
        for k, x in enumerate(range(bx - 6, bx + 28, 5)):
            bild.setze(x, 1 + k % 3, KRONE_H)
        bild.rechteck(bx + 12, 6, 5, 8, STAMM)
        bild.rechteck(bx + 12, 6, 2, 8, STAMM_H)
        bild.rechteck(bx + 10, 13, 9, 1, STAMM)
        u = f - FALL
        yy = 0 if u < 0 else min(10, 0.16 * u * u)
        wackelt = (f // 2) % 2 if FALL - 12 <= f < FALL else 0
        unten = yy >= 10
        breiten = (7, 11, 9) if not unten else (7, 11, 13)
        for k, w in enumerate(breiten):
            y = round(3 + 0.8 * yy) + k
            bild.rechteck(bx - w // 2 + wackelt, y, w, 1, (250, 252, 255) if k < 2 else (200, 214, 246))
        if u >= 0 and 8 <= u < 18:
            for k in range(8):
                r = (u - 6) * 0.9
                bild.setze(bx - 7 + (k % 2) * 14 + (k // 2 - 1.5) * r * 0.5, 13 - (k // 2) - r * 0.3, (255, 255, 255))
    # das Kleeblatt
    if f < BUECKT + 22:
        kx = KLEE - s
        if kx < 68:
            kleeblatt(bild, round(kx), 13)
    # der Schneeball saust vorbei
    u = f - (BUECKT + 6)
    if 0 <= u < 22:
        x, y = 68 - 3.6 * u, 4 + 0.004 * (u - 8) ** 2
        mal(bild, round(x), round(y) + 2, [".ww.", "wwws", "wwws", ".ss."], {"w": (255, 255, 255), "s": (170, 190, 240)})
        for k in range(3):
            bild.rechteck(round(x) + 4 + 3 * k, round(y) - 1 + k % 2 * 2, 2, 1, (150, 170, 226))
    # das Schwein
    froh = f >= REGNET + 16
    if BUECKT + 2 <= f < WEITER - 6:
        z = list(BUECKEN)
        if (f // 4) % 2 and f > BUECKT + 10:
            z[3] = z[3].replace("k", "e")
        mal(bild, SX + 0.5, 13, z, SCHWEINF)
        if f >= BUECKT + 12:                            # es mampft
            for k in range(2):
                if (f // 3 + k) % 2:
                    bild.setze(SX + 8 + k, 13, (80, 230, 100))
    else:
        geht = f < BUECKT or WEITER <= f < HALT
        schwein(bild, SX, 13 - ((f // 4) % 2 if geht else huepft(f, 2, 8) if froh else 0), f, geht=geht, zu_=froh and (f // 9) % 2)
        if geht and FALL + 14 < f:                              # es summt vor sich hin
            n = (f // 26) % 2
            note(bild, SX + 9 + 3 * n, 2 - (f // 9) % 2 + n, (255, 226, 110))
    # um Mitternacht regnet es Gold, genau dort, wo es steht
    if f >= REGNET:
        orte = (SX - 15, SX + 11, SX - 11, SX + 16, SX - 19, SX + 21, SX - 13, SX + 14, SX + 19, SX - 17)
        for k, x in enumerate(orte):
            t = REGNET + 5 * k
            if f < t:
                continue
            boden = 12 if k < 6 else 9                  # die letzten landen obenauf
            y = min(boden, -2 + 0.11 * (f - t) ** 2 * 1.0 + 0.3 * (f - t))
            muenze(bild, x, y)
        for k, x in enumerate((SX - 3, SX + 3)):        # und auf dem Rücken klimpert es auch
            t = REGNET + 9 + 11 * k
            if t <= f < t + 16:
                v = f - t
                y = min(5, -2 + 0.11 * v * v) if v < 9 else 5 - 3 * math.sin((v - 8) / 8 * math.pi)
                if v < 9:
                    muenze(bild, x, y)
    for t, x, y, c in ((REGNET + 4, 50, 5, ((255, 235, 240), (255, 70, 110))), (REGNET + 30, 56, 5, ((225, 250, 255), (80, 190, 255)))):
        strahlen(bild, f, t, x, y, c, r=5, grund=NACHT, dauer=30)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
