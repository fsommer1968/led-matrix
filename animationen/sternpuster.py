"""Der kleine Engel muss niesen und pustet aus Versehen alle Sterne am Himmel aus. Da holt er sich beim Mond ein bisschen Licht und zündet einen nach dem anderen wieder an."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "sternpuster"
TITEL = "Der Sternpuster"
MODELL = "Opus 5.6"

HIMMEL, AN, KERN, AUS, MOND, DUNKEL = (4, 5, 26), (255, 205, 0), (255, 245, 170), (48, 54, 105), (255, 225, 110), (60, 30, 0)
LUFT = (150, 200, 255)
STERN = ["..s..", "sskss", ".sss.", ".s.s."]
STERNE = ((23, 0), (32, 1), (41, 0), (50, 1), (59, 0))    # Mitte, oberste Zeile
# Mondsichel mit Gesicht nach rechts, oben links am Himmel
SICHEL = ["...mmm...", ".mmmm....", "mmmm.....", "mmkm.....", "mmmmm....", "mmmm.....", "mmmr.....", ".mmmm....", "...mmm..."]
EF = {"y": (255, 220, 60), "g": (255, 140, 0), "h": (225, 180, 150), "k": (20, 10, 20), "m": (190, 0, 30), "w": (245, 245, 255), "f": (90, 160, 255), "r": (255, 110, 110)}
KOPF = {"an": ["..yyy...", "........", "..gggg..", ".gghhhh.", ".gghkhh.", "..ghhhh."],
        "holt": [".yyy....", "........", ".gggg...", "gghkkh..", "gghhhmm.", ".ghhhmm."],      # der Kopf im Nacken, der Mund offen
        "niest": ["...yyy..", "........", "...gggg.", "..gghhhh", "..gghkkh", "...ghhmm"],
        "erschrickt": ["..yyy...", "........", "..gggg..", ".gghwhw.", ".gghkhk.", "..ghmh.."],
        "lacht": ["..yyy...", "........", "..gggg..", ".gghhhh.", ".gghkhk.", "..ghmmh."]}
LEIB = (["f..www..", "ffwwwww.", ".ffwwwww", "..wwwww."], ["...www..", "f.wwwww.", "fffwwwww", ".fwwwww."])
HOLT, NIEST, MONDFLUG, LICHT, ZURUECK = 24, 48, 84, 98, 110
AN_T = (122, 137, 152, 167, 182)                    # so gehen die Sterne wieder an
# Weg des Engels: linke Kante, oberste Zeile
WEG = [(0, 12, 5), (MONDFLUG, 12, 5), (LICHT - 2, 12, 4), (ZURUECK - 2, 12, 4)]
for (_x, _y), _t in zip(STERNE, AN_T):
    WEG += [(_t - 4, _x - 9, 6), (_t, _x - 9, 5 + _y), (_t + 4, _x - 9, 6)]
WEG += [(208, 37, 6), (240, 37, 6)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.figur(0, 1, SICHEL, {"m": MOND, "k": DUNKEL, "r": (200, 40, 30)})
        for x, y in STERNE:
            b.figur(x - 2, y, STERN, {"s": AN, "k": KERN})


def aus_seit(k):
    return NIEST + 5 + k * 4


def sterne(bild, f):
    for k, (x, y) in enumerate(STERNE):
        aus, an = f - aus_seit(k), f - AN_T[k]
        if aus < 0:
            if (f // 10 + k * 2) % 5 == 0:          # ein Stern nach dem anderen funkelt
                bild.setze(x, y + 1, (255, 255, 255))
            continue
        dunkel = an < 0
        wackelt = 1 if aus < 6 and (f // 2) % 2 else 0
        farbe = AUS if dunkel else AN
        bild.rechteck(x - 3, y - 1, 7, 6, HIMMEL)
        bild.figur(x - 2 + wackelt, y, STERN, {"s": farbe, "k": farbe if dunkel else KERN})
        if dunkel and 2 < aus < 20:                 # ein Wölkchen steigt vom ausgepusteten Stern
            bild.setze(x + 3 + aus // 7, y + 1 - aus // 7, (110, 115, 150))
        if 0 <= an < 12:                            # er blitzt auf
            r = 3 + an // 4
            for i in range(4):
                w = math.pi / 4 + i * math.pi / 2
                bild.setze(x + r * math.cos(w), y + 1 + r * math.sin(w), (255, 255, 255))


def extra(bild, f, leer):
    sterne(bild, f)
    x, y = pfad(f, WEG)
    links = MONDFLUG - 4 <= f < ZURUECK - 2
    if f < NIEST or 60 <= f < ZURUECK or f >= 208:
        y -= 0.6 + 0.6 * math.sin(f * 0.22)
    x, y = round(x), round(y)
    art = "an"
    if HOLT <= f < NIEST:
        art = "holt" if (f - HOLT) % 12 >= 4 else "an"
    elif NIEST <= f < NIEST + 16:
        art = "niest"
    elif NIEST + 20 <= f < MONDFLUG - 4:
        art = "erschrickt"
    elif f >= AN_T[-1] + 4:
        art = "lacht"
    if NIEST <= f < NIEST + 24:                     # die Luft fährt schräg hinauf durch alle Sterne
        u = f - NIEST
        for i, (steil, spaet) in enumerate(((-0.17, 0), (-0.11, 2), (-0.05, 1), (-0.14, 5), (-0.08, 8), (0.01, 4))):
            vorn = 23 + (u - spaet) * 2.6
            for k in range(7):
                px = vorn - k
                if 22 < px < 64 and u >= spaet:
                    bild.setze(px, 9 + (px - 22) * steil, mischen(HIMMEL, LUFT, 1 - u / 34))
    fluegel = LEIB[(f // 4) % 2]
    zeilen = KOPF[art] + fluegel
    if f >= NIEST and f < NIEST + 3:
        x += 1
    bild.figur(x, y, zeilen, EF, spiegeln=links)
    # ein Stab mit dem Licht vom Mond an der Spitze
    if MONDFLUG <= f < AN_T[-1] + 10:
        r = -1 if links else 1
        hx, hy = (x if links else x + 7), y + 7
        bild.linie(hx, hy, hx + r, hy - 3, (150, 110, 60))
        if f >= LICHT:
            lx, ly = hx + (r if not links else r - 1), hy - 5
            bild.rechteck(lx, ly, 2, 2, (255, 255, 200))
            if (f // 3) % 2:
                for dx, dy in ((-1, 0), (2, 1), (1, -1), (0, 2)):
                    bild.setze(lx + dx, ly + dy, AN)
    if LICHT - 2 <= f < LICHT + 12 and (f // 3) % 2:    # der Mond gibt ab und blinzelt
        bild.rechteck(2, 4, 1, 1, MOND)
    if f >= AN_T[-1] + 14 and (f // 7) % 2:
        bild.setze(2, 4, MOND)


bilder = szene("kammer", [],
    [eff("ausruf", NIEST + 22, 14, 25, 5), eff("herz", AN_T[-1] + 20, 30, 13, 6)],
    ende=240, hinten=hinten, extra=extra)
