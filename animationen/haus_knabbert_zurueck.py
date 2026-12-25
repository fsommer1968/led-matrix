"""Die Maus klettert auf ihren großen Keks und knabbert heimlich am Dach vom Lebkuchenhaus, erst eine Ecke und dann noch eine. Da gehen die beiden Fenster auf und sind Augen, und die Tür ist ein Mund. Schwupp, beißt das Haus der Maus ein großes Stück von ihrem Keks ab, und nun kauen beide vergnügt."""
from szene import szene
from _beiwerk import ausruf, herz
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft

NAME = "haus_knabbert_zurueck"
TITEL = "Das Lebkuchenhaus knabbert zurück"
MODELL = "Opus 5.6"

HIMMEL = (20, 40, 120)
TEIG, DACH, GUSS, KEKS, SCHOKO = (214, 130, 62), (164, 78, 40), (255, 255, 255), (250, 200, 110), (120, 56, 30)
MITTE = 47
HOCH, BISS1, BISS2, RUNTER, WACH, SCHNAPPT, BEISST, ZURUECK, LACHT, ENDE = 22, 48, 74, 92, 106, 140, 152, 160, 206, 288
KX = 27                                                 # der große Keks der Maus


def haus(b, dx, f, bisse, augen, mund):
    """Lebkuchenhaus, 28 breit und 14 hoch; augen: '' (dunkle Fenster), auf, froh; mund: 0 Tür, 1 offen, 2 zu, 3 lacht."""
    x = MITTE + dx
    dach = [(4, 0), (6, 1), (8, 2), (10, 3), (12, 4), (14, 5)]
    weg = [(x - 14, 5, 3.4), (x - 10, 3, 3.6)][:bisse]

    def da(px, py):
        return all((px - cx) ** 2 + (py - cy) ** 2 > r * r for cx, cy, r in weg)
    b.rechteck(x - 11, 6, 23, 8, TEIG)
    for h, y in dach:
        for px in range(x - h, x + h + 1):
            if da(px, y):
                b.setze(px, y, GUSS if y == 5 and (px - x) % 4 != 0 or y == 0 else DACH)
    for px, py, c in ((x - 4, 2, (255, 90, 110)), (x + 1, 2, (255, 220, 70)), (x + 6, 3, (110, 220, 255)), (x - 2, 4, (120, 230, 130)), (x + 3, 4, (255, 120, 210)), (x - 8, 4, (110, 220, 255)), (x + 9, 4, (255, 90, 110))):
        if da(px, py):
            b.setze(px, py, c)
    for s in (-1, 1):                                   # Fenster
        wx = x + 7 * s
        b.rechteck(wx - 2, 7, 5, 4, GUSS)
        if augen == "":
            b.rechteck(wx - 1, 8, 3, 2, (90, 50, 60))
        elif augen == "froh" and (f // 9) % 2:
            b.rechteck(wx - 2, 7, 5, 4, TEIG)
            b.rechteck(wx - 1, 8, 3, 1, (70, 24, 40))
            b.setze(wx - 2, 9, (70, 24, 40))
            b.setze(wx + 2, 9, (70, 24, 40))
        else:
            b.rechteck(wx - 2, 8, 2, 2, (40, 20, 60))
    if mund == 0:
        b.rechteck(x - 2, 9, 5, 5, SCHOKO)
        b.setze(x + 1, 11, (255, 214, 60))
    elif mund == 4:                                     # weit offen nach links, mit Zähnen
        b.rechteck(x - 11, 8, 13, 6, (120, 14, 40))
        b.rechteck(x - 8, 12, 9, 2, (255, 110, 130))
        for k in range(4):
            b.rechteck(x - 11 + 3 * k, 8, 2, 2, GUSS)
    elif mund == 1:
        b.rechteck(x - 4, 9, 9, 5, (120, 14, 40))
        b.rechteck(x - 2, 12, 5, 2, (255, 110, 130))
        b.rechteck(x - 3, 9, 7, 1, GUSS)
    elif mund == 2:
        b.rechteck(x - 3, 12, 7, 1, (120, 14, 40))
    else:
        b.rechteck(x - 3, 11, 7, 1, (120, 14, 40))
        b.rechteck(x - 2, 12, 5, 1, (255, 110, 130))


def grosser_keks(b, x, y, biss):
    """Runder Keks, 7 breit und 7 hoch; biss = rechts ist ein großes Stück abgebissen."""
    punkte = {(-2, 0), (0, -2), (1, 1), (-1, 2), (2, -1)}
    for dy, w in ((-3, 1), (-2, 2), (-1, 3), (0, 3), (1, 3), (2, 2), (3, 1)):
        for dx in range(-w, w + 1):
            if not (biss and dx >= dy % 2):
                b.setze(x + dx, y + dy, SCHOKO if (dx, dy) in punkte else KEKS)


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (14, 4), (24, 1)), HIMMEL)
    # das Haus
    wach = f >= WACH
    dx = 0
    if SCHNAPPT <= f < ZURUECK + 14:                    # es hüpft nach links und wieder zurück
        dx = round(wegpunkt(f, ((SCHNAPPT, 0), (SCHNAPPT + 10, -9), (ZURUECK, -9), (ZURUECK + 14, 0))))
    bisse = 0 if f < BISS1 else 1 if f < BISS2 else 2
    if not wach:
        mund, augen = 0, ""
    elif f < SCHNAPPT:
        mund, augen = 0 if f < WACH + 10 else 2, "auf"
    elif f < BEISST:
        mund, augen = 4, "auf"
    elif f < ZURUECK:
        mund, augen = 2, "auf"
    elif f < LACHT:
        mund, augen = 2 if (f // 6) % 2 else 1, "auf"
    else:
        mund, augen = 3, "froh"
    haus(bild, dx, f, bisse, augen, mund)
    grosser_keks(bild, KX, 10, f >= BEISST)
    # die Maus klettert auf den Keks und knabbert am Dach
    if f < RUNTER + 14:
        mx = wegpunkt(f, ((HOCH, 12), (HOCH + 14, 29), (RUNTER, 29), (RUNTER + 14, 12)))
        y = 13 - round(wegpunkt(f, ((HOCH, 0), (HOCH + 8, 7), (RUNTER + 6, 7), (RUNTER + 14, 0))))
    else:
        mx, y = 12, 13
    knabbert = HOCH + 18 <= f < RUNTER - 4
    if knabbert:                                        # der Kopf geht hin und her, Krümel fallen
        mx += (f // 4) % 2
        for k in range(3):
            v = (f + 7 * k) % 21
            if v < 12:
                bild.setze(31 + k % 2, 6 + v * 0.55, (206, 104, 56))
    kaut = RUNTER + 14 <= f < WACH or ZURUECK + 10 <= f
    hop = (f // 5) % 2 if kaut else 2 if SCHNAPPT <= f < SCHNAPPT + 8 else 0
    if f >= LACHT:
        hop = huepft(f, 2, 10)
    maus(bild, mx, y - hop, f, schal=(255, 80, 120))
    if ZURUECK - 8 <= f < ZURUECK + 16:
        ausruf(bild, 13, 0)
    if f >= LACHT + 6:
        herz(bild, 21, 1 + (f // 10) % 2, (255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
