"""Die Ziege frisst ein Kalenderblatt nach dem anderen von der Wand, und mit jedem Blatt springt draußen die Jahreszeit weiter, eben noch Schnee, dann Blumen, dann heiße Sonne und dann bunte Blätter. Der Bär kommt mit Schal, Regenschirm und Sonnenbrille kaum hinterher, und beim letzten Blatt schneit es wieder, und die Ziege rülpst eine Schneeflocke."""
import math

from szene import szene
from _beiwerk import baer, tropfen
from _buehne import huepft, scheibe, weich
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "kalenderziege"
TITEL = "Die Ziege frisst das Jahr"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, MAUER = (150, 60, 84), (206, 130, 80), (140, 84, 60), (250, 214, 160)
ZIEGE = ["......b.b...", ".......bb...", "......www...", "w....wwkww..", "wwwwwwwwwww.", ".wwwwwwww.b.", ".wwwwwwww...", ".w.w...w.w..", ".w.w...w.w.."]
KAUT = ZIEGE[:4] + ["wwwwwwwwkkw.", ".wwwwwwwww..", ".wwwwwwww.b.", ".w.w...w.w..", ".w.w...w.w.."]
ZF = {"w": (255, 255, 255), "k": (24, 16, 44), "b": (255, 190, 90)}
KX = 21                                                 # linke Kante des Kalenders
MX = 32                                                 # Hauswand zwischen drinnen und draußen
BISSE = (30, 82, 134, 186)                              # wann ein Blatt verschwindet
RUELPST, ENDE = 214, 254
# Himmel, Boden, Bodenkante, Krone des Baums
ZEITEN = (((110, 150, 214), (210, 222, 246), (255, 255, 255), None),
          ((130, 206, 250), (60, 170, 80), (130, 220, 110), (255, 160, 210)),
          ((70, 170, 255), (50, 150, 70), (110, 200, 80), (40, 160, 70)),
          ((150, 170, 200), (150, 110, 50), (220, 160, 60), (255, 120, 40)))
ZEICHEN = (["x.x.x", ".xxx.", "xx.xx", ".xxx.", "x.x.x"], [".xxx.", "xxoxx", "xooox", "xxoxx", ".xxx."], ["x.x.x", ".xxx.", "xxxxx", ".xxx.", "x.x.x"], ["..xx.", ".xxxx", "xxxxx", ".xxx.", "x...."])
ZFARBE = ((60, 130, 255), (255, 90, 160), (255, 180, 0), (230, 90, 20))


def welche(f):
    return sum(f >= t + 4 for t in BISSE)


def draussen(b, n):
    himmel, boden, kante, krone = ZEITEN[n % 4]
    b.rechteck(MX + 2, 0, 62 - MX, 13, himmel)
    b.rechteck(MX + 2, 13, 62 - MX, 1, kante)
    b.rechteck(MX + 2, 14, 62 - MX, 2, boden)


def hinten(bild, f, leer):
    for b, n in ((bild, welche(f)), (leer, 0)):
        b.rechteck(0, 0, MX, 14, WAND)
        b.rechteck(0, 14, MX, 1, BODEN)
        b.rechteck(0, 15, MX, 1, BODEN_D)
        b.rechteck(MX, 0, 2, 16, MAUER)
        draussen(b, n)


def blatt(b, x, y, n, klein=False):
    x, y = round(x), round(y)
    if klein:
        b.rechteck(x, y, 3, 3, (255, 255, 255))
        b.setze(x + 1, y + 1, ZFARBE[n % 4])
        return
    b.rechteck(x, y, 7, 7, (255, 255, 255))
    for dy, z in enumerate(ZEICHEN[n % 4]):
        for dx, c in enumerate(z):
            if c != ".":
                b.setze(x + 1 + dx, y + 1 + dy, ZFARBE[n % 4] if c == "x" else (255, 220, 60))


def baum(b, f, n):
    x = 40
    b.rechteck(x, 7, 2, 6, (130, 80, 56))
    krone = ZEITEN[n][3]
    if krone:
        scheibe(b, x + 0.5, 4.5, 4, krone)
        if n == 1:
            for dx, dy in ((-2, -1), (2, 1), (0, 2), (1, -2)):
                b.setze(x + dx, 5 + dy, (255, 255, 255))
        if n == 3:
            for dx, dy in ((-2, 0), (2, 1), (0, -2)):
                b.setze(x + dx, 5 + dy, (230, 50, 40))
    else:                                               # kahl und verschneit
        for x1, y1 in ((x - 3, 3), (x + 4, 3), (x - 1, 1)):
            b.linie(x, 7, x1, y1, (130, 80, 56))
            b.setze(x1, y1 - 1, (255, 255, 255))


def extra(bild, f, leer):
    n = welche(f)
    m = n % 4
    seit = f - (BISSE[n - 1] + 4 if n else -40)
    # der Kalender: rote Kante, vorderstes Blatt
    bild.rechteck(KX, 1, 7, 2, (240, 50, 70))
    bild.rechteck(KX + 1, 0, 1, 2, (255, 255, 255))
    bild.rechteck(KX + 5, 0, 1, 2, (255, 255, 255))
    blatt(bild, KX, 3, n)
    # die Ziege
    kaut = n and seit < 28
    p = 0
    for t in BISSE:
        p = max(p, weich(f, t - 10, t - 2) - weich(f, t + 4, t + 14))
    x = 9 + 5 * p
    z = list(KAUT if kaut and (f // 4) % 2 or RUELPST <= f < RUELPST + 12 else ZIEGE)
    if zu(f, 48, 12) or kaut and (f // 8) % 2:
        z[3] = z[3].replace("k", "w")
    mal(bild, x, 13, z, ZF)
    for k, t in enumerate(BISSE):                       # das Blatt im Maul wird kleiner
        if t <= f < t + 4:
            blatt(bild, KX - 1, 4, k)
        elif t + 4 <= f < t + 18:
            blatt(bild, x + 4, 9, k, True)
        elif t + 18 <= f < t + 28:
            bild.rechteck(round(x) + 5, 10, 1, 1, (255, 255, 255))
    if RUELPST <= f:                                    # hicks: eine Schneeflocke
        u = f - RUELPST
        if u < 34:
            sx, sy = 16, 7 - 0.2 * u
            for dx, dy in ((0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1), (0, 2), (2, 0), (-2, 0), (0, -2)):
                bild.setze(sx + dx, sy + dy, (190, 230, 255) if (dx, dy) != (0, 0) else (255, 255, 255))
    # draußen: Baum, Wetter, Bär
    baum(bild, f, m)
    if m == 0:
        for k in range(6):
            y = (f * 0.3 + 5 * k) % 15 - 1
            if y < 13:
                bild.setze(36 + (k * 11 + round(math.sin(f / 9 + k))) % 27, y, (255, 255, 255))
    elif m == 1:
        for x0, c in ((36, (255, 230, 80)), (46, (255, 255, 255)), (62, (255, 90, 150))):
            bild.setze(x0, 12, c)
            bild.setze(x0 - 1, 11, c)
            bild.setze(x0 + 1, 11, c)
            bild.setze(x0, 11, (255, 150, 40))
    elif m == 2:
        scheibe(bild, 61, 1, 3, (255, 220, 50))
    else:
        for k in range(4):                              # Blätter wehen
            u = (f * 0.4 + 6 * k) % 16
            if u < 13:
                bild.setze(36 + (k * 9 + u * 0.8) % 27, u, (255, 140, 30) if k % 2 else (240, 70, 40))
    bx = 54
    eilig = n and seit < 14
    hoch = huepft(f, 1, 4) if eilig else 0
    baer(bild, bx, 13 - hoch, f, schreck=bool(eilig), froh=m == 1 and not eilig)
    y = 13 - hoch
    if eilig:
        pass
    elif m == 0:                                        # Mütze und Schal
        bild.rechteck(bx - 4, y - 11, 8, 2, (240, 50, 70))
        bild.rechteck(bx - 1, y - 12, 2, 1, (255, 255, 255))
        bild.rechteck(bx - 4, y - 4, 8, 1, (240, 50, 70))
        bild.rechteck(bx + 2, y - 3, 2, 2, (240, 50, 70))
    elif m == 1:                                        # eine Blume hinter dem Ohr
        bild.rechteck(bx + 3, y - 11, 3, 3, (255, 90, 150))
        bild.setze(bx + 4, y - 10, (255, 230, 80))
    elif m == 2:                                        # Sonnenbrille
        bild.rechteck(bx - 4, y - 8, 8, 1, (24, 16, 44))
        bild.rechteck(bx - 3, y - 8, 3, 2, (24, 16, 44))
        bild.rechteck(bx + 1, y - 8, 3, 2, (24, 16, 44))
        tropfen(bild, f, bx - 6, 4, (255, 255, 255), -1)
    else:                                               # Regenschirm
        bild.rechteck(bx + 5, 3, 1, 8, (90, 60, 50))
        for k, h in enumerate((2, 5, 6)):
            bild.rechteck(bx + 1 - h, k, 2 * h + 1, 1, (90, 60, 220) if k % 2 == 0 else (150, 120, 255))
    if f > RUELPST + 16:
        herzen(bild, f, RUELPST + 16, ((3, 4),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
