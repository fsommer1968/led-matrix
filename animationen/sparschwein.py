"""Um Mitternacht hüpft das Sparschwein vor Freude, und bei jedem Satz springt ein goldener Taler heraus und platzt oben am Himmel als Feuerwerk. Da erschrickt es und sammelt hastig alle Taler wieder ein."""
import math

from szene import blume, eff, szene
from _pfad import pfad
from basis import mischen

NAME = "sparschwein"
TITEL = "Das Sparschwein"
MODELL = "Opus 5.6"

HIMMEL, STERN, SCHNEE, SCHATTEN = (5, 7, 38), (150, 150, 190), (235, 241, 255), (118, 134, 192)
F = {"p": (255, 105, 155), "d": (205, 45, 105), "h": (255, 185, 210), "k": (20, 6, 18), "w": (255, 255, 255), "g": (255, 215, 40), "s": (70, 8, 36)}
SCHWEIN = ["...........dd.dd.", "....pppppppddpdd.", "...hhppppppppppp.", "dd.hppwppppppppp.", ".dppwwgwwpppppphh", "..pppwwwpppppphdd", "..pppwpwpppppphhh", "..ppppppppppppph.", "...pppppppppppp..", "...ddd.....ddd..."]
GOLD, GLANZ, DUNKEL = (255, 180, 0), (255, 240, 140), (170, 90, 0)
MITTE = 24                                              # linke Kante in der Mitte
JUBEL, SATZ, JE = 16, 28, 24                            # vier Sätze, je 24 Bilder
ZIELE = ((48, 5, (255, 60, 60)), (15, 5, (0, 200, 255)), (58, 5, (60, 255, 90)), (5, 5, (255, 60, 220)))
SCHRECK, ENDE = 138, 252
# (Bild, linke Kante): eilt von Taler zu Taler
WEG = [(0, MITTE, 0), (150, MITTE, 0), (154, 32, 0), (162, 32, 0), (167, 41, 0), (175, 41, 0), (188, 17, 0), (196, 17, 0), (201, 7, 0), (209, 7, 0), (218, MITTE, 0), (ENDE, MITTE, 0)]
HOLT = ((154, 0), (167, 2), (188, 1), (201, 3))         # wann es welchen Taler aufhebt


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((20, 1), (45, 0)):
            b.setze(x, y, STERN)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)


TALER = ([".ggg.", "glggg", "gldgg", "ggggg", ".ggg."], [".g.", "glg", "gdg", "ggg", ".g."], ["l", "l", "l", "l", "l"], [".g.", "glg", "gdg", "ggg", ".g."])


def taler(bild, x, y, dreht=0):
    """Goldtaler, Mitte bei (x, y); dreht 0–3: von vorn, schräg, schmal, schräg."""
    form = TALER[dreht]
    bild.figur(round(x) - len(form[0]) // 2, round(y) - 2, form, {"g": GOLD, "l": GLANZ, "d": DUNKEL})


def liegt(bild, x, blitzt):
    """Ein Taler im Schnee."""
    bild.rechteck(x - 2, 13, 5, 1, GOLD)
    bild.rechteck(x - 1, 12, 3, 1, (255, 255, 255) if blitzt else GLANZ)


def platzt(bild, f, t, x, y, farbe):
    """Der Taler zerplatzt: außen ein bunter, innen ein goldener Ring."""
    u = f - t
    if 0 <= u < 3:
        bild.kreis(x, y, 1 + u, (255, 255, 230))
    elif 3 <= u < 28:
        hell = 1 if u < 18 else 0.55 if u < 23 else 0.25
        r = min(5, 1.5 + (u - 3) * 0.6)
        for k in range(10):
            w = k * math.pi / 5 + 0.3
            bild.setze(x + r * math.cos(w), y + r * math.sin(w), mischen(HIMMEL, farbe, hell))
            if k % 2:
                bild.setze(x + r * 0.55 * math.cos(w), y + r * 0.55 * math.sin(w), mischen(HIMMEL, GOLD, hell))


def schwein(bild, x, y, kippt=0, links=False, augen="auf", blick=0):
    """Es ist aus Porzellan: die Beine bleiben steif, es kippelt nur."""
    for dx in range(17):
        q = 16 - dx if links else dx
        dy = round((dx - 8) / 8 * kippt) - abs(kippt)   # eine Seite hebt sich, nichts sinkt in den Schnee
        for zy, zeile in enumerate(SCHWEIN):
            if zeile[q] != ".":
                bild.setze(x + dx, y + zy + dy, F[zeile[q]])
    kx = x + (4 if links else 12)
    dy = round((kx - x - 8) / 8 * kippt) - abs(kippt)
    if augen == "zu":                                   # ^
        bild.setze(kx - 1, y + 4 + dy, F["k"])
        bild.setze(kx, y + 3 + dy, F["k"])
        bild.setze(kx + 1, y + 4 + dy, F["k"])
    else:
        bild.rechteck(kx, y + 3 + dy, 2, 2, F["w"] if augen == "gross" else F["k"])
        bild.setze(kx + (blick if augen == "gross" else 0), y + (4 if augen == "gross" else 3) + dy, F["k"] if augen == "gross" else F["w"])
    sx = x + 7                                          # der Schlitz auf dem Rücken
    bild.rechteck(sx - (3 if not links else -1), y + 1 - abs(kippt), 5, 1, F["s"])


def extra(bild, f, leer):
    blume(bild, f, 6, 50, 4, (255, 210, 0), 4)
    weg = {n: t for t, n in HOLT}
    vor = []                                            # was vor dem Schwein gezeichnet wird
    x = round(pfad(f, WEG)[0])
    y, kippt, augen, blick, links = 4, 0, "auf", 0, False
    for n, (zx, zy, farbe) in enumerate(ZIELE):
        t = SATZ + n * JE                               # Absprung; beim Aufkommen springt der Taler heraus
        u = f - t
        if 0 <= u < 11:
            y = 4 - round(3 * 4 * (u / 10) * (1 - u / 10))
            augen = "zu"
        elif 11 <= u < 14:
            kippt = 1 if n % 2 else -1
        v = u - 7
        if 0 <= v < 12:
            p = v / 11
            taler(bild, MITTE + 7 + (zx - MITTE - 7) * p, 3 + (zy - 3) * p - 3 * math.sin(p * math.pi), (v // 2) % 4)
        platzt(bild, f, t + 19, zx, zy, farbe)
        if v >= 26 and f < weg[n]:                      # danach purzelt der Taler wieder herunter
            fy = zy + (v - 26) * 1.1
            if fy < 11:
                taler(bild, zx, fy, (v // 2) % 4)
            else:
                liegt(bild, zx, (f // 5 + n * 3) % 7 == 0)
        w = f - weg[n]
        if 0 <= w < 13:                                 # wirft ihn mit dem Rüssel hoch und fängt ihn mit dem Schlitz
            r = 1 if zx > 30 else -1
            weit = pfad(w, [(0, zx, 11), (4, zx + r, 4), (7, zx - 5 * r, 1), (10, x + 8 + r, 0), (13, x + 8 - 2 * r, 6)])
            vor.append((*weit, (w // 3) % 2))
    if JUBEL <= f < SATZ:
        augen, y = "zu", 4 - (f // 3) % 2
    if SCHRECK <= f < 150:                              # wo sind denn meine Taler?
        augen, blick = "gross", 1 if (f // 4) % 2 else 0
    elif 150 <= f < 218:
        eilt = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
        kippt = ((f // 2) % 2) * 2 - 1 if eilt else 0
        y = 4 - (1 if eilt and (f // 2) % 2 else 0)
        links = 175 <= f < 209
        augen, blick = "gross", 0 if links else 1
    elif f >= 218:                                      # alle wieder da – da spitzt noch einmal einer heraus
        augen = "gross" if 230 <= f < 241 else "zu"
        y = 4 - (1 if f < 228 and (f // 3) % 2 else 0)
    if 228 <= f < 244:
        hoch = pfad(f, [(228, 0, 0), (232, 3, 0), (240, 3, 0), (244, 0, 0)])[0]
        taler(bild, x + 7, 6 - hoch)
    for tx, ty, d in vor:                               # hinter dem Schwein verschwindet er im Schlitz
        taler(bild, tx, ty, d)
    schwein(bild, x, y, kippt, links, augen, blick)
    if 219 <= f < 228 or f >= 244:                      # klimper, klimper
        for k in range(3):
            if (f // 3 + k) % 3 == 0:
                bild.setze(x + 3 + k * 4, 1 + k % 2, GLANZ)


bilder = szene("kammer", [], [eff("ausruf", SCHRECK - 2, 12, 43, 1)], ende=ENDE, hinten=hinten, extra=extra)
