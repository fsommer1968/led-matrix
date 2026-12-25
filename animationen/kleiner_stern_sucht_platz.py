"""Ein kleiner Stern sucht einen Baum, auf dem er sitzen darf. Auf dem ersten sitzt schon ein Stern und auf dem zweiten ein rotes Vögelchen, und beide schütteln den Kopf. Ganz am Ende steht nur ein winziges Bäumchen, und er setzt sich vorsichtig darauf, da wächst es vor Freude, und alle seine Lichter gehen an."""
from szene import szene
from _figurinen import stern
from _form import mal, tannenbaum
from _kramkiste import sternkind, winternacht
from _kramladen import kreuz
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "kleiner_stern_sucht_platz"
TITEL = "Der kleine Stern sucht einen Platz"
MODELL = "Opus 5.6"

HIMMEL = (26, 44, 126)
FARBEN = ((255, 80, 90), (90, 200, 255), (255, 130, 220), (255, 170, 60), (255, 255, 255))
KOMMT, FRAGT1, NEIN1, DREHT, FRAGT2, NEIN2, ZIEHT, HOCH, SITZT, WAECHST, FROH, ENDE = 12, 40, 50, 74, 90, 100, 126, 160, 184, 192, 214, 280
X1, X2, X3 = 8, 34, 55
VOGEL = ["..rrr.", ".rrkro", "rrrrr.", "rrwwr.", ".rww..", "..o.o."]


def lichter(b, x, oben, unten, f):
    """Ein paar bunte Lämpchen auf den Zweigen."""
    for k, (dx, dy) in enumerate(((0, 2), (-1, 3), (2, 4), (-3, 5), (1, 6), (-1, 7), (4, 7), (-4, 7))):
        if oben + dy <= unten and abs(dx) < (0, 1, 2, 3, 2, 4, 5, 6)[dy]:
            b.setze(x + dx, oben + dy, FARBEN[(k + f // 10) % 5])


def vogel(b, x, y, f, links):
    """Rotes Vögelchen, 6 breit und 6 hoch."""
    z = list(VOGEL)
    if zu(f, 46, 12):
        z[1] = ".rrrro"
    mal(b, x, y, z, {"r": (255, 90, 100), "k": (24, 14, 40), "w": (255, 224, 210), "o": (255, 170, 40)}, links)


def extra(bild, f, leer):
    winternacht(bild, leer, ((47, 4), (62, 9)), HIMMEL)
    # der kleine Stern fragt links, fragt in der Mitte, zieht traurig weiter und findet rechts seinen Platz
    x = wegpunkt(f, ((KOMMT, 22), (FRAGT1, 17), (DREHT, 17), (FRAGT2, 25), (ZIEHT, 25), (HOCH, X3)))
    y = wegpunkt(f, ((KOMMT, -5), (FRAGT1, 4), (NEIN1 + 12, 4), (DREHT, 6), (FRAGT2, 4), (NEIN2 + 12, 4), (ZIEHT, 7), ((ZIEHT + HOCH) // 2, 9), (HOCH, 4), (SITZT, 7)))
    oben = round(10 - 3 * min(1, max(0, (f - WAECHST) / 18)))
    if f >= SITZT:
        y = oben - 3
    traurig = NEIN1 + 8 <= f < DREHT + 6 or NEIN2 + 8 <= f < HOCH - 10
    if f < HOCH - 6:                                    # er zieht hinter dem mittleren Baum vorbei
        sternkind(bild, x, y, 30 if traurig else f, mund=(150, 60, 60) if traurig else (226, 60, 90))
    # links der Baum, auf dem schon ein Stern sitzt; er schüttelt sich
    tannenbaum(bild, X1, 5, 12)
    lichter(bild, X1, 5, 12, f)
    nein1 = NEIN1 <= f < NEIN1 + 20
    stern(bild, X1 + ((0, 1, 0, -1)[(f // 3) % 4] if nein1 else 0), 2)
    # in der Mitte der Baum mit dem Vogel
    tannenbaum(bild, X2, 6, 12)
    lichter(bild, X2, 6, 12, f)
    nein2 = NEIN2 <= f < NEIN2 + 20
    vogel(bild, X2 + ((0, 1, 0, -1)[(f // 3) % 4] if nein2 else 0), 5, f, links=f < ZIEHT + 16)
    for t, kx in ((NEIN1, 2), (NEIN2, 41)):             # nein, hier ist besetzt
        if t <= f < t + 20:
            kreuz(bild, kx, 2)
    # rechts das winzige Bäumchen, es wächst mit dem Stern
    tannenbaum(bild, X3, oben, 12)
    if f >= WAECHST + 18:
        lichter(bild, X3, oben, 12, f)
    if f >= HOCH - 6:
        sternkind(bild, X3, y, f)
    if f >= FROH:                                       # er strahlt
        for k, (dx, dy) in enumerate(((-6, -2), (6, -2), (-6, 1), (6, 1))):
            if (f // 6 + k) % 2:
                bild.setze(X3 + dx, 4 + dy, (255, 246, 190))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
