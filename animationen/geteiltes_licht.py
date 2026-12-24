"""Auf dem Adventskranz stehen vier Kerzen, doch es gibt nur ein einziges Flämmchen. Es hüpft von einer zur anderen, und immer sind die drei übrigen traurig und dunkel. Da neigt sich die Kerze zur Nachbarin und gibt ihr einen Kuss, und auf einmal brennen beide, und bald leuchten alle vier."""
from szene import szene
from _figurinen import bogen
from _buehne import weich
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import mischen
from _stoeberkiste import flaemmchen, kerze

NAME = "geteiltes_licht"
TITEL = "Ein Licht für alle"
MODELL = "Opus 5.6"

WAND, WARM = (22, 24, 78), (96, 52, 96)
ORTE = (11, 25, 39, 53)
FARBEN = ((240, 56, 70), (255, 170, 50), (70, 170, 255), (220, 90, 230))
MATT = ((112, 44, 84), (116, 82, 78), (46, 80, 136), (100, 50, 132))
# das Flämmchen sitzt auf der Kerze n von Bild t an
WEG = ((0, 0), (34, 1), (58, 2), (82, 3), (106, 1))
SPRINGT, KUSS, BEIDE, DRITTE, VIERTE, ENDE = 10, 140, 156, 184, 208, 270


def raum(b, p):
    b.rechteck(0, 0, 64, 16, mischen(WAND, WARM, round(p * 4) / 4))


def hinten(bild, f, leer):
    raum(leer, 0)
    raum(bild, (weich(f, BEIDE, BEIDE + 10) + weich(f, DRITTE, DRITTE + 10) + weich(f, VIERTE, VIERTE + 10)) / 3)


def wo(f):
    """Liefert (Kerze, die brennt, oder None im Sprung; Ort des Flämmchens im Sprung)."""
    for (t0, a), (t1, n) in zip(WEG, WEG[1:]):
        if f < t1:
            return a, None
        if f < t1 + SPRINGT:
            return None, (a, n, (f - t1) / SPRINGT)
    return WEG[-1][1], None


def extra(bild, f, leer):
    brennt, sprung = wo(f)
    an = {brennt} if brennt is not None else set()
    if f >= BEIDE:
        an |= {1, 2}
    if f >= DRITTE + 14:
        an.add(3)
    if f >= VIERTE + 14:
        an.add(0)

    def neigt(n):
        """So weit neigt sich die Kerze zu ihrer Nachbarin."""
        w = 0
        for t, von, zu_ in ((KUSS, 1, 2), (DRITTE, 2, 3), (VIERTE, 1, 0)):
            q = weich(f, t, t + 12) - weich(f, t + 20, t + 30)
            if n in (von, zu_):
                w += 4 * q * (1 if (zu_ > von) == (n == von) else -1)
        return w

    froh = f >= VIERTE + 30
    for n, x in enumerate(ORTE):
        hop = 1 if froh and (f // 8 + n) % 2 else 0
        dx, dy = kerze(bild, x, 13 - hop, f, n in an, weit=neigt(n), versatz=7 * n, farbe=FARBEN[n], matt=MATT[n])
        if n in an:
            flaemmchen(bild, dx, dy - 1, f, n)
        elif f < KUSS and (f + 11 * n) % 40 < 14 and not sprung:      # eine Träne
            bild.rechteck(x + 2, 9 + ((f + 11 * n) % 40) // 5, 1, 2, (130, 210, 255))
    # der Kranz aus Tannenzweigen mit roten Beeren
    for x in range(2, 62):
        oben = 14 if (x // 2) % 3 else 13
        bild.rechteck(x, oben, 1, 16 - oben, (0, 128, 62) if (x // 3) % 2 else (20, 168, 84))
    for x in (4, 18, 32, 46, 60):
        bild.rechteck(x - 1, 14, 2, 2, (255, 70, 90))
        bild.setze(x - 1, 14, (255, 190, 200))
    if sprung:
        a, n, p = sprung
        x, y = bogen(p, ORTE[a], 5, ORTE[n], 5, 0)
        flaemmchen(bild, x, y, f)
    for t, x in ((KUSS + 25, 32), (DRITTE + 25, 46), (VIERTE + 25, 18)):
        if t <= f < t + 24 or froh:
            herzchen(bild, x, 6 + (f // 10) % 2 if froh else 8)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
