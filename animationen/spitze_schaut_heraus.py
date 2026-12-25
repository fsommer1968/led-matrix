"""Die Maus schiebt einen riesigen Christbaum in ihr kleines Haus, doch der Baum ist viel höher als das Dach. Drinnen rumpelt es, und auf einmal schaut oben aus dem Schornstein die Spitze heraus. Da klettert die zweite Maus hinauf und setzt den goldenen Stern darauf, und nun hat das ganze Haus einen Christbaum auf dem Dach."""
from szene import szene
from _form import STUFEN, TANNE, TANNE_H
from _gestalten import huepft, maus, wurf
from _krimskrams import puffchen, wegpunkt
from _raffen import gerafft
from _rumpelkammer import BUNT
from _schublade import kleiner_spitzenstern

NAME = "spitze_schaut_heraus"
TITEL = "Die Spitze schaut zum Schornstein heraus"
MODELL = "Opus 5.6"

HIMMEL = (16, 28, 96)
HX, TUER = 42, 31                                       # Mitte des Hauses (der Schornstein sitzt darüber) und die Kante der Tür
SCHIEBT, DRIN, RUMPELT, HERAUS, KOMMT, KLETTERT, OBEN, STERN, LICHT, ENDE = 16, 92, 100, 134, 142, 172, 194, 204, 218, 300


def baum(b, x, unten, hoch, zeilen=12, bis=None):
    """Christbaum, unterste Zweige auf unten; hoch < zeilen = er wird zusammengedrückt; bis = was rechts davon läge, ist schon im Haus."""
    for r in range(hoch):
        k = min(zeilen - 1, round((r + 0.5) * zeilen / hoch - 0.5))
        halb = STUFEN[min(len(STUFEN) - 1, k)]
        for dx in range(-halb, halb + 1):
            if bis is None or x + dx < bis:
                rand = abs(dx) == halb and k and halb > STUFEN[min(len(STUFEN) - 1, k + 1)]
                b.setze(x + dx, unten - hoch + 1 + r, TANNE_H if rand else TANNE)


def haus(b, licht, offen=False, wackelt=0):
    x = HX + wackelt
    b.rechteck(x - 11, 10, 23, 5, (232, 160, 104))      # Wand
    b.rechteck(x - 13, 9, 27, 1, (190, 206, 250))       # verschneites Dach
    b.rechteck(x - 12, 8, 25, 1, (246, 249, 255))
    b.rechteck(x - 10, 7, 21, 1, (246, 249, 255))
    b.rechteck(x - 3, 5, 7, 2, (214, 84, 80))           # der Schornstein
    b.rechteck(x - 2, 5, 5, 1, (90, 30, 50))
    b.rechteck(x - 11, 10, 5, 5, (255, 226, 110) if offen else (150, 60, 70))
    for s in (-3, 5):
        b.rechteck(x + s, 11, 4, 3, (255, 226, 110) if licht else (60, 60, 120))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 15, HIMMEL)
        for x, y in ((3, 2), (12, 0), (60, 1)):
            e.setze(x, y, (190, 200, 250))
        e.rechteck(0, 15, 64, 1, (238, 242, 255))
    haus(leer, False)
    w = (0, 1, 0, -1)[(f // 2) % 4] if RUMPELT <= f < HERAUS else 0
    hoch = round(wegpunkt(f, ((HERAUS, 0), (HERAUS + 12, 4)))) if f >= HERAUS else 0
    haus(bild, f >= DRIN, SCHIEBT <= f < DRIN or f >= LICHT, w)
    if hoch:                                            # die Spitze wächst aus dem Schornstein
        for r in range(hoch):
            bild.rechteck(HX - r, 5 - hoch + r, 2 * r + 1, 1, TANNE)
    if f >= LICHT:
        for k, (dx, dy) in enumerate(((0, 3), (-2, 4), (2, 4))):
            bild.setze(HX + dx, dy, BUNT[k] if (f // 8 + k) % 3 else (255, 250, 220))
    if f < DRIN:                                        # die Maus schiebt den Baum durch die Tür
        bx = round(wegpunkt(f, ((SCHIEBT, 17), (DRIN, 42))))
        ruck = (f // 5) % 2 if f >= SCHIEBT else 0
        hoch_ = 12 if bx + 9 < TUER else max(5, 12 - round((bx + 9 - TUER) * 0.9))    # an der Tür duckt er sich
        baum(bild, bx, 13, hoch_, bis=TUER)
        if bx < TUER:
            bild.rechteck(bx - 1, 14, 3, 1, (180, 112, 84))
        if bx - 12 < TUER - 2:
            maus(bild, bx - 12 - ruck, 14, f, schal=(255, 90, 110))
    if HERAUS <= f < HERAUS + 14:                       # Schnee stiebt vom Dach
        puffchen(bild, HX, 5, f - HERAUS, farbe=(226, 232, 252), weit=9, dauer=14)
    if f >= LICHT:                                      # sie schaut zur Tür heraus und hüpft
        maus(bild, 26, 14 - huepft(f, 2, 10), f, schal=(255, 90, 110))
    # die zweite Maus bringt den Stern
    if f >= KOMMT:
        if f < KLETTERT:
            mx, my = wegpunkt(f, ((KOMMT, 68), (KLETTERT, 59))), 14 - (f // 4) % 2
        elif f < OBEN:
            mx, my = wurf((f - KLETTERT) / (OBEN - KLETTERT), 59, 14, 51, 7, 2)
        else:
            mx, my = 51, 7 - (huepft(f, 1, 9) if f >= LICHT else 0)
        maus(bild, mx, my, f, links=True, schal=(90, 190, 255))
        if f < STERN - 8:
            kleiner_spitzenstern(bild, round(mx), round(my) - 7)
    if STERN - 8 <= f:
        p = min(1, (f - STERN + 8) / 8)
        px, py = wurf(p, 51, 0, HX, 0, 0)
        kleiner_spitzenstern(bild, round(px), round(py))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
