"""Zwei runde Kekse mit schwarzen Räubermasken schleichen nachts in der Küche zum großen Glas mit roter Marmelade und schleppen es zu zweit davon, da geht das Licht an, und die Maus mit der Polizeimütze steht vor ihnen. Vor Schreck lassen sie das Glas fallen, rutschen aus und kleben aufeinander fest, und nun sind sie ein echter Spitzbub auf dem Keksteller."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import laufweg
from _stell import mischen, platzer, zu
from _werkbank import gedreht

NAME = "spitzbuben"
TITEL = "Zwei Spitzbuben"
MODELL = "Opus 5.6"

DUNKEL, HELL = (24, 26, 92), (150, 80, 116)
BODEN_D, BODEN_H = (76, 66, 130), (236, 176, 110)
KEKS = ["..ccc..", ".chccc.", "mmmmmmm", "mwkmwkm", "ccccccc", ".ccscc.", "..ccc.."]
KF = {"c": (246, 188, 112), "h": (255, 222, 164), "m": (16, 12, 34), "w": (255, 255, 255), "k": (16, 12, 34), "s": (150, 74, 50)}
ROT, ROT_D, GLAS = (236, 24, 60), (170, 10, 50), (196, 226, 255)
KOMMT, HEBT, TRAEGT, LICHT, FAELLT, KLEBT, HOLT, TELLER, ENDE = 8, 58, 66, 112, 124, 152, 176, 214, 254
JX, SX = 44, 24                                         # wo das Glas steht und wo es hinfällt


def hinten(bild, f, leer):
    p = round(weich(f, LICHT, LICHT + 5) * 4) / 4
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(DUNKEL, HELL, q))
        b.rechteck(0, 14, 64, 1, mischen(BODEN_D, BODEN_H, q))
        b.rechteck(0, 15, 64, 1, mischen((50, 44, 96), (170, 110, 80), q))


def keks(b, x, y, f, geht=False, schreck=False, versatz=0, links=False):
    z = list(KEKS)
    if schreck:
        z[2], z[3], z[5] = "mwwmwwm", "mwkmwkm", ".cckcc."
    elif zu(f, 40, 8 + versatz):
        z[3] = "mmmmmmm"
    mal(b, x + 0.5, y - 1, z, KF, links)
    s = 1 if geht and (f // 4 + versatz) % 2 else 0
    b.setze(round(x) - 2 + s, y, KF["c"])
    b.setze(round(x) + 2 - s, y, KF["c"])


def glas(b, x, y):
    """Marmeladenglas, 9 breit und 9 hoch."""
    x = round(x)
    b.rechteck(x - 4, y - 8, 9, 9, GLAS)
    b.rechteck(x - 3, y - 5, 7, 5, ROT)
    b.rechteck(x - 3, y - 6, 7, 1, (255, 255, 255))
    b.rechteck(x - 4, y - 8, 9, 2, (255, 215, 80))
    b.rechteck(x - 2, y - 4, 1, 3, (255, 130, 150))
    b.setze(x + 1, y - 3, (255, 220, 120))
    b.setze(x + 2, y - 1, (255, 220, 120))


def liegt(b, x, y, f, augen=True):
    """Der Spitzbub von der Seite: Keks, Marmelade, Keks; 9 breit und 7 hoch."""
    x = round(x)
    for oben, n in ((y - 6, 0), (y - 2, 1)):
        b.rechteck(x - 3, oben, 7, 1, KF["h"] if n == 0 else KF["c"])
        b.rechteck(x - 4, oben + 1, 9, 1, KF["c"])
        b.rechteck(x - 3 if n else x - 4, oben + 2, 7 if n else 9, 1, KF["c"])
        if augen:
            b.rechteck(x - 4, oben + 1, 9, 1, KF["m"])
            if not zu(f, 34, 10 + 9 * n):
                for s in (-2, 2):
                    b.setze(x + s, oben + 1, KF["w"])
    b.rechteck(x - 4, y - 3, 9, 1, ROT)
    b.setze(x + 4, y - 2, ROT)


def tellerchen(b, x, y):
    b.rechteck(x - 7, y, 15, 1, (255, 255, 255))
    b.rechteck(x - 5, y + 1, 11, 1, (180, 210, 250))


def extra(bild, f, leer):
    schreck = f >= LICHT + 3
    # das Glas und die beiden Räuber
    if f < FAELLT:
        jx = JX - (JX - SX) * weich(f, TRAEGT, LICHT + 2)
        hebt = 1 if HEBT + 4 <= f else 0
        traegt = TRAEGT <= f < LICHT + 2
        if f < HEBT:                                    # auf Zehenspitzen
            for n, ziel in ((0, JX - 9), (1, JX + 9)):
                t0 = KOMMT + (0 if n else 14)
                x = -8 + (ziel + 8) * weich(f, t0, HEBT - (10 if n else 0))
                if n and f < HEBT - 10:                 # der erste schleicht hinter dem Glas vorbei
                    keks(bild, x, 13, f, geht=True, versatz=0)
                elif n:
                    keks(bild, x, 13, f, links=True)
            glas(bild, jx, 13)
            x = -8 + (JX - 9 + 8) * weich(f, KOMMT + 14, HEBT)
            keks(bild, x, 13, f, geht=f < HEBT - 2, versatz=1)
        else:
            glas(bild, jx, 13 - hebt)
            for n, dx in ((0, -9), (1, 9)):
                keks(bild, jx + dx, 13, f, geht=traegt, schreck=schreck, versatz=n)
    else:
        u = f - FAELLT
        # das Glas zerspringt, die Marmelade läuft aus
        w = min(26, 4 + 2 * u)
        if u < 4:
            glas(bild, SX, 13)
        else:
            bild.rechteck(SX - w // 2, 13, w, 1, ROT)
            bild.rechteck(SX - w // 2 + 3, 14, max(1, w - 6), 1, ROT_D)
            platzer(bild, f, FAELLT + 4, SX, 8, GLAS, 8, 12)
            platzer(bild, f, FAELLT + 5, SX, 9, ROT, 6, 12)
        if f < KLEBT:                                   # sie rutschen aus und wirbeln
            p = max(0, (u - 4) / (KLEBT - FAELLT - 4))
            z = list(KEKS)
            z[2], z[5] = "mwwmwwm", ".cckcc."
            q = max(0, p * 2 - 1)
            ax, ay = SX - 9 - 3 * math.sin(min(1, 2 * p) * math.pi / 2) + 12 * q, 9 - 4 * math.sin(p * math.pi)
            bx, by = SX + 9 + 3 * math.sin(min(1, 2 * p) * math.pi / 2) - 12 * q, 9 - 5 * p - 2 * math.sin(p * math.pi)
            gedreht(bild, ax, ay, z, KF, p * 6.3)
            gedreht(bild, bx, max(4, by), z, KF, -p * 6.3)
        elif f < HOLT:
            liegt(bild, SX, 12, f)
            if f < KLEBT + 10:
                for s in (-1, 1):
                    for k in range(3):
                        bild.setze(SX + s * (6 + (f - KLEBT) * 0.6 + k), 11 - 2 * k + (f - KLEBT) * 0.2, ROT)
    # die Polizeimaus
    if f >= LICHT:
        x, _, links = laufweg(f, (LICHT, 68), (LICHT + 8, 50), (KLEBT + 8, 50), (HOLT - 2, SX + 11), (HOLT + 12, SX + 11), (TELLER, 42), (TELLER + 1, 42))
        links = f < HOLT + 12
        if HOLT <= f < TELLER + 10:                     # der Spitzbub hüpft auf ihren Kopf und dann auf den Teller
            if f < TELLER:
                q = min(1, (f - HOLT) / 10)
                lx, ly = bogen(q, SX, 12, x, 6, 0)
            else:
                lx, ly = bogen((f - TELLER) / 10, x, 6, 55, 12, 0)
            liegt(bild, lx, max(6, round(ly)), f)
        maus(bild, x, 13, f, links=links)
        m = round(x) + (1 if links else -1)             # die Polizeimütze
        bild.rechteck(m - 2, 7, 5, 2, (40, 110, 255))
        bild.setze(m, 7, (255, 220, 80))
        bild.rechteck(m - 3 if links else m + 1, 9, 3, 1, (20, 40, 130))
        if LICHT + 6 <= f < FAELLT + 8:
            ausruf(bild, 58, 4)
    # der Keksteller
    if f >= HOLT - 8:
        tx = 55 + 16 * (1 - weich(f, HOLT - 8, HOLT + 6))
        tellerchen(bild, round(tx), 13)
        if f >= TELLER + 10:
            liegt(bild, tx, 12, f)
            herzen(bild, f, TELLER + 12, ((44, 3), (60, 4)), farbe=(255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
