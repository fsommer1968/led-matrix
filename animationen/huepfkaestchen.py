"""Im Schnee sind bunte Hüpfkästchen, und die Maus hüpft von einem zum anderen, jeder Sprung wird höher, und mit dem letzten landet sie oben auf der Wolke. Das will der kleine Bär auch, er hüpft und hüpft und landet ebenfalls auf der Wolke, doch die sinkt mit ihm ganz langsam auf den Schnee, und da sitzen sie nun wie auf einem Sofa."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, scheibe, weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _schwenk import Blick

NAME = "huepfkaestchen"
TITEL = "Hüpf bis auf die Wolke"
MODELL = "Opus 5.6"

HIMMEL = (44, 100, 206)
KASTEN = ((255, 70, 90), (255, 210, 60), (70, 210, 120), (90, 170, 255), (255, 120, 220))
ORTE = (10, 17, 24, 31, 38)                             # Mitte der Kästchen
WOLKE, HOCH, TIEF = 54, 5, 9                            # Mitte der Wolke, ihre oberste Zeile oben und unten
MAUS, TM, BAER, TB = 16, 13, 100, 14                    # Beginn und Bilder je Hüpfer
OBEN_M = MAUS + 6 * TM                                  # 94
OBEN_B = BAER + 6 * TB                                  # 184
SINKT, FROH, ENDE = OBEN_B, 212, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, c in zip(ORTE, KASTEN):
            b.rechteck(x - 3, 14, 6, 1, c)
            b.rechteck(x - 3, 15, 6, 1, tuple(v * 2 // 3 for v in c))


def wolke(b, oben, platt=0):
    """Dicke Wolke, 19 breit und 5 hoch: vier Bäuschchen unten, zwei als Lehnen außen."""
    y, hell, grau = round(oben), (250, 252, 255), (180, 198, 240)
    b.rechteck(WOLKE - 7, y + 4, 15, 1, grau)
    b.rechteck(WOLKE - 8, y + 1, 17, 3, hell)
    for dx, r in ((-7, 2.0), (-2, 2.2), (3, 2.2), (7, 2.0)):
        scheibe(b, WOLKE + dx, y + 1, r, hell)
    for dx in (-5, 0, 5):                               # weiche Schatten zwischen den Bäuschen
        b.rechteck(WOLKE + dx, y + 2, 2, 1, (214, 226, 250))


def huepfer(f, t0, takt, start, ziel, stufe):
    """Ort beim Hüpfen über die Kästchen auf die Wolke; liefert (x, y, unterwegs?)."""
    orte = (start,) + ORTE + (ziel,)
    u = f - t0
    if u < 0:
        return start, 13, False
    n, v = divmod(u, takt)
    if n >= 6:
        return ziel, HOCH - 1, False
    p = min(1, v / (takt - 3))
    hoch = (1.5, 2.5, 3.5, 4.5, 5.5, 1.5)[n] * stufe
    y1 = HOCH - 1 if n == 5 else 13
    if n == 5:                                          # erst steil hinauf, dann hinüber auf die Wolke
        return orte[n] + (ziel - orte[n]) * p ** 1.6, bogen(p, 0, 13, 0, y1, 5.5)[1], p < 1
    x, y = bogen(p, orte[n], 13, orte[n + 1], y1, hoch)
    return x, y, p < 1


def extra(bild, f, leer):
    froh = f >= FROH
    sinkt = weich(f, SINKT, SINKT + 24)
    oben = HOCH + (TIEF - HOCH) * sinkt
    federt = round(1.2 * math.sin((f - SINKT) * 0.6)) if SINKT <= f < SINKT + 6 else 0
    # die Kamera hebt sich ein wenig, wenn der kleine Bär oben landet
    cam = round(5 * max(weich(f, t - TM, t - 5) * (1 - weich(f, t + 6, t + 16)) for t in (OBEN_M, OBEN_B)))
    b = bild
    if cam:
        b = Blick(bild, 0, -cam)
        alt = [list(z) for z in bild.px]
        for y in range(16):
            bild.px[y] = list(alt[y - cam]) if y >= cam else [HIMMEL] * 64
    wippt = huepft(f, 1, 8) if OBEN_M <= f < OBEN_M + 8 else 0
    # die Maus
    mx, my, fliegt = huepfer(f, MAUS, TM, 3, 60, 1.0)
    if f >= OBEN_M:
        my = oben + federt - 1 - (huepft(f, 2, 8) if froh else 0)
    maus(b, mx, my, f, links=f >= OBEN_M, zu_=froh and (f // 9) % 2)
    if OBEN_M <= f < OBEN_M + 6 or OBEN_B <= f < OBEN_B + 6:
        t = OBEN_M if f < OBEN_B else OBEN_B
        for k in range(4):                              # Wolkenflöckchen stieben weg
            b.setze(WOLKE - 11 - (f - t) * (1 + k % 2) // 2 - k, oben + (3, 0, 4, 1)[k] - (f - t) // 4, (250, 252, 255))
    # der kleine Bär
    if f >= BAER - 16:
        if f < BAER:
            bx, by, geht = -8 + 11 * weich(f, BAER - 16, BAER - 2), 13, True
        else:
            bx, by, geht = huepfer(f, BAER, TB, 3, 48, 0.8)
            geht = False
        if f >= OBEN_B:
            by = oben + federt - 1 - (huepft(f + 4, 1, 8) if froh else 0)
        baerchen(b, bx, by, f, geht=geht, froh=froh, staunt=SINKT + 2 <= f < SINKT + 24)
    wolke(b, oben + federt + wippt)                     # sie sinken ein wenig ein
    # wohin man hüpft, da leuchtet das Kästchen auf
    for t0, takt in ((MAUS, TM), (BAER, TB)):
        u = f - t0
        n, v = divmod(u, takt)
        if 0 <= n < 5 and v >= takt - 4 or 1 <= n < 6 and v < 3:
            k = n if v >= takt - 4 else n - 1
            b.rechteck(ORTE[k] - 3, 14, 6, 1, (255, 255, 255))
    if f >= FROH + 6:
        herz(b, 54, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
