"""Das Kind malt in der Silvesternacht mit der Wunderkerze Strich für Strich einen Hund in die Luft, und als die Linie sich schließt, wird er lebendig und tollt mit ihm durch den Schnee. Um Mitternacht springt er hoch, zerspringt in lauter Sterne und steht als funkelndes Sternbild am Himmel."""
import math

from szene import blume, eff, szene
from _pfad import pfad

NAME = "funkenhund"
TITEL = "Der Funkenhund"
MODELL = "Opus 5.6"

HIMMEL, STERN, SCHNEE, SCHATTEN = (5, 7, 38), (150, 150, 190), (235, 241, 255), (118, 134, 192)
KF = {"a": (255, 255, 255), "b": (255, 0, 0), "c": (214, 173, 143), "d": (50, 25, 10), "e": (0, 90, 255), "f": (255, 200, 0), "g": (60, 80, 170), "s": (70, 34, 8)}
KIND = ["....aa....", "...bbbb...", "...bbbb...", "...ccdc...", "...cccc...", "...eeee...", "...eeee...", "...eeee...", "...gggg...", "...s..s..."]
SCHRITT = KIND[:-1] + ["....ss...."]
# der Hund: o Umriss, i innen, r Schlappohr, k Auge
HF = {"o": (255, 215, 70), "i": (84, 38, 0), "r": (255, 110, 0), "k": (255, 255, 255)}
STEHT = [".........oooo...", ".o......rriiio..", "o.......rriikooo", "o......orriiiiio", ".oooooooriiioooo", "..oiiiiiiiiio...", "..oiiiiiiiiio...", "..oiooooooiio...", "..oio....oio....", "..ooo....ooo...."]
WEDELT = [STEHT[0], "o.......rriiio..", "o.......rriikooo", ".o.....orriiiiio"] + STEHT[4:]
RENNT = ([".........oooo...", "oo......rriiio..", ".oo.....rriikooo", "..o....orriiiiio", "..oooooiriiioooo", "..oiiiiiiiiio...", ".oiiiiiiiiiioo..", "oiooooooooooiio.", "ooo.........ooo."],
         [".........oooo...", ".o......rriiio..", "o.......rriikooo", "oo.....orriiiiio", ".oooooooriiioooo", "..oiiiiiiiiio...", "..oiiiiiiiiio...", "...oiooooooio...", "....oio.oio.....", "....ooo.ooo....."])
# der Strich, mit dem er gemalt wird: vom Nacken über Kopf, Brust, Bauch und Schwanz zurück zum Nacken
STRICH = [(8, 3), (8, 2), (8, 1), (9, 0), (10, 0), (11, 0), (12, 0), (13, 1), (13, 2), (14, 2), (15, 2), (15, 3), (15, 4), (14, 4), (13, 4), (12, 4), (12, 2),
          (9, 1), (9, 2), (9, 3), (12, 5), (12, 6), (12, 7), (11, 8), (11, 9), (10, 9), (9, 9), (9, 8), (9, 7), (8, 7), (7, 7), (6, 7), (5, 7), (4, 7),
          (4, 8), (4, 9), (3, 9), (2, 9), (2, 8), (2, 7), (2, 6), (2, 5), (1, 4), (0, 3), (0, 2), (1, 1), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3)]
BILD = [(8, 1), (10, 0), (13, 1), (15, 3), (12, 5), (12, 7), (11, 9), (9, 8), (6, 7), (4, 9), (2, 9), (2, 6), (0, 2), (4, 4)]     # hier sitzen die hellen Sterne des Sternbilds
LINIE = (120, 82, 14)
FUNKEN = ((255, 255, 230), (255, 230, 90), (255, 150, 0))
MALT, JE, HX, HY = 18, 1.5, 22, 3
LEBT = round(MALT + JE * len(STRICH))                   # der Strich ist zu
LOS, KEHRT, HALT, SPRUNG, PLATZT, FEST, ENDE = LEBT + 18, LEBT + 42, LEBT + 66, LEBT + 80, LEBT + 92, LEBT + 116, 252
SX, SY = 40, 1                                          # hier steht das Sternbild
KWEG = [(LEBT, 9, 0), (LOS + 2, 9, 0), (KEHRT, 30, 0), (KEHRT + 4, 30, 0), (HALT, 8, 0), (ENDE, 8, 0)]
HWEG = [(LEBT, HX, HY + 1), (LOS, HX, HY + 1), (KEHRT, 47, HY + 1), (KEHRT + 6, 47, HY + 1), (HALT + 2, 23, HY + 1), (SPRUNG, 23, HY + 1), (PLATZT, 36, 1)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((3, 2), (34, 1), (61, 6)):
            b.setze(x, y, STERN)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)


def sprueht(bild, f, x, y):
    """Funken der Wunderkerze."""
    for k in range(6):
        u = (f + k * 2) % 8
        w = k * 2.1 + (f + k * 2) // 8 * 1.7
        bild.setze(x + u * 0.42 * math.cos(w), y + u * 0.36 * math.sin(w) + u * u * 0.03, FUNKEN[min(2, u // 3)])
    bild.setze(x, y, FUNKEN[0])


def malstelle(f):
    i = min(len(STRICH) - 1, max(0, (f - MALT) / JE))
    a = STRICH[int(i)]
    return HX + a[0], HY + a[1]


def kind(bild, f):
    if f < LEBT:
        # rückt so mit, dass die Wunderkerze immer reicht (geglättet)
        x = sum(min(23, max(9, malstelle(f + d)[0] - 13)) for d in range(-5, 6)) / 11
        geht = abs(x - sum(min(23, max(9, malstelle(f + 1 + d)[0] - 13)) for d in range(-5, 6)) / 11) > 0.15
        links = False
        sx, sy = malstelle(f) if f >= MALT - 4 else (x + 12, 5)
    else:
        x = pfad(f, KWEG)[0]
        geht = LOS + 2 <= f < KEHRT or KEHRT + 4 <= f < HALT
        links = KEHRT + 2 <= f < HALT
        sx, sy = None, None
    x = round(x)
    hopp = 0
    if LEBT <= f < LOS or HALT <= f < SPRUNG or f >= FEST:
        hopp = round(1.4 * abs(math.sin((f - LEBT) * 0.33)))
    elif geht and f > LEBT:
        hopp = (f // 3) % 2
    form = SCHRITT if geht and (f // 3) % 2 else KIND
    bild.figur(x, 4 - hopp, form, KF, spiegeln=links)
    r = -1 if links else 1
    schulter = (x + (3 if links else 6), 9 - hopp)
    if f < LEBT:                                        # Arm und Wunderkerze zeigen zur Malstelle
        d = max(1, math.dist(schulter, (sx, sy)))
        hx, hy = round(schulter[0] + (sx - schulter[0]) * 3 / d), round(schulter[1] + (sy - schulter[1]) * 3 / d)
        bild.linie(schulter[0] + 1, schulter[1], hx, hy, KF["e"])
        bild.linie(hx, hy, round(sx), round(sy), (150, 150, 165))
        bild.setze(hx, hy, KF["f"])
        sprueht(bild, f, sx, sy)
    else:                                               # beide Arme hoch, in der Hand die Wunderkerze
        for s in (1, -1):
            ax = x + (7 if s > 0 else 2)
            bild.setze(ax, 9 - hopp, KF["e"])
            bild.setze(ax + s, 8 - hopp, KF["e"])
            bild.setze(ax + s, 7 - hopp, KF["f"])
        ax = x + (7 if r > 0 else 2) + r
        bild.linie(ax, 6 - hopp, ax + r, 4 - hopp, (150, 150, 165))
        sprueht(bild, f, ax + r, 3 - hopp)


def hund(bild, f):
    if f < LEBT:
        n = int((f - MALT) / JE) + 1
        for k, (dx, dy) in enumerate(STRICH[:max(0, n)]):
            frisch = n - k < 5
            bild.setze(HX + dx, HY + dy, FUNKEN[0] if frisch or (k * 7 + f // 3) % 13 == 0 else HF["r"] if k in (17, 18, 19) else HF["o"])
        return
    if f >= PLATZT:
        return
    x, y = pfad(f, HWEG)
    links = KEHRT + 2 <= f < HALT + 2 or HALT + 2 <= f < SPRUNG
    if LOS <= f < KEHRT or KEHRT + 6 <= f < HALT + 2 or f >= SPRUNG:
        k = (f // 3) % 2 if f < SPRUNG else 0
        form = RENNT[k]
        if f < SPRUNG:
            y -= 1 - k
    else:
        form = STEHT if (f // 3) % 2 else WEDELT
        y -= round(1.5 * abs(math.sin((f - LEBT) * 0.4))) if f >= HALT or f < LEBT + 14 else 0
    x, y = round(x), round(y) + 10 - len(form)
    if f < LEBT + 4:                                    # ein Blitz, dann lebt er
        farben = {c: (255, 255, 230) for c in HF}
    else:
        farben = HF
    if LOS <= f < HALT + 2 or f >= SPRUNG:              # er zieht Funken hinter sich her, nie über das Kind
        for k in range(6):
            u = (f + k * 3) % 9
            fx, fy = x + (17 + u if links else -1 - u), y + 3 + (k * 5 + (f + k * 3) // 9) % 6
            if bild.hole(fx, fy) == HIMMEL:
                bild.setze(fx, fy, FUNKEN[min(2, u // 3)])
    bild.figur(x, y, form, farben, spiegeln=links)
    for k in range(5):                                  # Funken glimmen in seinem Fell
        dx, dy = (3, 5, 7, 9, 11)[k], 5 + (k * 2 + f // 4) % 2
        if (f // 4 + k * 2) % 5 < 2 and bild.hole(x + dx, y + dy) == HF["i"]:
            bild.setze(x + dx, y + dy, FUNKEN[2 if (f // 4 + k) % 2 else 1])
    for k in range(3):                                  # und es knistert am Umriss
        dx, dy = STRICH[(f // 3 * 11 + k * 19) % len(STRICH)]
        if bild.hole(x + dx, y + dy) == HF["o"]:
            bild.setze(x + dx, y + dy, FUNKEN[0])


def sterne(bild, f):
    if f < PLATZT:
        return
    u = f - PLATZT
    if u < 5:
        bild.kreis(44, 6, 2 + u, (255, 255, 230) if u < 3 else (255, 200, 60))
    p = min(1, max(0, (f - PLATZT - 12) / (FEST - PLATZT - 12)))
    p = p * p * (3 - 2 * p)
    if p == 1:                                          # eine zarte Linie verbindet die Sterne: da ist er wieder
        for dx, dy in STRICH:
            bild.setze(SX + dx, SY + dy, LINIE)
    for k, (dx, dy) in enumerate(BILD):
        w = math.atan2(dy - 5, (dx - 7.5) * 0.6)        # jeder fliegt nach außen und kommt auf demselben Weg zurück
        r = min(1, 0.25 + u * 0.07) * (0.72 if k % 3 == 1 else 1)
        ax, ay = 46 + 16 * r * math.cos(w), 6 + 6.5 * r * math.sin(w)
        x, y = ax + (SX + dx - ax) * p, ay + (SY + dy - ay) * p
        bild.setze(x, y, FUNKEN[0] if (f // 5 + k) % 3 else (255, 200, 40))
        if p < 0.8 and u > 2:
            bild.setze(x + 1, y, FUNKEN[1])
    if p == 1:                                          # das Auge zwinkert
        bild.setze(SX + 12, SY + 2, (120, 220, 255) if (f // 9) % 4 else HIMMEL)


def extra(bild, f, leer):
    blume(bild, f, HALT - 8, 59, 5, (255, 40, 90), 4)
    blume(bild, f, HALT - 4, 50, 3, (60, 200, 255), 3)
    blume(bild, f, FEST - 4, 29, 5, (60, 255, 90), 4)
    blume(bild, f, FEST + 12, 24, 4, (255, 40, 160), 3)
    kind(bild, f)
    hund(bild, f)
    sterne(bild, f)


bilder = szene("kammer", [], [eff("ausruf", LEBT + 3, 14, 8, 0)], ende=ENDE, hinten=hinten, extra=extra)
