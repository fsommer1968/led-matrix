"""Jede Rakete, die platzt, lässt nur ein eckiges buntes Stück am Himmel stehen, und die Maus versteht nicht, was das soll. Noch ein Stück und noch eines, und auf einmal erkennt sie ein Ohr und eine Nase. Als die letzte Lücke voll ist, strahlt am Himmel ein riesiges Glücksschwein, macht die Augen auf und zwinkert."""
from szene import szene
from _beiwerk import ausruf, frage
from _fundus import ebene
from _gestalten import huepft, maus
from _raffen import gerafft
from _schatulle import schweinskopf
from _setzkasten import herzchen, nacht

NAME = "raketenmosaik"
TITEL = "Stück für Stück am Himmel"
MODELL = "Opus 5.6"

STERNE = ((3, 2), (15, 4), (61, 2))
FELD = (62, 40, 140)                                    # Grund der Stücke
X0, BREIT, HOCH = 24, 10, 7                             # drei mal zwei Stücke, je 10 mal 7
CX = 38
# in dieser Reihenfolge fallen die Stücke an ihren Platz: (Spalte, Reihe)
FOLGE = ((0, 1), (1, 0), (2, 1), (0, 0), (1, 1), (2, 0))
FARBEN = ((255, 90, 120), (90, 220, 255), (255, 214, 60), (120, 240, 120), (255, 150, 60), (255, 130, 220))
ERST, TAKT, STEIGT = 16, 26, 12
GANZ = ERST + 5 * TAKT + STEIGT + 10
AUGEN, FROH, ENDE = GANZ + 14, GANZ + 26, GANZ + 100


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    kopf = ebene()
    if f < AUGEN:
        augen = "zu"
    elif f >= FROH:
        augen = "zwinkert" if (f // 16) % 3 == 1 else "auf"
    else:
        augen = "auf"
    schweinskopf(kopf, CX, 7, augen)
    fertig = f >= GANZ
    for n, (s, r) in enumerate(FOLGE):
        t = ERST + TAKT * n + STEIGT
        x0, y0 = X0 + BREIT * s - (1 if s == 0 else 0), HOCH * r
        breit = BREIT + (s != 1)
        mx, my = x0 + breit // 2, y0 + 3
        if f >= t:
            weiss = f < t + 3
            for y in range(y0, y0 + HOCH):
                for x in range(x0, x0 + breit):
                    c = kopf.px[y][x]
                    bild.setze(x, y, tuple((v + 255) // 2 for v in FARBEN[n]) if weiss else c if c is not None else None if fertig else FELD)
            if t <= f < t + 9:                          # Funken an den Ecken
                q = (f - t) // 2 + 1
                for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                    x, y = mx + dx * (breit // 2 + q), my + dy * (3 + q // 2)
                    if y < 14:
                        bild.setze(x, y, FARBEN[n])
        elif f >= t - STEIGT:                           # die Rakete
            u = (f - t + STEIGT) / STEIGT
            y = round(13 - (13 - my) * u)
            bild.rechteck(mx - 1, y, 2, 2, FARBEN[n])
            bild.setze(mx - 1, y - 1, (255, 255, 255))
            for k, c in enumerate(((255, 214, 60), (255, 130, 40))):
                if y + 2 + k < 14:
                    bild.rechteck(mx - 1, y + 2 + k, 2 - k, 1, c)
    # die Maus rätselt und jubelt
    froh = f >= FROH
    hop = huepft(f, 3, 9) if GANZ <= f < FROH else huepft(f, 2, 9) if froh else 0
    maus(bild, 9, 13 - hop, f, schal=(120, 230, 140))
    if ERST + STEIGT + 10 <= f < ERST + 3 * TAKT and (f // 20) % 3:
        frage(bild, 8, 2)
    if ERST + 4 * TAKT + STEIGT <= f < GANZ:
        ausruf(bild, 9, 2)
    if froh:
        herzchen(bild, 9, 1 + (f // 10) % 2)
        for k, (x, y) in enumerate(((20, 2), (57, 3), (18, 11), (58, 11))):
            c = FARBEN[(f // 8 + k) % 6]
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x + dx, y + dy, c)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
