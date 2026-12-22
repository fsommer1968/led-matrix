"""Oma strickt einen Pullover, und der Faden kommt geradewegs vom Schaf, das ahnungslos sein Heu kaut. Mit jeder Reihe wird der Pullover größer und das Schaf dünner, bis es nackt dasteht und bibbert, da wirft Oma ihm den fertigen Ringelpullover über."""
import math

from szene import eff, gestalt, szene

NAME = "schafpulli"
TITEL = "Pullover vom Schaf"
MODELL = "Opus 5.6"

WAND, KANTE, DIELE = (52, 24, 52), (150, 80, 24), (84, 40, 10)
WOLLE, WOLLE_D, HAUT, HAUT_D = (250, 242, 222), (196, 184, 176), (255, 150, 140), (214, 104, 104)
ROT, NADEL, HEU = (235, 24, 50), (190, 215, 240), (240, 184, 30)
OMA, OF = gestalt("oma")
SF = {"f": (136, 116, 128), "d": (96, 78, 92), "k": (10, 8, 16), "e": (255, 255, 255), "w": WOLLE}
KOPF = [".ww....", "dfffff.", "dffkfff", ".ffffff", "..ffff."]     # Blick nach rechts zum Heu
KOPF_KAUT = [".ww....", "dfffff.", "dffkfff", ".fffff.", "..fffff"]
KOPF_SCHRECK = [".ww....", "dfeeff.", "dfekfff", ".ffffff", "..fddf."]
KOPF_FROH = [".ww....", "dfffff.", "dfkkfff", ".ffffff", "..fddf."]
# der Pullover Reihe für Reihe: Weiß vom Schaf, dazwischen rote Ringel
PULLI = ["wwwwwwwwwwwww", "rrrrrrrrrrrrr", "www.wwwww.www", "www.rrrrr.www", "....wwwww....", "....rrrrr....", "....wwwww...."]
PX, PY = 15, 7                                          # linke obere Ecke des Pullovers an der Nadel
CX, CY = 46, 8                                          # Mitte des Schafs
LOS, JE, NACKT, FLIEGT, AN, ENDE = 14, 17, 135, 164, 178, 226


def reihen(f):
    """Wie viele Reihen fertig sind (0 bis 7)."""
    return min(7, max(0, (f - LOS) / JE))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, DIELE)


def oval(bild, rx, ry, farbe, unten=None, dx=0, dy=0):
    for y in range(-6, 7):
        q = 1 - (y / (ry + 0.35)) ** 2
        if q > 0:
            h = int(rx * math.sqrt(q) + 0.5)
            bild.rechteck(CX - h + dx, CY + y + dy, 2 * h + 1, 1, unten if unten and y >= ry - 1 else farbe)


def schaf(bild, f):
    fehlt = reihen(f) / 7
    friert = NACKT <= f < AN
    traegt = f >= AN
    dx = (f // 2) % 2 if friert and f > NACKT + 8 else 0
    dy = -round(2.2 * abs(math.sin((f - AN) * 0.22))) if traegt and f > AN + 6 else 0
    beinfarbe = SF["f"]
    for x in (-5, -2, 2, 5):                            # Beine
        bild.rechteck(CX + x + dx, CY + 2 + dy, 1, 4, beinfarbe)
    if not traegt:
        oval(bild, 6, 2, HAUT, HAUT_D, dx)              # der nackte Schafbauch und der dünne Hals
        for i in range(4):
            bild.rechteck(CX + 4 + i + dx, CY - 1 - i, 2, 2, HAUT)
        if fehlt < 1:                                   # darum herum die Wolle, die immer weniger wird
            rx, ry = 6 + 4.2 * (1 - fehlt), 2 + 3.4 * (1 - fehlt)
            oval(bild, rx, ry, WOLLE, WOLLE_D)
            oben = int(ry + 0.35)                       # Löckchen obenauf
            breit = int(rx * math.sqrt(1 - (oben / (ry + 0.35)) ** 2) + 0.5)
            for x in (-4, 0, 4):
                if abs(x) < breit and fehlt < 0.75:
                    bild.rechteck(CX + x - 1, CY - oben - 1, 2, 1, WOLLE)
        else:
            bild.setze(CX - 7 + dx, CY - 1, HAUT)       # Stummelschwänzchen
    else:
        for y in range(-3, 4):                          # der Pullover sitzt
            h = (6, 7, 7, 7, 7, 7, 6)[y + 3]
            bild.rechteck(CX - h, CY + y + dy, 2 * h + 1, 1, ROT if (y + 3) % 2 else WOLLE)
        bild.rechteck(CX + 5, CY - 4 + dy, 4, 2, ROT)   # Rollkragen
        for x in (2, 5):                                # Ärmel an den Vorderbeinen
            bild.rechteck(CX + x, CY + 3 + dy, 1, 2, WOLLE)
        bild.setze(CX - 8, CY - 1 + dy, HAUT)
    # Kopf
    if traegt:
        k = KOPF_FROH
    elif friert:
        k = KOPF_SCHRECK
    else:
        k = KOPF_KAUT if (f // 6) % 2 else KOPF
    links = NACKT <= f < FLIEGT + 4 and f > NACKT + 4   # es schaut sich nach seiner Wolle um
    bild.figur(CX + 6 + dx - (1 if links else 0), CY - 6 + dy, k, SF, spiegeln=links)


def oma(bild, f):
    bild.figur(0, 1, OMA, OF)
    n = reihen(f)
    if f < FLIEGT:
        ganz, bruch = int(n), n - int(n)
        for i in range(ganz):
            bild.figur(PX, PY + i, [PULLI[i]], {"w": WOLLE, "r": ROT})
        if ganz < 7 and f >= LOS:                       # die Reihe, an der sie gerade strickt
            teil = PULLI[ganz][:max(1, round(13 * bruch))]
            bild.figur(PX, PY + ganz, [teil], {"w": WOLLE, "r": ROT})
        # Nadeln
        bild.rechteck(13, PY - 1, 17, 1, NADEL)
        w = (f // 3) % 2 if LOS <= f < NACKT - 3 else 0
        bild.linie(13, 9, 20, 3 + w, NADEL)
        bild.rechteck(13, 8, 2, 2, OF["c"])
        if LOS <= f < NACKT - 3:                        # der Faden, geradewegs vom Schaf
            r = round(6 + 4.2 * (1 - n / 7))
            bild.linie(PX + 14, PY - 1, CX - r, CY - (f // 3) % 2, WOLLE)
        if ganz < 6:                                    # das rote Knäuel für die Ringel wird auch kleiner
            bild.figur(29, 10 + ganz // 2, ([".rr.", "rrrr", "rrrr", ".rr."], [".rr.", "rrrr", "rrrr"], ["rr", "rr"])[ganz // 2], {"r": ROT})
    elif f < AN:                                        # hui, der Pullover fliegt hinüber
        p = (f - FLIEGT) / (AN - FLIEGT)
        x, y = PX + (CX - 6 - PX) * p, PY + (4 - PY) * p - 20 * p * (1 - p)
        bild.figur(round(x), max(0, round(y)), PULLI, {"w": WOLLE, "r": ROT})


def extra(bild, f, leer):
    for x, y, b in ((58, 11, 6), (56, 13, 8)):          # der Heuhaufen
        bild.rechteck(x, y, b, 2, HEU)
    schaf(bild, f)
    oma(bild, f)
    if NACKT + 8 <= f < FLIEGT + 4 and (f // 5) % 2:            # bibber, bibber
        for x in (CX - 10, CX + 10):
            bild.rechteck(x, CY, 1, 2, (150, 200, 255))


bilder = szene("kammer", [], [eff("ausruf", NACKT + 2, 16, 44, 0), eff("herz", AN + 8, 34, 33, 5)], ende=ENDE, hinten=hinten, extra=extra)
