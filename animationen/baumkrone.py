"""Der Wind weht dem König die Krone vom Kopf, und sie landet auf der kleinsten Tanne, die reckt sich stolz, und die beiden großen verneigen sich vor ihr bis zum Boden. Da verneigt sich auch der König, die kleine Tanne verneigt sich höflich zurück, und die Krone rutscht ihr vom Wipfel genau auf seinen Kopf, dafür bekommt sie von ihm einen goldenen Stern."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import bogen, stern
from _raffen import gerafft
from _stell import zu
from _wundertuete import biegen

NAME = "baumkrone"
TITEL = "Die Baumkrone"
MODELL = "Opus 5.6"

HIMMEL = (38, 44, 128)
GROSS = [".....g.....", ".....g.....", "....ggh....", "...ggggh...", "....ggh....", "...ggggh...", "..ggkgkgh..", "...ggggh...", "..ggggggh..", ".ggggggggh.", "ggggggggggh", ".....s....."]
KLEIN = ["...g...", "...g...", "..ggh..", ".gkgkh.", "..ggh..", ".ggggh.", "gggggh.", "...s..."]
TF = {"g": (30, 160, 90), "h": (90, 220, 130), "s": (170, 110, 80), "k": (10, 16, 40)}
KOENIG = [".bbb.", ".bhk.", ".hhh.", ".www.", "rwwwr", "rrwrr", "rrrrr", "rrwrr"]
KF = {"b": (150, 90, 60), "h": (245, 200, 165), "k": (20, 14, 34), "w": (255, 255, 255), "r": (235, 45, 65)}
GOLD = (255, 210, 50)
KX, TX, G1, G2 = 13, 31, 46, 58
WEHT, SITZT, STOLZ, NEIGT, HOCH, KNICKS, ZURUECK, RUTSCHT, AUF, WIRFT, OBEN, ENDE = 32, 52, 58, 70, 108, 114, 138, 154, 166, 188, 204, 254


def krone(b, x, y, dreh=0):
    x, y = round(x), round(y)
    if dreh % 2:
        z = ["yy.", ".yy", "ryy", ".yy", "yy."]
        for dy, r in enumerate(z):
            for dx, c in enumerate(r):
                if c != ".":
                    b.setze(x - 1 + dx, y - 3 + dy, GOLD if c == "y" else (255, 80, 110))
        return
    for dx in (-2, 0, 2):
        b.setze(x + dx, y - 2, GOLD)
    b.rechteck(x - 2, y - 1, 5, 2, GOLD)
    b.setze(x, y - 1, (255, 80, 110))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for x, y in ((4, 3), (22, 1)):
        bild.setze(x, y, (150, 160, 226))


def extra(bild, f, leer):
    # die beiden großen Tannen verneigen sich vor der kleinen
    for k, gx in enumerate((G1, G2)):
        t = NEIGT + 5 * k
        p = weich(f, t, t + 14) - weich(f, HOCH - 6 + 5 * k, HOCH + 8 + 5 * k)
        wind = math.sin(f * 0.6 + k) * 1.2 if WEHT - 8 < f < SITZT else 0
        z = GROSS if not zu(f, 50, 9 + 11 * k) and p < 0.6 else [r.replace("k", "g") for r in GROSS]
        biegen(bild, gx, 13, z, TF, -1.35 * p + 0.1 * wind)
    # die kleine Tanne mit der Krone
    p = weich(f, ZURUECK, RUTSCHT) - weich(f, AUF, AUF + 12)
    stolz = STOLZ <= f < KNICKS
    wind = math.sin(f * 0.6 + 2) * 1.2 if WEHT - 8 < f < SITZT else 0
    wackel = 1.4 * math.sin((f - AUF - 12) * 0.7) * max(0, 1 - (f - AUF - 12) / 16) if f > AUF + 12 else 0
    z = list(KLEIN)
    if stolz:
        z.insert(4, ".ggggh.")
    if zu(f, 50, 20) or p > 0.6 or f > OBEN and (f // 9) % 2:
        z = [r.replace("k", "g") for r in z]
    spitze = biegen(bild, TX, 13, z, TF, -1.7 * p + 0.12 * wind + 0.2 * wackel)
    # der König
    if f < 24:
        kx = -5 + (KX + 5) * weich(f, 0, 24)
    else:
        kx = KX
    q = weich(f, KNICKS, KNICKS + 10) - weich(f, ZURUECK - 4, ZURUECK + 6)
    kz = list(KOENIG)
    if zu(f, 48, 12) or q > 0.5:
        kz[1] = ".bhh."
    if f < 24 and (f // 4) % 2:
        kz[-1] = ".rwr."
    ky = 13 - (huepft(f, 1, 8) if AUF + 4 < f < WIRFT - 8 or f > OBEN else 0)
    biegen(bild, kx, ky, kz, KF, 1.1 * q)
    # der Wind und der Weg der Krone
    if WEHT - 12 <= f < SITZT + 6:
        for k in range(4):
            x = (3 * f + 19 * k) % 84 - 10
            bild.rechteck(x, 1 + 2 * k if k < 2 else 2 * k - 1, 5, 1, (130, 150, 230))
    if f < WEHT:
        krone(bild, kx, ky - 8)
    elif f < SITZT:
        x, y = bogen((f - WEHT) / (SITZT - WEHT), KX, 5, TX, 5, 1.2)
        krone(bild, x, y, dreh=((f - WEHT) // 4) % 2 if f < SITZT - 4 else 0)
    elif f < RUTSCHT:
        krone(bild, spitze[0], spitze[1] - 1 + round(p))
    elif f < AUF:
        x, y = bogen((f - RUTSCHT) / (AUF - RUTSCHT), spitze[0], spitze[1], KX, 5, 1.6)
        krone(bild, x, y)
    else:
        krone(bild, kx, ky - 8)
    if WEHT + 4 <= f < SITZT + 10:
        ausruf(bild, 8, 2)
    # der Stern
    if WIRFT - 14 <= f < WIRFT:
        stern(bild, KX + 7, 8 - round(2 * weich(f, WIRFT - 14, WIRFT - 6)))
    elif f >= WIRFT:
        x, y = bogen((f - WIRFT) / (OBEN - WIRFT), KX + 7, 6, TX, 4, 2)
        stern(bild, x, max(2, y))
        if f > OBEN and (f // 4) % 3 == 0:
            for dx, dy in ((-4, -1), (4, -1), (-3, 2), (3, 2)):
                bild.setze(TX + dx, 4 + dy, (255, 250, 200))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
