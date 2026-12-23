"""Auf dem letzten Türchen steht eine große 24, und die Maus klopft daran. Da wird die 2 ein Schwan und die 4 ein Segelboot, die Maus steigt ein, und der Schwan zieht sie über den nächtlichen See."""
from szene import szene
from _buehne import scheibe, weich
from _figurinen import bogen, zittern
from _fundus import faden
from _gestalten import maus
from _raffen import gerafft

NAME = "vierundzwanzig"
TITEL = "Schwan und Segelboot"
MODELL = "Opus 5.6"

ZWEI = ["...yyyyy.......", "..yyyyyyy......", "..yy...yy......", ".......yy......", "......yyy......", ".....yyy.......", "....yyy........", "...yyy.........", "..yyy..........",
        "..yyyyyyyy.....", "..yyyyyyyy....."]
SCHWAN = ["...wwww........", "..wkwwww.......", "ooww.www.......", ".o....ww.......", "......ww.......", ".....www.......", "....www....ww..", "...www..wwwww..", "...wwwwwwwwwwww",
          "...wwwwwwwwwww.", "....wwwwwwwww.."]
VIER = [".......yyy.......", "......yyyy.......", "......yyyy.......", ".....yy.yy.......", ".....yy.yy.......", "....yy..yy.......", "...yy...yy.......", "..yyyyyyyyy......",
        "..yyyyyyyyy......", "........yy.......", "........yy......."]
BOOT = [".......lm........", "......llm........", "......llm........", ".....lllm........", "....llllm........", "....llllm........", "...lllllm........", "..llllllm........",
        "........m........", "rrrrrrrrrrrrrrrrr", ".rrrrrrrrrrrrrrr."]
FARBEN = {"y": (255, 214, 60), "w": (255, 255, 255), "k": (24, 14, 40), "o": (255, 140, 40), "l": (255, 236, 170), "m": (226, 150, 90), "r": (240, 60, 70)}
WAND, BODEN, BODEN_D = (44, 84, 156), (206, 128, 76), (134, 80, 60)
TUER, TUER_D = (206, 36, 62), (120, 16, 50)
NACHT, WASSER, WASSER_D = (14, 22, 84), (30, 90, 180), (22, 60, 140)
KLOPF, RUCK, AUF, WEIT, SCHWAN_AB, BOOT_AB, SPRUNG, FAHRT, ENDE = 26, 48, 60, 82, 64, 82, 106, 124, 254
STERNE = ((4, 2), (14, 6), (29, 1), (30, 8), (49, 3), (60, 6), (71, 2), (86, 7), (98, 3), (112, 1), (124, 6))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 2, BODEN_D)
        b.rechteck(0, 14, 64, 1, BODEN)


def see(b, x0, y0, x1, y1, s, f):
    """Der See unter den Sternen im Ausschnitt; s = gefahrene Spalten."""
    for y in range(max(0, y0), min(15, y1) + 1):
        for x in range(max(0, x0), min(63, x1) + 1):
            c = NACHT if y < 12 else WASSER if y < 14 else WASSER_D
            if y in (13, 15) and (x - round(s) + 5 * y + f // 8) % 13 < 3:
                c = (90, 160, 236)
            b.setze(x, y, c)
    for x, y in STERNE:
        px = x - 60 + round(s * 0.5)
        if x0 <= px <= x1 and y0 <= y <= y1:
            b.setze(px, y, (226, 230, 255))
    if x0 <= 0 and x1 >= 63:                            # Mond und Ufer kommen beim Fahren ins Bild
        mx = -10 + min(15, round(s * 0.3))
        scheibe(b, mx, 4, 3.3, (255, 240, 180))
        for x in range(64):
            h = 2 - abs(x - 60 - round(s)) // 4 if x < 60 + round(s) else 2
            if h > 0:
                b.rechteck(x, 14 - h, 1, 2 + h, (232, 240, 255))


def verwandelt(b, x0, y0, alt, neu, p):
    """Von oben nach unten wird aus dem Zeichen etwas anderes."""
    k = round(p * len(alt))
    for n in range(len(alt)):
        z = neu[n] if n < k else alt[n]
        b.figur(x0, y0 + n, [z], FARBEN)
        if 0 < p < 1 and n == k:
            for x, c in enumerate(z):
                if c != ".":
                    b.setze(x0 + x, y0 + n, (255, 255, 255))


def extra(bild, f, leer):
    s = 60 * weich(f, FAHRT, ENDE + 40) * 1.3
    q = weich(f, AUF, WEIT)
    # Tür
    x0, x1, y0, y1 = 13, 50, 0, 13
    if q < 1:
        if f < AUF:
            bild.rechteck(x0 - 1, y0, x1 - x0 + 3, 14, (255, 190, 80))
            bild.rechteck(x0, y0 + 1, x1 - x0 + 1, 13, TUER)
            bild.rechteck(x0, y0 + 1, 1, 13, TUER_D)
            bild.rechteck(x1 - 2, 7, 2, 2, (255, 214, 60))
        else:
            see(bild, round(x0 - (x0 + 1) * q), y0, round(x1 + (64 - x1) * q), 13 + round(2 * q), 0, f)
    else:
        see(bild, 0, 0, 63, 15, s, f)
    ruck = zittern(f) if RUCK <= f < AUF + 4 else 0
    # aus der 2 wird der Schwan
    p = 0 if f < SCHWAN_AB else min(1, (f - SCHWAN_AB) / 18)
    eng = 4 * (1 - weich(f, AUF - 2, WEIT - 6))         # erst stehen die Ziffern dicht beisammen
    sx = 16 + round(eng) - round(2 * weich(f, FAHRT, FAHRT + 30))
    verwandelt(bild, sx + ruck, 2, ZWEI, SCHWAN, p)
    # aus der 4 wird das Boot
    p2 = 0 if f < BOOT_AB else min(1, (f - BOOT_AB) / 18)
    bx = 35 - round(1.6 * eng) - round(2 * weich(f, FAHRT, FAHRT + 30))
    if f >= FAHRT - 6:
        faden(bild, sx + 13, 11, bx, 11, (255, 200, 120))
    verwandelt(bild, bx - ruck, 2, VIER, BOOT, p2)
    # die Maus klopft, staunt und springt ins Boot
    if f < SPRUNG:
        mx = 70 - 14 * min(1, f / 20)
        klopft = KLOPF <= f < RUCK - 4 and (f // 5) % 2 == 0
        maus(bild, mx - klopft, 13 - (1 if AUF <= f < AUF + 8 else 0), f, links=True)
        if klopft:
            for dx, dy in ((0, 6), (1, 8), (0, 10)):
                bild.setze(52 + dx, dy, (255, 240, 150))
    else:
        p = min(1, (f - SPRUNG) / 14)
        mx, my = bogen(p, 56, 12, bx + 13, 10, 2.2)
        maus(bild, mx, my, f, links=True, schal=(90, 220, 255), zu_=f >= FAHRT + 20 and (f // 10) % 4 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
