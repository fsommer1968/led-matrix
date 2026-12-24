"""Ein gelbes Plus und ein oranges Malzeichen streiten sich, wer oben auf den Christbaum darf, und schubsen sich gegenseitig herunter. Da springen beide zugleich los und stoßen genau über der Spitze zusammen, und auf einmal sind sie zusammen ein großer Stern mit acht Strahlen."""
import math

from szene import szene
from _beiwerk import ausruf
from _figurinen import bogen
from _form import mal, tannenbaum
from _krimskrams import schneestaub, wegpunkt
from _manege import funkeln
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _stell import zu

NAME = "plus_und_mal"
TITEL = "Plus und Mal werden ein Stern"
MODELL = "Opus 5.6"

PLUS = ["..ppp..", "..ppp..", "ppppppp", "ppkpkpp", "ppppppp", "..ppp..", "..ppp.."]
MAL = ["mm...mm", "mmm.mmm", ".mwmwm.", "..mmm..", ".mmmmm.", "mmm.mmm", "mm...mm"]
STERN = ["...s...", ".s.s.s.", "..sss..", "ssesess", "..sss..", ".s.s.s.", "...s..."]
FARBEN = {"p": (255, 222, 60), "m": (255, 140, 40), "s": (255, 226, 80), "e": (190, 80, 30), "w": (255, 255, 255), "k": (40, 16, 40)}
BX, OBEN = 32, 6                                        # die Füße stehen auf der Spitze
STERNE = ((4, 3), (14, 1), (22, 5), (47, 2), (58, 5))
P1, P2, M1, M2, STOSS1, STOSS2, ZWEI, KNALL, LICHT, ENDE = 20, 34, 62, 78, 78, 118, 158, 172, 188, 254


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def figur(b, muster, x, y, f, versatz=0, froh=False):
    z = [r.replace("k", "m" if muster is MAL else "p").replace("e", "s").replace("w", "m") for r in muster] if zu(f, 50, 10 + versatz) or froh and (f // 9) % 2 else muster
    mal(b, x + 0.5, y, z, FARBEN)


def extra(bild, f, leer):
    tannenbaum(bild, BX, OBEN + 1, 12)
    if f >= LICHT:
        for k, (dx, y, c) in enumerate(((-3, 12, (255, 80, 90)), (2, 12, (90, 200, 255)), (-1, 10, (255, 220, 70)), (3, 10, (255, 120, 220)), (5, 12, (255, 150, 60)), (0, 8, (120, 230, 255)))):
            bild.setze(BX + dx, y, c if (f // 7 + k) % 3 else (255, 255, 255))
    # das Plus: hinauf, heruntergeschubst, noch einmal hinauf und schubsen, wieder herunter
    def lauf(punkte):
        return wegpunkt(f, punkte)

    if f < KNALL:
        # Plus
        if f < P1:
            px, py = lauf(((2, 6), (P1 - 2, 18))), 13
        elif f < P2:
            px, py = bogen((f - P1) / (P2 - P1), 18, 13, BX, OBEN, 1.2)
        elif f < STOSS1:
            px, py = BX, OBEN
        elif f < STOSS1 + 12:
            px, py = bogen((f - STOSS1) / 12, BX, OBEN, 14, 13, 0.5)
        elif f < STOSS2 - 14:
            px, py = lauf(((STOSS1 + 20, 14), (STOSS2 - 18, 18))), 13
        elif f < STOSS2:
            px, py = bogen((f - STOSS2 + 14) / 14, 18, 13, BX - 5, OBEN, 1.2)
        elif f < STOSS2 + 14:
            px, py = bogen((f - STOSS2) / 14, BX - 5, OBEN, 10, 13, 0.5)
        elif f < ZWEI:
            px, py = lauf(((STOSS2 + 20, 10), (ZWEI - 6, 12))), 13
        else:
            px, py = bogen((f - ZWEI) / (KNALL - ZWEI), 12, 13, BX - 3, OBEN, 1.2)
        # Mal
        if f < M1:
            mx, my = lauf(((4, 60), (18, 54), (M1 - 14, 54), (M1 - 2, 46))), 13
        elif f < M2:
            mx, my = bogen((f - M1) / (M2 - M1), 46, 13, BX + 6, OBEN, 1.2)
        elif f < M2 + 6:
            mx, my = BX + 6 - 6 * (f - M2) / 6, OBEN
        elif f < STOSS2:
            mx, my = BX, OBEN
        elif f < STOSS2 + 12:
            mx, my = bogen((f - STOSS2) / 12, BX, OBEN, 52, 13, 0.5)
        elif f < ZWEI:
            mx, my = lauf(((STOSS2 + 20, 52), (ZWEI - 6, 52))), 13
        else:
            mx, my = bogen((f - ZWEI) / (KNALL - ZWEI), 52, 13, BX + 3, OBEN, 1.2)
        figur(bild, PLUS, px, py, f)
        figur(bild, MAL, mx, my, f, 20)
        schneestaub(bild, 14, 13, f - STOSS1 - 12, 4, dauer=10)
        schneestaub(bild, 10, 13, f - STOSS2 - 14, 4, dauer=10)
        schneestaub(bild, 52, 13, f - STOSS2 - 12, 4, dauer=10)
        for t, x in ((STOSS2 + 18, 10), (STOSS2 + 18, 52)):
            if t <= f < t + 14:
                ausruf(bild, x, 1)
        return
    u = f - KNALL
    if u < 8:                                           # es blitzt hell auf
        r = 3 + u // 2
        bild.kreis(BX, OBEN - 3, 3.4 if u < 5 else 2.4, (255, 255, 235))
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(BX + (r + 2) * math.cos(w), OBEN - 3 + (r + 1) * math.sin(w), (255, 250, 190))
        return
    figur(bild, STERN, BX, OBEN, f, froh=f > LICHT + 10)
    if (f // 8) % 2:                                    # die Strahlen zucken in alle Richtungen
        for dx, dy in ((-5, 0), (5, 0), (-4, -3), (4, -3), (-4, 3), (4, 3), (-4, 0), (4, 0)):
            bild.setze(BX + dx, OBEN - 3 + dy, FARBEN["s"])
    if f >= LICHT:
        funkeln(bild, f, BX, 3, (255, 240, 160), 7)
        for x in (15, 49):
            herzchen(bild, x, 5 + ((f + x) // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
