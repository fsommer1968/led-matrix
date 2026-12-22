"""Am Hammerspiel haut der Hase, und das Licht steigt nur ein kleines Stück, dann der große Bär, und es reicht nicht ganz. Zuletzt hüpft die winzige Maus auf den Knopf, da schießt das Licht bis zur Glocke und platzt am Himmel als Feuerwerk."""
import math

from szene import blume, eff, gestalt, szene
from _buehne import draussen, weich

NAME = "kraftprobe"
TITEL = "Die Kraftprobe"
MODELL = "Opus 5.6"

HIMMEL = (22, 30, 104)
TURM, SKALA, KNOPF, PLATTE, GLOCKE, GLOCKE_H, LICHT = (200, 40, 60), (250, 240, 235), (255, 90, 60), (120, 125, 170), (255, 200, 40), (255, 245, 170), (255, 235, 70)
STIEL, HAMMER, HAMMER_D = (225, 165, 95), (240, 190, 60), (190, 130, 40)
B = {"b": (175, 105, 55), "d": (130, 74, 38), "m": (240, 205, 160), "k": (18, 12, 24), "w": (255, 255, 255)}
BAER = [".bb....bb.", ".bbbbbbbb.", ".bkbbbbkb.", ".bbmmmmbb.", ".bbmkkmbb.", "..bmmmmb..", ".bbbbbbbb.", "bbbmmmmbbb", "bbbmmmmbbb", ".bbmmmmbb.", ".bbbbbbbb.", ".ddd..ddd."]
FARBEN = [(255, 80, 90), (255, 215, 60), (90, 220, 255), (255, 120, 220), (110, 240, 120)]
TX, KX = 33, 25                                         # Turm (Mitte), Knopf (Mitte)
HASE = (4, 22, 34, 58)                                  # kommt, holt aus, schlägt, geht
BAERT = (64, 86, 98, 124)
MAUS = (128, 146, 158)
KLINGT, ENDE = 166, 248


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        b.rechteck(TX - 1, 3, 4, 11, TURM)
        b.rechteck(TX, 4, 2, 10, SKALA)
        b.rechteck(KX - 3, 13, TX - KX + 5, 1, PLATTE)


def hoehe(f):
    """Wie weit das Licht im Turm gestiegen ist, 0 bis 1."""
    for t, h in ((HASE[2], 0.36), (BAERT[2], 0.84)):
        u = f - t
        if 0 <= u < 24:
            p = u / 24
            return h * 4 * p * (1 - p)
    if MAUS[2] <= f < KLINGT:
        return (f - MAUS[2]) / (KLINGT - MAUS[2])
    return 0


def turm(bild, f):
    h = hoehe(f)
    y = round(13 - 9 * h)
    if h > 0.02:
        bild.rechteck(TX, y, 2, 14 - y, (255, 170, 60))
        bild.rechteck(TX, y, 2, 1, (255, 60, 40))
    else:
        bild.rechteck(TX, 13, 2, 1, (255, 60, 40))
    gedrueckt = any(t <= f < t + 6 for t in (HASE[2], BAERT[2], MAUS[2]))
    bild.rechteck(KX - 2, 12 + (1 if gedrueckt else 0), 4, 1, KNOPF)
    # die Glocke
    laeutet = KLINGT <= f < KLINGT + 50
    dx = (0, 1, 0, -1)[(f // 2) % 4] if laeutet else 0
    c = GLOCKE_H if laeutet and (f // 4) % 2 else GLOCKE
    bild.rechteck(TX + dx, 0, 2, 1, c)
    bild.rechteck(TX - 1 + dx, 1, 4, 1, c)
    bild.rechteck(TX - 2 + dx, 2, 6, 1, c)


def hammer(bild, x, y, winkel, lang):
    """Hammer mit Griff bei (x, y); winkel in Grad, 90 = senkrecht nach oben, 0 = waagerecht nach rechts."""
    w = math.radians(winkel)
    for k in range(lang * 2):
        bild.setze(x + k / 2 * math.cos(w), y - k / 2 * math.sin(w), STIEL)
    hx, hy = round(x + lang * math.cos(w)), round(y - lang * math.sin(w))
    if winkel > 45:
        bild.rechteck(hx - 2, hy - 1, 5, 3, HAMMER)
        bild.rechteck(hx - 2, hy + 1, 5, 1, HAMMER_D)
    else:
        bild.rechteck(hx - 1, hy - 2, 3, 5, HAMMER)
        bild.rechteck(hx - 1, hy - 2, 1, 5, HAMMER_D)


def schlag(f, zeiten):
    """Winkel des Hammers."""
    _, holt, haut, _ = zeiten
    if f < holt:
        return 70
    if f < haut - 3:
        return 70 + 45 * weich(f, holt, haut - 4)
    if f < haut:
        return 115 - 115 * (f - haut + 4) / 4
    return 0


def weg(f, zeiten, von, platz, ziel):
    """x der Figur: von links heran, nach dem Schlag hinter dem Turm vorbei nach rechts."""
    kommt, holt, haut, geht = zeiten
    if f < holt:
        return von + (platz - von) * min(1, max(0, (f - kommt) / (holt - 4 - kommt)))
    if f < geht:
        return platz
    return platz + (ziel - platz) * min(1, (f - geht) / 26)


def hase(bild, f):
    x = weg(f, HASE, -8, 14, 60)
    geht = f < HASE[1] - 4 or HASE[3] <= f < HASE[3] + 26
    z, c = gestalt("hase", "maennchen", (f // 6) % 2 if geht else 0)
    froh = f >= KLINGT
    hop = 1 if geht and (f // 4) % 2 or froh and (f // 5) % 2 else 0
    bild.figur(round(x) - 3, 14 - len(z) - hop, z, c, spiegeln=f >= HASE[3] + 26)
    if f < HASE[3]:
        hammer(bild, round(x) + 3, 9 - hop, schlag(f, HASE), 7)


def baer(bild, f):
    if f < BAERT[0]:
        return
    x = weg(f, BAERT, -8, 12, 47)
    geht = f < BAERT[1] - 4 or BAERT[3] <= f < BAERT[3] + 26
    hop = 1 if geht and (f // 5) % 2 or f >= KLINGT + 4 and (f // 6) % 2 else 0
    y = 14 - len(BAER) - hop
    bild.figur(round(x) - 5, y, BAER, B)
    if BAERT[2] + 14 <= f < KLINGT:                     # enttäuscht
        for ax in (round(x) - 3, round(x) + 2):
            bild.setze(ax, y + 1, B["d"])
    if f >= KLINGT:                                     # staunt mit hohen Tatzen
        bild.rechteck(round(x) - 6, y + 4, 1, 3, B["b"])
        bild.rechteck(round(x) + 5, y + 4, 1, 3, B["b"])
        bild.rechteck(round(x) - 1, y + 5, 2, 1, (170, 40, 60))
    if f < BAERT[3]:
        hammer(bild, round(x) + 5, 9 - hop, schlag(f, BAERT), 8)


def maus(bild, f):
    if f < MAUS[0]:
        return
    if f < MAUS[1]:
        x, y, geht = -6 + 20 * (f - MAUS[0]) / (MAUS[1] - MAUS[0]), 13, True
    elif f < MAUS[2]:                                   # ein großer Satz
        p = (f - MAUS[1]) / (MAUS[2] - MAUS[1])
        x, y, geht = 14 + (KX - 14) * p, 13 - 1 * p - 22 * p * (1 - p), False
    else:
        x, y, geht = KX, 12 - (1 if f >= KLINGT and (f // 5) % 2 else 0), False
    z, c = gestalt("maeuschen", "geht" if geht else "steht", (f // 4) % 2 if geht else 0)
    bild.figur(round(x) - 4, round(y) - len(z) + 1, z, c)


def extra(bild, f, leer):
    hase_hinten = f >= HASE[3]
    if hase_hinten:                                     # wer fertig ist, läuft hinter dem Turm vorbei
        hase(bild, f)
    if f >= BAERT[3]:
        baer(bild, f)
    bild.rechteck(TX - 1, 3, 4, 11, TURM)
    bild.rechteck(TX, 4, 2, 10, SKALA)
    turm(bild, f)
    for n, (dt, x, y) in enumerate(((2, 13, 4), (14, 5, 5), (26, 15, 5), (38, 7, 4), (48, 14, 4))):
        blume(bild, f, KLINGT + dt, x, y, FARBEN[n % 5], 4)
    if not hase_hinten:
        hase(bild, f)
    if f < BAERT[3]:
        baer(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("frage", HASE[2] + 10, 14, 20, 0), eff("frage", BAERT[2] + 12, 14, 20, 0), eff("stern", KLINGT, 10, TX + 6, 2), eff("herz", KLINGT + 50, 24, 40, 3)], ende=ENDE, hinten=hinten, extra=extra)
