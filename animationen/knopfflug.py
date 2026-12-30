"""Der Weihnachtsmann nascht einen Keks nach dem anderen, und sein Bauch wird runder und runder, bis der goldene Knopf vom Mantel springt. In hohem Bogen saust er über den traurigen Schneemann hinweg gegen die Glocke, prallt zurück und landet mitten in seinem Gesicht, und nun hat er endlich eine Nase."""
import math

from szene import szene
from _form import strich
from _gestalten import wurf
from _neubau import DUNKEL, HAUT, SCHATTEN, SCHNEE, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "knopfflug"
TITEL = "Der Knopf fliegt"
MODELL = "Opus 5.6"

HIMMEL = (30, 48, 132)
ROT, ROT_D = (236, 34, 52), (160, 12, 40)
GOLD, GOLD_H, GOLD_D = (255, 206, 40), (255, 246, 180), (214, 140, 10)
KEKS = [".ccc.", "cdccc", "cccdc", ".ccc."]
KEKSF = {"c": (226, 150, 70), "d": (110, 50, 24)}
GLOCKE = ["..yyy..", ".yyyyy.", ".yyyyy.", ".yyyyy.", "yyyyyyy"]
SX, NX, GX = 22, 42, 59                                  # Weihnachtsmann, Schneemann, Glocke
STAPEL = [(4, 5), (1, 9), (7, 9)]                        # die Kekse auf dem Teller (linke Spalte, unterste Zeile)
GREIFT, TAKT = 10, 23                                    # so lange braucht er für einen Keks
PLOPP, DING, NASE, FROH, ENDE = 100, 117, 126, 141, 204


def keks(b, x, y, halb=False):
    z = [q[:3] + ".." for q in KEKS] if halb else KEKS
    b.figur(round(x), round(y) - 3, z, KEKSF)


def knopf(b, x, y, f=0, fliegt=False):
    """Runder goldener Knopf, 3 breit und 3 hoch, um (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, GOLD_D)               # dunkle Ecken machen ihn rund
    b.rechteck(x - 1, y, 3, 1, GOLD)
    b.rechteck(x, y - 1, 1, 3, GOLD)
    b.setze(x, y, GOLD_H)
    if fliegt and (f // 2) % 2:
        b.setze(x, y - 1, GOLD_H)


def santa(b, x, f, w, augen="auf", mund="zu", mit_knopf=True, zittert=0, dy=0):
    """Weihnachtsmann von vorn, 14 Zeilen hoch, halbe Breite des Bauchs w."""
    x, w = round(x), round(w)
    for s in (-1, 1):                                    # Stiefel
        b.rechteck(x + s * 3 - 1, 13, 3, 1, DUNKEL)
    b.rechteck(x - w + 1, 12, 2 * w - 1, 1, WEISS)
    for y, d in ((6, 2), (7, 1), (8, 0), (9, 0), (10, 0), (11, 1)):
        h = max(5, w) - d
        b.rechteck(x - h, y, 2 * h + 1, 1, ROT)
    b.rechteck(x - max(5, w) + 1, 11, 2 * max(5, w) - 1, 1, DUNKEL)       # Gürtel
    if mit_knopf:
        knopf(b, x + zittert, 9)
    else:                                                # wo der Knopf war, klafft der Mantel
        b.rechteck(x - 1, 8, 3, 3, (255, 244, 226))
    y = dy
    b.rechteck(x - 1, y, 3, 1, ROT)
    b.rechteck(x - 3, y + 1, 7, 1, ROT)
    b.rechteck(x + 4, y + 1, 2, 2, WEISS)
    b.rechteck(x - 4, y + 2, 8, 1, WEISS)
    b.rechteck(x - 3, y + 3, 7, 2, HAUT)
    b.rechteck(x - 4, y + 5, 9, 2, WEISS)                # Bart
    b.rechteck(x - 3, y + 7, 7, 1, WEISS)
    b.setze(x - 4, y + 4, WEISS)
    b.setze(x + 4, y + 4, WEISS)
    b.setze(x, y + 4, (255, 120, 110))
    for s in (-1, 1):
        if augen == "zu" or augen == "auf" and zu(f, 50, 6):
            b.rechteck(x + s * 2 - (s < 0), y + 3, 2, 1, (150, 84, 84))
        elif augen == "weit":
            b.rechteck(x + s * 2, y + 2, 1, 3, DUNKEL)
        else:
            b.rechteck(x + s * 2 + (augen == "rechts"), y + 3, 1, 2, DUNKEL)
    if mund == "auf":
        b.rechteck(x - 1, y + 5, 3, 2, (150, 20, 50))
    elif mund == "lacht":
        b.rechteck(x - 2, y + 5, 5, 1, (150, 20, 50))
        b.rechteck(x - 1, y + 6, 3, 1, (150, 20, 50))
    elif mund == "kaut":
        b.rechteck(x - 1 + (f // 3) % 2, y + 6, 2, 1, (150, 20, 50))
    else:
        b.rechteck(x - 1, y + 6, 3, 1, (150, 20, 50))


def arm(b, x, hx, hy):
    """Der linke Arm von der Schulter bis zur Hand bei (hx, hy)."""
    strich(b, [(x - 5, 8), (hx, hy)], ROT_D, 2)
    b.rechteck(round(hx), round(hy), 2, 2, WEISS)


def schneemann(b, x, f, mund="traurig", blick=(0, 0), nase=False, augen="auf", dx=0, dy=0, arme=0):
    """Runder Schneemann ohne Hut, 13 breit und 10 hoch, damit der Knopf über ihn hinwegfliegen kann."""
    x = round(x)
    for y, h in ((9, 5), (10, 7), (11, 7), (12, 7), (13, 6)):
        b.rechteck(x - h, y, 2 * h + 1, 1, WEISS if y < 13 else (206, 218, 255))
    for s in (-1, 1):                                    # Äste
        strich(b, [(x + s * 7, 11), (x + s * 9, 10 - (3 if arme else -1))], (190, 120, 70))
    b.setze(x, 12, DUNKEL)
    k = x + dx
    for y, h in ((4, 3), (5, 4), (6, 5), (7, 5), (8, 5), (9, 4)):
        b.rechteck(k - h, y + dy, 2 * h + 1, 1, WEISS)
    b.rechteck(x - 5, 10, 11, 1, (40, 190, 110))         # Schal
    b.rechteck(x + 2, 11, 2, 2, (40, 190, 110))
    for s in (-1, 1):
        ex, ey = k + s * 3 + (s < 0) * 0, 5 + dy
        if augen == "zu" or augen == "auf" and zu(f, 58, 30):
            b.rechteck(ex - (s < 0), ey + 1, 2, 1, (110, 100, 160))
        else:
            b.rechteck(ex + blick[0], ey + blick[1], 1, 2, DUNKEL)
    if nase:
        knopf(b, k, 7 + dy)
        b.setze(k - 4, 7 + dy, (255, 150, 180))
        b.setze(k + 4, 7 + dy, (255, 150, 180))
    if mund == "traurig":
        b.rechteck(k - 1, 8 + dy, 3, 1, (130, 30, 90))
        b.setze(k - 2, 9 + dy, (130, 30, 90))
        b.setze(k + 2, 9 + dy, (130, 30, 90))
    elif mund == "o":
        b.rechteck(k - 1, 8 + dy, 3, 2, (130, 30, 90))
    elif mund == "froh":
        b.rechteck(k - 2, 9 + dy, 5, 1, (200, 30, 80))
        b.setze(k - 3, 8 + dy, (200, 30, 80))
        b.setze(k + 3, 8 + dy, (200, 30, 80))


def glocke(b, f):
    """Die Glocke hängt am Zweig und schwingt, wenn der Knopf sie trifft."""
    u = f - DING
    a = 1.3 * math.sin(u * math.pi / 7) * max(0, 1 - u / 60) if u >= 0 else 0
    b.rechteck(57, 0, 7, 1, (20, 130, 70))
    b.rechteck(GX, 1, 1, 1, (255, 90, 110))
    for r, z in enumerate(GLOCKE):
        d = round(a * r / 4)
        b.figur(GX - 3 + d, 2 + r, [z], {"y": (176, 192, 236)})
    b.rechteck(GX + round(a * 1.5), 7, 1, 1, (255, 226, 140))
    if 0 <= u < 26 and (u // 4) % 2 == 0:                # sie klingt
        for s in (-1,):
            b.setze(GX - 6, 3, GOLD_H)
            b.rechteck(GX - 7, 4, 1, 2, GOLD_H)
            b.setze(GX - 6, 6, GOLD_H)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    satt = sum(f >= GREIFT + TAKT * k + 18 for k in range(3))
    w = 5 + sum(min(1, max(0, (f - GREIFT - TAKT * k - 16) / 5)) for k in range(3))
    # Tisch mit Teller
    b.rechteck(1, 11, 11, 1, (196, 120, 70))
    b.rechteck(4, 12, 5, 2, (196, 120, 70))
    b.rechteck(1, 10, 11, 1, (206, 226, 255))
    for k, (x, y) in enumerate(STAPEL):
        if f < GREIFT + TAKT * k + 5:
            keks(b, x, y)
    glocke(b, f)
    # der Schneemann schaut dem Knopf nach
    if f < PLOPP:
        schneemann(b, NX, f, blick=(0, 0))
    elif f < DING:
        p = (f - PLOPP) / (DING - PLOPP)
        schneemann(b, NX, f, "o", blick=(-1 if p < 0.35 else 0 if p < 0.65 else 1, 0), augen="offen")
    elif f < NASE:
        schneemann(b, NX, f, "o", blick=(1, 0), augen="offen")
    elif f < NASE + 3:
        schneemann(b, NX, f, "o", nase=True, augen="zu", dx=-1)
    elif f < FROH:                                       # er schielt auf seine neue Nase
        schneemann(b, NX, f, "", blick=(0, 1), nase=True, augen="offen")
    else:
        hop = round(1.4 * abs(math.sin((f - FROH) * math.pi / 9)))
        schneemann(b, NX, f, "froh", nase=True, augen="zu" if (f // 12) % 3 == 1 else "offen", arme=(f // 6) % 2 + 1, dy=-hop)
    if 10 <= f < 30 or 58 <= f < 82:                     # er träumt von einer Möhrennase
        b.setze(NX + 7, 5, WEISS)
        b.figur(NX + 4, 0, [".wwwwwwww.", "wggoooooow", "wwgoooowww", ".wwwwwwww."], {"w": WEISS, "g": (30, 170, 70), "o": (255, 120, 20)})
    # der Weihnachtsmann
    k = (f - GREIFT) // TAKT
    u = (f - GREIFT) % TAKT
    if f < GREIFT:
        santa(b, SX, f, w)
        arm(b, SX, SX - 7, 10)
    elif k < 3:
        x, y = STAPEL[k]
        hx, hy = x + 3, y - 1
        zx, zy = SX - 5, 8                               # am Mund
        if u < 5:
            q = u / 5
            px, py = SX - 7 + (hx - SX + 7) * q, 10 + (hy - 10) * q
        elif u < 11:
            q = (u - 5) / 6
            px, py = hx + (zx - hx) * q, hy + (zy - hy) * q
        elif u < 18:
            px, py = zx, zy
        else:
            q = (u - 18) / 6
            px, py = zx + (SX - 7 - round(w) + 5 - zx) * q, zy + (10 - zy) * q
        santa(b, SX, f, w, "zu" if u >= 18 else "auf", "auf" if 8 <= u < 13 else "kaut" if u >= 13 else "zu")
        arm(b, SX, px, py)
        if 5 <= u < 13:
            keks(b, px - 2, py + 1)
        elif 13 <= u < 17:
            keks(b, px, py + 1, True)
    elif f < PLOPP:                                      # der Mantel spannt, der Knopf zittert
        santa(b, SX, f, w, "weit", "zu", zittert=(f // 2) % 2)
        arm(b, SX, SX - 9, 10)
        if (f // 3) % 2:
            for s in (-1, 1):
                b.rechteck(min(SX + s * 3, SX + s * 5), 8, 3, 1, ROT_D)
                b.rechteck(min(SX + s * 3, SX + s * 5), 10, 3, 1, ROT_D)
    elif f < FROH:
        santa(b, SX, f, w, "weit" if f < PLOPP + 6 else "rechts", "auf", mit_knopf=False)
        arm(b, SX, SX - 9, 10)
    else:                                                # er lacht, dass der Bauch wackelt
        hop = (f // 3) % 2
        santa(b, SX, f, w, "zu", "lacht", mit_knopf=False, dy=0)
        arm(b, SX, SX - 5, 9 + hop)
    # der Knopf im Flug
    if PLOPP <= f < NASE:
        if f < DING:
            p = (f - PLOPP) / (DING - PLOPP)
            orte = [wurf(max(0, p - 0.07 * q), SX, 9, GX - 5, 5, 5.7) for q in (3, 2, 1, 0)]
        else:
            p = (f - DING) / (NASE - DING)
            orte = [wurf(max(0, p - 0.12 * q), GX - 5, 5, NX, 7, 1.4) for q in (2, 1, 0)]
        for x, y in orte[:-1]:
            b.setze(round(x), round(y), (255, 170, 60))
        knopf(b, *orte[-1], f, True)
    if PLOPP <= f < PLOPP + 5:
        for s, t in ((-3, -2), (3, -2), (-4, 1), (4, 1)):
            b.setze(SX + s, 9 + t, GOLD_H)
    if NASE <= f < NASE + 8:                             # plopp, er sitzt
        r = 4 + (f - NASE) // 3
        for q in range(8):
            a = q * math.pi / 4 + 0.4
            b.setze(NX + r * 1.5 * math.cos(a), 7 + r * math.sin(a), GOLD)
    if f >= FROH + 10:
        herzchen(b, NX - 11, 2 + (f // 9) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 186)
