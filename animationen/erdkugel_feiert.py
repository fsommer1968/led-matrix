"""Die kleine Erdkugel dreht sich vergnügt im All, und an ihrem Rand platzt ein winziges Feuerwerk nach dem anderen. Der Mond kommt neugierig näher und setzt ihr ein Partyhütchen auf."""
import math

from szene import eff, szene
from _buehne import scheibe, weich

NAME = "erdkugel_feiert"
TITEL = "Die Erdkugel feiert"
MODELL = "Opus 5.6"

ALL, MEER, LAND, MOND, KRATER = (8, 8, 40), (30, 110, 240), (70, 210, 80), (255, 235, 150), (225, 190, 100)
CX, CY, R = 28, 10, 5.4
KARTE = ["......ooo.........oo......", "..oo..oooo.......oooooo...", ".oooo..oo...oo...oooooooo.", "..ooo......oooo...ooo.oo..", "...oo......ooo.....o......", "...o........oo.......ooo..", "...o........o........oo..."]
FUNKEN = [(255, 80, 90), (255, 215, 60), (120, 255, 140), (255, 130, 230), (255, 160, 50), (150, 220, 255)]
KOMMT, UEBER, SETZT, ZURUECK, RUHT, ENDE = 84, 126, 140, 146, 172, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, ALL)
        for x, y in ((4, 3), (11, 12), (57, 13), (44, 14), (14, 5), (61, 2)):
            b.setze(x, y, (150, 160, 220))


def funken(bild, f):
    """Kleine Feuerwerke rund um den Rand, zuletzt überall zugleich."""
    takt = 13
    for n in range(20):
        t = 12 + takt * n
        u = f - t
        if not 0 <= u < 22:
            continue
        w = math.radians((200, 340, 160, 20, 225, 350, 180, 5)[n % 8])
        orte = [w] if f < RUHT else [w, w + math.pi]
        for w in orte:
            steigt = min(1, u / 6)
            x, y = CX + (R + 5.5 * steigt) * math.cos(w), CY + (R + 5.5 * steigt) * math.sin(w)
            farbe = FUNKEN[n % 6]
            if u < 6:
                bild.setze(x, y, (255, 255, 255))
            else:
                r = min(3, 1 + (u - 6) // 3)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + r * dx, y + r * dy, farbe)
                    if r > 1:
                        bild.setze(x + (r - 1) * (dx + dy), y + (r - 1) * (dy - dx), (255, 255, 255) if u < 14 else farbe)


def erde(bild, f):
    dreh = f * 0.12
    cy = CY
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            if math.hypot(dx, dy) <= R + 0.2:
                h = math.sqrt(max(0.3, R * R - dy * dy))
                laenge = math.asin(max(-1, min(1, dx / h))) * 4.2
                z = KARTE[min(6, max(0, round((dy + R) / (2 * R) * 6)))]
                bild.setze(CX + dx, cy + dy, LAND if z[int(laenge + dreh + 6) % len(z)] == "o" else MEER)
    froh = f >= SETZT
    for ax in (CX - 3, CX + 2):                         # ein vergnügtes Gesicht
        bild.rechteck(ax, cy - 2, 2, 2, (255, 255, 255))
        if UEBER - 20 <= f < SETZT:
            bild.setze(ax + 1, cy - 2, (10, 10, 30))
        else:
            bild.setze(ax + (1 if KOMMT <= f < UEBER or f >= RUHT and (f // 30) % 2 else 0), cy - 1, (10, 10, 30))
    bild.rechteck(CX - 2, cy + 2, 5, 1, (190, 20, 60))
    bild.setze(CX - 3, cy + 1, (190, 20, 60))
    bild.setze(CX + 3, cy + 1, (190, 20, 60))
    if froh:
        bild.rechteck(CX - 1, cy + 3, 3, 1, (190, 20, 60))
    return cy


def hut(bild, x, y):
    """Partyhütchen, unten Mitte bei (x, y)."""
    bild.rechteck(x, y - 4, 1, 1, (255, 255, 255))
    bild.rechteck(x, y - 3, 1, 1, (255, 60, 150))
    bild.rechteck(x - 1, y - 2, 3, 1, (255, 225, 60))
    bild.rechteck(x - 2, y - 1, 5, 1, (255, 60, 150))
    bild.rechteck(x - 2, y, 5, 1, (255, 225, 60))


def mond(bild, f):
    if f < KOMMT:
        x, y = 56, 4
    elif f < ZURUECK:
        x, y = 56 - 18 * weich(f, KOMMT, UEBER), 4
    else:
        x, y = 38 + 13 * weich(f, ZURUECK, RUHT), 4 + 3 * weich(f, ZURUECK, RUHT)
    x, y = round(x), round(y)
    if f >= RUHT and (f // 7) % 2 == 0:
        y -= 1
    if KOMMT - 40 <= f < SETZT:                         # das Hütchen hat er dabei
        hx = x - 6 if f < UEBER else round(x - 6 + (CX - x + 6) * weich(f, UEBER, SETZT))
        hut(bild, hx, 4)
    scheibe(bild, x, y, 3.1, MOND)
    bild.setze(x + 2, y + 2, KRATER)
    bild.setze(x + 1, y - 3, KRATER)
    froh = f >= SETZT
    for ax in (x - 2, x + 1):
        bild.rechteck(ax, y - 1, 1, 1 if froh and f % 40 > 25 else 2, (60, 40, 60))
    bild.rechteck(x - 1, y + 2, 2, 1, (190, 60, 60))


def extra(bild, f, leer):
    funken(bild, f)
    cy = erde(bild, f)
    mond(bild, f)
    if f >= SETZT:
        hut(bild, CX, cy - 6)


bilder = szene("kammer", [], [eff("herz", RUHT + 6, 26, 41, 4)], ende=ENDE, hinten=hinten, extra=extra)
