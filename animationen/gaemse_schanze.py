"""Das Kind saust auf Skiern über die Schneekuppe, springt und steckt stolz sein rotes Fähnchen in den Schnee. Da nimmt die Gämse Anlauf, springt ganz ohne Skier über das Fähnchen und über das Kind hinweg und landet viel weiter, und das Kind hängt ihr die goldene Medaille um."""
from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import schneestaub, wegpunkt
from _neubau import DUNKEL, HAUT, WEISS, tag
from _setzkasten import herzchen
from _stell import zu

NAME = "gaemse_schanze"
TITEL = "Wer springt weiter?"
MODELL = "Opus 5.6"

GELB, ROT, GOLD = (255, 206, 50), (236, 40, 66), (255, 206, 50)
KOPF = [".....hh.hh.....", ".......h..h....", ".......h..h....", "......bbcc.....", "......bdkccc...", "......bcddcccn."]
GAEMSE = [*KOPF, "bbbbbbbbccc....", "bbbbbbbbb......", "bbbbbbbbb......", "bb.....bb......", "b.d....b.d.....", "k.k....k.k....."]
FLIEGT = [*KOPF, ".bbbbbbbccc....", "bbbbbbbbbb.....", "bbbbbbbb.bbk...", "bb.......bk....", "k.............."]
GF = {"b": (166, 96, 60), "d": (110, 58, 46), "h": (46, 30, 50), "c": (255, 236, 206), "k": DUNKEL, "n": DUNKEL}
KOMMT, SPRUNG1, LAND1, FAHNE1, ANLAUF, SPRUNG2, LAND2, STAUNT, MEDAILLE, FROH, ENDE = 8, 34, 52, 62, 84, 108, 136, 142, 158, 176, 210


def kuppe(b):
    """Schneekuppe links: erst hinauf, dann steil ab."""
    for x in range(0, 19):
        h = round(1 + 2.4 * (x / 15) ** 1.6) if x < 16 else (3, 2, 1)[x - 16]
        b.rechteck(x, 14 - h, 1, h, (238, 242, 255))
        b.setze(x, 14 - h, WEISS)


def hoehe(x):
    x = round(x)
    return 13 - (round(1 + 2.4 * (max(0, x) / 15) ** 1.6) if x < 16 else 0)


def gaemse(b, x, y, f, links=False, geht=False, springt=False, froh=False, gold=False):
    z = list(FLIEGT if springt else GAEMSE)
    if zu(f, 52, 22) or froh and (f // 9) % 2:
        z[4] = z[4].replace("k", "d")
    if geht and (f // 3) % 2:
        z[10], z[11] = ".bd.....bd.....", ".k.k...k..k...."
    mal(b, x, y, z, GF, links)
    if gold:                                            # die Medaille am blauen Band
        s = -1 if links else 1
        b.rechteck(round(x) + (1 if s > 0 else -2), round(y) - 5, 2, 1, (60, 110, 240))
        b.rechteck(round(x) + (1 if s > 0 else -4), round(y) - 4, 3, 3, GOLD)
        b.setze(round(x) + (2 if s > 0 else -3), round(y) - 3, WEISS)


def fahne(b, x, farbe, u):
    n = min(5, max(0, u // 2))
    b.rechteck(x, 14 - n - 1, 1, n + 1, (120, 80, 70))
    if n > 3:
        b.rechteck(x + 1, 8, 4, 1, farbe)
        b.rechteck(x + 1, 9, 3, 1, farbe)
        b.rechteck(x + 1, 10, 1, 1, farbe)


SKIKIND = ["..w....", ".rrrr..", "wwwwww.", ".hkhk..", ".hhhhh.", ".jjjj..", ".jjjjh.", "..pp...", "..ppp..", "..bb.b."]
KF = {"w": WEISS, "r": ROT, "h": HAUT, "k": DUNKEL, "j": (40, 110, 240), "p": (90, 60, 170), "b": (150, 84, 60), "g": (170, 100, 90)}


def skikind(b, x, y, f, links=False, froh=False, faehrt=False):
    """Kind auf zwei langen Skiern mit Stöcken; y = Zeile der Skier."""
    x, y, s = round(x), round(y), -1 if links else 1
    z = list(SKIKIND)
    if zu(f, 54, 10) or froh and (f // 9) % 2:
        z[3] = ".hghg.."
    for r, (dx, c) in enumerate(((-1, (214, 150, 30)), (1, GELB))):    # zwei Skier mit hochgebogener Spitze
        yy = y - 1 + r
        b.rechteck(x - 5 + dx * s, yy, 10, 1, c)
        b.setze(x + s * 6 + dx * s - (s < 0) * 0, yy - 1, c)
    mal(b, x + 0.5, y - 1, z, KF, links)
    for k in range(6):                                  # der Stock, beim Fahren nach hinten
        b.setze(x + s * (3 - (k if faehrt else k // 3)), y - 4 + (k // 2 if faehrt else k) - (0 if faehrt else 1), (70, 76, 130))


def extra(bild, f, leer):
    tag(bild, leer)
    for e in (bild, leer):
        for x, h in ((24, 5), (50, 7)):                 # Berge in der Ferne
            for k in range(h):
                e.rechteck(x - k * 2, 14 - h + k, 4 * k + 1, 1, (120, 182, 246))
        kuppe(e)
    # das Kind springt zuerst
    if f < SPRUNG1:
        x = wegpunkt(f, ((KOMMT, -8), (SPRUNG1 + 8, 24)))
        skikind(bild, x, hoehe(x + 2), f, faehrt=True)
        kx = x
    elif f < LAND1:
        p = (f - SPRUNG1) / (LAND1 - SPRUNG1)
        kx, y = 17 + 13 * p, 10 + 3 * p ** 3
        skikind(bild, kx, y, f, faehrt=True)
    else:
        kx = 30
    if f >= FAHNE1:
        fahne(bild, 38, ROT, f - FAHNE1)
    if f >= LAND1:
        links = SPRUNG2 - 26 <= f < SPRUNG2 + 6
        hop = huepft(f, 1, 7) if FAHNE1 <= f < FAHNE1 + 16 or f >= FROH else 0
        if not SPRUNG2 + 2 <= f < SPRUNG2 + 22:
            skikind(bild, kx, 13 - hop, f, links=links, froh=FAHNE1 <= f < FAHNE1 + 16 or f >= FROH)
        else:                                           # die Gämse fliegt vorbei, es duckt sich
            bild.rechteck(25, 13, 10, 1, GELB)
            mal(bild, 30.5, 12, [".rrrr..", "wwwwww.", ".hkhk..", "jjjjjjj"], KF)
        schneestaub(bild, kx, 13, f - LAND1, 5, WEISS, 12)
        zeichen(bild, f, "ausruf", LAND2 + 2, 20, 23, 1, (255, 236, 90))
    # die Gämse nimmt Anlauf
    if ANLAUF <= f < SPRUNG2:
        x = wegpunkt(f, ((ANLAUF, -10), (SPRUNG2 + 8, 20)))
        gaemse(bild, x, hoehe(x + 2), f, geht=True)
    elif SPRUNG2 <= f < LAND2:
        p = (f - SPRUNG2) / (LAND2 - SPRUNG2)
        x = 15 + 38 * p
        y = 10 + 3 * p ** 6                             # ein langer, flacher Flug
        gaemse(bild, x, min(13, y), f, springt=True)
        for k in range(3):
            bild.rechteck(round(x) - 11 - 4 * k, 3 + 2 * k, 3, 1, WEISS)
    elif f >= LAND2:
        froh = f >= FROH
        gaemse(bild, 54, 13 - (huepft(f, 1, 7) if froh else 0), f, links=f >= STAUNT, froh=froh, gold=f >= MEDAILLE + 12)
        schneestaub(bild, 53, 13, f - LAND2, 6, WEISS, 12)
    if MEDAILLE <= f < MEDAILLE + 12:                   # die Medaille wandert hinüber
        p = (f - MEDAILLE) / 12
        mx, my = round(35 + 16 * p), round(8 - 4 * p * (1 - p) * 2)
        for q in (-2, -1, 1, 2):                        # runde Goldmedaille am blauen Band
            bild.setze(mx + q, my - abs(q), (40, 90, 230))
        bild.rechteck(mx - 1, my, 3, 3, GOLD)
        bild.setze(mx, my + 1, WEISS)
    if f >= FROH:
        herzchen(bild, 42, 0 + (f // 10) % 2)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
