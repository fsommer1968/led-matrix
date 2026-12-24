"""Hinter dem Schneehügel schauen zwei Ohren heraus, ganz links eines und ganz rechts eines, und die Maus denkt an einen riesigen Hasen und zittert. Da bewegen sich die Ohren und kommen hervor, und es sind zwei winzig kleine Hasen, und jeder hat nur ein Ohr hochgestellt. Alle drei kugeln sich vor Lachen."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import mal, oval
from _gestalten import huepft, maus, wurf
from _krabbelkiste import einohrhase
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen

NAME = "zwei_ohren_zwei_hasen"
TITEL = "Der riesige Hase hinter dem Hügel"
MODELL = "Opus 5.6"

BLASE, BLAU = (190, 206, 255), (70, 96, 200)
HUEGEL, KANTE = (120, 150, 226), (238, 242, 255)
A, B_ = 38, 57                                          # hier stecken die beiden Hasen
KOMMT, SIEHT, DENKT, WEG_DENK, WACKELT, HOCH, OBEN, LACHT, RUNTER, UNTEN, ENDE = 6, 34, 50, 104, 110, 128, 142, 156, 176, 192, 248
RIESE = ["..ww....ww..", "..wp....pw..", "..wp....pw..", ".wwwwwwwwww.", "wwkkwwwwkkww", "wwkkwwwwkkww", "wwwwwppwwwww", "wwwwrrrrwwww", ".wwwwttwwww."]
RF = {"w": (255, 255, 255), "p": (255, 150, 180), "k": (30, 20, 60), "r": (190, 30, 70), "t": (255, 255, 255)}


def hinten(bild, f, leer):
    winternacht(bild, leer, ((61, 1),))


def hoehe(x):
    """Oberste Zeile des Hügels in Spalte x."""
    q = (x - 47.5) / 18
    return 14 - 6.4 * math.sqrt(max(0, 1 - q * q)) if abs(q) < 1 else 14


def extra(bild, f, leer):
    froh = f >= LACHT
    # die Hasen hinter dem Hügel: erst nur je ein Ohr
    for n, (x, links) in enumerate(((A, False), (B_, True))):
        stellt = 0
        if f < HOCH:
            y = 14 + (1 if (f + 13 * n) % 40 < 5 else 0)
            dx = (1 if (f // 3) % 2 else -1) if WACKELT <= f < HOCH else 0
        else:
            y = 14 - 4 * min(1, (f - HOCH) / (OBEN - HOCH))
            dx = 0
        if f < HOCH:                                    # nur das eine Ohr schaut heraus
            mal(bild, x + dx, y - 6, [".ww.....", ".wp.....", ".wp....."], RF, links)
        elif f < RUNTER:
            einohrhase(bild, x + dx, y - (huepft(f + 5 * n, 2, 9) if froh and y < 11 else 0), f, links=links, froh=froh)
    for y in (14, 15):                                  # im Boden ist von ihnen nichts zu sehen
        bild.px[y] = list(leer.px[y])
    for x in range(29, 64):
        h = round(hoehe(x))
        if h < 14:
            bild.rechteck(x, h, 1, 14 - h, HUEGEL)
            bild.rechteck(x, h, 1, 1, KANTE)
    if f >= RUNTER:                                     # sie hopsen vor den Hügel
        p = min(1, (f - RUNTER) / (UNTEN - RUNTER))
        for n, (x, links, ziel) in enumerate(((A, False, 26), (B_, True, 39))):
            hx, hy = wurf(p, x, 10, ziel, 13, 1.5)
            einohrhase(bild, hx, hy - (huepft(f + 5 * n, 2, 9) if p >= 1 else 0), f, links=links, froh=froh)
    # die Maus und ihre Denkblase mit dem riesigen Hasen
    mx = wegpunkt(f, ((KOMMT, -8), (SIEHT, 7)))
    denkt = DENKT <= f < WEG_DENK
    bang = DENKT + 8 <= f < HOCH
    hop = (f // 3) % 2 if f < SIEHT else huepft(f, 2, 9) if froh else 0
    if denkt:                                           # Denkpünktchen und eine helle Blase
        bild.setze(10, 7, BLASE)
        if f >= DENKT + 3:
            bild.rechteck(11, 5, 2, 2, BLASE)
        if f >= DENKT + 6:
            for (rx, ry), c in (((9.3, 5.4), BLASE), ((8.3, 4.6), BLAU)):
                oval(bild, 22.5, 5.5, rx, ry, c)
            mal(bild, 22.5, 9, RIESE, RF)
    maus(bild, mx + ((f // 2) % 2 if bang else 0), 13 - hop, f, schal=(255, 214, 60))
    if SIEHT <= f < DENKT:
        ausruf(bild, 8, 2)
    if froh and f > LACHT + 20:
        herzchen(bild, 8, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
