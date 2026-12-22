"""Der Wichtel steigt in der Silvesternacht auf die Leiter und pflückt die Feuerwerksblüten samt ihrem Funkenstiel vom Himmel wie Blumen. Den bunten Strauß schenkt er Oma, und in der Vase funkelt er noch lange weiter."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "funkenstrauss"
TITEL = "Der Funkenstrauß"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (6, 10, 46), (225, 232, 250), (120, 136, 192)
HOLZ, STIEL, FUNKE, WEISS = (170, 92, 30), (0, 190, 80), (255, 200, 80), (255, 255, 255)
VASE, TUCH = (40, 130, 255), (150, 20, 50)
FARBEN = ((255, 40, 60), (60, 170, 255), (255, 200, 0))
WF = {"w": (250, 250, 255), "r": (228, 20, 40), "h": (226, 180, 146), "k": (20, 12, 10), "g": (0, 165, 60), "b": (130, 66, 24)}
WICHTEL = ["..w...", "..rr..", ".rrrr.", "rrrrrr", ".hkhk.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
SCHRITT = WICHTEL[:-1] + ["..bb.."]
OF = {"s": (208, 210, 232), "h": (226, 180, 146), "k": (30, 40, 90), "v": (176, 30, 255), "f": (255, 0, 140), "m": (190, 20, 50)}
OMA = ["...sss..", "..sssss.", ".sssssss", ".hkhsss.", ".hhhhs..", ".mhhh...", ".vvvvv..", ".vvvvvv.", ".vvvvvv.", ".vvvvvv.", ".vvvvvv.", "..f..f.."]
BLUETE = ["c.c.c", ".ccc.", "ccwcc", ".ccc.", "c.c.c"]
LX = 15                                                 # Mitte der Leiter
OBEN = 9                                                # Zeile der Füße ganz oben auf der Leiter
STEIGT, RAKETEN, RUNTER, GEHT, SCHENKT, FREUT, VASE_T, FUNKELT, ENDE = 8, (20, 44, 68), 94, 105, 120, 126, 146, 156, 214
BX, BY = 5, 3                                           # hier blüht das Feuerwerk auf
VX = 57                                                 # Mitte der Vase


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def bluete(bild, x, y, k, f, klein=0):
    """Eine Funkenblüte mit Mitte (x, y); klein: 1 = erst eine Knospe."""
    c = FARBEN[k]
    if klein:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, c if dx or dy else WEISS)
        return
    bild.figur(x - 2, y - 2, BLUETE, {"c": c, "w": WEISS})
    if (f // 5) % 4 == k:                               # reihum blitzen die Spitzen auf
        bild.setze(x - 2, y - 2, WEISS)
        bild.setze(x + 2, y - 2, WEISS)


def strauss(bild, x, y, n, f):
    """Der Strauß mit n Blüten; (x, y) ist die Hand, die die Stiele hält."""
    orte = ((-3, -5), (3, -5), (0, -7))[:n]
    bild.rechteck(x, y - 4, 1, 5, STIEL)
    for k, (dx, dy) in enumerate(orte):
        bild.setze(x + (dx > 0) - (dx < 0), y - 2, STIEL)
        bluete(bild, x + dx, y + dy, k, f)


def leiter(bild):
    for i in range(5):                                  # Trittleiter: zwei Holme und drei Sprossen
        bild.setze(LX - 3 - i // 2, OBEN + 1 + i, HOLZ)
        bild.setze(LX + 2 + i // 2, OBEN + 1 + i, HOLZ)
    for y, b in ((OBEN + 1, 6), (OBEN + 3, 8)):
        bild.rechteck(LX - b // 2, y, b, 1, HOLZ)


def tisch(bild):
    bild.rechteck(VX - 5, 11, 11, 3, TUCH)              # der Tisch mit einem langen Tischtuch
    bild.figur(VX - 2, 7, ["vvvvv", ".vvv.", "vvvvv", "vvvvv"], {"v": VASE})


def gepflueckt(f):
    return sum(f >= t + 29 for t in RAKETEN)


def wichtel(bild, f):
    x, y = pfad(f, [(0, 21, 13), (STEIGT, 21, 13), (STEIGT + 5, LX - 3, 12), (STEIGT + 15, LX - 3, OBEN), (RUNTER, LX - 3, OBEN), (RUNTER + 10, LX - 3, 12), (GEHT, 20, 13), (SCHENKT, 25, 13), (ENDE, 25, 13)])
    laeuft = STEIGT <= f < STEIGT + 15 or RUNTER <= f < SCHENKT
    froh = f >= FREUT
    hopp = round(1.6 * abs(math.sin(f * 0.3))) if froh and (f < VASE_T or f >= FUNKELT) else 0
    x, y = round(x), round(y) - hopp
    bild.figur(x, y - 8, SCHRITT if laeuft and (f // 3) % 2 else WICHTEL, WF)
    n = gepflueckt(f)
    # rechts der Strauß
    if n and f < SCHENKT:
        hx, hy = x + 11, min(y, 11)
        bild.linie(x + 5, y - 2, hx - 1, hy, WF["g"])
        strauss(bild, hx, hy, n, f)
        bild.setze(hx, hy, WF["h"])
    # links greift er nach der Blüte
    for t in RAKETEN:
        if t + 12 <= f < t + 28:
            p = min(1, (f - t - 12) / 7) if f < t + 22 else max(0, 1 - (f - t - 22) / 6)
            hx = x - round(5 * p)
            bild.linie(x, y - 2, hx, y - 2, WF["g"])
            bild.setze(hx - 1, y - 2, WF["h"])
    return x, y


def raketen(bild, f):
    for k, t in enumerate(RAKETEN):
        u = f - t
        if 0 <= u < 6:                                  # der Funkenschweif steigt auf und wird zum Stiel
            y = 13 - round((13 - BY) * u / 6)
            bild.rechteck(BX, y, 1, min(5, 14 - y), FUNKE)
        elif 6 <= u < 22:
            lang = 8 if u < 12 else 6
            bild.rechteck(BX, BY, 1, lang, FUNKE if u < 16 else STIEL)
            bluete(bild, BX, BY, k, f, klein=1 if u < 9 else 0)
        elif 22 <= u < 29:                              # gepflückt und hinüber zum Strauß
            p = (u - 22) / 7
            x, y = BX + (LX + 7 - BX) * p, BY - 1 * math.sin(math.pi * p)
            bild.rechteck(round(x), round(y), 1, 6, STIEL)
            bluete(bild, round(x), round(y), k, f)


def oma(bild, f):
    links = f < VASE_T - 6
    x = 43 if f < VASE_T - 6 else 44
    hopp = 1 if FREUT <= f < VASE_T - 10 and (f // 5) % 2 or f >= FUNKELT and (f // 6) % 2 else 0
    bild.figur(x, 2 - hopp, OMA, OF, spiegeln=not links)
    if SCHENKT - 6 <= f < VASE_T - 6:
        hx = x - 6 if f >= SCHENKT else x - 2 - round(4 * (f - SCHENKT + 6) / 6)
        bild.linie(hx + 1, 9 - hopp, x, 9 - hopp, OF["v"])
        if f >= SCHENKT:
            strauss(bild, hx, 10 - hopp, 3, f)
        bild.setze(hx, 9 - hopp, OF["h"])
    elif VASE_T - 6 <= f < VASE_T + 4:                  # hinein in die Vase
        bild.linie(x + 7, 9, VX - 3, 8, OF["v"])
        strauss(bild, VX, 6 + min(3, (f - VASE_T + 6) // 2), 3, f)


def extra(bild, f, leer):
    leiter(bild)
    if f >= VASE_T + 4:
        strauss(bild, VX, 9, 3, f)
    tisch(bild)
    raketen(bild, f)
    oma(bild, f)
    wichtel(bild, f)
    if f >= FUNKELT:                                    # noch lange sprühen Funken aus der Vase
        for k in range(5):
            v = (f - FUNKELT + k * 7) % 34
            if v < 18 and f - FUNKELT >= v:
                w = math.pi * (0.15 + 0.7 * ((k * 3) % 5) / 4)
                x, y = VX + (3 + 0.45 * v) * math.cos(w) * 1.5, 4 - (2 + 0.35 * v) * math.sin(w) + 0.035 * v * v
                if x > 51 or y < 1.5:                   # nicht über Omas Gesicht
                    bild.setze(x, y, FARBEN[k % 3] if v % 4 else WEISS)


bilder = szene("kammer", [], [eff("herz", FREUT, 26, 20, 5)], ende=ENDE, hinten=hinten, extra=extra)
