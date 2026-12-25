"""Der kleine Pinguin schaut dem Engel nach, der über ihm fliegt, und schlägt mit seinen kurzen Flügeln, doch er plumpst nur in den Schnee. Da landet der Engel, nimmt seine großen weißen Flügel ab und schenkt sie ihm. Nun saust der Pinguin jubelnd über den Himmel, und der Engel hüpft unten vor Freude."""
import math

from szene import szene
from _beiwerk import herz
from _form import mal
from _gestalten import huepft
from _kramkiste import winternacht
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "pinguin_leiht_sich_fluegel"
TITEL = "Geliehene Flügel"
MODELL = "Opus 5.6"

HIMMEL = (30, 50, 136)
#        Engel ohne Flügel, 5 breit und 8 hoch
ENGEL = [".yyy.", "yyyyy", "ykhky", ".hhh.", ".ppp.", "hpppH", "ppppp", "ppppp"]
EF = {"y": (255, 206, 80), "h": (250, 208, 176), "H": (250, 208, 176), "k": (40, 20, 50), "p": (255, 110, 170)}
PINGU = [".kkkk.", "kkkkkk", "kwewek", "kwoowk", "kwwwwk", "kwwwwk", "kwwwwk", ".oo.oo"]
PF = {"k": (92, 116, 214), "w": (255, 255, 255), "e": (16, 14, 44), "o": (255, 150, 30)}
FLUEGEL = (["ww..", "www.", "wwww", ".www", "..ww"], ["....", "..ww", "wwww", "www.", "ww.."])
W, WD = (255, 255, 255), (180, 204, 255)
EX, PX = 15, 42                                         # wo der Engel und der Pinguin stehen
HUEPFT, PLUMPS, LANDET, GIBT, HAT, FLIEGT, ENDE = 34, 84, 100, 130, 150, 164, 300


def fluegel(b, x, y, f, schlaegt, innen):
    """Flügelpaar: Ansatz auf Zeile y, je 4 breit, links und rechts im Abstand innen von der Mitte x."""
    z = FLUEGEL[(f // 4) % 2 if schlaegt else 0]
    x, y = round(x), round(y)
    for r, zeile in enumerate(z):
        for c, q in enumerate(zeile):
            if q == "w":
                farbe = W if r < 3 else WD
                b.setze(x - innen - 3 + c, y - 3 + r, farbe)
                b.setze(x + innen + 3 - c - (innen == 4), y - 3 + r, farbe)


def engel(b, x, y, f, froh=False):
    z = list(ENGEL)
    if zu(f, 48, 12) or froh and (f // 9) % 4 == 1:
        z[2] = "yhhhy"
    mal(b, x + 0.5, y, z, EF)


def pinguin(b, x, y, f, froh=False, arme=0):
    z = list(PINGU)
    if zu(f, 52, 20) or froh and (f // 9) % 4 == 2:
        z[2] = "kwwwwk"
    mal(b, x, y, z, PF)
    x, y = round(x), round(y)
    if arme:                                            # die kurzen Flügel schlagen
        for s in (-1, 1):
            b.setze(x + (3 if s > 0 else -4), y - (4 if arme == 1 else 3), PF["k"])
            b.setze(x + (4 if s > 0 else -5), y - (5 if arme == 1 else 2), PF["k"])


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 1), (22, 3), (36, 1), (60, 5)), HIMMEL)
    # der Engel
    if f < LANDET:
        u = f / LANDET
        ex = 15 + 7 * math.sin(u * math.tau * 2)
        ey = 9 + 1.2 * math.sin(f * 0.13)
        if f >= LANDET - 16:
            ey = wegpunkt(f, ((LANDET - 16, 9), (LANDET, 13)))
        fluegel(bild, ex, ey - 2, f, True, 3)
        engel(bild, ex, ey, f)
    else:
        froh = f >= FLIEGT + 10
        ey = 13 - (huepft(f, 2, 11) if froh else 0)
        if f < GIBT:
            fluegel(bild, EX, 11, f, False, 3)
        engel(bild, EX, ey, f, froh)
    # der Pinguin
    if f < FLIEGT:
        u = f - HUEPFT
        hop, arme = 0, 0
        if 0 <= u < PLUMPS - HUEPFT:
            arme = 1 + (f // 3) % 2
            hop = huepft(u, 4, 17)
        if f >= HAT:
            fluegel(bild, PX, 11, f, True, 4)
        pinguin(bild, PX, 13 - hop, f, arme=arme)
        for t in (17, 34, 50):
            schneestaub(bild, PX, 13, u - t, 6)
        if GIBT <= f < HAT:                             # die Flügel wandern hinüber
            p = (f - GIBT) / (HAT - GIBT)
            fluegel(bild, EX + (PX - EX) * p, 11 - 14 * p * (1 - p), f, True, 3 if p < 0.5 else 4)
    else:
        w = (f - FLIEGT) * 0.075                        # eine liegende Acht
        p = min(1, (f - FLIEGT) / 24)
        x = PX + (4 + 9.5 * math.sin(w)) * p
        y = 13 - 3.4 * p + 1.6 * math.sin(2 * w) * p
        fluegel(bild, x, y - 2, f, True, 4)
        pinguin(bild, x, y, f, True)
    if GIBT - 6 <= f < FLIEGT:
        herz(bild, 28, 2 + (f // 10) % 2, (255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
