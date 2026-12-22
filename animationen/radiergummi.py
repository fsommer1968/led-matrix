"""Auf dem weißen Papier malt der Bleistift einen Schneemann, und der Radiergummi rubbelt ihn sofort wieder weg, auch die Tanne, da kritzelt der Bleistift vor Wut das ganze Blatt dunkel. Doch der Radiergummi rubbelt einen weißen Mond hinein, dann Sterne und Schnee, und es ist die schönste Winternacht, und beide freuen sich."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "radiergummi"
TITEL = "Bleistift gegen Radiergummi"
MODELL = "Opus 5.6"

PAPIER, STRICH, GRAPHIT = (214, 220, 238), (60, 70, 130), (52, 62, 132)
MANN = ["..aaaa..", "..aaaa..", ".aaaaaa.", "..a..a..", ".a.aa.a.", ".a....a.", "..aaaa..", ".a....a.", "a..aa..a", "a......a", "a..aa..a", ".aaaaaa."]
BAUM = ["....a....", "...aaa...", "..a...a..", "...a.a...", "..a...a..", ".a.....a.", "..a...a..", ".a.....a.", "a.......a", "aaaaaaaaa", "...a.a...", "...aaa..."]
GUMMI = ["ppppbbb", "ppppbbb", "wkpkwbb", "ppppbbb", "ppppbbb"]
GF = {"p": (255, 120, 160), "b": (70, 140, 255), "w": (255, 120, 160), "k": (30, 14, 50), "m": (170, 30, 80)}
B1, A1, W1, B2, A2, W2, WUT, VOLL, MOND, STERNE, SCHNEE, FERTIG, ENDE = 8, 44, 66, 78, 110, 130, 136, 172, 184, 200, 216, 236, 254
MX, BX = 20, 24
STERNORTE = ((8, 3), (15, 6), (32, 3), (41, 6), (61, 8))
HX, SX = 37, 47                                         # hier warten Radiergummi und Bleistift


def punkte(z, x0, y0):
    """Die Striche einer Zeichnung in der Reihenfolge, in der sie entstehen."""
    p = [(x0 + dx, y0 + dy) for dy, r in enumerate(z) for dx, c in enumerate(r) if c == "a"]
    return p


MANN_P, BAUM_P = punkte(MANN, MX - 4, 2), punkte(BAUM, BX - 4, 2)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, PAPIER)


def bleistift(b, x, y, f, wut=False, froh=False):
    """Gelber Bleistift, schräg; die Spitze zeigt nach links unten auf (x, y)."""
    x, y = round(x), round(y)
    c = (255, 80, 60) if wut and (f // 3) % 2 else (255, 190, 20)
    b.setze(x, y, (40, 40, 70))
    b.setze(x + 1, y - 1, (240, 200, 160))
    b.setze(x + 1, y, (240, 200, 160))
    b.setze(x, y - 1, (240, 200, 160))
    for k in range(6):
        for dx, dy in ((0, 0), (1, 0), (0, -1), (-1, 0)):
            b.setze(x + 2 + k + dx, y - 2 - k + dy, c if dx >= 0 else (216, 140, 10))
    b.rechteck(x + 8, y - 9, 2, 2, (200, 206, 230))
    b.rechteck(x + 9, y - 10, 2, 2, (255, 120, 150))
    # zwei Augen auf dem Schaft
    for dx, dy in ((4, -5), (6, -5)):
        if froh and (f // 9) % 2 or zu(f, 48, 10):
            b.setze(x + dx, y + dy, (120, 60, 10))
        else:
            b.setze(x + dx, y + dy, (255, 255, 255))
            b.setze(x + dx, y + dy + 1, (20, 14, 40))


def gummi(b, x, y, f, reibt=False, froh=False):
    """Radiergummi, halb rosa und halb blau, 7 breit und 5 hoch; Mitte unten bei (x, y)."""
    x = round(x) + (1 if reibt and (f // 2) % 2 else 0)
    z = list(GUMMI)
    if froh and (f // 9) % 2 or zu(f, 44, 20):
        z[2] = "ppppbbb"
    if froh:
        z[3] = "pmmmbbb"
    mal(b, x + 0.5, y, z, GF)
    b.setze(x - 2, round(y) + 1, (120, 70, 130))
    b.setze(x + 2, round(y) + 1, (120, 70, 130))


def zeichnung(b, p, u, weg):
    """Bis zum Anteil u gezeichnet, bis zum Anteil weg (von oben) schon wieder ausradiert."""
    n = round(len(p) * u)
    grenze = 1 + 13 * weg
    for x, y in p[:n]:
        if weg <= 0 or y > grenze:
            b.setze(x, y, STRICH)
    return p[min(len(p) - 1, max(0, n - 1))]


def extra(bild, f, leer):
    stift, wut, froh = (SX, 12), False, f > FERTIG
    gx, gy, reibt = HX, 13, False
    if f < W1:
        ort = zeichnung(bild, MANN_P, weich(f, B1, A1), (f - A1 - 12) / (W1 - A1 - 12) if f > A1 + 12 else 0)
        if B1 < f < A1:
            stift = ort
    elif B2 <= f < W2:
        ort = zeichnung(bild, BAUM_P, weich(f, B2, A2), (f - A2 - 12) / (W2 - A2 - 12) if f > A2 + 12 else 0)
        if f < A2:
            stift = ort
    for a, w, mitte in ((A1, W1, MX), (A2, W2, BX)):    # der Radiergummi rubbelt von oben nach unten
        a += 12
        if a - 6 <= f < w + 8:
            hin = weich(f, a - 6, a) * (1 - weich(f, w, w + 8))
            gx = HX + (mitte - HX) * hin
            gy = 13 + (max(5, 4 + 9 * (f - a) / (w - a)) - 13) * hin
            reibt = a <= f < w
            if reibt:
                gx += 3 * math.sin(f * 0.9)
                for k in range(4):                      # Krümel
                    bild.setze(mitte - 6 + 4 * k, 14 - (f + k) % 3, (255, 150, 180))
    if A1 < f < B2 or A2 < f < WUT:
        stift = (SX, 12 - huepft(f, 2, 6))
        wut = True
    # mit einem hohen Bogen fliegt der Bleistift hin und her
    for t0, t1, von, nach in ((B1 - 7, B1, (SX, 12), MANN_P[0]), (A1, A1 + 8, MANN_P[-1], (SX, 12)), (B2 - 7, B2, (SX, 12), BAUM_P[0]),
                              (A2, A2 + 8, BAUM_P[-1], (SX, 12)), (WUT - 6, WUT, (SX, 12), (0, 1))):
        if t0 <= f < t1:
            p = weich(f, t0, t1)
            stift = (von[0] + (nach[0] - von[0]) * p, von[1] + (nach[1] - von[1]) * p - 9 * math.sin(math.pi * p))
    # vor Wut wird alles dunkel gekritzelt
    if f >= WUT:
        p = min(1, (f - WUT) / (VOLL - WUT))
        n = p * 8.0                                     # acht Bahnen zu zwei Zeilen
        for r in range(8):
            q = min(1, max(0, n - r))
            if q > 0:
                breit = round(64 * q)
                bild.rechteck(0 if r % 2 == 0 else 64 - breit, 2 * r, breit, 2, GRAPHIT)
        if p < 1:
            r = int(n)
            q = n - r
            stift = (64 * q if r % 2 == 0 else 64 - 64 * q, 2 * r + 1 + (f % 2))
            wut = True
    # der Radiergummi zaubert Weiß hinein
    if f >= MOND:
        p = weich(f, MOND, STERNE)
        for y in range(1, 9):                           # die Mondsichel
            for x in range(20, 30):
                if math.hypot(x - 24.5, y - 4.5) <= 3.8 and math.hypot(x - 26.8, y - 3.6) > 3.1 and y <= 1 + 8 * p:
                    bild.setze(x, y, (255, 255, 255))
        for k, (x, y) in enumerate(STERNORTE):
            t = STERNE + 3 * k
            if f >= t:
                bild.setze(x, y, (255, 255, 255))
                if f < t + 6 or (f // 8 + k) % 3 == 0:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        bild.setze(x + dx, y + dy, (235, 240, 255))
        q = weich(f, SCHNEE, FERTIG)
        for x in range(round(64 * (1 - q)), 64):        # Schneehügel, von rechts her frei gerubbelt
            h = round(2.4 + 1.3 * math.sin(x * 0.16 + 0.6))
            bild.rechteck(x, 16 - h, 1, h, (255, 255, 255))
        for dx, h in ((0, 7), ):                        # und ein weißes Tännchen
            if q > 0.86:
                for k in range(h):
                    halb = (0, 1, 2, 1, 2, 3, 4)[k]
                    bild.rechteck(9 - halb, 7 + k, 2 * halb + 1, 1, (255, 255, 255))
        if f < STERNE:
            gx, gy, reibt = 25 + 3 * math.sin(f * 0.9), 4 + 6 * p, True
        elif f < SCHNEE:
            k = min(4, (f - STERNE) // 3)
            gx, gy, reibt = STERNORTE[k][0], STERNORTE[k][1] + 5, True
        elif f < FERTIG:
            gx, gy, reibt = 66 - (66 - HX) * min(1, q * 1.25), 12, q < 0.8
        else:
            gx, gy = HX, 12
    if VOLL <= f:                                       # er hüpft zur Seite, wenn der Radiergummi vorbeikommt
        nah = max(0, 1 - abs(gx - SX - 2) / 14) if gy > 9 else 0
        stift = (SX * weich(f, VOLL, VOLL + 10), 13 - round(9 * min(1, nah * 1.6)))
    if f > FERTIG:
        stift = (SX, 13 - huepft(f, 1, 9))
        gy = 12 - huepft(f + 4, 1, 9)
        herz(bild, 45, 1 + (f // 10) % 2)
    gummi(bild, gx, gy, f, reibt, froh)
    bleistift(bild, stift[0], stift[1], f, wut, froh)
    if VOLL <= f < MOND + 4:
        bild.rechteck(44, 1, 1, 3, (255, 240, 120))
        bild.setze(44, 5, (255, 240, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
