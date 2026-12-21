"""Bei jedem Knall hüpft dem Schneemann der Zylinder vom Kopf und landet wieder darauf. Beim größten fliegt er bis aus dem Bild, fällt auf den Hasen herunter, und nur noch zwei Ohren schauen oben aus dem Hut, der nun von allein zum Schneemann hoppelt."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad
from basis import dimmen

NAME = "hut_hopst"
TITEL = "Der hüpfende Zylinder"
MODELL = "Opus 5.6"

HIMMEL, KANTE, SCHNEE, STERN = (4, 6, 30), (240, 245, 255), (185, 200, 235), (150, 150, 190)
HUT = ["..hhhhh..", "..hhhhh..", "..rrrrr..", "hhhhhhhhh"]
MANN = ["...www...", "..wwwww..", "..wkwkw..", "..wwooo..", ".rrrrrrr.", "wwwwwwwrr", "wwwwkwwww", ".wwwwwww."]
STAUNT = ["...www...", "..wkwkw..", "..wwwww..", "..wwooo..", ".rrrrrrr.", "wwwwwwwrr", "wwwwkwwww", ".wwwwwww."]
MF = {"w": (235, 240, 255), "k": (0, 0, 0), "o": (255, 110, 0), "r": (255, 0, 30), "h": (120, 70, 190)}
OHREN = ["bb.bb", "bp.pb", "bp.pb", "bp.pb"]
OHREN2 = ["b..bb", "bb.pb", "bp.pb", "bp.pb"]
OF = {"b": (255, 255, 255), "p": (255, 130, 170)}
MAENNCHEN = [gestalt("hase", "maennchen", k)[0] for k in range(2)]
HOPPELT = [gestalt("hase", "geht", k)[0] for k in range(2)]
HF = dict(gestalt("hase")[1], a=(120, 120, 150))
MX, MY = 12, 6                                      # Schneemann: linke Kante, oberste Zeile
HX = 47                                             # linke Kante des Hutes, wenn er auf dem Hasen sitzt
# Raketen: Knall, x, y, Farbe
RAKETEN = ((26, 35, 4, (255, 60, 170)), (62, 54, 4, (0, 200, 255)), (100, 34, 4, (255, 200, 0)), (112, 5, 4, (60, 230, 60)))
GROSS = 148
FAELLT, SITZT, OHR, LOS, DA = GROSS + 24, GROSS + 33, GROSS + 42, GROSS + 54, GROSS + 72
HASE_KOMMT, HASE_DA = 72, 92


def bluete(bild, f, t, x, y, farbe, gross=False):
    """Ein Kranz aus acht Strahlen, der aufgeht und verglüht; der große hat drei Ringe."""
    u = f - t
    if -10 <= u < 0:                                # die Rakete steigt auf
        ry = y + (13 - y) * -u / 10
        bild.setze(x, ry, (255, 255, 255))
        if round(ry + 1) < 14:
            bild.setze(x, ry + 1, (255, 140, 0))
    elif 0 <= u < (34 if gross else 24):
        aus = 22 if gross else 14
        c = dimmen(farbe, 1 if u < aus else 0.5 if u < aus + 6 else 0.25)
        weit = 7 if gross else 4
        rad = min(weit, 1 + u * (0.9 if gross else 0.6))
        for k in range(12 if gross else 8):
            w = k * 2 * math.pi / (12 if gross else 8)
            for ab in (0, 2, 4) if gross else (0, 2):
                if rad - ab > 1:
                    bild.setze(x + (rad - ab) * math.cos(w), y + (rad - ab) * math.sin(w), c if ab != 2 or not gross else dimmen((255, 200, 0), 1 if u < aus else 0.4))
        if u < 9:
            bild.rechteck(x - gross, y - gross, 1 + 2 * gross, 1 + 2 * gross, (255, 255, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((3, 9), (27, 9), (60, 8)):
            b.setze(x, y, STERN)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, SCHNEE)


def hut(bild, x, y, schief=0):
    """Der Zylinder; schief schiebt die oberen Zeilen zur Seite."""
    for k, z in enumerate(HUT):
        bild.figur(round(x) + (schief if k < 2 else 0), round(y) + k, [z], MF)


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:
        bluete(bild, f, t, x, y, farbe)
    bluete(bild, f, GROSS, 34, 6, (255, 40, 60), True)
    # der Schneemann
    froh = f >= OHR + 4 and (f // 5) % 2
    schaut_hoch = GROSS + 4 <= f < SITZT
    bild.figur(MX, MY - (1 if froh and f >= DA else 0), STAUNT if schaut_hoch else MANN, MF)
    # der Hase, soweit ihn der Hut nicht zudeckt
    hy = pfad(f, [(FAELLT, -5, 0), (SITZT, 10, 0)])[0] if f >= FAELLT else -9
    if HASE_KOMMT <= f < HASE_DA:
        p = (f - HASE_KOMMT) / (HASE_DA - HASE_KOMMT)
        form = HOPPELT[(f // 4) % 2]
        bild.figur(round(66 - 18 * p), 14 - len(form) - (f // 4) % 2, form, HF, spiegeln=True)
    elif HASE_DA <= f < SITZT:
        knall = any(t <= f < t + 6 for t, *_ in RAKETEN + ((GROSS,),))
        for k, z in enumerate(MAENNCHEN[(f // 9) % 2]):
            if 4 + k > round(hy) + 3:
                bild.figur(48, 4 + k - (1 if knall else 0), [z], HF, spiegeln=True)
    # der Zylinder
    if f < GROSS:
        hoch = schief = 0
        for t, *_ in RAKETEN:
            u = f - t
            if 0 <= u < 12:
                hoch = round(3 * math.sin(math.pi * u / 11) ** 0.7)
                schief = (0, 1, 1, 0, -1, -1, 0, 0, 0, 0, 0, 0)[u]
        hut(bild, MX, MY - 3 - hoch, schief if hoch else 0)
    elif f < GROSS + 10:
        u = f - GROSS
        hut(bild, MX + u * 0.6, MY - 3 - u * 1.3, (0, 1, 0, -1)[(u // 2) % 4])
    elif FAELLT <= f < SITZT:
        hut(bild, HX, hy, (0, 1, 0, -1)[(f // 2) % 4])
    elif f >= SITZT:
        x, hopst = HX, 0
        if LOS <= f < DA:                           # der Hut hoppelt zum Schneemann
            x = round(HX - 19 * (f - LOS) / (DA - LOS))
            hopst = round(2 * abs(math.sin(math.pi * (f - LOS) / 6)))
        elif f >= DA:
            x, hopst = HX - 19, 1 if (f // 5) % 2 == 0 else 0
        elif f < SITZT + 6:
            x += (f // 2) % 2                       # er wackelt nach dem Aufprall
        if f >= OHR:                                # plopp, die Ohren
            lang = min(4, 1 + (f - OHR) // 2)
            form = OHREN2 if (f // 6) % 3 == 0 and f > OHR + 8 else OHREN
            bild.figur(x + 2, 10 - hopst - lang, form[:lang], OF)
        if hopst:
            bild.rechteck(x + 2, 13, 2, 1, OF["b"])
            bild.rechteck(x + 5, 13, 2, 1, OF["b"])
        hut(bild, x, 10 - hopst)


bilder = szene("kammer", [],
    [eff("frage", GROSS + 12, 18, 6, 2), eff("ausruf", OHR, 12, 24, 2), eff("herz", DA + 2, 32, 24, 4)],
    ende=250, hinten=hinten, extra=extra)
