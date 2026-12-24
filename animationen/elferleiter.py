"""Der Christbaum ist viel zu hoch, und die Maus kommt mit dem Stern nicht hinauf. Da springen die beiden Einsen der großen 11 vom Türchen und stellen sich nebeneinander, vom Baum fliegen drei Zuckerstangen dazwischen, und fertig ist die Leiter. Als der Stern oben leuchtet, gehen die Einsen wieder heim auf ihr Türchen."""
import math

from szene import szene
from _buehne import weich
from _figurinen import bogen, stern, zittern
from _form import tannenbaum
from _fundstuecke import malfest
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht, tuerchen
from _stoeberkiste import EINS
from _zutaten import LICHTER

NAME = "elferleiter"
TITEL = "Leiter aus zwei Einsen"
MODELL = "Opus 5.6"

STERNE = ((23, 2), (46, 1), (62, 5))
BLAU, DUNKEL, ROT, WEISS = (120, 206, 255), (24, 14, 50), (240, 40, 60), (255, 255, 255)
BX = 55                                                 # der Baum
H1, H2 = 3, 11                                          # Plätze der Einsen auf dem Türchen
L1, L2 = 26, 38                                         # Plätze als Leiter
SPROSSEN = (12, 9, 6)
STANGEN = ((52, 8), (57, 10), (51, 12))                 # hier hängen die Zuckerstangen am Baum
WARTET, MITTE = 47, 35                                  # die Maus neben dem Baum und auf der Leiter
VERSUCH, WUNDERT, AB1, AB2, SPROSSE, TAKT, KLETTERT, OBEN, SETZT, DRAN, RUNTER, WEG, ENDE = 20, 48, 54, 66, 92, 13, 136, 164, 170, 180, 190, 226, 284


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def eins(b, x, y, f, versatz, lebt, froh=False):
    malfest(b, x, y, EINS, {"y": BLAU})
    if lebt and not ((f + versatz) % 50 in (4, 5, 6) or froh and (f // 9) % 2):
        b.setze(round(x) + 4, round(y) - 8, DUNKEL)
        b.setze(round(x) + 2, round(y) - 8, DUNKEL)


def stange(b, x, y, breit):
    """Zuckerstange, liegend und so breit wie gewünscht; ganz kurz hängt sie als Häkchen am Baum."""
    x = round(x)
    if breit <= 2:
        for dx, dy in ((0, -1), (1, -1), (0, 0), (0, 1)):
            b.setze(x + dx, y + dy, ROT if (dx + dy) % 2 else WEISS)
        return
    for k in range(round(breit)):
        b.setze(x + k, y, ROT if (k // 2) % 2 == 0 else WEISS)


def extra(bild, f, leer):
    tuerchen(bild, 1, 19, 1, 13)
    tannenbaum(bild, BX, 5, 12)
    an, froh = f >= DRAN + 4, f >= WEG + 24
    for k, (dx, dy) in enumerate(((0, 8), (3, 8), (0, 11), (4, 12), (-2, 10), (-6, 12), (1, 9))):
        c = LICHTER[k % 5]
        if an:
            bild.setze(BX + dx, dy, c if (f // 8 + k) % 3 else WEISS)
    # die Einsen: am Türchen, im Sprung, als Leiter, wieder daheim
    for n, (h, l, ab) in enumerate(((H1, L1, AB2), (H2, L2, AB1))):
        heim = WEG + (0 if n == 0 else 12)
        if f < ab:
            x, y = h + (zittern(f) if f >= ab - 10 else 0), 12
        elif f < heim:
            x, y = bogen((f - ab) / 20, h, 12, l, 13, 1.5)
        else:
            x, y = bogen((f - heim) / 20, l, 13, h, 12, 1.5)
        eins(bild, x, max(9, y), f, 9 * n, f >= WUNDERT, f >= heim + 24)
    # drei Zuckerstangen fliegen vom Baum zur Leiter und werden Sprossen
    for k, (zeile, (sx, sy)) in enumerate(zip(SPROSSEN, STANGEN)):
        p = min(1, max(0, (f - SPROSSE - TAKT * k) / 12))
        if f >= RUNTER + 16:                            # am Ende hängen sie wieder am Baum
            p = 1 - min(1, max(0, (f - RUNTER - 16 - 5 * (2 - k)) / 12))
        x, y = bogen(p, sx, sy, 31, zeile, (8, 7.5, 12)[k])         # hoch über den Kopf der Maus hinweg
        stange(bild, x, round(max(1, y)), 1 + 9 * p)
    # die Maus mit dem Stern
    if f < WUNDERT:
        mx, links = wegpunkt(f, ((4, 24), (VERSUCH, WARTET - 6))), False
        u = f - VERSUCH
        my = 13 - (round(2 * abs(math.sin(u * math.pi / 13))) if 0 <= u < 26 else 0)
    elif f < KLETTERT:
        mx, my, links = wegpunkt(f, ((WUNDERT, WARTET - 6), (WUNDERT + 8, WARTET), (KLETTERT - 10, WARTET), (KLETTERT, MITTE))), 13, True
    elif f < RUNTER:
        mx, my, links = MITTE + 2 * weich(f, OBEN, SETZT), 13 - 8 * weich(f, KLETTERT, OBEN), False
    else:
        mx = wegpunkt(f, ((RUNTER + 14, MITTE), (RUNTER + 30, WARTET - 1)))
        my, links = 5 + 8 * weich(f, RUNTER, RUNTER + 14), False
        if froh:
            my -= huepft(f, 2, 9)
            links = True
    maus(bild, mx, my, f, links=links, schal=(255, 110, 190), zu_=froh and (f // 10) % 2 == 1)
    if f < WUNDERT:                                     # sie streckt ihn vor sich aus, dann hebt sie ihn über den Kopf
        stern(bild, mx + 6, my - 2)
    elif f < SETZT:
        p = weich(f, OBEN - 14, OBEN - 2)
        q = weich(f, WUNDERT, WUNDERT + 6)
        stern(bild, mx + 6 * (1 - q) + 6 * p, max(2, my - 2 - 5 * q))
    elif f < DRAN:
        stern(bild, 43 + (BX - 43) * weich(f, SETZT, DRAN), 2)
    else:
        stern(bild, BX, 2, (255, 226, 90) if (f // 8) % 2 else (255, 200, 60))
    if froh:
        herzchen(bild, 32, 5 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
