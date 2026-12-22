"""Mitten auf der schmalen Brücke treffen sich zwei Ziegen, keine will weichen, sie schieben Kopf an Kopf hin und her, während der Schnee auf ihnen immer höher wird. Da legt sich die kleine einfach hin, die große steigt über sie hinweg, und beide verbeugen sich."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "brueckenziegen"
TITEL = "Zwei Ziegen auf der Brücke"
MODELL = "Opus 5.6"

HIMMEL, BERG, TIEF = (24, 40, 120), (40, 58, 146), (14, 20, 76)
SCHNEE, FELS, HOLZ, HOLZ_D = (232, 240, 255), (112, 104, 156), (214, 142, 84), (150, 90, 50)
# beide schauen nach rechts
GROSS = [".......w.w..", "........w.w.", ".......www..", "w......wkww.", "wwwwwwwwwww.", ".wwwwwwww.b.", ".wwwwwwww...", ".w.w...w.w..", ".w.w...w.w.."]
GROSS2 = GROSS[:7] + ["..ww...ww...", "..ww...ww..."]
STOESST = ["............", "............", "w......w.w..", "wwwwwww.w.w.", ".wwwwwwwwwww", ".wwwwwwwwkww", ".wwwwwww.wb.", ".w.w...w.w..", ".w.w...w.w.."]
KLEIN = ["......w.w", ".......w.", "......ww.", "c....wkww", "cccccwww.", ".ccccc.b.", ".c.c.c.c.", ".c.c.c.c."]
KLEIN2 = KLEIN[:6] + ["..cc.cc..", "..cc.cc.."]
KSTOESST = [".........", ".........", "c....w.w.", "cccccc.w.", ".cccccwww", ".ccccwkww", ".c.c.cwb.", ".c.c.c.c."]
LIEGT = ["......w.w.", "c.....wkw.", ".cccccwww.", ".ccccccc.."]
GF = {"w": (176, 186, 226), "k": (24, 16, 44), "b": (235, 238, 255)}
CF = {"w": (255, 214, 150), "c": (240, 150, 70), "k": (24, 16, 44), "b": (255, 235, 200)}
BODEN = 12                                              # Zeile der Hufe auf der Brücke
TRIFFT, SCHIEBT, LEGT, STEIGT, DRUEBEN, NICKT, ENDE = 34, 40, 132, 146, 184, 200, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):                             # zwei sanfte Berge in der Ferne
            h = min(4 + abs(x // 3 * 3 - 12) // 3, 5 + abs(x // 3 * 3 - 51) // 3)
            b.rechteck(x, h, 1, 14 - h, BERG)
        for x in range(12, 52):                         # die Schlucht
            b.rechteck(x, 14, 1, 2, TIEF)
        for x0 in (0, 52):
            b.rechteck(x0, 13, 12, 3, FELS)
            b.rechteck(x0, 13, 12, 1, SCHNEE)
        for x in range(12, 52):                         # Hängebrücke
            b.setze(x, 13, HOLZ if x // 3 % 2 else HOLZ_D)
    for k in range(4):                                  # sanfter Schneefall
        bild.setze((5 + k * 17 + round(1.4 * math.sin(f * 0.05 + k))) % 64, (f // 4 + k * 5) % 13, (190, 205, 250))


def ziege(bild, x, y, z, farben, links, schnee=0):
    mal(bild, x, y, z, farben, links)
    if schnee:                                          # Schneekappe auf Rücken und Kopf
        breit = max(map(len, z))
        x0 = round(x - breit / 2)
        for c in range(breit):
            r = next((r for r, zeile in enumerate(z) if c < len(zeile) and zeile[c] != "."), None)
            if r is None:
                continue
            px = x0 + (breit - 1 - c if links else c)
            oben = round(y) - len(z) + 1 + r
            h = schnee if 1 <= c < breit - 1 else schnee - 1
            for k in range(h):
                bild.setze(px, oben - 1 - k, SCHNEE)


def extra(bild, f, leer):
    schieb = 0
    if SCHIEBT <= f < LEGT:                             # hin und her
        schieb = round(3.4 * math.sin((f - SCHIEBT) * 0.105)) + (f // 2) % 2 * (1 if f % 30 < 15 else 0)
    schnee = 0 if f < SCHIEBT else min(3, (f - SCHIEBT) // 26)
    schritt = (f // 4) % 2
    # die kleine rechts
    if f < TRIFFT:
        x = 70 - 33 * f / TRIFFT
        kz, ky, links, s = KLEIN2 if schritt else KLEIN, BODEN, True, 0
    elif f < LEGT:
        x, kz, ky, links, s = 37 + schieb, KSTOESST, BODEN, True, schnee
    elif f < DRUEBEN:                                   # legt sich hin, der Schnee rutscht ab
        x, kz, ky, links, s = 36, LIEGT, BODEN, True, 0
    else:
        x, kz, ky, links, s = 36 - 6 * weich(f, DRUEBEN, NICKT) , KLEIN, BODEN, True, 0
        if f >= DRUEBEN + 10:
            links = False
    if zu(f, 50, 20):
        kz = [r.replace("k", "w") for r in kz]
    nickt = f >= NICKT and (f - NICKT) % 24 < 12
    if nickt:
        kz = KSTOESST
    kx = x
    # die große links
    if f < TRIFFT:
        x = -8 + 33 * f / TRIFFT
        gz, gy, gl, gs = GROSS2 if schritt else GROSS, BODEN, False, 0
    elif f < LEGT:
        x, gz, gy, gl, gs = 26 + schieb, STOESST, BODEN, False, schnee
    elif f < STEIGT:
        x, gz, gy, gl, gs = 24, GROSS, BODEN, False, 0
    elif f < DRUEBEN:                                   # steigt mit einem großen Satz über sie hinweg
        p = (f - STEIGT) / (DRUEBEN - STEIGT)
        x = 24 + 26 * p
        gy = BODEN - 4 * min(1, 2.4 * math.sin(math.pi * p))
        gz, gl, gs = GROSS2 if schritt else GROSS, False, 0
    else:
        x, gz, gy, gl, gs = 50, GROSS, BODEN, f >= DRUEBEN + 6, 0
        if nickt:
            gz = STOESST
    if zu(f, 58, 8):
        gz = [r.replace("k", "w") for r in gz]
    ziege(bild, kx, ky, kz, CF, links, s)
    ziege(bild, x, gy, gz, GF, gl, gs)
    if SCHIEBT <= f < LEGT and f % 30 < 12:             # Dampf aus den Nüstern
        for s2 in (-1, 1):
            bild.setze(32 + schieb + s2 * (2 + f % 30 // 4), 4 - f % 30 // 6, (170, 190, 245))
    if LEGT <= f < LEGT + 12:                           # der Schnee fällt herunter
        for k in range(10):
            bild.setze(20 + k * 2.4, 4 + (f - LEGT) * 0.9 + (k * 3) % 4, SCHNEE)
    if f >= NICKT + 6:
        herz(bild, 40, 2 - (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 218)
