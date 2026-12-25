"""Bär und Maus ziehen an einem riesigen Knallbonbon, er links und sie rechts, doch es geht nicht auf, und er zieht sie samt Bonbon zu sich herüber. Da hilft ihr der Hase, und alle ziehen, so fest sie können. Peng, regnet es Konfetti, und mittendrin sitzt ein winziges Küken mit einer goldenen Krone."""
import math

from szene import szene
from _beiwerk import tropfen
from _form import mal
from _fundgrube import kueken
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _sammelsurium import baerchen
from _setzkasten import herzchen
from _stell import zu

NAME = "kueken_im_knallbonbon"
TITEL = "Das große Knallbonbon"
MODELL = "Opus 5.6"

WAND = (72, 78, 170)
ROT, GOLD, WEISS = (236, 44, 80), (255, 214, 70), (255, 255, 255)
ZIEHT, RUTSCHT, HASE, KOMMT, ALLE, PENG, SITZT, ENDE = 34, 60, 96, 122, 134, 176, 192, 280
#      Hase von der Seite, 7 breit und 9 hoch, schaut nach links
HASE_Z = [".ww.ww.", ".wp.wp.", ".ww.ww.", ".wwwww.", ".wkwww.", "pwwwww.", ".wwwwww", "..wwwww", ".ww.ww."]
HF = {"w": (250, 250, 255), "p": (255, 140, 170), "k": (24, 16, 44)}
BUNT = ((255, 90, 120), (255, 214, 60), (110, 220, 255), (130, 240, 130), (255, 130, 220), (255, 150, 60))


def zipfel(b, x, s, lang):
    """Gekräuseltes Ende vom Bonbon: schmaler Hals, dann ein Fächer; x = Ansatz, s = Richtung."""
    hoehen = [1, 1] + [2, 3, 3][:lang]
    for k, h in enumerate(hoehen):
        b.rechteck(round(x) + s * k, 9 - h, 1, 2 * h + 1, GOLD if k in (0, 1) else ROT if k % 2 else WEISS)


def bonbon(b, x, dehnt, f, wackelt=0):
    """Riesiges Knallbonbon um (x, 9): 15 breit und 9 hoch, an beiden Enden ein Zipfel; dehnt = so weit ist es auseinandergezogen."""
    x = round(x) + wackelt
    h = 7 + dehnt
    for px in range(-h, h + 1):
        rand = abs(px) == h
        b.rechteck(x + px, 5 + rand, 1, 9 - 2 * rand, GOLD if abs(px) >= h - 1 else ROT if (px + 20) // 3 % 2 else (255, 110, 150))
    mal(b, x + 0.5, 11, ["..s..", "sssss", ".sss.", ".s.s."], {"s": GOLD})
    zipfel(b, x - h - 1, -1, 3)
    zipfel(b, x + h + 1, 1, 3)
    return x - h - 5, x + h + 5


def haelfte(b, x, y, s):
    """Eine Hälfte nach dem Knall, s = -1 linke oder 1 rechte."""
    for k in range(5):
        b.rechteck(round(x) + s * k, round(y) - 4 - (k % 2 == 0 and k < 1), 1, 5 + (k < 1), GOLD if k in (0, 4) else ROT if k % 2 else (255, 110, 150))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    froh = f >= SITZT + 4
    m = wegpunkt(f, ((RUTSCHT, 32), (HASE - 8, 23), (ALLE, 23), (ALLE + 14, 30)))
    ruck = (f // 3) % 2 if ZIEHT <= f < RUTSCHT or ALLE <= f < PENG else 0
    dehnt = 0 if f < ALLE + 14 else min(3, (f - ALLE - 14) // 8)
    if f < PENG:
        l, r = bonbon(bild, m, dehnt, f, (1 if ruck else 0) if f < PENG - 20 else ((f // 2) % 2))
    else:
        l, r = 30 - 15 - 2, 30 + 15 + 2
    # der Bär links
    bx = wegpunkt(f, ((4, -8), (28, 14))) if f < ZIEHT - 2 else l - 4 if f < PENG else wegpunkt(f, ((PENG, l - 4), (PENG + 10, 9)))
    zieht = ZIEHT <= f < PENG
    if f < ZIEHT - 2:
        bx = min(bx, l - 4)
    baerchen(bild, bx, 13 - (huepft(f, 2, 9) if froh else 2 if PENG <= f < PENG + 6 else 0), f, zu_=zieht and (f // 10) % 2 == 1, froh=froh, geht=f < 28)
    # die Maus rechts
    mx = max(r + 4, wegpunkt(f, ((4, 70), (28, 48)))) if f < ZIEHT - 2 else r + 4 if f < PENG else wegpunkt(f, ((PENG, r + 4), (PENG + 10, 49)))
    rutscht = RUTSCHT <= f < HASE - 8
    maus(bild, mx, 13 - ((f // 3) % 2 if f < 28 else huepft(f + 4, 2, 9) if froh else 2 if PENG <= f < PENG + 6 else 0), f, links=True, schal=(255, 214, 60), zu_=zieht and (f // 10) % 2 == 0)
    if rutscht:                                         # sie rutscht über den Boden mit
        for k in range(3):
            bild.rechteck(round(mx) + 5 + (f + 3 * k) % 5, 11 + k, 2, 1, (190, 200, 255))
    if ZIEHT + 6 <= f < HASE or ALLE + 8 <= f < PENG:
        tropfen(bild, f, round(mx) + 2, 6, (150, 220, 255))
        tropfen(bild, f + 4, round(bx) - 2, 4, (150, 220, 255), -1)
    # der Hase hilft
    if f >= HASE:
        hx = wegpunkt(f, ((HASE, 70), (KOMMT, r + 11))) if f < KOMMT else r + 11 if f < PENG else wegpunkt(f, ((PENG, r + 11), (PENG + 10, 58)))
        z = list(HASE_Z)
        if zu(f, 52, 18) or ALLE <= f < PENG and (f // 10) % 2 or froh and (f // 9) % 2:
            z[4] = ".wwwww."
        mal(bild, hx, 13 - ((f // 3) % 2 if f < KOMMT else huepft(f + 7, 2, 9) if froh else 2 if PENG <= f < PENG + 6 else 0), z, HF)
    # Peng: ein Blitz, die Hälften fliegen auseinander, und es regnet Konfetti
    u = f - PENG
    if 0 <= u < 5:
        for k in range(12):
            w = k * math.pi / 6
            for q in range(3, 6 + 2 * u):
                bild.setze(30 + 1.6 * q * math.cos(w), 8 + q * 0.8 * math.sin(w), (255, 250, 200) if q % 2 else GOLD)
    if u >= 0:
        p = min(1, u / 14)
        for s in (-1, 1):
            haelfte(bild, 30 + s * (4 + 7 * p), 13 - round(5 * math.sin(math.pi * p)), s)
        if u >= 4:
            kueken(bild, 30.5, 13 - (huepft(f, 1, 9) if froh else 0), f)
            ky = 13 - (huepft(f, 1, 9) if froh else 0)
            mal(bild, 30.5, ky - 4, ["o.o.o", "ooooo", "wwwww"], {"o": (255, 178, 20), "w": (255, 255, 255)})
        for k in range(16):                             # Konfetti schwebt herab
            t = u - 2 - (k % 4) * 3
            if t < 0:
                continue
            sx = 30 + ((k * 37) % 61 - 30) * min(1, t / 10)
            y = 8 - 7 * min(1, t / 8) + max(0, t - 8) * (0.10 + 0.03 * (k % 3))
            sx = round(sx) + round(0.8 * math.sin(t * 0.25 + k))
            if y < 13 and bild.hole(sx, y) == WAND and not (abs(sx - 41) < 5 and y < 7):     # niemandem ins Gesicht und nicht ans Herz
                bild.setze(sx, y, BUNT[k % 6])
    if f >= SITZT + 14:
        herzchen(bild, 41, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
