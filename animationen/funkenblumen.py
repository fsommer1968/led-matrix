"""In der Silvesternacht fallen die Funken des Feuerwerks in den Schnee, und wo sie landen, wächst aus jedem ein kleiner leuchtender Trieb. Am Neujahrsmorgen öffnen sich lauter bunte Blumen, und das Kind steht staunend mitten in einer blühenden Wiese."""
from szene import P, R, L, blume, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "funkenblumen"
TITEL = "Funkenblumen"
MODELL = "Opus 5.5"

DAEMMERT, TAG, LOS, DA, ABEND = 128, 150, 152, 176, 224
GRUEN, MITTE = (0, 150, 30), (255, 220, 0)
SONNE = (255, 200, 40)
# Feuerwerk: (Bild, x, y, Farbe, Landestellen der drei Funken)
FEUERWERK = ((14, 24, 4, (255, 0, 160), (21, 25)),
             (40, 48, 3, (255, 200, 0), (45, 49)),
             (66, 16, 4, (0, 200, 255), (9, 13, 17)),
             (92, 56, 3, (190, 90, 255), (53, 57, 61)),
             (112, 36, 4, (255, 60, 0), (41,)))
FALL = 22                                           # so lange fällt ein Funke
HIMMEL = ((4, 6, 30), (16, 18, 60), (70, 60, 120), (110, 160, 220))


def stufe(f):
    """0 Nacht … 3 heller Tag; am Ende der Runde wird es wieder Nacht."""
    if f < DAEMMERT:
        return 0
    if f < ABEND:
        return min(3, (f - DAEMMERT) // 7)
    return max(0, 3 - (f - ABEND) // 4)


def hinten(bild, f, leer):
    s = stufe(f)
    for b in (bild, leer):
        winterhimmel(b, nacht=s == 0, boden=13)
        if s:
            b.rechteck(0, 0, 64, 13, HIMMEL[s])
        if s == 2:                                      # Morgenrot über dem Schnee
            b.rechteck(0, 11, 64, 2, (150, 60, 70))
        if s >= 2:                                      # die Sonne steigt rechts auf
            sy = 12 - min(8, max(0, f - DAEMMERT - 10) // 3) if f < ABEND else 4 + (f - ABEND) // 2
            b.kreis(60, sy, 2, SONNE)
            b.rechteck(0, 13, 64, 1, (240, 245, 255))


def blumen():
    """(x, Landebild, Farbe) jeder Blume."""
    for t, bx, by, farbe, stellen in FEUERWERK:
        for k, x in enumerate(stellen):
            yield x, t + 8 + FALL + k * 3, farbe, (t + 8 + k * 3, bx, by)


def extra(bild, f, leer):
    for t, x, y, farbe, _ in FEUERWERK:
        blume(bild, f, t, x, y, farbe, 4)
    s = stufe(f)
    for i, (x, landet, farbe, (start, bx, by)) in enumerate(blumen()):
        hoch = 9 + i % 2                                # Höhe der Blüte, leicht versetzt
        if start <= f < landet:                         # Funke fällt im Bogen in den Schnee
            p = (f - start) / (landet - start)
            fx, fy = bx + (x - bx) * p, by + (13 - by) * p * p
            bild.setze(fx, fy, farbe)
            bild.setze(fx - (x - bx) * 0.05, fy - 1.5 * p, tuple(c // 3 for c in farbe))
        elif f >= landet:
            u = f - landet
            if u < 3:                                   # kurzes Aufglühen im Schnee
                bild.setze(x, 13, (255, 255, 255))
            stiel = min(13 - hoch, 1 + u // 3)
            bild.rechteck(x, 13 - stiel, 1, stiel, GRUEN)
            if s < 3 or f < TAG + i:                    # nachts eine leuchtende Knospe
                if stiel == 13 - hoch:
                    bild.setze(x, hoch - 1, farbe)
            else:                                       # am Morgen geht die Blüte auf
                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    bild.setze(x + dx, hoch - 1 + dy, farbe)
                bild.setze(x, hoch - 1, MITTE)
                bild.setze(x - 1, 12, GRUEN)


def kind(bild, f, leer):
    if f < LOS:                                         # schaut dem Feuerwerk zu
        haltung = "jubelt" if any(0 <= f - t < 10 and (f - t) // 5 == 0 for t, *_ in FEUERWERK) else "steht"
        bild.figur(1, 5, *gestalt("kind_rot", haltung))
    elif f < DA:                                        # geht hinaus in die Wiese
        x = 1 + (f - LOS) * 30 // (DA - LOS)
        bild.figur(x, 5 - (f // 4) % 2, *gestalt("kind_rot", "geht"))
    elif f < DA + 30:                                   # staunt und schaut sich nach allen Seiten um
        bild.figur(31, 5, *gestalt("kind_rot"), spiegeln=(f - DA) // 10 == 1)
    else:
        haltung = "jubelt" if (f // 8) % 2 else "steht"
        bild.figur(31, 5 - (1 if haltung == "jubelt" else 0), *gestalt("kind_rot", haltung))


def vorne(bild, f, leer):
    extra(bild, f, leer)
    kind(bild, f, leer)


bilder = szene("kammer", [],
    [eff("ausruf", DA + 1, 14, 34, 0), eff("herz", DA + 36, 40, 38, 3), eff("herz", DA + 54, 36, 28, 2)],
    ende=240, hinten=hinten, extra=vorne)
