"""Hinter dem hohen Haus platzt das Feuerwerk, doch die kleine Maus davor sieht nur ein paar Funken. Sie hüpft und hüpft, und es reicht nicht. Da macht das Haus seine Fensteraugen auf, schaut zu ihr hinunter, geht in die Knie und duckt sich ganz tief, und nun sieht sie alles, und das Haus schaut auch hinauf."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, aufstieg, feuerblume, herzchen, nacht

NAME = "haus_duckt_sich"
TITEL = "Das höfliche Haus"
MODELL = "Opus 5.6"

WAND, WAND_D, DACH, WEISS, LICHT, DUNKEL = (240, 120, 90), (190, 80, 80), (120, 70, 190), (246, 249, 255), (255, 230, 120), (40, 20, 60)
HX, BREIT = 32, 23                                      # Mitte und Breite des Hauses
HUEPFT, MERKT, SCHAUT, DUCKT, UNTEN, ENDE = 34, 92, 104, 128, 150, 268
# hinter dem Haus: von links sieht man nur die Spitzen; danach steigen sie höher
VORHER = ((14, 40, 5, 5, (255, 90, 150)), (40, 47, 6, 5, (255, 214, 60)), (68, 41, 5, 5, (110, 220, 255)), (96, 47, 6, 5, (140, 240, 130)))
NACHHER = ((154, 32, 4, 4, (255, 90, 150)), (166, 46, 4, 4, (255, 214, 60)), (180, 20, 4, 4, (110, 220, 255)), (194, 34, 4, 4, (140, 240, 130)), (206, 48, 5, 4, (230, 120, 255)), (218, 21, 4, 4, (255, 150, 60)), (230, 35, 4, 4, (110, 220, 255)))


def hinten(bild, f, leer):
    nacht(bild, leer, ((4, 2), (16, 5), (60, 4)))


def haus(b, f, tief, augen, blick, mund):
    """Haus mit Gesicht, 23 breit und 14 hoch; tief = so viele Zeilen hat es sich geduckt (es wird dabei etwas breiter)."""
    hoch = 14 - tief
    oben = 14 - hoch
    dach = max(2, round(5 - tief * 0.45))
    dick = tief // 3
    x0, x1 = HX - BREIT // 2 - dick, HX + BREIT // 2 + dick
    for k in range(dach):                               # das Dach mit Schnee
        rand = round((dach - 1 - k) * (6 + dick * 0.6) / max(1, dach - 1))
        b.rechteck(x0 - 1 + rand, oben + k, x1 - x0 + 3 - 2 * rand, 1, WEISS if k == 0 or k == 1 and tief < 6 else DACH)
    b.rechteck(x0, oben + dach, x1 - x0 + 1, hoch - dach, WAND)
    b.rechteck(x1, oben + dach, 1, hoch - dach, WAND_D)
    ay = oben + dach + (1 if hoch > 9 else 0)
    h = 3
    for s in (-1, 1):                                   # die Fenster sind die Augen
        ex = HX + s * 6 - 2
        b.rechteck(ex, ay, 5, h, LICHT if augen != "aus" else (110, 60, 90))
        if augen == "zu":
            b.rechteck(ex, ay, 5, h - 1, WAND_D)
            b.rechteck(ex, ay + h - 1, 5, 1, DUNKEL)
        elif augen == "auf":
            px = ex + (0 if blick[0] < 0 else 2)
            b.rechteck(px, ay + (1 if blick[1] > 0 and h > 2 else 0), 2, 1 if blick[1] < 0 else 2, DUNKEL)
        else:
            b.rechteck(ex + 2, ay, 1, h, WAND_D)
    ty = oben + dach + (5 if hoch > 9 else 3)           # die Tür ist der Mund
    if mund == "tuer":
        b.rechteck(HX - 2, 14 - 4, 5, 4, (130, 60, 60))
        b.setze(HX + 1, 12, LICHT)
    elif mund == "froh":
        ty = min(12, ty)
        b.rechteck(HX - 3, ty, 7, 1, (130, 30, 60))
        b.rechteck(HX - 2, ty + 1, 5, 1, (255, 120, 150))


def extra(bild, f, leer):
    tief = round(7 * weich(f, DUCKT, UNTEN))
    # das Feuerwerk hinter dem Haus
    for t, x, y, r, c in VORHER:
        if f < DUCKT + 10:
            aufstieg(bild, f - t, x, y, 13, 12)
            feuerblume(bild, f - t - 12, x, y, c, r, 26)
    for t, x, y, r, c in NACHHER:
        feuerblume(bild, f - t, x, y, c, r, 30)
    froh = f >= UNTEN + 6
    if f < MERKT:
        augen, blick, mund = "aus", (0, 0), "tuer"
    elif f < SCHAUT:
        augen, blick, mund = "zu" if (f // 5) % 2 == 0 else "auf", (0, 0), "tuer"
    elif f < UNTEN + 4:
        augen, blick, mund = "zu" if DUCKT + 6 <= f < UNTEN - 4 else "auf", (-1, 1), "froh" if f >= SCHAUT + 10 else "tuer"
    else:
        augen, blick, mund = "zu" if f % 46 < 4 else "auf", (0, -1), "froh"
    haus(bild, f, tief, augen, blick, mund)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    # die Maus links davor
    hop = 0
    if HUEPFT <= f < MERKT - 4:
        hop = huepft(f - HUEPFT, 4, 12)
    elif froh:
        hop = huepft(f, 2, 9)
    x = wegpunkt(f, ((0, -5), (26, 9), (ENDE, 9)))
    maus(bild, x, 13 - hop, f, schal=(90, 210, 255), zu_=MERKT - 4 <= f < MERKT + 4)
    if MERKT + 6 <= f < MERKT + 24:
        ausruf(bild, 9, 2)
    if f >= UNTEN + 20:
        herzchen(bild, 9, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
