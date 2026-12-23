"""Die Maus saust mit dem Schlitten den Berg hinunter und steht unten und seufzt, denn jetzt muss sie wieder hinauf. Da macht der Berg die Augen auf und kippt freundlich auf die andere Seite, und sie saust zurück, und wieder kippt er, hin und her wie eine Wippe."""

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _form import mal
from _gestalten import MAUS, MF
from _raffen import gerafft
from _stell import zu
from _zutaten import zett

NAME = "kippberg"
TITEL = "Der freundliche Rodelberg"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (40, 92, 200), (238, 244, 255), (176, 196, 240)
L, R = 9, 54
AB, UNTEN, WACH, KIPPT, OBEN, AB2, UNTEN2, KIPPT2, OBEN2, ENDE = 16, 48, 80, 96, 120, 130, 162, 176, 202, 254


def gipfel(f):
    """Spalte des Gipfels: links, rechts, wieder links."""
    return L + (R - L) * (weich(f, KIPPT, OBEN) - weich(f, KIPPT2, OBEN2))


def kontur(g):
    """Oberste Zeile des Berges je Spalte; Gipfel bei g auf Zeile 7, die Enden auf Zeile 13."""
    zeilen = []
    for x in range(64):
        if x <= g:
            p = (g - x) / max(1, g + 3)
        else:
            p = (x - g) / max(1, 66 - g)
        zeilen.append(7 + 6.4 * min(1, p) ** 0.92)
    return zeilen


def berg(b, g, augen, f=0):
    k = kontur(g)
    neigung = (31.5 - g) / 22.5                         # 1 = Gipfel links, -1 = rechts
    for x in range(64):
        y = round(k[x])
        b.rechteck(x, y, 1, 16 - y, SCHNEE)
        if (x + 3 * y) % 17 == 0:
            b.setze(x, 15, SCHNEE_D)
    tinte = (50, 60, 140)
    for s in (-1, 1):
        x, y = 31 + s * 6, round(11.4 + s * 0.7 * neigung)
        if augen == "zu" or augen == "froh" and (f // 9) % 2 or augen != "zu" and zu(f, 50, 9):
            b.rechteck(x - 1, y + 1, 3, 1, tinte)
        else:
            b.rechteck(x - 1, y, 2, 2, tinte)
        b.rechteck(x + s * 3 - (s < 0), 13 + (s * neigung > 0.5), 2, 1, (255, 170, 190))
    if augen == "zu":                                   # im Schlaf ein kleiner runder Mund
        b.rechteck(30, 13, 2, 2, tinte)
    else:
        b.rechteck(30, 14, 3, 1, tinte)
        b.setze(29, 13, tinte)
        b.setze(33, 13, tinte)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
    schlaeft = f < WACH
    berg(bild, gipfel(f), "zu" if schlaeft else "froh" if f >= AB2 else "auf", f)
    berg(leer, L, "zu")


def extra(bild, f, leer):
    g = gipfel(f)
    k = kontur(g)
    # Ort der Maus auf dem Berg
    if f < AB:
        x, links = L, False
    elif f < KIPPT:
        p = min(1, (f - AB) / (UNTEN - AB))
        x, links = L + (R - L) * p ** 1.7, f >= WACH - 6
    elif f < AB2:
        x, links = R, True
    elif f < KIPPT2:
        p = min(1, (f - AB2) / (UNTEN2 - AB2))
        x, links = R + (L - R) * p ** 1.7, f < UNTEN2 + 4
    else:
        x, links = L, False
    saust = AB + 6 <= f < UNTEN or AB2 + 6 <= f < UNTEN2
    y = min(k[max(0, round(x) - 2)], k[min(63, round(x) + 2)]) - 1
    y = round(y)
    for q in range(-4, 5):                              # der Schlitten liegt am Hang an
        xx = round(x) + q
        if 0 <= xx < 64:
            bild.setze(xx, round(k[xx]) - 1, (255, 60, 80))
    s = -1 if links else 1
    bild.setze(round(x) + 5 * s, round(k[max(0, min(63, round(x) + 5 * s))]) - 2, (255, 60, 80))
    z = list(MAUS)
    froh = saust or f >= OBEN2 + 6
    seufzt = UNTEN + 6 <= f < WACH
    if zu(f, 44) or seufzt or froh and (f // 8) % 2:
        z[2] = z[2].replace("k", "b")
    mal(bild, x, y - 1, z, MF, links)
    if saust:                                           # Schnee stiebt hinter dem Schlitten auf
        for q in range(3):
            xx = round(x) - s * (6 + 2 * q)
            if 0 <= xx < 64:
                bild.setze(xx, round(k[xx]) - 2 - (f // 2 + q) % 3, (255, 255, 255))
    if f < WACH - 4:                                    # der Berg schläft noch
        zett(bild, f, 34, 4)
    if seufzt:                                          # ein Seufzer als Wölkchen
        u = f - UNTEN - 6
        for q in range(2):
            v = u - 12 * q
            if 0 <= v < 14:
                bild.rechteck(round(x) - 7 - v // 4, 7 - v // 5, 2, 1, (214, 228, 255))
                bild.setze(round(x) - 6 - v // 4, 6 - v // 5, (214, 228, 255))
    if WACH + 2 <= f < WACH + 18:
        ausruf(bild, round(x) - 7, 1)
    if f >= OBEN2 + 8:
        herz(bild, 24, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
