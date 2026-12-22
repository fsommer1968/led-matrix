"""Das Rentier möchte so gern mit einem Luftballon feiern, doch jeder platzt ihm am Geweih, und traurig lässt es den Kopf hängen. Um Mitternacht bringen ihm die Freunde ihre Ballons, und nun regnet es bei jedem Peng buntes Konfetti."""
import math

from szene import blume, eff, gestalt, szene
from _pfad import pfad

NAME = "geweihballon"
TITEL = "Der Geweihballon"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, SCHNUR = (20, 48, 112), (232, 238, 252), (124, 140, 196), (235, 238, 255)
RF = {"g": (240, 205, 140), "b": (150, 74, 28), "d": (96, 44, 14), "h": (222, 168, 116), "k": (10, 6, 10), "n": (255, 20, 30), "w": (255, 255, 255), "r": (225, 20, 40), "y": (255, 200, 0)}
# Rentier, Blick nach rechts: Kopf mit Geweih und Leib einzeln, damit es den Kopf hängen lassen kann
KOPF = {"da": ["g..g.g..g..", ".gg...gg...", "..gg.gg....", "..dbbbb....", ".ddbbkbbb..", "...bbbbbhn.", "...bbbbhhh."],
        "schreck": ["g..g.g..g..", ".gg...gg...", "..gg.gg....", "..dbbbb....", ".ddbwkbbb..", "...bwbbbhn.", "...bbbbhkh."],
        "froh": ["g..g.g..g..", ".gg...gg...", "..gg.gg....", "..dbbbb....", ".ddbkkbbb..", "...bbbbbhn.", "...bbbbrrh."]}
LEIB = ["..........bbb", "d........bbbb", "dbbbbbbbbbrrr", ".bbbbbbbbbbb.", ".bbbbbbbbbbb.", ".bb.dd.dd.bb.", ".bb.dd.dd.bb.", ".kk.kk.kk.kk."]
BALLON = [".ccc.", "cwccc", "ccccc", ".ccc."]
FARBEN = ((255, 40, 60), (60, 190, 255), (255, 210, 0), (70, 230, 100), (255, 80, 210))
FREUNDE = (("maeuschen", 27, "steht", "geht"), ("baerchen", 40, "steht", "geht"), ("husky", 53, "steht", "geht"))
RX, MX, MY = 4, 20, 6                                   # linke Kante des Rentiers, sein Maul
AX, AY = 20, 2                                          # hier trifft der Ballon die Geweihspitze
PENG1, MAUS, GIBT, PENG2, TRAURIG, IDEE, FORT, ZWOELF, KOMMEN, DA, ENDE = 36, 44, 66, 92, 100, 109, 117, 134, 142, 164, 242
FLIEGT = (172, 188, 204)                                # dann lassen die Freunde ihre Ballons los
KNALLT = (182, 199, 217)
FEUERWERK = ((ZWOELF, 34, 4, (255, 60, 80)), (ZWOELF + 8, 52, 4, (80, 220, 255)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    for t, x, y, farbe in FEUERWERK:
        blume(bild, f, t, x, y, farbe, 4)


def ballon(bild, x, y, k, hand=None):
    """Ballon k mit Mitte x, Oberkante y; hand = (x, y), wo die Schnur gehalten wird."""
    x, y = round(x), round(y)
    if hand:
        bild.linie(x, y + 4, hand[0], hand[1], SCHNUR)
    else:
        bild.rechteck(x, y + 4, 1, 3, SCHNUR)
    bild.figur(x - 2, y, BALLON, {"c": FARBEN[k], "w": (255, 255, 255)})


def peng(bild, f, t, k, konfetti):
    u = f - t
    if 0 <= u < 6:
        for i in range(10):
            w = i * math.pi / 5
            for r in (2 + u * 0.8, 3 + u * 0.8):
                bild.setze(AX + 1 + r * 1.2 * math.cos(w), AY + 1 + r * 0.8 * math.sin(w), (255, 255, 255) if i % 2 else FARBEN[k])
    if konfetti:                                        # es regnet bunte Schnipsel
        for i in range(13):
            v = u - (i % 4)
            if v < 0:
                continue
            zx = AX + ((i * 17) % 47 - 14) * min(1, v / 16)
            y = AY - 5 * math.sin(min(1, v / 14) * math.pi / 2) * ((i % 3) / 2) + 0.012 * v * v * (1 + (i % 4) * 0.25) + v * 0.1
            zx += round(math.sin(v * 0.25 + i)) if y < 13 else 0
            if y < 14:
                bild.setze(zx, max(0, y), FARBEN[(i + k) % 5])
            elif i % 2:                                 # und bleibt im Schnee liegen
                bild.setze(AX + (i * 17) % 47 - 14, 14, FARBEN[(i + k) % 5])
    elif 0 <= u < 26:                                   # nur ein paar Fetzen fallen herunter
        for i in range(3):
            y = AY + 1 + i + 0.03 * u * u
            if y < 14:
                bild.rechteck(round(AX + 2 * i + math.sin(u * 0.4 + i)), round(y), 2 if i % 2 else 1, 1, FARBEN[k])


def rentier(bild, f):
    froh = f >= KNALLT[0] + 10
    schreck = any(t <= f < t + 12 for t in (PENG1, PENG2, KNALLT[0]))
    n = pfad(f, [(0, 0, 0), (TRAURIG, 0, 0), (TRAURIG + 8, 1, 0), (ZWOELF + 8, 1, 0), (ZWOELF + 16, 0, 0)])[0]
    if f < PENG1 - 8 or GIBT + 4 <= f < PENG2 - 8:      # es freut sich über seinen Ballon
        n = 0.25 * ((f // 7) % 2)
    hopp = round(1.4 * abs(math.sin(f * 0.25))) if f >= KNALLT[1] + 8 else 0
    zittert = (f // 2) % 2 if schreck else 0
    bild.figur(RX + zittert, 6 - hopp, LEIB, RF)
    art = "schreck" if schreck or f in range(ZWOELF + 12, KOMMEN + 12) else "froh" if froh or f < PENG1 - 6 and f > 8 or GIBT + 4 <= f < PENG2 else "da"
    bild.figur(RX + 7 + zittert + round(n), max(0, round(4 * n) - hopp), KOPF[art], RF)


def freunde(bild, f):
    for k, (name, ziel, steht, geht) in enumerate(FREUNDE):
        x, links, laeuft, hat = None, True, False, None
        if k == 0 and MAUS <= f < KOMMEN - 8:           # zuerst kommt nur die Maus
            x = pfad(f, [(MAUS, 66, 0), (GIBT - 4, 26, 0), (FORT, 26, 0), (FORT + 16, 66, 0)])[0]
            laeuft = f < GIBT - 4 or f >= FORT
            links = f < FORT
            hat = 1 if f < GIBT else None
        elif f >= KOMMEN + 5 * k:
            t = KOMMEN + 5 * k
            x = pfad(f, [(t, 66, 0), (DA + 2 * k, ziel, 0)])[0]
            laeuft = f < DA + 2 * k
            hat = 2 + k if f < FLIEGT[k] else None
        if x is None:
            continue
        bilder_ = gestalt(name, geht if laeuft else steht, (f // 4) % 2 if laeuft else 0)
        hopp = round(1.8 * abs(math.sin(f * 0.24 + k))) if f >= KNALLT[0] + 6 and not laeuft else 0
        x = round(x)
        if hat is not None:
            ballon(bild, x + 1, round(0.6 + 0.6 * math.sin(f * 0.15 + k)), hat, (x + 1, 10))
        bild.figur(x, 14 - len(bilder_[0]) - hopp, bilder_[0], bilder_[1], spiegeln=links)


def extra(bild, f, leer):
    # die beiden ersten Ballons hält das Rentier selbst im Maul
    for k, (t, peng_) in enumerate(((0, PENG1), (GIBT, PENG2))):
        if t <= f < peng_:
            x = pfad(f, [(t, 27, 0), (peng_ - 12, 27, 0), (peng_, AX + 2, 0)])[0]
            ballon(bild, x, 0.6 + 0.6 * math.sin(f * 0.15), k, (MX + 1, MY + 1))
    freunde(bild, f)
    rentier(bild, f)
    for k, (t, knall) in enumerate(zip(FLIEGT, KNALLT)):        # einer nach dem anderen schwebt zum Geweih
        if t <= f < knall:
            x = FREUNDE[k][1] + 1
            p = (f - t) / (knall - t)
            ballon(bild, x + (AX + 2 - x) * p, 0.5 - 0.5 * math.sin(p * 9), 2 + k)
    peng(bild, f, PENG1, 0, False)
    peng(bild, f, PENG2, 1, False)
    for k, t in enumerate(KNALLT):
        if f >= t:
            peng(bild, f, t, 2 + k, True)


bilder = szene("kammer", [], [eff("ausruf", IDEE - 3, 11, 29, 1)], ende=ENDE, hinten=hinten, extra=extra)
