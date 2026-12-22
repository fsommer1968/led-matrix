"""Unten im dicken Christbaum ist ein Tunnel, die graue Lok fährt hinein und kommt kunterbunt wieder heraus, der Kater kommt mit Kugeln und Lametta heraus. Dann zwängt sich der dicke Bär hinein, und auf einmal läuft der ganze Baum auf Bärenbeinen davon, und Lok und Kater ziehen hinterher."""
from basis import Bild
from szene import eff, gestalt, szene
from _buehne import weich
from _figurinen import stern
from _form import mal
from _raffen import gerafft
from _stell import zimmer

NAME = "tunnelbaum"
TITEL = "Der Tunnelbaum"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (30, 42, 112), (186, 108, 58), (110, 60, 32)
LOK = ["kkkkk...kk.", ".cc.k...kk.", ".cc.kkkkkk.", "kkkkkkkkkkk", "kkkkkkkkkkk", "r.oo..oo.oo", "..oo..oo.oo"]
GRAU = {"k": (138, 146, 176), "c": (90, 98, 130), "r": (90, 98, 130), "o": (84, 90, 122)}
BUNT = {"k": (255, 60, 70), "c": (255, 225, 90), "r": (255, 225, 90), "o": (70, 210, 120)}
KATER = [gestalt("kater", "geht", k)[0] for k in (0, 1)]
KF = {"a": (255, 125, 20), "b": (20, 14, 34), "c": (255, 225, 190), "p": (255, 150, 170)}
BAER = [".bb.......", "bbbbb.....", "bbkbbb....", "nbbbbbbbb.", "nnbbbbbbbb", "..bbbbbbbb", "..bbbbbbbb", "..bb..bbb.", "..bb..bbb."]
BF = {"b": (196, 118, 58), "k": (24, 14, 30), "n": (250, 205, 150)}
BX = 32                                                 # Mitte des Baums
L_T, K_T, B_T, STECKT, LAEUFT, ZIEHT, ENDE = 4, 62, 112, 138, 154, 164, 252
GRUEN, HELL = (0, 125, 50), (40, 185, 85)
HALB = (0, 1, 2, 3, 5, 4, 6, 8, 10, 9, 11, 12)          # halbe Breite je Zeile von der Spitze an
KUGELN = ((-1, 5, (255, 60, 70)), (2, 7, (90, 170, 255)), (-5, 8, (255, 205, 50)), (0, 10, (255, 110, 200)), (5, 10, (255, 205, 50)), (-5, 11, (90, 170, 255)), (2, 12, (255, 60, 70)))
RAHMEN, FINSTER = (205, 180, 220), (8, 8, 26)


class Neben(Bild):
    """Zeichnet nur links (oder rechts) von einer Spalte: So verschwindet eine Figur im Tunnel."""

    def __init__(self, bild, grenze, rechts):
        self.px, self.grenze, self.rechts = bild.px, grenze, rechts

    def setze(self, x, y, farbe):
        if round(x) != self.grenze and (round(x) > self.grenze) == self.rechts:
            super().setze(x, y, farbe)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=BODEN, dunkel=BODEN_D)


def baum(bild, x, y=0, zeilen=12, tore=True):
    """Dicker Christbaum mit Stern und Kugeln, unten links und rechts je ein Tunneltor."""
    x, y = round(x), round(y)
    for k, h in enumerate(HALB[:zeilen]):
        bild.rechteck(x - h, 2 + y + k, 2 * h + 1, 1, GRUEN)
        if k + 1 == zeilen or HALB[k + 1] < h or k > 9:
            bild.setze(x - h, 2 + y + k, HELL)
            bild.setze(x + h, 2 + y + k, HELL)
    if tore:
        for s in (-1, 1):
            bild.rechteck(x + (8 if s > 0 else -12), 6 + y, 5, 8, RAHMEN)
            bild.rechteck(x + (9 if s > 0 else -13), 7 + y, 5, 7, FINSTER)
    for dx, zy, c in KUGELN:
        if zy + 1 < 2 + zeilen:
            bild.rechteck(x + dx, zy + y, 2, 2, c)
            bild.setze(x + dx, zy + y, tuple(min(255, k + 90) for k in c))
    stern(bild, x, 2 + y, gross=False)


def kater(b, x, f, links=False, geschmueckt=False):
    mal(b, x, 13, KATER[(f // 4) % 2], KF, links)
    if geschmueckt:
        x, s = round(x), -1 if links else 1
        for k in range(9):                              # Lametta über dem Rücken
            b.setze(x + s * (k - 5), 9 + (k // 2) % 2, (235, 242, 255))
        for k, dx in enumerate((-4, -1, 2)):            # Kugeln am Bauch
            b.rechteck(x + s * dx, 11, 2, 2, ((255, 60, 90), (90, 170, 255), (255, 225, 60))[k])
        kx = x + (4 if s > 0 else -5)                   # ein Stern zwischen den Ohren
        for dx, dy in ((0, 0), (0, -1), (0, 1), (-1, 0), (1, 0)):
            b.setze(kx + dx, 5 + dy, (255, 225, 70))


def lok(b, x, f, farben, links=False):
    mal(b, x, 13 - (f // 3) % 2, LOK, farben, links)
    if farben is BUNT:
        for k in range(2):                              # bunter Dampf
            u = (f + 8 * k) % 16
            b.rechteck(round(x) + (2 - u // 3 if not links else u // 3 - 4), 5 - u // 5, 2, 2, ((255, 255, 255), (255, 190, 225))[k])


def extra(bild, f, leer):
    # der Baum bebt, wenn einer drin ist
    drin = any(a <= f < b for a, b in ((L_T + 24, L_T + 36), (K_T + 24, K_T + 34), (STECKT - 4, LAEUFT)))
    if f < LAEUFT:
        baum(bild, BX + ((f // 2) % 2 if drin else 0))
    hinein, heraus = Neben(bild, BX - 9, False), Neben(bild, BX + 9, True)
    if L_T <= f < L_T + 26:                             # die Lok: grau hinein, bunt heraus
        lok(hinein, -8 + 1.4 * (f - L_T), f, GRAU)
    elif L_T + 32 <= f < K_T + 8:
        lok(heraus, 34 + 1.4 * (f - L_T - 32), f, BUNT)
    if K_T <= f < K_T + 26:                             # der Kater: hinein und geschmückt heraus
        kater(hinein, -8 + 1.4 * (f - K_T), f)
    elif K_T + 32 <= f < B_T + 8:
        kater(heraus, 34 + 1.4 * (f - K_T - 32), f, geschmueckt=True)
    if B_T <= f < LAEUFT:                               # der dicke Bär zwängt sich von rechts hinein
        x = 70 - 30 * weich(f, B_T + 4, STECKT + 8)
        z = list(BAER)
        if (f // 4) % 2 and f < STECKT + 8:
            z[-1] = ".bb..bbb.."
        mal(heraus, x, 13, z, BF)
    # der Baum läuft auf Bärenbeinen davon, die bunte Lok und der Kater ziehen hinterher
    if f >= LAEUFT:
        x = BX - 92 * min(1, max(0, (f - ZIEHT) / (ENDE - ZIEHT - 4)))
        geht = f > ZIEHT
        wippt = (f // 5) % 2 if geht else 0
        for k, dx in enumerate((-8, -4, 5, 9)):
            hebt = 1 if geht and (f // 5 + k) % 2 else 0
            bild.rechteck(round(x) + dx - 1, 12, 3, 2 - hebt, BF["b"])
        baum(bild, x, -1, zeilen=11, tore=False)
        mal(bild, round(x) - 13, 11 - wippt, [r[:6] for r in BAER[:5]], BF)
        fern = 26 * (1 - weich(f, LAEUFT + 2, ZIEHT + 14))
        lok(bild, x + 26 + fern, f, BUNT, links=True)
        kater(bild, x + 42 + fern, f, links=True, geschmueckt=True)


bilder = gerafft(szene("kammer", [], [eff("ausruf", LAEUFT, 14, 12, 1)], ende=ENDE, hinten=hinten, extra=extra), 236)
