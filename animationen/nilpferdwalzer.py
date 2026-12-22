"""Das dicke Nilpferd im rosa Röckchen tanzt auf Zehenspitzen so leicht wie eine Feder. Doch beim letzten großen Sprung landet es mit einem Rums, alle Mäuse hüpfen in die Luft, und die Sterne purzeln vom Himmel."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import stern
from _form import mal
from _gestalten import maus

NAME = "nilpferdwalzer"
TITEL = "Der Nilpferdwalzer"
MODELL = "Opus 5.6"

HIMMEL = (18, 24, 96)
NF = {"h": (150, 140, 205), "m": (190, 180, 235), "n": (90, 76, 140), "k": (20, 14, 40), "t": (255, 120, 185), "r": (255, 175, 215), "s": (240, 60, 130), "w": (255, 255, 255)}
KOPF = ["..hh...hh..", "...hhhhh...", "..hkhhhkh..", ".mmmmmmmmm.", ".mmnmmmnmm.", ".mmmmmmmmm."]
KOPF_ZU = ["..hh...hh..", "...hhhhh...", "..hnhhhnh..", ".mmmmmmmmm.", ".mmnmmmnmm.", ".mmmkkkmmm."]
KOPF_WEIT = ["..hh...hh..", "...hhhhh...", "..hwhhhwh..", ".mmmmmmmmm.", ".mmnkkknmm.", ".mmmkkkmmm."]
ARME = {"hoch": ["h.hhhhhhh.h", "hhhhhhhhhhh"], "links": ["h.hhhhhhh..", "hhhhhhhhhhh"], "rechts": ["..hhhhhhh.h", "hhhhhhhhhhh"]}
ROCK = ["ttttttttttt", "r.trtrtrt.r"]
BEINE = {"spitze": ["...hh.hh...", "....s.s...."], "links": ["..hhh.hh...", ".s.....s..."], "rechts": ["...hh.hhh..", "...s.....s."], "sprung": [".hh.....hh.", "s.........s"]}
MAEUSE = (5, 58, 51)
# Tanz: (Bild, x) – gleitet hin und her
WEG = ((0, 20), (34, 20), (64, 40), (94, 18), (118, 32), (136, 32))
ANLAUF, FLUG, RUMS, STILL, ENDE = 136, 146, 166, 186, 248
STERNE = ((11, 2), (46, 1), (62, 3), (32, 1))       # der letzte bleibt dem Nilpferd als Krönchen auf dem Kopf


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    bebt = f - RUMS if RUMS <= f < RUMS + 12 else None
    if bebt is not None and bebt % 4 < 2:               # der Boden bebt
        bild.rechteck(0, 13, 64, 1, (225, 232, 250))
    for k, (x, y) in enumerate(STERNE):
        stern(leer, x, y, (255, 225, 110), gross=False)
        yy = y
        if f >= RUMS:                                   # die Sterne purzeln herunter
            u = max(0, f - RUMS - 3 * k)
            yy = min(12 if k < 3 else 2 - (huepft(f, 1, 8) if f >= STILL else 0), y + 0.05 * u * u)
        stern(bild, x, yy, (255, 225, 110), gross=False)


def nilpferd(bild, f):
    x = WEG[-1][1]
    for (t0, a), (t1, b) in zip(WEG, WEG[1:]):
        if t0 <= f < t1:
            x = a + (b - a) * weich(f, t0, t1)
    y = 13
    kopf, arme, beine = KOPF, "links", "spitze"
    if f < ANLAUF:
        takt = (f // 9) % 4
        arme = ("links", "hoch", "rechts", "hoch")[takt]
        beine = ("links", "spitze", "rechts", "spitze")[takt]
        kopf = KOPF_ZU if (f // 18) % 3 == 1 else KOPF
        y -= round(2.4 * abs(math.sin(f * math.pi / 18)))   # schwebt fast
    elif f < FLUG:                                      # geht tief in die Knie
        y += 1
        arme = "rechts"
    elif f < RUMS:                                      # der große Sprung, oben aus dem Bild
        p = (f - FLUG) / (RUMS - FLUG)
        y = 13 - 4 * 15 * p * (1 - p)
        arme, beine, kopf = "hoch", "sprung", KOPF_ZU
    elif f < STILL:
        kopf, arme, beine = KOPF_WEIT, "rechts", "sprung"
        y = 14
    else:                                               # lacht verlegen und verbeugt sich
        arme = "hoch" if (f // 12) % 2 else "links"
        kopf = KOPF_ZU if (f // 12) % 2 else KOPF
        y = 13 - huepft(f, 1, 8)
    if FLUG <= f < RUMS and y < 6:                      # sein Schatten im Schnee
        b = 3 + round(4 * abs(2 * (f - FLUG) / (RUMS - FLUG) - 1))
        bild.rechteck(round(x) - b, 14, 2 * b + 1, 1, (120, 130, 190))
    z = kopf + ARME[arme] + ROCK + BEINE[beine]
    mal(bild, x + 0.5, y + 1, z, NF)
    return x


def extra(bild, f, leer):
    x = nilpferd(bild, f)
    for n, mx in enumerate(MAEUSE):
        hoch = 0
        if RUMS <= f < RUMS + 20:                       # alle fliegen in die Luft
            p = (f - RUMS) / 20
            hoch = round(4 * (8 - n) * p * (1 - p))
        elif f > STILL + 6:
            hoch = huepft(f + 5 * n, 2)
        elif f < ANLAUF:                                # wiegen sich im Takt
            hoch = (f // 9 + n) % 2 if n != 1 else (f // 9) % 2
        maus(bild, mx, 13 - hoch, f, n > 0, schal=((255, 200, 60), (90, 220, 130), (90, 190, 255))[n], versatz=9 * n)
    if RUMS <= f < RUMS + 12:                           # Schnee spritzt nach beiden Seiten
        u = f - RUMS
        for s in (-1, 1):
            for k in range(4):
                bild.rechteck(round(x + s * (7 + u * (0.6 + 0.25 * k))), round(13 - u * (0.9 - 0.15 * k) + 0.09 * u * u), 2 if u < 6 else 1, 1, (255, 255, 255))


bilder = szene("kammer", [], [eff("note", 14, 20, 10, 6), eff("note", 46, 20, 18, 6), eff("note", 82, 20, 47, 5), eff("note", 112, 20, 17, 6), eff("herz", STILL + 12, 26, 44, 4)], ende=ENDE, hinten=hinten, extra=extra)
