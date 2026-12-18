"""Um Mitternacht läutet die Glocke so kräftig, dass der kleine Kirchturm bei jedem Schlag mithüpft und seine Schneemütze hoch in die Luft wirft. Beim letzten Schlag fällt die Mütze vom Himmel und landet genau wieder auf seiner Spitze."""
import math

from szene import blume, eff, szene
from _winterbild import winterhimmel

NAME = "turm_huepft"
TITEL = "Der hüpfende Kirchturm"
MODELL = "Opus 5.5"

TX = 32                                             # Mitte des Turms
MAUER, FUGE, DACH = (125, 120, 150), (95, 90, 120), (150, 0, 20)
LOCH, GLOCKE, KLANG = (10, 10, 35), (255, 170, 0), (255, 240, 150)
TUER, MUETZE = (40, 15, 0), (240, 245, 255)
SCHLAEGE = [30 + 12 * k for k in range(12)]          # zwölf Schläge um Mitternacht
WIRFT, LETZTER = SCHLAEGE[2], SCHLAEGE[-1]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def schlag(f):
    """(Nummer, Bilder seit dem letzten Schlag) oder (None, 0) vor dem ersten."""
    for k in range(len(SCHLAEGE) - 1, -1, -1):
        if f >= SCHLAEGE[k]:
            return k, f - SCHLAEGE[k]
    return None, 0


def turm(bild, f, dy, kappe):
    """Kirchturm mit Glockenstube; dy hebt ihn an, kappe: Schneemütze auf der Spitze."""
    k, u = schlag(f)
    y0 = dy
    bild.rechteck(TX - 3, 6 + y0, 7, 7, MAUER)
    bild.rechteck(TX - 3, 6 + y0, 7, 1, FUGE)
    bild.rechteck(TX - 2, 7 + y0, 5, 3, LOCH)           # Glockenstube
    schwung = 0 if k is None or u >= 8 or f > LETZTER + 8 else (1 if k % 2 else -1)
    bild.rechteck(TX - 1 + schwung, 8 + y0, 3, 2, GLOCKE)
    bild.setze(TX + schwung, 7 + y0, GLOCKE)
    bild.rechteck(TX - 1, 11 + y0, 3, 2, TUER)
    for i in range(6):                                  # schlanke, spitze Turmhaube
        w = i // 2
        bild.rechteck(TX - w, i + y0, 2 * w + 1, 1, DACH)
    if kappe:
        bild.setze(TX, y0, MUETZE)
        bild.rechteck(TX - 1, 1 + y0, 3, 1, MUETZE)


def extra(bild, f, leer):
    k, u = schlag(f)
    dy = 0
    if k is not None:
        dy = -1 if u < (7 if k in (2, 11) else 4) else 0
    # Schneemütze: fliegt beim dritten Schlag davon und fällt zum letzten Schlag zurück
    auf = f < WIRFT or f >= LETZTER
    turm(bild, f, dy, auf)
    turm(leer, 0, 0, True)                              # beim Ein- und Ausblenden bleibt der Turm stehen
    if not auf:
        if f < WIRFT + 12:
            p = (f - WIRFT) / 12
            mx, my = TX, dy - 9 * p
        elif f >= LETZTER - 14:
            p = (LETZTER - f) / 14
            mx, my = TX + round(2 * math.sin(p * 6)), -7 * p
        else:
            mx, my = None, None
        if mx is not None:
            my = round(my)
            bild.setze(mx, my, MUETZE)
            bild.rechteck(mx - 1, my + 1, 3, 1, MUETZE)
    if k is not None and u < 8 and f < LETZTER + 8:     # Klangbögen bei jedem Schlag
        r = 6 + u // 2
        for s in (-1, 1):
            for d in (-1, 0, 1):
                bild.setze(TX + s * r, 8 + d + dy, KLANG)
    for t, x, y, farbe, r in ((LETZTER + 16, 12, 4, (255, 0, 160), 3), (LETZTER + 28, 52, 3, (0, 200, 255), 3),
                              (LETZTER + 40, 18, 2, (255, 210, 0), 2), (LETZTER + 50, 47, 5, (0, 220, 90), 3)):
        blume(bild, f, t, x, y, farbe, r)


bilder = szene("kammer", [],
    [eff("ausruf", WIRFT + 4, 14, 38, 0), eff("frage", WIRFT + 40, 30, 38, 1), eff("stern", LETZTER + 2, 12, 36, 0)],
    ende=240, hinten=hinten, extra=extra)
