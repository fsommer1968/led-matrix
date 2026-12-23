"""Im Malbuch ist die Silvesternacht nur mit weißen Strichen gezeichnet, und der Bär steht farblos unter dem farblosen Feuerwerk. Da kommt die Maus mit dem Buntstift und malt eines nach dem anderen aus, und zuletzt bekommt auch der Bär seine Farbe und malt ihr dafür ein großes rotes Herz."""
import math

from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import weich
from _gestalten import huepft, maus
from _raffen import gerafft

NAME = "malbuch"
TITEL = "Das Malbuch"
MODELL = "Opus 5.6"

SEITE, KANTE, STRICH = (22, 24, 58), (110, 116, 176), (214, 220, 244)
ROT, BLAU, GELB, BRAUN = (255, 70, 90), (80, 180, 255), (255, 214, 60), (206, 124, 60)
BLUMEN = ((9, 5, ROT), (21, 4, GELB), (33, 5, BLAU))
BX, HX, HY = 57, 46, 3                                  # Bär, Herz (Mitte, oberste Zeile)
UMRISS = [".ww....ww.", "w..wwww..w", "w........w", "w.w....w.w", "w...ww...w", ".w..ww..w.", ".w.w..w.w.", "w........w", "w.w....w.w", ".w......w.", ".www..www."]
HERZ = [".ww.ww.", "wwwwwww", "wwwwwww", ".wwwww.", "..www..", "...w..."]
HERZRAND = [".ww.ww.", "w..w..w", "w.....w", ".w...w.", "..w.w..", "...w..."]
MALT, TAKT, BAERMALT, FERTIG, STIFT, HERZMALT, HERZDA, ENDE = 24, 32, 122, 156, 170, 182, 212, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, SEITE)
        b.rechteck(0, 14, 64, 1, STRICH)
        for k in range(8):                              # Heftung des Buches am linken Rand
            b.setze(0, 2 * k, KANTE)


def blume(b, x, y, farbe, p):
    """Gezeichnete Feuerwerksblume mit acht dicken Strahlen, von links her bis zum Anteil p ausgemalt."""
    for k in range(8):
        w = k * math.pi / 4
        for q in (2, 3, 4):
            d = q if k % 2 == 0 else q * 0.75
            px, py = x + round(d * math.cos(w)), y + round(d * math.sin(w))
            b.setze(px, py, farbe if px <= x - 5 + 11 * p else STRICH)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + dy, (255, 250, 210) if x + dx <= x - 5 + 11 * p else SEITE if dx == dy == 0 else STRICH)


def baer(b, f, p, y, froh):
    """Der Bär: erst nur Umrisse, von oben nach unten ausgemalt."""
    z = list(BAER)
    if froh and (f // 9) % 2:
        z[2] = "bbnbbbbnbb"
    if froh:
        z[5] = ".bbbkkbbb."
    n = len(z)
    for r in range(n):
        gemalt = r < n * p
        for c in range(10):
            if gemalt and z[r][c] != ".":
                b.setze(BX - 5 + c, y - n + 1 + r, BAERF[z[r][c]])
            elif not gemalt and UMRISS[r][c] == "w":
                b.setze(BX - 5 + c, y - n + 1 + r, STRICH)


def stift(b, x, y, farbe, links=False):
    """Buntstift, immer gleich schräg: die Spitze ist bei (x, y), das Ende zeigt zur Pfote hinunter."""
    x, y = round(x), round(y)
    s = 1 if links else -1
    b.setze(x, y, farbe)
    b.setze(x + s, y + 1, (255, 232, 190))
    b.setze(x, y + 1, (255, 232, 190))
    for k in range(2, 6):
        b.setze(x + s * (k // 2 + 1), y + k, farbe)
        b.setze(x + s * (k // 2), y + k, tuple(v * 3 // 4 for v in farbe))


def extra(bild, f, leer):
    # drei Feuerwerke, eines nach dem anderen ausgemalt; die Spitze fährt hin und her, die Maus geht darunter mit
    spitze, farbe = None, ROT
    for n, (x, y, c) in enumerate(BLUMEN):
        t = MALT + TAKT * n
        p = min(1, max(0, (f - t) / 22))
        blume(bild, x, y, c, p)
        if f >= t - 9:
            farbe = c
            spitze = (x - 5 + 9 * p, y + 1.6 * math.sin(f * 0.9) * (0 < p < 1))
        if p >= 1 and (f // 8 + n) % 4 == 0:            # fertig gemalt funkelt es
            for dx, dy in ((5, -3), (-5, 3), (5, 3)):
                bild.setze(x + dx, y + dy, c)
    pb = min(1, max(0, (f - BAERMALT) / (FERTIG - BAERMALT - 4)))
    if f >= BAERMALT - 12:
        q = weich(f, BAERMALT - 12, BAERMALT)
        farbe = BRAUN
        spitze = (38 + (BX - 6 - 38) * q, 5 - 2 * q + 5 * pb + (f // 3) % 2 * (0 < pb < 1))
    froh = f >= FERTIG
    baer(bild, f, pb, 13 - (huepft(f, 1, 10) if f >= HERZDA else 0), froh)
    # Wege der Maus: immer drei Spalten links unter der Spitze
    if spitze is None:
        spitze = (BLUMEN[0][0] - 5 - 12 * (1 - weich(f, 0, MALT - 9)), 5)
    x = spitze[0] - 4
    if f >= FERTIG:                                     # fertig: sie tritt zurück und schaut zu
        x = BX - 10 - 6 * weich(f, FERTIG, STIFT)
    nah = f >= HERZDA
    maus(bild, x, 13 - (huepft(f, 1, 9) if nah else 0), f, zu_=nah and (f // 9) % 2 == 0)
    if f < FERTIG:
        stift(bild, spitze[0], spitze[1], farbe)
    # der Bär nimmt den roten Stift und malt ihr ein Herz
    if f >= HERZMALT:
        p = min(1, (f - HERZMALT) / (HERZDA - HERZMALT))
        rand, voll = min(1, p * 2), max(0, p * 2 - 1)
        puls = nah and (f // 8) % 2
        for r in range(6):
            for c in range(7):
                if HERZRAND[r][c] == "w" and c <= 7 * rand or HERZ[r][c] == "w" and r < 6 * voll:
                    bild.setze(HX - 3 + c, HY + r, (255, 110, 130) if puls else (255, 40, 70))
        if p < 1:
            stift(bild, HX + 3 - (3 * abs(math.sin(f * 0.35)) if p < 1 else 0), HY + 5 * abs(math.sin(p * 9)), ROT, links=True)
    elif f >= STIFT:
        stift(bild, HX + 3, HY + 3, ROT, links=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
