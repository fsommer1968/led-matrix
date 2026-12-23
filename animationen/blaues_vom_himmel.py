"""Die Maus zittert vor Kälte, da holt ihr der Kater das Blaue vom Himmel herunter, er zieht und zieht daran wie an einem großen Tuch, und dahinter kommt die Nacht mit allen Sternen zum Vorschein. Er wickelt sie in das blaue Tuch, bis ihr warm ist, und dann wirft sie es wieder hinauf, und es ist Tag."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import oval
from _gestalten import maus
from _raffen import gerafft
from _truhe import katersitzt

NAME = "blaues_vom_himmel"
TITEL = "Das Blaue vom Himmel"
MODELL = "Opus 5.6"

BLAU, BLAU_H, BLAU_D, NACHT = (60, 140, 250), (130, 196, 255), (36, 100, 214), (20, 22, 82)
STERNE = ((5, 3), (20, 1), (23, 7), (46, 2), (53, 3), (2, 9))
GREIFT, FERTIG, TRAEGT, DORT, WARM, WIRFT, HELL, ENDE = 34, 104, 112, 134, 142, 198, 206, 254
KX, MX = 12, 48


def kante(f):
    """Bis zu welcher Spalte ist der Himmel noch blau? Sechs kräftige Züge."""
    p = 0
    for k in range(6):
        t = GREIFT + 8 + 10 * k
        p += weich(f, t, t + 7) / 6
    return 66 - 72 * p


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, BLAU)
    # hinter dem blauen Tuch ist es Nacht
    rund = 0 if f < HELL else 3 + 74 * weich(f, HELL, HELL + 24)
    if GREIFT < f and rund < 77:
        k = kante(f)
        for y in range(14):
            x0 = round(k + 1.6 * math.sin(y * 0.9 + f * 0.2)) if k > -5 else 0
            for x in range(max(0, x0), 64):
                bild.px[y][x] = NACHT
            if 0 <= x0 - 1 < 64 and k > -5:
                bild.setze(x0 - 1, y, BLAU_H)
                bild.setze(x0 - 2, y, BLAU_D)
        for x, y in STERNE:
            if x > k + 3:
                bild.setze(x, y, (255, 246, 190) if (f // 7 + x) % 4 else (170, 170, 220))
        if k < 54:
            scheibe(bild, 59, 4, 2.6, (255, 240, 180))
            scheibe(bild, 61, 3, 2.2, NACHT)
        if rund:                                        # das Tuch breitet sich wieder aus
            for y in range(14):
                for x in range(64):
                    d = math.hypot(x - MX, y - 1)
                    if d <= rund:
                        bild.px[y][x] = BLAU_H if d > rund - 2 else BLAU
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, (230, 238, 252))
        b.rechteck(0, 15, 64, 1, (126, 144, 204))


def tuch(b, x, y, gross=1.0):
    """Zusammengeraffter Himmel mit einem Zipfel Wolke, Mitte unten bei (x, y)."""
    rx, ry = 5 * gross, 2.6 * gross
    oval(b, x, y - ry + 0.5, rx, ry, BLAU)
    for k in (-3, 0, 3):
        b.setze(x + k * gross, y - round(ry), BLAU_H)
        b.setze(x + k * gross + 1, y - round(ry) + 1, BLAU_D)
        b.setze(x + k * gross, y - round(2 * ry) + 1 + abs(k) // 2, BLAU_H)


def extra(bild, f, leer):
    zug = GREIFT + 8 <= f < FERTIG and (f - GREIFT - 8) % 10 < 6
    # Falten laufen zu den Pfoten des Katers
    if GREIFT <= f < FERTIG:
        k = kante(f)
        for ziel in (0, 5, 10):
            for q in range(1, 9):
                p = q / 9
                x = KX + 6 + (max(KX + 8, k) - KX - 6) * p
                if x < k - 1 and x < 62:
                    for s in range(3):
                        bild.setze(x + s, 7 + (ziel - 7) * p, BLAU_H)
    # der Kater
    kx, ky = KX, 13
    if f < GREIFT:
        kx = KX
        if GREIFT - 10 <= f:
            ky -= round(2 * math.sin(math.pi * (f - GREIFT + 10) / 10))
    elif f < FERTIG:
        kx = KX - (1 if zug else 0)
    elif f >= TRAEGT:
        kx = KX + 21 * weich(f, TRAEGT, DORT) - 3 * weich(f, WARM, WARM + 10)
        ky -= (f // 4) % 2 if f < DORT else 0
    froh = f > WARM + 8
    katersitzt(bild, kx, ky, f, augen="zu" if zug or froh and (f // 10) % 3 == 0 else "auf")
    kx = round(kx)
    if GREIFT <= f < FERTIG:                            # Pfoten am Tuch, das neben ihm immer mehr wird
        bild.rechteck(kx + 4, 7, 3, 2, (255, 140, 40))
        g = 0.35 + 0.65 * weich(f, GREIFT + 6, FERTIG)
        tuch(bild, KX + 11, 13, g)
    elif FERTIG <= f < WARM:
        q = weich(f, FERTIG, TRAEGT)
        if f < DORT:
            tuch(bild, KX + 11 + (kx - KX), 13 - round(q), 1)
        else:
            x, y = bogen((f - DORT) / (WARM - DORT), 44, 12, MX, 9, 3)
            tuch(bild, x, y, 1 - 0.2 * (f - DORT) / (WARM - DORT))
    # die Maus
    if f < WARM:
        zittert = (f // 2) % 2
        maus(bild, MX + zittert, 13, f, links=True)
        if (f // 9) % 3 == 0:
            bild.setze(MX - 5, 7, (210, 240, 255))
            bild.setze(MX + 5, 9, (210, 240, 255))
    elif f < WIRFT:                                     # eingewickelt bis zur Nase
        y = 13 - (huepft(f, 1, 10) if f > WARM + 20 else 0)
        oval(bild, MX + 1, y - 2, 4.6, 2.4, BLAU)
        for k in (-2, 1, 4):
            bild.setze(MX + k, y - 1, BLAU_H)
            bild.setze(MX + k, y - 2, BLAU_D)
        maus(bild, MX, y - 2, f, links=True, zu_=(f // 12) % 2 == 0)
        for k in range(-3, 6):
            bild.setze(MX + k, y - 2 + (abs(k - 1) > 3), BLAU_H)
            bild.rechteck(MX + k, y - 1 + (abs(k - 1) > 3), 1, 1 if abs(k - 1) > 3 else 2, BLAU if k % 3 else BLAU_D)
        if f > WARM + 12:
            herz(bild, 39, 4 - (f // 10) % 2, gross=True)
    else:
        maus(bild, MX, 13 - (1 if f < WIRFT + 6 else huepft(f, 2, 8)), f, links=True, zu_=f > HELL + 20 and (f // 9) % 2 == 0)
        if f < HELL:
            u = (f - WIRFT) / (HELL - WIRFT)
            tuch(bild, MX, 9 - 6 * u, 0.8)
    if 14 <= f < GREIFT - 4:
        ausruf(bild, 20, 2, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
