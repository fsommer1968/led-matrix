"""Die Maus badet gemütlich in der großen dampfenden Teetasse, der Weihnachtsmann liest daneben Zeitung und greift nach der Tasse, ohne hinzuschauen, sie schwebt höher und höher bis vor seinen Mund. Da sehen sich beide erschrocken in die Augen, er lacht, stellt sie wieder hin und wirft ihr einen Keks als Luftmatratze hinein."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import zittern
from _gesichter import arm, muetze, santa
from _raffen import gerafft
from _stell import zimmer
from _truhe import mausvorn

NAME = "tassenbad"
TITEL = "Badezeit in der Teetasse"
MODELL = "Opus 5.6"

WAND = (40, 88, 110)
TASSE, TASSE_D = (90, 150, 255), (50, 96, 214)
CX, TX = 49, 14                                         # Kopf und Tasse
GREIFT, HEBT, OBEN, SIEHT, LACHT, STELLT, STEHT, KEKS, LIEGT, ENDE = 46, 64, 98, 104, 130, 148, 176, 186, 202, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 96, 60), (110, 56, 36))


def tasse(b, x, y, f):
    """Große Tasse, 15 breit und 8 hoch, mit Henkel links; Mitte bei x, Boden auf Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 7, y - 7, 15, 6, TASSE)
    b.rechteck(x - 6, y - 1, 13, 1, TASSE)
    b.rechteck(x - 5, y, 11, 1, TASSE_D)
    b.rechteck(x - 7, y - 7, 15, 1, (235, 242, 255))
    for k in range(3):                                  # weiße Punkte
        b.rechteck(x - 4 + 4 * k, y - 4, 2, 2, (235, 242, 255))
    b.rechteck(x - 10, y - 6, 3, 1, TASSE)
    b.rechteck(x - 10, y - 5, 1, 3, TASSE)
    b.rechteck(x - 10, y - 2, 3, 1, TASSE)


def extra(bild, f, leer):
    # der Weihnachtsmann, erst hinter der Zeitung versteckt
    zeitung = 1 - weich(f, OBEN - 2, SIEHT)
    lacht = f >= LACHT
    augen = "weit" if SIEHT - 2 <= f < LACHT else "froh" if lacht and (f // 10) % 3 else "auf"
    santa(bild, CX, 5 - (1 if lacht and (f // 5) % 2 and f < STELLT + 10 else 0), f, augen=augen)
    muetze(bild, CX, 5 - (1 if lacht and (f // 5) % 2 and f < STELLT + 10 else 0), 17, 7, (230, 35, 50), schief=3)
    if zeitung > 0.05:
        oben = 5 + round(10 * (1 - zeitung))
        b_ = 21
        bild.rechteck(CX - 10, oben, b_, 14 - oben, (232, 234, 242))
        for y in range(oben + 2, 14, 2):
            for k in (0, 1):
                bild.rechteck(CX - 8 + 10 * k, y, 7, 1, (140, 146, 176))
        if oben < 9:                                    # ein Bild in der Zeitung
            bild.rechteck(CX + 2, oben + 2, 7, 4, (120, 180, 120))
        bild.rechteck(CX, oben, 1, 14 - oben, (180, 184, 206))
    # Weg der Tasse
    p = weich(f, HEBT, OBEN) - weich(f, STELLT, STEHT)
    tx = TX + 17 * p
    ty = 13 - round(2 * min(1, 1.6 * p))
    schreck = SIEHT <= f < LACHT
    ruft = OBEN - 22 <= f < LACHT
    # die Maus badet
    my = ty - 7 - (1 if (f // 14) % 2 and not ruft and f < KEKS else 0)
    if f < KEKS + 6:
        mausvorn(bild, tx + (zittern(f) if schreck else 0), my + 1, f, froh=f < HEBT and (f // 30) % 2 == 1, schreck=ruft)
    else:                                               # auf dem Keks
        q = weich(f, KEKS + 6, LIEGT)
        mausvorn(bild, tx, 7 - round(3 * q), f, froh=f > LIEGT + 6)
    if f >= KEKS:
        q = min(1, (f - KEKS) / 10)
        kx, ky = CX - 14 + (tx - CX + 14) * q, 7 - 12 * q * (1 - q) - 2 * q
        bild.rechteck(round(kx) - 5, round(ky), 11, 1, (240, 180, 90))
        for d in (-3, 1, 4):
            bild.setze(round(kx) + d, round(ky), (130, 60, 40))
    tasse(bild, tx, ty, f)
    # Dampf und Schaum
    for k in range(2):
        u = (f + 17 * k) % 34
        if u < 26:
            x = tx - 5 + 10 * k + round(math.sin(u * 0.3))
            bild.setze(x, ty - 9 - u // 5, (200, 226, 240))
            bild.setze(x, ty - 8 - u // 5, (200, 226, 240)) if u // 5 < 4 else None
    for d in (-5, -3, 3, 5):
        if (d + f // 9) % 3:
            bild.setze(round(tx) + d, round(ty) - 8, (245, 250, 255))
    # der Arm greift nach der Tasse
    if GREIFT <= f < STEHT + 10:
        a = weich(f, GREIFT, HEBT - 4) - weich(f, STEHT, STEHT + 10)
        x1 = tx + 6 if HEBT - 4 <= f < STEHT else CX - 6 + (tx + 6 - CX + 6) * a
        if CX - 7 - x1 > 1:
            arm(bild, CX - 9, 11, x1, max(8, ty - 4))
        else:
            bild.rechteck(round(x1), round(ty) - 4, 3, 3, (60, 170, 90))
    if schreck:
        ausruf(bild, 21, 1)
    if f > LIEGT + 10:
        herz(bild, 30, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
