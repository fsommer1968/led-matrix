"""Ein großes Geschenk hüpft auf der Stelle und bellt, und das Kind wundert sich. Da fliegt der Deckel in die Höhe, und heraus schauen zwei junge Huskys mit hängender Zunge, springen in den Schnee und zerren vergnügt am selben Knochen, bis sie beide auf den Po plumpsen."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import schneestaub, wegpunkt
from _neubau import WEISS, kind, tag
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "geschenk_bellt"
TITEL = "Das bellende Geschenk"
MODELL = "Opus 5.6"

HIMMEL = (70, 124, 214)
ROT, ROT_D, GOLD, GOLD_D = (230, 40, 66), (170, 24, 54), (255, 214, 60), (214, 150, 40)
HUSKY = [".......g..g...", ".......gg.gg..", "gg.....ggggg..", "wgg....gwbwww.", ".gg....wwwwwwn", ".ggggggrrrrz..", "..gggggwwwz...", "..ggwwwwww....", "..ww.w..ww.w..", "..ww.w..ww.w.."]
VORN = ["g.......g", "gg.....gg", "ggggggggg", "gbwgggwbg", "gwwwnwwwg", ".wwwwwww.", "..wwzww..", "...zz...."]
HF = {"g": (96, 112, 160), "w": WEISS, "b": (30, 120, 255), "n": (30, 18, 40), "r": (255, 90, 70), "z": (255, 110, 140), "d": (60, 70, 110)}
HF2 = {**HF, "g": (150, 96, 66), "r": (60, 200, 120)}
HUEPFT, DECKEL, SCHAUEN, RAUS1, RAUS2, KNOCHEN, ZERRT, PLUMPS, FROH, ENDE = 12, 62, 70, 96, 110, 128, 134, 180, 190, 226
KX, GX = 5, 53


def husky(b, x, y, f, farben, links=False, geht=False, froh=False, zunge=True):
    z = list(HUSKY)
    if zu(f, 50, 12) or froh and (f // 9) % 2:
        z[3] = z[3].replace("b", "d")
    if not zunge:
        z = [r.replace("z", ".") for r in z]
    if geht and (f // 3) % 2:
        z[8], z[9] = "...ww....ww...", "..ww....ww...."
    if (f // 4) % 2:                                    # der Schwanz wedelt
        z[1], z[2] = "g" + z[1][1:], ".gg" + z[2][3:]
    mal(b, x, y, z, farben, links)


def karton(b, x, y, offen):
    """Großes Geschenk, 19 breit und 7 hoch; ohne Deckel, wenn offen."""
    b.rechteck(x - 9, y - 6, 19, 7, ROT)
    b.rechteck(x + 8, y - 6, 2, 7, ROT_D)
    b.rechteck(x - 1, y - 6, 3, 7, GOLD)
    b.rechteck(x - 9, y - 3, 19, 1, GOLD)
    if offen:
        b.rechteck(x - 8, y - 6, 17, 1, (90, 14, 44))


def deckel(b, x, y):
    """Deckel mit Schleife; y = unterste Zeile."""
    x, y = round(x), round(y)
    b.rechteck(x - 10, y - 1, 21, 2, ROT)
    b.rechteck(x - 10, y, 21, 1, ROT_D)
    b.rechteck(x - 1, y - 1, 3, 2, GOLD)
    b.rechteck(x - 4, y - 3, 3, 1, GOLD)
    b.rechteck(x + 2, y - 3, 3, 1, GOLD)
    b.rechteck(x - 3, y - 2, 7, 1, GOLD)


def knochen(b, x, y):
    b.rechteck(x - 3, y, 7, 1, WEISS)
    for s in (-4, 3):
        b.rechteck(x + s, y - 1, 2, 1, WEISS)
        b.rechteck(x + s, y + 1, 2, 1, WEISS)


def extra(bild, f, leer):
    tag(bild, leer, HIMMEL)
    # das Geschenk hüpft und bellt
    if f >= 0:
        hop = 0
        if HUEPFT <= f < DECKEL:
            hop = round(3 * abs(math.sin((f - HUEPFT) * math.pi / 12.5)))
        weg = 0
        offen = f >= DECKEL
        if offen and SCHAUEN <= f:                      # zwei Köpfe schauen über den Rand
            for k, (dx, fb, raus) in enumerate(((-5, HF, RAUS1), (5, HF2, RAUS2))):
                if f < raus:
                    n = min(7, (f - SCHAUEN - 5 * k) // 2)
                    if n > 0:
                        z = list(VORN)
                        if zu(f, 40, 8 + 9 * k):
                            z[3] = z[3].replace("b", "d")
                        for r in range(min(n, 8)):
                            for q, c in enumerate(z[r]):
                                if c != ".":
                                    bild.setze(GX + dx - 4 + q, 7 - n + r + (f // 5 + k) % 2, fb[c])
        karton(bild, GX, 13 - hop, offen)
        if not offen:
            deckel(bild, GX, 6 - hop)
            if hop and (f // 6) % 2:                    # wuff! kräftige Bellstriche auf beiden Seiten
                for s in (-1, 1):
                    for dy in (-3, 0, 3):
                        x = GX + s * (13 + (dy == 0))
                        bild.rechteck(x - (s < 0), 9 - hop + dy, 2, 1, (255, 240, 120))
        elif f < DECKEL + 26:                           # der Deckel fliegt davon
            u = f - DECKEL
            deckel(bild, GX - 0.9 * u, 6 - 1.1 * u + 0.012 * u * u)
    # das Kind
    froh = f >= DECKEL + 10
    if f < RAUS1:
        kind(bild, KX, 13, f, froh=froh, mund="lacht" if froh else "o" if f > HUEPFT + 8 else "", arme="hoch" if froh else "")
        zeichen(bild, f, "frage", HUEPFT + 10, 34, 12, 0, (255, 236, 90))
    else:
        kind(bild, KX, 13 - huepft(f, 1, 8), f, froh=True, mund="lacht", arme="hoch")
    # heraus in den Schnee, und dann zerren beide am Knochen
    if f >= RAUS1:
        for k, (t, fb, ziel) in enumerate(((RAUS1, HF, 18), (RAUS2, HF2, 41))):
            if f < t:
                continue
            p = min(1, (f - t) / 16)
            x = GX + (-5 if k == 0 else 5) + (ziel - GX + (5 if k == 0 else -5)) * p
            y = max(9, 13 - 4 * (1 - p) - 3 * math.sin(math.pi * p)) if p < 1 else 13
            zieht = 0
            if ZERRT <= f < PLUMPS:                     # hin und her
                zieht = 2.4 * math.sin((f - ZERRT) * 0.28)
            hop = huepft(f, 1, 8, 5 * k) if f >= FROH else 0
            if PLUMPS <= f < FROH:                      # beide sitzen kurz auf dem Po
                x += -2 if k == 0 else 2
                y += 1
            husky(bild, x + zieht, min(14, y) - hop, f, fb, links=k == 1 or p < 1, geht=ZERRT <= f < PLUMPS, froh=f >= FROH, zunge=not RAUS2 <= f < PLUMPS)
            schneestaub(bild, ziel, 13, f - t - 16, 6, WEISS, 10)
            if k == 1 and f < KNOCHEN:                  # der Braune bringt den Knochen gleich mit
                knochen(bild, round(x) - 11, round(min(13, y)) - 4)
        if KNOCHEN <= f:
            zieht = 2.4 * math.sin((f - ZERRT) * 0.28) if ZERRT <= f < PLUMPS else 0
            knochen(bild, round(29 + zieht), 9 if f < PLUMPS else 12)
    if f >= FROH:
        herzchen(bild, 29, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)
