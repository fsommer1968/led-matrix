"""Die Biene hat sich im Winter verflogen, entdeckt am Fenster lauter Blumen und will naschen, doch es sind Eisblumen, und ihr wird ganz kalt. Da stellt das Kind eine echte rote Blüte aufs Fensterbrett."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "eisblumenbiene"
TITEL = "Die Eisblumenbiene"
MODELL = "Opus 5.6"

WAND, FUGE, RAHMEN, GLAS, WARM, SIMS, SIMS_D = (150, 70, 62), (120, 52, 50), (245, 245, 255), (40, 44, 120), (110, 74, 130), (240, 245, 255), (175, 190, 230)
EIS, EIS_H = (140, 205, 255), (235, 248, 255)
B = {"y": (255, 205, 0), "k": (24, 18, 34), "w": (225, 240, 255), "o": (255, 255, 255)}
BIENE = ["..ww.ww....", ".wwwwww....", "..wwwwyyk..", ".ykykyyyoyk", "kykykyyykyy", ".ykykyyyyy.", "..k..k.k..."]
KALT = {"y": (120, 180, 230), "k": (40, 60, 120), "w": (225, 240, 255), "o": (255, 255, 255)}
K = {"h": (120, 62, 30), "s": (255, 210, 175), "k": (30, 20, 40), "r": (225, 60, 80), "g": (50, 170, 90), "p": (255, 150, 150)}
KIND = [".hhhhhh.", "hhhhhhhh", "hsssssh.", "hskssks.", ".ssssss.", ".pssrsp.", "..ssss..", ".gggggg."]
BLUETE = ["..r.r..", ".rrrrr.", "rrryrrr", ".rrrrr.", "..r.r..", "...g...", ".g.g...", "..gg...", ".ttttt.", "..ttt.."]
T = {"r": (255, 40, 70), "y": (255, 225, 70), "g": (50, 180, 70), "t": (225, 120, 50)}
FX, FB = 14, 27                                         # Fenster: linke Kante des Glases, Breite
BLUMEN = [(4, 3, 12), (12, 5, 0), (20, 3, 24), (24, 8, 36)]   # (x im Glas, y, Bild) der Eisblumen
DA, NASCHT, FRIERT, KIND_DA, STELLT, STEHT, FLIEGT, SITZT, ENDE = 46, 58, 72, 100, 126, 140, 150, 168, 232


def hinten(bild, f, leer):
    licht = f >= KIND_DA - 4
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)
        b.rechteck(0, 4, 64, 1, FUGE)
        b.rechteck(0, 9, 64, 1, FUGE)
        b.rechteck(FX - 2, 0, FB + 4, 13, RAHMEN)
        b.rechteck(FX, 0, FB, 12, WARM if licht and b is bild else GLAS)
        b.rechteck(FX - 4, 13, 46, 1, SIMS)
        b.rechteck(FX - 4, 14, 46, 1, SIMS_D)


def eisblume(bild, x, y, w):
    """Eine Eisblume wächst: w von 0 bis 1."""
    r = round(3 * w)
    bild.rechteck(x, y, 1, 12 - y, EIS)
    for k in range(1, r + 1):
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            bild.setze(x + dx * k, y + dy * k, EIS_H if k == r else EIS)
        if k < r:
            for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                bild.setze(x + dx * k, y + dy * k, EIS)
    bild.setze(x, y, EIS_H)
    if w > 0.8:                                         # Blättchen am Stiel
        bild.setze(x - 1, 10, EIS)
        bild.setze(x + 1, 9, EIS)


def kind(bild, f):
    if f < KIND_DA:
        return
    hoch = round(8 * weich(f, KIND_DA, KIND_DA + 12))
    x, y = FX + 15, 12 - hoch
    z = list(KIND)
    if f >= SITZT and (f // 16) % 2 or f % 54 in (3, 4, 5):
        z[3] = "hsssssss"[:7] + "."
    if hoch:
        bild.figur(x, y, z[:hoch], K)
    if f >= SITZT:
        bild.rechteck(x + 3, y + 5, 3, 1, K["r"])


def bluete(bild, f):
    if f < STELLT:
        return
    p = weich(f, STELLT, STEHT)                         # das Kind schiebt sie nach draußen auf den Sims
    bild.figur(round(FX + 23 + 8 * p), 3, BLUETE, T)


def biene_ort(f):
    if f < DA:                                          # sie taumelt heran
        p = f / DA
        return -8 + (FX + 5 + 8) * p, 7 - 3 * p + 2 * math.sin(f * 0.3), False
    if f < FLIEGT:
        u = f - FRIERT
        zittert = (f // 2) % 2 if f >= FRIERT else 0
        if f >= FRIERT:                                 # steif sinkt sie auf den Sims
            return FX + 5 + zittert, 4 + 3.2 * weich(f, FRIERT + 6, FRIERT + 20), False
        return FX + 5 + (1 if f >= NASCHT and (f // 4) % 2 else 0), 4 + 0.6 * math.sin(f * 0.4), False
    if f < SITZT:
        p = weich(f, FLIEGT, SITZT)
        return FX + 5 + (50 - FX - 5) * p, 7.2 - 6.2 * p - 8 * p * (1 - p), False
    return 50, 1 + (1 if (f // 14) % 2 else 0), True


def biene(bild, f):
    x, y, sitzt = biene_ort(f)
    x, y = round(x), max(0, round(y))
    kalt = weich(f, FRIERT, FRIERT + 24) - weich(f, STEHT, FLIEGT)
    z = list(BIENE)
    if not (FRIERT + 8 <= f < FLIEGT) and (f // 2) % 2:   # Flügelschlag
        z[0], z[1] = "...........", "..ww.ww...."
    grenze = 11 * kalt
    for dy, r in enumerate(z):                          # die Kälte kriecht von der Nase her über sie
        for dx, ch in enumerate(r):
            if ch != ".":
                xx = 10 - dx if sitzt else dx
                bild.setze(x + xx, y + dy, (KALT if dx >= 11 - grenze else B)[ch])


def extra(bild, f, leer):
    for x, y, t in BLUMEN:
        if x > 14 and f >= KIND_DA + 6:                 # der warme Atem des Kindes taut sie weg
            continue
        if f >= t:
            eisblume(bild, FX + x, y, weich(f, t, t + 14))
    kind(bild, f)
    bild.rechteck(FX + FB, 0, 2, 13, RAHMEN)
    bluete(bild, f)
    biene(bild, f)


bilder = szene("kammer", [], [eff("herz", DA - 6, 18, 33, 5), eff("frage", FRIERT + 4, 18, 32, 2), eff("herz", SITZT + 6, 24, 38, 5), eff("herz", SITZT + 34, 24, 38, 5)], ende=ENDE, hinten=hinten, extra=extra)
