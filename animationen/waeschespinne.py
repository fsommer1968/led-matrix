"""Die Maus hat lauter bunte Nikolaussocken gewaschen und weiß nicht, wohin damit. Da seilt sich eine dicke Spinne ab und streckt ihre langen Beine aus, an jedes kommt eine Socke, und dann dreht sie sich vergnügt im Kreis, denn sie ist eine echte Wäschespinne."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _schmuckkasten import socke
from _stell import zimmer, zu

NAME = "waeschespinne"
TITEL = "Die Wäschespinne"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (24, 66, 104), (206, 128, 76), (134, 80, 60)
LEIB, LEIB_H, BEIN = (176, 96, 232), (220, 160, 255), (150, 84, 210)
FARBEN = ((240, 60, 70), (255, 205, 60), (80, 200, 110), (90, 160, 255), (255, 130, 200), (255, 140, 50))
CX = 40
# Beinpaare: Abstand der Enden, Zeile des Hakens
PAARE = ((7, 7), (14, 5), (21, 3))
KNIE = (5, 3, 1)                                        # Zeile, in der das Bein nach außen läuft
KOMMT, STRECKT, WIRFT, TAKT, DREHT, ENDE = 34, 62, 86, 11, 160, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def ziele():
    """Sechs Haken in der Reihenfolge des Aufhängens: der fernste zuerst, damit keine Socke durch eine andere fliegt."""
    return [(1, 2), (1, 1), (1, 0), (-1, 0), (-1, 1), (-1, 2)]


def winkel(f):
    """Drehung, läuft weich an und bleibt gleichmäßig schnell."""
    u = max(0, f - DREHT)
    return 0.105 * (u - 14 * (1 - math.exp(-u / 14)))


def haken(f, s, k):
    """Ort des Beinendes und seine Tiefe (positiv = vorn)."""
    r, y = PAARE[k]
    p = weich(f, STRECKT + 3 * k, STRECKT + 3 * k + 14)
    w = winkel(f)
    versatz = 0.9 * (k - 1) * weich(f, DREHT, DREHT + 30)
    a = w + versatz + (0 if s > 0 else math.pi)
    if f < DREHT:
        return CX + s * (3 + (r - 3) * p), 6 - (6 - y) * p, 0
    return CX + r * math.cos(a), y, math.sin(a)


def spinne(b, f, y):
    b.rechteck(CX, 0, 1, max(0, round(y) - 2), (200, 214, 240))
    scheibe(b, CX, y, 2.3, LEIB)
    b.setze(CX - 1, y - 2, LEIB_H)
    if zu(f, 50, 12) or f >= DREHT + 10 and (f // 9) % 2:
        b.setze(CX - 1, y, (60, 20, 80))
        b.setze(CX + 1, y, (60, 20, 80))
    else:
        for s in (-1, 1):
            b.setze(CX + s, y - 1, (255, 255, 255))
            b.setze(CX + s, y, (30, 14, 50))
    b.setze(CX, y + 1, (255, 150, 170))


def extra(bild, f, leer):
    bild.rechteck(0, 0, 64, 1, (60, 110, 150))
    y = -4 + 8 * weich(f, KOMMT, STRECKT - 4)
    alle = ziele()
    haengt = {}
    for n, (s, k) in enumerate(alle):
        if f >= WIRFT + n * TAKT + 9:
            haengt[(s, k)] = n
    teile = []
    for n, (s, k) in enumerate(alle):
        hx, hy, tief = haken(f, s, k)
        teile.append((tief, hx, hy, s, k))
    teile.sort()

    def bein(hx, hy, tief, s, k):
        c = tuple(round(v * (0.7 if tief < -0.2 else 1)) for v in BEIN)
        if f >= STRECKT:
            q = 1 if hx >= CX else -1
            if abs(hx - CX) > 4:
                strich(bild, [(CX + q, y), (CX + 3 * q, KNIE[k]), (hx - q, KNIE[k]), (hx, KNIE[k] + 1), (hx, hy)], c)
            else:
                strich(bild, [(CX, y), (hx, hy)], c)
        elif f >= KOMMT:                                # noch angezogen
            for q in (-1, 1):
                strich(bild, [(CX + 2 * q, y + k - 1), (CX + 4 * q, y + k - 2 + (f // 6) % 2)], c)
        if (s, k) in haengt:
            socke(bild, round(hx), round(hy) + 1, FARBEN[haengt[(s, k)]], links=hx < CX, dunkel=0.6 if tief < -0.2 else 1.0)

    for t in teile:
        if t[0] < -0.2:
            bein(*[t[1], t[2], t[0], t[3], t[4]])
    if f < DREHT:
        for t in teile:
            bein(t[1], t[2], t[0], t[3], t[4])
    if f >= DREHT:
        for t in teile:
            if t[0] >= -0.2:
                bein(t[1], t[2], t[0], t[3], t[4])
    if f >= KOMMT:
        spinne(bild, f, y)
        for q in (-1, 1):                               # die zwei kurzen Beine vorn winken
            bild.setze(CX + 2 * q, y + 2, BEIN)
            bild.setze(CX + (3 if (f // 6) % 2 else 2) * q, y + 3, BEIN)
    # der Korb mit den nassen Socken
    kx = 13
    rest = 6 - sum(f >= WIRFT + n * TAKT for n in range(6))
    for k in range(rest):
        socke(bild, kx - 2 + (k % 3) * 2, 6 + (k % 3) % 2 + (1 if k < 3 else 0), FARBEN[(5 - k) % 6], links=k % 2 == 0)
    bild.rechteck(kx - 4, 10, 9, 4, (255, 226, 160))
    for k in range(4):
        bild.rechteck(kx - 3 + 2 * k, 11 + k % 2, 1, 2, (214, 150, 80))
    # die Maus
    froh = f >= DREHT + 14
    wirft = any(0 <= f - WIRFT - n * TAKT < 5 for n in range(6))
    maus(bild, 4, 13 - (huepft(f, 2, 12) if froh else 1 if wirft else 0), f, links=False)
    if 8 <= f < KOMMT:
        frage(bild, 4, 2)
    if KOMMT + 6 <= f < STRECKT + 4:
        ausruf(bild, 4, 3)
    for n, (s, k) in enumerate(alle):                   # Socken im Flug
        u = f - WIRFT - n * TAKT
        if 0 <= u < 9:
            hx, hy, _ = haken(f, s, k)
            sx, sy = bogen(u / 9, kx, 5, hx, hy + 1, -2.8 if s > 0 else 0.6)
            socke(bild, sx, sy, FARBEN[n], links=hx < CX)
        elif 9 <= u:
            hx, hy, _ = haken(f, s, k)
            if u < 40 and f < DREHT and (u // 5) % 3 == 0:            # es tropft noch
                bild.setze(hx, min(12, hy + 6 + (u % 5)), (150, 220, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
