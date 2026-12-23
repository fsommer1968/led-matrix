"""Die kleine Spielzeuglok dampft durch die Stube und pfeift, da pfeift der rote Teekessel auf dem Herd zurück, und sie bleibt stehen und fährt rückwärts zu ihm. Aus seiner Tülle steigen Herzchen aus Dampf, ihr Schornstein antwortet mit einem großen, da hüpft der Kessel auf ihren Wagen, und beide dampfen zusammen davon."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "kesselliebe"
TITEL = "Lok und Teekessel"
MODELL = "Opus 5.6"

WAND = (96, 50, 112)
LOK = [".bbbbb...gg..", ".bfffb...gg..", ".bfffb..bbbb.", ".bbbbbbbbwwkb", ".bbbbbbbbwwkb", ".bbbbbbbbbbmm", "yyyyyyyyyyyyy", ".rr..rr..rr..", ".rr..rr..rr.."]
LF = {"b": (40, 130, 250), "g": (255, 210, 60), "f": (255, 240, 170), "w": (255, 255, 255), "k": (20, 14, 40), "y": (255, 210, 60), "r": (240, 60, 80), "m": (255, 150, 180)}
KESSEL = ["...ggggg....", "..g..y..g...", "..rrrrrrr..t", ".rrrrrrrrrtt", ".rrkrrkrrrt.", ".rwrrrrwrr..", "..rrrrrrr..."]
KF = {"r": (240, 50, 70), "y": (255, 215, 80), "g": (255, 215, 80), "w": (255, 255, 255), "k": (20, 14, 40), "t": (255, 120, 110)}
HERD, HERD_H, GLUT = (74, 96, 150), (190, 205, 240), (255, 120, 40)
DAMPF = (240, 236, 255)
FAEHRT, PFIFF, ANTWORT, HALT, RUECK, BLICK, GROSS, HUEPFT, DRIN, LOS, ENDE = 6, 38, 54, 66, 78, 100, 126, 148, 164, 178, 254
KX = 9                                                  # der Kessel auf dem Herd


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 130, 80), (140, 84, 60))
    for b in (bild, leer):                              # das Gleis und der Herd
        for x in range(0, 64, 4):
            b.rechteck(x, 14, 2, 1, (90, 56, 60))


def herd(b, f):
    b.rechteck(2, 9, 15, 5, HERD)
    b.rechteck(1, 8, 17, 1, HERD_H)
    b.rechteck(6, 11, 7, 2, GLUT if (f // 9) % 2 else (255, 170, 60))


def lok(b, x, f, faehrt, zurueck=False, froh=False):
    z = list(LOK)
    if zurueck:                                         # sie schaut nach hinten
        z[3] = z[4] = ".bbbbbbbbkwwb"
    if zu(f, 46, 12) or froh and (f // 11) % 2:
        z[3] = ".bbbbbbbbbbbb"
        z[4] = ".bbbbbbbbkkkb"
    if froh:
        z[5] = ".bbbbbbbbbmmb"
    if faehrt and (f // 3) % 2:
        z[7], z[8] = ".rr..rr..rr..", "..rr..rr..rr."
    mal(b, x + 0.5, 13, z, LF)
    w = round(x) - 13                                   # der flache Wagen dahinter
    b.rechteck(w - 5, 11, 11, 1, (80, 210, 120))
    b.rechteck(w + 6, 11, 1, 1, LF["y"])
    for dx in (-4, 3):
        b.rechteck(w + dx, 12, 2, 2, LF["r"])


def wolken(b, f, x, y, n=3):
    """Dampfwölkchen ziehen nach hinten weg."""
    for k in range(n):
        u = (f + 7 * k) % 21
        g = 1 + u // 8
        b.rechteck(round(x - 1 - u * 0.7), max(0, round(y - g - u * 0.14)), g + 1, g, DAMPF)


def extra(bild, f, leer):
    # Weg der Lok
    if f < RUECK:
        x = -10 + 56 * weich(f, FAEHRT - 6, HALT)
    elif f < LOS:
        x = 46 - 9 * weich(f, RUECK, BLICK)
    else:
        x = 37 + 54 * weich(f, LOS, ENDE + 20)
    faehrt = f < HALT or RUECK <= f < BLICK or f >= LOS
    liebt = f >= BLICK
    lok(bild, x, f, faehrt, zurueck=ANTWORT + 4 <= f < HUEPFT, froh=f >= DRIN or GROSS <= f < HUEPFT)
    sx, sy = round(x) + 3, 4                            # über dem Schornstein
    if f >= LOS:                                        # nun kommen Herzen heraus
        for k in range(2):
            u = (f - LOS + 15 * k) % 30
            if u < 24:
                herz(bild, round(sx - 1 - u * 0.75), max(0, 2 - u // 8), (255, 90, 140))
    elif faehrt:
        wolken(bild, f, sx, sy)
    if PFIFF <= f < ANTWORT - 2:                        # die Lok pfeift
        for k in range(3):
            if (f // 3 + k) % 3:
                bild.rechteck(sx - 3 + 3 * k, 1 - (k == 1), 1, 2, (255, 240, 120))
    if GROSS <= f < HUEPFT:                             # ihr großes Herz
        u = f - GROSS
        herz(bild, sx, max(0, 3 - u // 6) if u < 6 else 0, (255, 60, 110), gross=u >= 6)
    herd(bild, f)
    # der Kessel
    kocht = ANTWORT <= f < HUEPFT
    wippt = (f // 3) % 2 if kocht and f < BLICK else 0
    if f < HUEPFT:
        kx, ky = KX, 7
    elif f < DRIN:
        kx, ky = bogen((f - HUEPFT) / (DRIN - HUEPFT), KX, 7, round(x) - 13, 10, 2.2)
    else:
        kx, ky = round(x) - 13, 10
    z = list(KESSEL)
    if zu(f, 50, 20) or liebt and (f // 12) % 2:
        z[4] = z[4].replace("k", "r")
        z[5] = ".rkrrrkrrr.."
    if wippt:                                           # der Deckel hüpft beim Kochen
        z[0], z[1] = "...ggygg....", "..g.....g..."
    mal(bild, kx, ky, z, KF)
    if ANTWORT <= f < HALT + 6:                         # er pfeift: Dampfstrahl aus der Tülle
        for k in range(4):
            u = (f + 4 * k) % 16
            bild.rechteck(15 + u, max(0, round(3 - u * 0.15)), 2, 1 + u // 9, DAMPF)
        if f < ANTWORT + 16:
            ausruf(bild, 47, 0)
    elif BLICK - 8 <= f < HUEPFT:                       # Herzchen aus Dampf
        for k in range(2):
            u = (f - BLICK + 8 + 13 * k) % 26
            if u < 21:
                herz(bild, round(16 + u * 0.75), max(0, 2 - u // 9), DAMPF if u < 9 else (255, 150, 190))
    elif f >= LOS and (f // 6) % 4:
        bild.rechteck(round(kx) + 6, 5 - (f // 6) % 4 // 2, 2, 1, DAMPF)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
