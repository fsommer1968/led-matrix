"""Vier Adventskerzen stehen nebeneinander, die erste ist schon ganz heruntergebrannt und schaut traurig zu den großen hinauf. Da schiebt ihr der Wichtel ein Päckchen unter, und nun strahlen alle vier auf gleicher Höhe."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "kerzenhocker"
TITEL = "Der Kerzenhocker"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (26, 14, 46), (0, 110, 50), (0, 62, 30)
WACHS, WACHS_H, DOCHT = (225, 20, 40), (255, 110, 110), (90, 60, 40)
KERN, FLAMME, GLUT = (255, 240, 150), (255, 170, 0), (255, 80, 0)
AUGE, WEISS, TRAENE = (20, 6, 14), (255, 255, 255), (110, 210, 255)
PAKET, BAND = (40, 110, 255), (255, 210, 0)
WF = {"w": (250, 250, 255), "r": (0, 170, 70), "h": (236, 190, 156), "k": (20, 12, 10), "g": (150, 60, 220), "b": (150, 80, 30)}
WICHTEL = ["...w..", "..rr..", ".rrrr.", "rrrrrr", ".hkhk.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
SCHRITT = WICHTEL[:-1] + ["..bb.."]
KX = (23, 35, 47, 59)                                   # Mitten der Kerzen
SEUFZT, KOMMT, DA, SPRUNG, UNTER, STEHT, STRAHLT, ENDE = 14, 58, 96, 104, 112, 126, 138, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, KANTE)


def flamme(bild, x, y, f, k, klein=False):
    """Flamme mit der untersten Zeile y."""
    hell = f >= STRAHLT
    w = round(0.7 * math.sin(f * 0.21 + k * 1.7))
    if klein:                                           # sie flackert nur noch schwach
        bild.rechteck(x, y - 1, 1, 2, FLAMME)
        bild.setze(x + w, y - 1, GLUT)
        return
    bild.rechteck(x - 1, y - 1, 3, 2, FLAMME)
    bild.rechteck(x, y - 1, 1, 2, KERN)
    bild.setze(x + (w > 0), y - 2, FLAMME)
    if hell or (f // 6 + k) % 3:
        bild.setze(x + w, y - 3, FLAMME)
    if hell and y > 2:
        for s in (-1, 1):                               # ein warmer Schein
            if (f // 7 + k) % 2:
                bild.setze(x + 3 * s, y - 2, GLUT)


def kerze(bild, x, oben, hoch, f, art, blick=0, dx=0):
    """Kerze mit Gesicht; oben = oberste Wachszeile."""
    x += dx
    bild.rechteck(x - 3, oben, 7, hoch, WACHS)
    bild.rechteck(x - 2, oben, 1, hoch, WACHS_H)
    y = oben + 1 if hoch < 6 else oben + 2
    for ax in (x - 2, x + 1):
        if art == "zu" or art == "froh" and (f + x) % 46 < 4:
            bild.rechteck(ax, y + 1, 2, 1, AUGE)
        else:
            bild.rechteck(ax, y, 2, 2, WEISS)
            bild.setze(ax + (1 if blick > 0 else 0), y + (0 if art == "traurig" else 1), AUGE)
    m = y + 3 if hoch > 5 else y + 2
    if art == "traurig":
        for d, h in ((-1, 1), (0, 0), (1, 1)):          # die Mundwinkel hängen
            bild.setze(x + d, m + h, AUGE)
    elif art == "froh":                                 # ein breites Lächeln
        m = oben + hoch - 1 if hoch < 6 else m
        bild.rechteck(x - 1, m, 3, 1, WEISS)
        bild.setze(x - 2, m - 1, WEISS)
        bild.setze(x + 2, m - 1, WEISS)
    else:
        bild.rechteck(x - 1, m, 3, 1, WEISS)


def paket(bild, x, y):
    """Päckchen, 9 breit, 5 hoch, linke obere Ecke."""
    bild.rechteck(x, y, 9, 5, PAKET)
    bild.rechteck(x + 4, y, 1, 5, BAND)
    bild.rechteck(x, y + 2, 9, 1, BAND)


def extra(bild, f, leer):
    froh = f >= STEHT
    wiegt = round(1.2 * math.sin((f - STRAHLT) * 2 * math.pi / 34)) if f >= STRAHLT + 6 else 0
    for k in (1, 2, 3):
        blinzelt = (f + 23 * k) % 67 < 3
        art = "froh" if froh else "zu" if blinzelt else "da"
        kerze(bild, KX[k], 4, 10, f, art, -1, wiegt)
        flamme(bild, KX[k] + wiegt, 3, f, k)
    # der Wichtel schiebt das Päckchen vor sich her
    if f >= KOMMT:
        x = -12 + 8 * weich(f, KOMMT, KOMMT + 14) + 7 * weich(f, KOMMT + 14, DA) + 9 * weich(f, SPRUNG, UNTER)
        laeuft = f < DA or SPRUNG <= f < UNTER
        hopp = round(2 * abs(math.sin((f - STRAHLT) * 0.28))) if f >= STRAHLT else 0
        px = round(x) + 7 if f < UNTER else KX[0] - 4
        wx = round(x) if f < UNTER else round(12 - 5 * weich(f, UNTER + 2, STEHT))
        paket(bild, min(px, KX[0] - 4), 9)
        bild.figur(wx - 1, 5 - hopp, SCHRITT if laeuft and (f // 4) % 2 else WICHTEL, WF)
        if f < UNTER:
            bild.rechteck(wx + 5, 11, 2, 1, WF["h"])
    # die kleine Kerze springt hoch, und das Päckchen rutscht darunter
    y = 9
    if SPRUNG <= f < STEHT:
        p = (f - SPRUNG) / (STEHT - SPRUNG)
        y = 9 - 5 * p - 14 * p * (1 - p)
    elif f >= STEHT:
        y = 4
    y = max(3, round(y))
    seufzt = SEUFZT < f < KOMMT + 14
    art = "froh" if froh else "traurig" if seufzt or f < SEUFZT else "da"
    kerze(bild, KX[0], y, 5, f, art, 1 if f < KOMMT + 10 else -1 if f < SPRUNG else 1, wiegt)
    flamme(bild, KX[0] + wiegt, y - 1, f, 0, klein=f < STEHT)
    if seufzt and (f - SEUFZT) % 24 < 14:
        bild.setze(KX[0] - 3, 11 + (f - SEUFZT) % 24 // 6, TRAENE)


bilder = szene("kammer", [], [eff("ausruf", DA - 2, 9, 29, 4), eff("herz", STRAHLT + 6, 26, 14, 4)], ende=ENDE, hinten=hinten, extra=extra)
