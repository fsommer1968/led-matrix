"""Der Bär schiebt am großen Rechenrahmen die bunten Perlen hin und her und rechnet und rechnet, doch es will einfach nicht aufgehen. Da schiebt die Maus auf jedem Draht ein paar Perlen in die Mitte, und auf einmal steht dort ein leuchtender Christbaum aus Perlen."""
from szene import szene
from _beiwerk import baer, frage, herz
from _buehne import weich
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer

NAME = "rechenrahmen"
TITEL = "Eins, zwei, Christbaum"
MODELL = "Opus 5.6"

WAND = (40, 36, 92)
BX, X0, PLAETZE = 7, 28, 17                             # Bär, erste Spalte innen, Plätze zu je zwei Spalten
HOLZ, DRAHT = (120, 100, 230), (74, 78, 140)
G1, G2, R, Y, B_, P, O = (0, 170, 80), (50, 210, 110), (255, 60, 76), (255, 215, 60), (80, 160, 255), (255, 110, 210), (230, 130, 50)
PERLEN = ((Y,), (G1, G2, G1), (G2, R, G1, Y, G2), (G1, B_, G2, G1, P, G2, G1), (Y, G1, G2, R, G1, G2, B_, G1, R), (O,))
# Bär schiebt: (Bild, Draht, so viele Perlen liegen danach links)
LINKS0 = (1, 2, 1, 5, 3, 0)
ZUEGE = ((22, 3, 2), (38, 1, 0), (54, 2, 4), (70, 3, 6), (86, 1, 3))
GRUEBELT, MAUS, TAKT, FERTIG, ENDE = 98, 122, 11, 194, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def orte(k, f):
    """Plätze der Perlen auf Draht k."""
    n, links, t0 = len(PERLEN[k]), LINKS0[k], None
    alt = links
    for t, d, neu in ZUEGE:
        if d == k and f >= t:
            alt, links, t0 = links, neu, t

    def liegt(m):
        return [i if i < m else PLAETZE - n + i for i in range(n)]
    p = 1 if t0 is None else weich(f, t0, t0 + 9)
    a = [u + (v - u) * p for u, v in zip(liegt(alt), liegt(links))]
    t = MAUS + TAKT * (5 - k) + 4                       # die Maus fängt unten an
    q = weich(f, t, t + 9)
    ziel = [(PLAETZE - n) // 2 + i for i in range(n)]
    return [u + (v - u) * q for u, v in zip(a, ziel)]


def extra(bild, f, leer):
    fertig = f >= FERTIG
    for y in range(1, 13, 2):                           # Drähte
        bild.rechteck(X0, y + 1, 2 * PLAETZE, 1, DRAHT)
    for k in range(6):
        for i, x in enumerate(orte(k, f)):
            c = PERLEN[k][i]
            px, y = X0 + round(2 * x), 1 + 2 * k
            bild.rechteck(px, y, 2, 2, c)
            if not fertig or c not in (G1, G2):
                bild.setze(px, y, tuple(min(255, v + 110) for v in c))
    for x in (X0 - 2, X0 + 2 * PLAETZE):                # der Rahmen steht auf Füßen
        bild.rechteck(x, 0, 2, 14, HOLZ)
    bild.rechteck(X0 - 2, 0, 2 * PLAETZE + 4, 1, HOLZ)
    bild.rechteck(X0 - 2, 13, 2 * PLAETZE + 4, 1, HOLZ)
    # der Bär rechnet
    froh = f >= FERTIG
    baer(bild, BX, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh, zu_=GRUEBELT + 4 <= f < GRUEBELT + 14, schreck=MAUS + 40 <= f < FERTIG)
    for t, d, _ in ZUEGE:
        if t - 5 <= f < t + 11:
            q = weich(f, t - 5, t) * (1 - weich(f, t + 7, t + 11))
            y = 1 + 2 * d
            strich(bild, [(BX + 4, 6), (BX + 4 + 14 * q, 6 + (y - 6) * q)], (222, 142, 74), 2)
    if GRUEBELT <= f < MAUS:
        frage(bild, 16, 0)
    # die Maus hüpft und schiebt
    u = f - MAUS
    hoch = huepft(u, 2 + u // TAKT, TAKT) if 0 <= u < 6 * TAKT else huepft(f, 2, 8) if froh else 0
    maus(bild, 21, 13 - hoch, f, zu_=froh and (f // 9) % 2)
    if f >= FERTIG + 10:
        herz(bild, 17, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
