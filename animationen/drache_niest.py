"""Der kleine Drache bestaunt im verschneiten Dorf einen prächtigen Schneemann, bis ihm eine Schneeflocke auf der Nase landet und er heftig niesen muss. Die Flamme schmilzt den Schneemann zu einer Pfütze, und der Drache rollt schuldbewusst drei neue Kugeln und setzt ihm den Hut wieder auf."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "drache_niest"
TITEL = "Hatschi!"
MODELL = "Opus 5.5"

WAND, DACH, FENSTER = (40, 40, 75), (220, 230, 250), (255, 200, 0)
KUGEL, SCHATTEN, PFUETZE = (235, 240, 255), (165, 180, 220), (70, 130, 230)
FLAMME, GLUT, FLOCKE, TROPFEN = (255, 90, 0), (255, 210, 0), (240, 245, 255), (90, 170, 255)
SM = 34                                             # linke Kante des Schneemanns
DRACHE = gestalt("drache")
SCHNEEMANN = gestalt("schneemann")
HUT = (SCHNEEMANN[0][:3], SCHNEEMANN[1])
RUMPF = SCHNEEMANN[0][3:]
DX = 22                                             # dort bleibt der Drache stehen
FLOCKE_AB, HOLT, NIEST, SCHMILZT, WEG = 50, 66, 78, 82, 112
K1, K2, K3, HUT_AUF = 130, 158, 182, 204
# drei neue Kugeln: (Beginn, Startkante, Endkante, Durchmesser, Ziel oben links nach dem Heben)
KUGELN = ((K1, 18, 35, 6, None), (K2, 20, 28, 4, (36, 5)), (K3, 22, 29, 3, (36, 3)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x0 in (0, 54):                              # zwei Häuser im Dorf
            b.rechteck(x0, 7, 10, 6, WAND)
            for i in range(4):
                b.rechteck(x0 + 1 + i, 6 - i, 8 - 2 * i, 1, DACH)
            b.rechteck(x0 + 4, 9, 2, 2, FENSTER)


def kugel(bild, x, oben, d, f=0, rollt=False):
    r = d / 2
    for yy in range(d):
        for xx in range(d):
            if (xx + 0.5 - r) ** 2 + (yy + 0.5 - r) ** 2 <= r * r + 0.3:
                bild.setze(x + xx, oben + yy, SCHATTEN if yy == d - 1 or xx == d - 1 else KUGEL)
    if rollt and d >= 3:                                # ein Fleck zeigt, dass sie rollt
        w = f / 2
        bild.setze(round(x + r - 0.5 + (r - 1) * math.cos(w)), round(oben + r - 0.5 + (r - 1) * math.sin(w)), SCHATTEN)


def schneemann(bild, f):
    if f < SCHMILZT:
        bild.figur(SM, 2, *SCHNEEMANN, spiegeln=True)
        return
    m = min(1, (f - SCHMILZT) / (WEG - SCHMILZT))
    breit = 4 + round(8 * m)                            # die Pfütze wächst
    bild.rechteck(39 - breit // 2, 13, breit, 1, PFUETZE)
    tief = round(10 * m)                                # der Rumpf sinkt in die Pfütze
    for i, zeile in enumerate(RUMPF):
        y = 5 + i + tief
        if y <= 12:
            bild.figur(SM, y, [zeile], SCHNEEMANN[1], spiegeln=True)
    if f < HUT_AUF:                                     # der Hut sinkt mit und kippt zur Seite
        if m < 1:
            bild.figur(SM, 2 + tief, *HUT, spiegeln=True)
        else:
            bild.figur(SM + 9, 10, *HUT, spiegeln=True)
            bild.setze(34, 12, (255, 150, 0))           # die Möhre liegt im Wasser


def drache(bild, f):
    zeilen, farben = DRACHE
    if f < 30:                                          # kommt herein
        x = round(pfad(f, [(0, -8, 0), (30, DX, 0)])[0])
        bild.figur(x, 6, gestalt("drache", "geht", (f // 4) % 2)[0], farben)
        return
    if HOLT <= f < NIEST:                               # holt Luft und reckt den Kopf
        bild.figur(DX - 1, 5, zeilen, farben)
        return
    if NIEST <= f < NIEST + 4:
        bild.figur(DX + 1, 6, zeilen, farben)
        return
    if WEG <= f < K1:                                   # duckt sich schuldbewusst
        bild.figur(DX, 7, zeilen[:-1], farben)
        u = f - WEG
        if u < 12:
            bild.setze(DX + 2, 6 + u // 3, TROPFEN)
        return
    x = DX
    geht = False
    for t, x0, x1, d, hoch in KUGELN:
        if t <= f < t + 6:                              # zurück, frischen Schnee holen
            vorher = KUGELN[KUGELN.index((t, x0, x1, d, hoch)) - 1][2] - 8 if t != K1 else DX
            x, geht = round(vorher + (x0 - 8 - vorher) * (f - t) / 6), True
        elif t + 6 <= f < t + 20:                       # schiebt die Kugel vor sich her
            x, geht = round(x0 - 8 + (x1 - x0) * (f - t - 6) / 14), True
        elif f >= t + 20:
            x = x1 - 8
    bild.figur(x, 6, gestalt("drache", "geht", (f // 3) % 2)[0] if geht else zeilen, farben)


def neue_kugeln(bild, f):
    for t, x0, x1, d, hoch in KUGELN:
        if f < t + 6:
            continue
        if f < t + 20:
            p = (f - t - 6) / 14
            g = max(1, round(1 + (d - 1) * p))
            kugel(bild, round(x0 + (x1 - x0) * p), 14 - g, g, f, rollt=True)
        elif hoch is None:
            kugel(bild, x1, 14 - d, d)
        elif f < t + 24:                                # mit der Schnauze hinaufgestupst
            p = (f - t - 20) / 4
            kugel(bild, round(x1 + (hoch[0] - x1) * p), round(14 - d + (hoch[1] - 14 + d) * p - 4 * p * (1 - p)), d)
        else:
            kugel(bild, *hoch, d)


def extra(bild, f, leer):
    schneemann(bild, f)
    if f >= K1:
        neue_kugeln(bild, f)
    if f >= HUT_AUF:                                    # der Hut fliegt auf den neuen Kopf
        p = min(1, (f - HUT_AUF) / 6)
        bild.figur(round(SM + 9 - 10 * p), round(10 - 10 * p - 3 * math.sin(math.pi * p)), *HUT, spiegeln=True)
        if p == 1:
            bild.setze(35, 4, (255, 150, 0))
            bild.setze(36, 3, (40, 40, 50))
    drache(bild, f)
    if FLOCKE_AB <= f < HOLT:                           # eine Flocke landet auf der Nase
        p = min(1, (f - FLOCKE_AB) / 12)
        bild.setze(round(33 - 3 * p + math.sin(f / 3)), round(8 * p), FLOCKE)
    if NIEST <= f < NIEST + 14:                         # Hatschi: ein Feuerstoß
        lang = min(10, (f - NIEST) * 3)
        for k in range(lang):
            x = DX + 9 + k
            bild.setze(x, 9, GLUT if (k + f) % 3 else FLAMME)
            if k > 1:
                bild.setze(x, 8 + (k + f) % 2 * 2, FLAMME)


bilder = szene("kammer", [],
    [eff("herz", 32, 18, DX + 3, 3), eff("ausruf", NIEST + 2, 14, DX + 2, 1),
     eff("rauch", SCHMILZT + 4, 26, 39, 8), eff("herz", HUT_AUF + 8, 26, 30, 4)],
    ende=240, hinten=hinten, extra=extra)
