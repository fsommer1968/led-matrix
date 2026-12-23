"""Die Maus fährt Auto, und der Hund hält den Kopf aus dem Dach, seine Ohren flattern im Wind. Es schneit und schneit, und als sie anhalten, ist sein Kopf eine weiße Schneekugel mit zwei Augen, er schüttelt sich kräftig, und nun ist der Kater am Straßenrand schneeweiß."""
import random

from szene import szene
from _buehne import draussen, weich
from _flohmarkt import strecke, tanne
from _form import mal
from _gestalten import MAUS, MF
from _raffen import gerafft
from _stell import mischen, zu
from _truhe import katersitzt

NAME = "kopf_im_wind"
TITEL = "Der Kopf im Wind"
MODELL = "Opus 5.6"

HIMMEL = (34, 62, 142)
AX, KATER = 8, 57                                       # hier fährt das Auto, dort wartet der Kater
BREMST, STEHT, SCHUETTELT, RUHE, ENDE = 136, 158, 184, 208, 254
ROT, ROT_D, GLAS, SCHWARZ, FELGE = (236, 46, 60), (160, 24, 60), (150, 214, 255), (40, 36, 70), (210, 216, 240)
OHREN = (["bbb.hhh..", ".bbbhhhh.", "...hhkhhh", "...hhhhhn", "...hhhhz.", "....hhh.."], [".....hhh..", "bbbbbhhhh."[0:9], ".bbhhkhhh", "...hhhhhn", "...hhhhz.", "....hhh.."])
SCHLAPP = ["....hhh..", "..bbhhhh.", "..bbhkhhh", "..bbhhhhn", "..b.hhhh.", "....hhh.."]
HF = {"h": (250, 228, 184), "b": (214, 116, 54), "k": (24, 16, 40), "n": (60, 40, 70), "z": (255, 100, 130)}
KUGEL = ["...wwwwww..", "..wwwwwwww.", ".wwwwkwwkww", "bbwwwwnnwww", "bbwwwwzzwww", "bbwwwwwwww."]
Z = random.Random(5)
FLOCKEN = [(Z.randrange(64), Z.randrange(14), Z.choice((1.5, 2.0))) for _ in range(13)]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def fahrt(f):
    t = min(f, STEHT)
    if t <= BREMST:
        return 1.3 * t
    d = STEHT - BREMST
    u = t - BREMST
    return 1.3 * BREMST + 1.3 * (u - u * u / (2 * d))


ZIEL = fahrt(ENDE)


def extra(bild, f, leer):
    s = fahrt(f)
    faehrt = f < STEHT
    tempo = 1.0 if f < BREMST else max(0.0, 1 - (f - BREMST) / (STEHT - BREMST))
    baum = lambda b, x: tanne(b, x, 13, (24, 110, 110), (90, 70, 110))
    strecke(bild, s, [(k * 27 + 14, baum) for k in range(9) if abs(k * 27 + 14 - ZIEL - KATER) > 9 and not ZIEL + 2 < k * 27 + 14 < ZIEL + 46])
    for k in range(7):                                  # Spuren auf der Straße
        bild.rechteck(round((k * 11 - s) % 77) - 6, 15, 4, 1, (170, 186, 230))
    # Schnee kommt schräg von vorn
    menge = weich(f, 16, 60) * (1 - weich(f, SCHUETTELT - 20, SCHUETTELT - 6))
    for k, (x, y, v) in enumerate(FLOCKEN):
        if k < 13 * menge:
            xx = (x - s * 0.5 - f * v * tempo * 0.5) % 68 - 2
            yy = (y + f * 0.28) % 15
            if yy < 14:
                bild.setze(xx, yy, (226, 234, 255))
    # der Kater wartet am Straßenrand
    kx = KATER + (ZIEL - s)
    weiss = weich(f, SCHUETTELT + 6, RUHE)
    weiss = round(weiss * 5) / 5
    if kx < 72:
        fb = {"o": mischen((255, 140, 40), (250, 252, 255), weiss), "w": mischen((255, 245, 230), (214, 226, 250), weiss)}
        katersitzt(bild, kx, 13, f, augen="weit" if SCHUETTELT + 6 <= f < ENDE - 22 else "auf", farben=fb)
    # der Hund schaut aus dem Dach
    huckel = 1 if faehrt and (f // 6) % 3 == 0 and tempo > 0.4 else 0
    bedeckt = weich(f, 40, BREMST)
    schuettelt = SCHUETTELT <= f < RUHE
    hx, hy = AX + 13, 6 - huckel
    if faehrt or f >= RUHE:
        if f >= RUHE:
            z = list(SCHLAPP)
        else:
            z = list(OHREN[(f // 3) % 2])
        if zu(f, 44, 8) or f >= RUHE and (f // 9) % 2:
            z[2] = z[2].replace("k", "h")
    else:
        z = list(SCHLAPP)
    dreh = (0, 1, 0, -1)[(f // 2) % 4] if schuettelt else 0
    kopf = [r.ljust(9, ".") for r in z]
    mal(bild, hx + dreh, hy, kopf, HF)
    # der Schnee setzt sich von vorn nach hinten fest
    if f < SCHUETTELT + 12:
        voll = bedeckt if f < SCHUETTELT else 1 - weich(f, SCHUETTELT, SCHUETTELT + 12)
        k2 = list(KUGEL)
        if zu(f, 14, 2) and f >= STEHT:
            k2[2] = k2[2].replace("k", "w")
        x0 = round(hx + dreh - 5.5)
        for dy, r in enumerate(k2):
            for dx, c in enumerate(r):
                if c == ".":
                    continue
                rang = (10 - dx) / 11 + ((dx * 5 + dy * 3) % 7) / 24
                if rang < voll * 1.25:
                    bild.setze(x0 + dx + 1, hy - 5 + dy, (30, 20, 50) if c in "kn" else HF[c] if c in "bz" else (255, 255, 255) if dy < 5 else (206, 218, 246))
    if schuettelt:                                      # Schnee fliegt zum Kater hinüber
        u = f - SCHUETTELT
        for k in range(20):
            p = ((u * 0.075) + k * 0.31) % 1
            if u * 0.075 > 0.31 * (k % 4) * 0.5:
                bild.setze(hx + 6 + (KATER - 10 - hx) * p, 2 + (k * 3) % 6 + 5 * p * p - 2 * p, (255, 255, 255))
        for k in range(6):
            p = (u * 0.09 + k * 0.17) % 1
            bild.setze(hx - 6 - 8 * p, 2 + (k * 2) % 5 + 6 * p * p, (255, 255, 255))
    # das Auto
    y = 13 - huckel
    x = AX
    bild.rechteck(x + 5, y - 6, 17, 1, ROT)             # Dach
    bild.rechteck(x + 4, y - 5, 19, 3, GLAS)
    bild.rechteck(x + 13, y - 5, 2, 3, ROT)             # Säule
    bild.rechteck(x + 3, y - 5, 2, 3, ROT)
    bild.rechteck(x + 22, y - 5, 1, 3, ROT)
    bild.rechteck(x, y - 2, 29, 2, ROT)
    bild.rechteck(x + 1, y, 27, 1, ROT_D)
    bild.setze(x + 28, y - 2, (255, 240, 150))
    bild.setze(x, y - 2, (255, 150, 60))
    mal(bild, x + 18, y - 3, MAUS[:3], MF)              # die Maus am Steuer
    for rx in (x + 6, x + 22):
        bild.rechteck(rx - 1, 11, 4, 3, SCHWARZ)
        bild.rechteck(rx, 12, 2, 1, FELGE if (f // 2) % 2 or not faehrt else (120, 126, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
