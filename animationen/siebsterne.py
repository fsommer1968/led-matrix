"""Die kleinen Mäuse im Keller haben kein Fenster und sehen nichts vom Feuerwerk. Da stülpt die große Maus ein Nudelsieb über die Lampe und dreht daran, und über die dunkle Wand wandern lauter bunte Sterne."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft

NAME = "siebsterne"
TITEL = "Die Sterne aus dem Nudelsieb"
MODELL = "Opus 5.6"

HELL, DUNKEL, STEIN, FUGE = (86, 70, 110), (16, 12, 44), (120, 90, 80), (70, 52, 60)
LAMPE, LAMPE_H, SIEB, SIEB_D, LOCH = (255, 220, 100), (255, 250, 210), (190, 202, 235), (120, 134, 190), (255, 235, 130)
GROSS = [".bbb......", "baaab.....", "baaabbbb..", ".bbbbbkbb.", "..bbbbbbba", "..bbbbbb..", ".rrrrrr...", "abbbbbb...", ".bb..bb..."]
GF = {"a": (255, 130, 165), "b": (190, 192, 214), "k": (20, 14, 34), "r": (240, 60, 80)}
BUNT = ((255, 90, 110), (255, 220, 80), (110, 235, 150), (110, 190, 255), (255, 130, 220))
LX = 27                                                 # hier steht die Lampe
KLEINE = (45, 52, 59)
HOLT, STUELPT, SITZT, DREHT, SCHNELL, ENDE = 48, 80, 94, 108, 160, 254


def hinten(bild, f, leer):
    p = round(weich(f, STUELPT + 6, SITZT + 4) * (1 - weich(f, ENDE - 10, ENDE)) * 4) / 4
    leer.rechteck(0, 0, 64, 14, HELL)
    bild.rechteck(0, 0, 64, 14, mischen(HELL, DUNKEL, p))
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, STEIN)
        b.rechteck(0, 15, 64, 1, FUGE)


def sterne(bild, f):
    """Lichtpunkte wandern gemeinsam über die Wand, so schnell, wie das Sieb sich dreht; später funkeln sie wie Feuerwerk."""
    if f < SITZT + 2:
        return
    weg = 0.3 * max(0, f - DREHT) + 0.3 * max(0, f - SCHNELL)
    for k in range(8):
        if f < SITZT + 2 + 2 * k:
            continue
        x = round((k * 9 + weg) % 72) - 4
        y = (2, 5, 2, 4, 1, 5, 2, 4)[k]
        c = BUNT[k % 5]
        bild.setze(x + 5, (5, 1, 6, 1, 5, 1, 6, 1)[k], BUNT[(k + 2) % 5])      # kleine Punkte dazwischen
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, c)
        if f >= SCHNELL and (f // 8 + k) % 3 == 0:      # blüht kurz auf
            for dx, dy in ((2, 2), (-2, 2), (2, -2), (-2, -2), (3, 0), (-3, 0), (0, 3), (0, -3)):
                if y + dy >= 0:
                    bild.setze(x + dx, y + dy, c)
            bild.setze(x, y, (255, 250, 220))


def extra(bild, f, leer):
    sterne(bild, f)
    # die Lampe auf dem Boden
    bild.rechteck(LX - 1, 13, 3, 1, SIEB_D)
    drauf = f >= SITZT
    if not drauf:
        bild.rechteck(LX - 1, 10, 3, 3, LAMPE)
        bild.setze(LX, 11, LAMPE_H)
        bild.setze(LX, 9, SIEB_D)
        if (f // 8) % 2:
            for dx, dy in ((-3, 11), (3, 11), (-3, 9), (3, 9)):
                bild.setze(LX + dx, dy, LAMPE)
    # die große Maus holt das Sieb und stülpt es darüber
    if f < HOLT:
        x, links = 14, False
    else:
        x = 14 - 26 * weich(f, HOLT, HOLT + 12) + 27 * weich(f, HOLT + 14, STUELPT)
        links = HOLT <= f < HOLT + 12
    geht = HOLT <= f < STUELPT
    dreht = f >= DREHT
    if dreht:
        x = 15 + (1 if (f // 6) % 2 else 0)
    z = list(GROSS)
    if f % 58 in (30, 31, 32) or f > SCHNELL + 30 and (f // 12) % 2:
        z[3] = z[3].replace("k", "b")
    y = 13 - (1 if geht and (f // 3) % 2 else 0)
    mal(bild, x, y, z, GF, links=links)
    if f >= HOLT + 13:
        if f < STUELPT:                                 # trägt es über dem Kopf
            sx, sy = x, 5
        else:
            p = weich(f, STUELPT, SITZT)
            sx, sy = 15 + (LX - 15) * p, 5 + 8 * p - 3 * math.sin(math.pi * p)
        sx, sy = round(sx), round(sy)
        loch = (f // 4) % 3 if dreht else 0
        for k, h in enumerate((3, 5, 6, 6)):            # halbrundes Sieb mit leuchtenden Löchern
            for dx in range(-h, h + 1):
                c = SIEB
                if drauf and k > 0 and (dx + k + loch) % 3 == 0:
                    c = LOCH
                elif not drauf and k > 0 and (dx + k) % 3 == 0:
                    c = SIEB_D
                if sy - 4 + k >= 0:
                    bild.setze(sx + dx, sy - 4 + k, c)
        bild.rechteck(sx - 7, sy, 15, 1, SIEB_D)
        if dreht:                                       # die Pfote dreht am Rand
            bild.rechteck(19, 11 + (f // 6) % 2, 2, 1, GF["b"])
    # drei kleine Mäuse: erst traurig, dann begeistert
    for n, mx in enumerate(KLEINE):
        froh = f >= SITZT + 6
        hopp = huepft(f + 5 * n, 3 if f > SCHNELL else 2, 8) if froh and (f > SCHNELL or (f // 24 + n) % 2) else 0
        maus(bild, mx, 13 - hopp, f, links=not froh or (f // 30 + n) % 2 == 0, versatz=6 * n, zu_=not froh and (f // 20) % 2 == 1 and f < STUELPT)
    # die Kleinen träumen vom Feuerwerk: eine Denkblase
    if 10 <= f < HOLT - 4:
        bild.rechteck(47, 0, 11, 6, (245, 245, 255))
        bild.rechteck(46, 1, 13, 4, (245, 245, 255))
        bild.setze(51, 7, (245, 245, 255))
        r = 1 + (f // 5) % 3
        for w in range(8):
            if r < 3 or w % 2 == 0:
                bild.setze(52 + round(r * math.cos(w * math.pi / 4)), 2 + round(min(r, 2) * math.sin(w * math.pi / 4)), ((240, 50, 80), (60, 120, 250))[w % 2])


bilder = gerafft(szene("kammer", [], [eff("ausruf", HOLT - 8, 12, 14, 0), eff("herz", SCHNELL + 40, 24, 39, 11)], ende=ENDE, hinten=hinten, extra=extra), 214)
