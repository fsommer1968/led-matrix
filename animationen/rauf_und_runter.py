"""Ein Kind stapft mit dem Schlitten den Rodelberg hinauf, Schritt für Schritt, ganz langsam. Hinunter dauert es nur einen Augenblick – und gleich geht es wieder nach oben."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "rauf_und_runter"
TITEL = "Rauf und runter"
MODELL = "Opus 5.5"

OBEN, UNTEN = 150, 162


def hang(x):
    return 13 - round(11 * min(max(x - 6, 0), 46) / 46)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (110, 160, 220))
        for x in range(64):
            y = hang(x) if x < 54 else 2
            b.rechteck(x, y, 1, 16 - y, (200, 215, 240))
            b.setze(x, y, (240, 245, 255))


def extra(bild, f, leer):
    if f < OBEN:                                        # Schlitten hinterher
        x = round(zwischen(f, 0, OBEN, 2, 46))
        bild.rechteck(x - 6, hang(x - 4) - 2, 5, 1, (180, 40, 40))
        bild.linie(x - 1, hang(x) - 3, x - 2, hang(x - 4) - 2, (150, 100, 50))
    if OBEN <= f < UNTEN + 6 and f % 2 == 0:
        for k in range(4):
            bild.setze(round(zwischen(f, OBEN, UNTEN, 50, 6)) + 4 + 2 * k, hang(round(zwischen(f, OBEN, UNTEN, 50, 6)) + 4 + 2 * k) - 1, (255, 255, 255))


AUF = [P(t, round(zwischen(t, 0, OBEN, 2, 50)), y=hang(round(zwischen(t, 0, OBEN, 2, 50))), **R) for t in range(0, OBEN + 1, 15)]
AUF2 = [P(t, round(zwischen(t, UNTEN + 40, 240, 2, 20)), y=hang(round(zwischen(t, UNTEN + 40, 240, 2, 20))), **R) for t in range(UNTEN + 40, 241, 13)]
bilder = szene("kammer", [
    fig("kind_rot", *AUF, P(OBEN + 4, 50, y=hang(50), haltung="jubelt"), P(UNTEN, 4, y=hang(4), haltung="jubelt"), P(UNTEN + 30, 4, y=hang(4), haltung="jubelt", bewegung="huepfen"), *AUF2)],
    [eff("rauch", 40, 80, 20, 3), eff("ausruf", OBEN + 2, 10, 50, 0), eff("stern", UNTEN + 2, 24, 8, 4), eff("herz", UNTEN + 10, 30, 4, 0)],
    ende=240, hinten=hinten, extra=extra)
