"""Der Stern auf der Spitze des kleinen Christbaums hängt schief, und der Wichtel steigt auf die Leiter und rückt ihn gerade. Doch kaum ist er unten, kippt der Stern wieder, bis der Wichtel aufgibt und der schiefe Stern plötzlich am hellsten von allen strahlt."""
from szene import P, R, L, eff, fig, gestalt, sternchen, szene
from basis import GELB
from _baum_klein import GRUEN, STAMM, KUGELN
from _pfad import pfad

NAME = "schiefer_stern"
TITEL = "Der schiefe Stern"
MODELL = "Opus 5.5"

X, OBEN, WX = 26, 5, 32
LEITER = (150, 150, 165)
GERADE = (46, 92, 136)                              # Wichtel rückt den Stern gerade
KIPPT = (66, 112, 139)                              # Stern kippt wieder
STRAHLT = 168
WICHTEL = [(0, 70, 13), (28, WX, 13), (30, WX, 13), (42, WX, 9), (50, WX, 9), (62, WX, 13), (76, WX, 13), (88, WX, 9),
           (96, WX, 9), (108, WX, 13), (120, WX, 13), (132, WX, 9), (142, WX, 9), (154, WX, 13), (164, 44, 13), (240, 44, 13)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        for i, y in enumerate(range(OBEN, 13)):         # schmaler kleiner Baum
            h = round(i * 0.6)
            b.rechteck(X - h, y, 2 * h + 1, 1, GRUEN)
        b.setze(X, 13, STAMM)
        for k, (dx, y) in enumerate(((-1, 8), (2, 10), (-3, 11), (1, 12), (0, 7))):
            b.setze(X + dx, y, KUGELN[k])
        b.rechteck(WX - 1, 6, 1, 8, LEITER)              # Leiter
        b.rechteck(WX + 1, 6, 1, 8, LEITER)
        for y in (7, 9, 11, 13):
            b.setze(WX, y, LEITER)


def schief(f):
    zustand = True
    for t in sorted(GERADE + KIPPT):
        if f >= t:
            zustand = t in KIPPT
    return zustand or f < GERADE[0]


def extra(bild, f, leer):
    if schief(f):                                       # hängt nach links
        bild.setze(X - 1, OBEN - 1, GRUEN)
        cx, cy = X - 3, OBEN - 1
    else:
        bild.setze(X, OBEN - 1, GRUEN)
        cx, cy = X, OBEN - 3
    sternchen(bild, cx, cy)
    if f >= STRAHLT:                                    # der schiefe Stern strahlt am hellsten
        r = 2 + (f // 4) % 2
        for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r), (r - 1, r - 1), (1 - r, r - 1), (r - 1, 1 - r), (1 - r, 1 - r)):
            bild.setze(cx + dx, cy + dy, (255, 255, 200))
        bild.setze(cx, cy, (255, 255, 255))
    x, y = pfad(f, WICHTEL)
    x, y = round(x), round(y)
    zeilen, farben = gestalt("wichtel", "jubelt" if f >= STRAHLT + 12 and (f // 8) % 2 else "steht")
    bild.figur(x - 2, y - 7, zeilen, farben, spiegeln=not 154 <= f < 164)


bilder = szene("kammer", [],
    [eff("frage", 30, 14, 32, 0), eff("ausruf", KIPPT[0] + 1, 12, 33, 2), eff("ausruf", KIPPT[1] + 1, 12, 33, 2),
     eff("ausruf", KIPPT[2] + 1, 10, 33, 0), eff("herz", STRAHLT + 20, 40, 44, 1)],
    ende=240, extra=extra, hinten=hinten)
