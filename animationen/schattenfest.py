"""Kater, Hund und Maus sind vor Mitternacht eingeschlafen, da richten sich an der Wand ihre Schatten auf, setzen sich Hütchen auf und tanzen. Bis der Kater ein Auge aufmacht, da liegen alle Schatten sofort wieder still."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich

NAME = "schattenfest"
TITEL = "Das Schattenfest"
MODELL = "Opus 5.6"

WAND, WAND_H, SCHATTEN, BODEN, BODEN_D = (196, 118, 52), (228, 152, 74), (52, 20, 44), (110, 56, 30), (70, 34, 22)
# die drei Schläfer vorn auf dem Boden (Blick nach rechts)
KATER = ["........o.o.", ".ooooo.oooo.", "ooooooooKoKo", "owoowoooooow"]
HUND = [".........bww.", ".wwwwww.bbwww", "wwwwwwwwbwKwk", "wwwwwwwwwwwww"]
MAUS = ["....aa..", ".ggaag..", "gggggKga", "aggggggg"]
FARBEN = {"o": (255, 120, 20), "w": (255, 250, 235), "K": (70, 30, 30), "b": (130, 70, 35), "k": (20, 15, 25), "g": (170, 172, 192), "a": (255, 120, 160)}
# ihre Schatten: flach an der Wand, dann aufrecht in zwei Tanzschritten
AUF = [
    [["..s...s..", "..sssss..", "..sssss..", "...sss...", "sssssssss", "..sssss..", "..sssss..s", "..ss.sss.", ".ss...ss."], ["..s...s..", "..sssss..", "s.sssss.s", ".s.sss.s.", "..sssss..", "..sssss..", ".sssssss.", ".s.ss.ss.", "...ss..ss"]],
    [[".sssssss.", "sssssssss", "ss.sss.ss", "s..sss..s", "sssssssss", "..sssss..", "..sssss..", "..ss.ss..", ".sss.sss."], [".sssssss.", "sssssssss", "ss.sss.ss", ".s.sss.s.", ".sssssss.", "s.sssss.s", "..sssss..", ".sss.ss..", "....sss.."]],
    [["ss...ss..", "ss.s.ss..", ".sssss...", ".sssss...", "..sss...s", "sssssss.s", "..ssssss.", ".ss.ss..."], ["ss...ss..", "ss.s.ss..", ".sssss...", ".sssss..s", "s.sss.s.s", ".sssss.s.", "..sssss..", "..s..ss.."]],
]
ORTE = [12, 33, 53]                                     # Mitte der Schläfer
STEHTAUF, HUT, TANZ, WACH, FLACH, SCHAUT, NOCHMAL, ENDE = (34, 44, 54), 70, 84, 178, 184, 190, 214, 248
FEST = [(255, 60, 90), (60, 220, 255), (120, 240, 100)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 0, 64, 2, WAND_H)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, BODEN_D)


def schatten(bild, f):
    c = {"s": SCHATTEN}
    for n, x0 in enumerate(ORTE):
        t = STEHTAUF[n]
        hoch = weich(f, t, t + 12)
        if f >= FLACH - 4:
            hoch = max(0, 1 - (f - FLACH + 4) / 4)
        if n == 2 and f >= NOCHMAL:                     # einer lugt noch einmal hervor
            hoch = weich(f, NOCHMAL, NOCHMAL + 8)
        if hoch < 0.1:                                  # flach: nur ein Hügel hinter dem Schläfer
            breit = (6, 7, 4)[n]
            bild.rechteck(x0 - breit, 9, 2 * breit + 1, 4, SCHATTEN)
            bild.rechteck(x0 - breit + 2, 8, 2 * breit - 3, 1, SCHATTEN)
            continue
        schritt, dx, hopp = 0, 0, 0
        if TANZ <= f < WACH:
            u = f - TANZ
            schritt = (u // 9 + n) % 2
            dx = round(3 * math.sin(u * 0.105))
            hopp = round(1.4 * abs(math.sin(u * math.pi / 9)))
        elif n == 2 and f >= NOCHMAL + 8:
            schritt = (f // 9) % 2
        z = AUF[n][schritt]
        zeigen = max(1, round(len(z) * hoch))
        fuss = 11 - hopp
        x = x0 - (len(z[0]) // 2 if n < 2 else 3) + dx
        for dy, r in enumerate(z[:zeigen]):
            bild.figur(x, fuss - zeigen + 1 + dy, [r], c)
        if HUT + 4 * n <= f < WACH or n == 2 and f >= NOCHMAL:           # ein buntes Hütchen
            fall = max(0, 1 - (f - HUT - 4 * n) / 8) if f < WACH else 0
            hy = fuss - len(z) + (1 if n < 2 else 2) - round(6 * fall)
            hx = x + (4, 4, 3)[n]
            bild.rechteck(hx - 1, hy, 3, 1, FEST[n])
            bild.setze(hx, hy - 1, FEST[n])


def schlaefer(bild, f):
    for n, (z, x0) in enumerate(zip((KATER, HUND, MAUS), ORTE)):
        atmet = 1 if (f // 16 + n) % 2 and not WACH <= f < NOCHMAL else 0
        y = 14 - len(z) + 1
        x = x0 - len(z[0]) // 2
        c = FARBEN
        reihen = list(z)
        if atmet:                                       # der Rücken hebt sich
            bild.figur(x, y, [reihen[1].replace("K", "o")[:6]], c) if n < 2 else None
        bild.figur(x, y, reihen, c)
        if n == 0 and WACH <= f < NOCHMAL:              # ein Auge geht auf und schaut hin und her
            q = 0 if f < SCHAUT + 8 else 1
            bild.rechteck(x + 7, y + 1, 2, 2, (255, 255, 255))
            bild.setze(x + 7 + q, y + 2, (20, 120, 40))


def extra(bild, f, leer):
    schatten(bild, f)
    schlaefer(bild, f)
    if f < STEHTAUF[0] + 6:
        schnarchen(bild, f, 21, 5, (255, 240, 200))
    elif f >= NOCHMAL - 4:
        schnarchen(bild, f, 21, 5, (255, 240, 200))


NOTEN = [eff("note", TANZ + 4 + 22 * k, 20, (22, 43, 3, 43)[k], 3) for k in range(4)]
bilder = szene("kammer", [], [eff("ausruf", WACH, 14, 20, 2), *NOTEN], ende=ENDE, hinten=hinten, extra=extra)
