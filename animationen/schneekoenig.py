"""Die Maus setzt dem Schneemann eine Krone auf, und er freut sich wie ein Schneekönig, hüpft hoch und höher und springt zuletzt oben aus dem Bild hinaus. Herunter plumpsen drei einzelne Kugeln, eine große, eine mittlere und eine kleine, die Maus holt noch zwei Kronen, und nun ziehen drei kleine Könige dem Stern hinterher."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, stern
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "schneekoenig"
TITEL = "Er freut sich wie ein Schneekönig"
MODELL = "Opus 5.6"

HIMMEL = (40, 48, 140)
GROSS = ["..wwww..", ".wwwwww.", "wwwwwwws", "wwwwwwss", ".wwwsss."]
MITTEL = [".wwww.", "wwwwww", "wwwwws", "wwwsss", ".wsss."]
KLEIN = [".www.", "wwwww", "wwwws", ".wss."]
SF = {"w": (255, 255, 255), "s": (176, 196, 246), "k": (24, 20, 50), "o": (255, 140, 30)}
STEINE = ((255, 70, 100), (80, 170, 255), (90, 230, 120))
RUNTER, HOLT, KRONT, HUI = 18, 24, 36, 86
LANDET = (108, 118, 128)                                # große, mittlere, kleine Kugel
KRONE_DA, WURF_M, WURF_K, WACH, STERN, ZUG, ENDE = 140, 150, 164, 158, 178, 188, 254
ORTE = (34, 20, 47)


def krone(b, x, y, n=0):
    """Krone, 5 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    for dx in (-2, 0, 2):
        b.setze(x + dx, y - 2, (255, 215, 60))
    b.rechteck(x - 2, y - 1, 5, 2, (255, 200, 40))
    b.setze(x, y - 1, STEINE[n])


def kugel(b, n, x, y, wach=0, f=0):
    """Schneekugel n (0 groß, 1 mittel, 2 klein); wach = mit Gesicht."""
    z = [list(r) for r in (GROSS, MITTEL, KLEIN)[n]]
    if wach:
        a, c, q = ((2, 5, 1), (1, 4, 1), (1, 3, 1))[n]
        if not zu(f, 40, 7 + 9 * n) and wach > 1:
            z[q][a] = z[q][c] = "k"
        for d in ((3, 4), (2, 3), (2,))[n]:
            z[q + 1][d] = "o"
            if n < 2:
                z[q + 2][d] = "k"
    mal(b, x + (0.5 if n == 2 else 0), y, ["".join(r) for r in z], SF)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, boden=15)
    for x, y in ((6, 3), (18, 1), (58, 6)):
        if f < STERN or x < 40:
            bild.setze(x, y, (150, 160, 226))


def schneemann(b, x, y, f, gekroent, froh):
    kugel(b, 0, x, y)
    b.setze(x, y - 2, SF["k"])
    kugel(b, 1, x, y - 4)
    b.setze(x, y - 6, SF["k"])
    kugel(b, 2, x, y - 8, 2, 7 + 9 * 2 if froh and (f // 6) % 2 else f)
    if gekroent:
        krone(b, x, y - 11)


def extra(bild, f, leer):
    # der Schneemann bekommt die Krone und hüpft vor Freude
    if f < HUI + 12:
        y = 14
        if KRONT + 8 <= f < HUI:
            u = f - KRONT - 8
            y -= round(abs(math.sin(u * math.pi / 12)))
        elif f >= HUI:
            y -= round(0.16 * (f - HUI) ** 2 + 0.6 * (f - HUI))
        schneemann(bild, 34, y, f, f >= KRONT + 6, f >= KRONT + 8)
        if f >= HUI:
            for k in range(4):                          # Schnee stiebt vom Absprung
                bild.setze(34 + (k - 1.5) * (3 + (f - HUI) * 0.6), 14 - round(1.5 * math.sin((f - HUI) * 0.26)), (255, 255, 255))
    # drei Kugeln plumpsen herunter
    weiter = 5 * weich(f, ZUG, ENDE)
    for n, (t, x) in enumerate(zip(LANDET, ORTE)):
        if f < t - 10:
            continue
        if f < t:
            y = -4 + 18 * ((f - t + 10) / 10) ** 2
        else:
            y = 14 - (2 if 2 <= f - t < 6 else 1 if f - t in (1, 6, 7) else 0)
        if f >= ZUG:
            y -= round(2 * abs(math.sin((f - ZUG) * math.pi / 13 + n)))
        kx = x + weiter
        wach = 0 if f < WACH else 2
        if n == 2 and f < WACH:
            wach = 1
        kugel(bild, n, kx, y, wach, f)
        an = (KRONE_DA, WURF_M + 12, WURF_K + 14)[n]
        hoch = (5, 5, 4)[n]
        if f >= an:
            krone(bild, kx, y - hoch, n)
        elif n == 0 and f >= KRONE_DA - 9:
            krone(bild, kx, -2 + 11 * ((f - KRONE_DA + 9) / 9) ** 1.5, 0)
    # die Maus bringt Kronen
    mx = 7
    if f < KRONT:
        mx = -6 + 13 * weich(f, 4, RUNTER)
    if RUNTER - 14 <= f < HOLT:
        krone(bild, mx, 8, 0)
    elif HOLT <= f < KRONT + 6:
        x, y = bogen((f - HOLT) / (KRONT + 6 - HOLT), 7, 8, 34, 3, 1)
        krone(bild, x, y, 0)
    froh = KRONT + 8 < f < HUI or f > ZUG
    if WURF_M - 8 <= f < WURF_M:
        krone(bild, mx, 9, 1)
    elif WURF_M <= f < WURF_M + 12:
        krone(bild, *bogen((f - WURF_M) / 12, 7, 9, 20, 9, 3), 1)
    if WURF_K - 8 <= f < WURF_K:
        krone(bild, mx, 9, 2)
    elif WURF_K <= f < WURF_K + 14:
        krone(bild, *bogen((f - WURF_K) / 14, 7, 9, 47, 10, 6), 2)
    maus(bild, mx + (4 * weich(f, ZUG, ENDE)), 14 - (huepft(f, 2, 7) if froh else (f // 4) % 2 if f < RUNTER else 0), f, zu_=froh and (f // 9) % 2 == 0)
    # der Stern geht voran
    if f >= STERN:
        sy = -3 + 5 * weich(f, STERN, STERN + 10)
        sx = 58
        stern(bild, sx, sy + 0.4, gross=True)
        if f > STERN + 10:
            for k in range(3):
                if (f // 4 + k) % 3:
                    bild.setze(sx - 4 - 2 * k, 1 + k % 2, (255, 230, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
