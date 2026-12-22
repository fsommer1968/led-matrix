"""Dichter Nebel verdeckt das ganze Feuerwerk, das Kind lässt den Kopf hängen, da reicht ihm Opa ein buntes Rohr. Es schaut hinein, und auf einmal dreht sich ringsum ein Feuerwerk aus lauter funkelnden Sternen."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import zu

NAME = "kaleidoskop"
TITEL = "Das Kaleidoskop"
MODELL = "Opus 5.6"

HIMMEL, NEBEL, NEBEL_H = (18, 26, 88), (96, 106, 146), (136, 146, 184)
KIND = ["..mmm..", ".mmmmm.", ".hhhhh.", ".hhkhk.", ".hhhhh.", "..hhh..", ".jjjjj.", "jjjjjjj", "h.jjj.h", "..b.b..", "..b.b.."]
KC = {"m": (235, 40, 60), "h": (245, 200, 165), "k": (15, 12, 30), "j": (50, 130, 245), "b": (70, 60, 130), "z": (180, 120, 95)}
OPA = ["..hhhh.", ".hhhhhh", ".ssssh.", ".ksksh.", "nssssh.", ".wwwws.", "..www..", ".jjjjj.", "jjjjjjj", "s.jjjjs", ".jjjjj.", "..b.b..", "..b.b.."]
OC = {"h": (190, 196, 220), "s": (245, 200, 165), "k": (15, 12, 30), "n": (245, 180, 145), "w": (255, 255, 255), "j": (40, 150, 90), "b": (90, 84, 110)}
FARBEN = [(255, 60, 90), (255, 215, 60), (60, 210, 255), (150, 80, 255), (70, 230, 120)]
KX, OX = 20, 42
KOMMT, GIBT, HAT, HEBT, AUF, ZU, FROH, ENDE = 34, 62, 74, 80, 90, 196, 206, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):                              # eine dicke Nebelbank
        b.rechteck(0, 0, 64, 6, NEBEL)
        b.rechteck(0, 6, 64, 1, NEBEL_H)
        for x, w in ((4, 9), (24, 12), (48, 10)):
            b.rechteck(x, 7, w, 1, NEBEL_H)
            b.rechteck(x, 6, w, 1, NEBEL)
    for t, x, c in ((6, 48, 0), (30, 12, 2), (56, 52, 1), (ZU + 6, 50, 3)):      # dahinter schimmert es nur
        u = f - t
        if 0 <= u < 22:
            r = min(4, 1 + u // 3)
            bild.rechteck(x - r, 1, 2 * r + 1, 3, mischen(NEBEL, FARBEN[c], 0.35 if u < 14 else 0.18))


def rohr(bild, x, y, lang=7):
    """Das bunte Rohr, waagerecht."""
    x, y = round(x), round(y)
    for k in range(lang):
        bild.rechteck(x + k, y, 1, 3, FARBEN[(k // 2) % 3])
    bild.rechteck(x + lang, y, 1, 3, (255, 255, 255))


def kind(bild, f):
    z = list(KIND)
    y = 13
    if f < GIBT:                                        # es lässt den Kopf hängen
        z[3] = ".hzhzh." if f % 60 > 24 else ".hhkhk."
        z[5] = "..hzz.."
        if f % 60 > 24:
            u = f % 18
            bild_traene = (KX + 3, 7 + u // 3)
        else:
            bild_traene = None
    else:
        bild_traene = None
        if zu(f, 44):
            z[3] = ".hhzhz."
    if f >= FROH:
        y -= round(3 * abs(math.sin((f - FROH) * math.pi / 13)))
        z[3], z[5] = ".hzhzh.", "..krk.."
        z[7], z[8] = "jjjjjjj", "..jjj.."
        z[6] = "hjjjjjh"
    c = {**KC, "r": (255, 90, 110)}
    mal(bild, KX, y, z, c)
    if bild_traene:
        bild.rechteck(*bild_traene, 1, 2, (110, 205, 255))
    return y


def opa(bild, f):
    if f < KOMMT:
        return
    p = weich(f, KOMMT, GIBT - 4)
    x = 70 + (OX - 70) * p
    z = list(OPA)
    if zu(f, 50, 30) or f >= FROH and (f // 10) % 2:
        z[3] = z[3].replace("k", "h")
    mal(bild, x, 13 - (1 if 0 < p < 1 and (f // 5) % 2 else 0), z, OC)
    if f < GIBT:
        rohr(bild, x - 11, 8)


def muster(x, y, f):
    """Farbe des Musters: in jeder Kachel ein Stern, achtfach gespiegelt, der sich langsam dreht und wandelt."""
    dx, dy = x % 16 - 7.5, y - 7.5
    r = math.hypot(dx, dy)
    s = (f - AUF) // 3 * 3                              # alle drei Bilder ein neues Muster
    w = math.atan2(dy, dx) + s * 0.022
    k = math.pi / 4
    q = abs((w % (2 * k)) - k) / k                      # 0 an der Spitze, 1 im Tal
    stern = r + 3.4 * q * (1 + 0.35 * math.sin(s * 0.05))
    ring = int((stern - s * 0.075) // 2.2)
    if r < 1.2:
        return (255, 255, 255)
    return FARBEN[ring % 5]


def blick(bild, f):
    """Der Blick durch das Rohr füllt das ganze Bild, erst als Kreis, dann ganz."""
    if not AUF <= f < ZU + 8:
        return
    if f < ZU:
        weit = 40 * weich(f, AUF, AUF + 16)
    else:
        weit = 40 * (1 - weich(f, ZU, ZU + 8))
    mx, my = 31.5, 7.5
    for y in range(16):
        for x in range(64):
            d = math.hypot(x - mx, (y - my) * 1.3)
            if d <= weit:
                bild.px[y][x] = muster(x, y, f)
            elif d <= weit + 1.6:
                bild.px[y][x] = (12, 10, 24)


def extra(bild, f, leer):
    opa(bild, f)
    y = kind(bild, f)
    if GIBT <= f < HAT:
        p = weich(f, GIBT, HAT)
        rohr(bild, OX - 11 - 8 * p, 8)
    elif HAT <= f < FROH:                               # ans Auge damit
        p = weich(f, HAT, HEBT + 4)
        rohr(bild, KX + 3, 8 - round(3 * p))
    elif f >= FROH:
        rohr(bild, KX + 4, y - 7)
    blick(bild, f)


bilder = szene("kammer", [], [eff("ausruf", HAT - 6, 10, 31, 1), eff("herz", FROH + 6, 28, 54, 11)], ende=ENDE, hinten=hinten, extra=extra)
