"""Der Bär will das Feuerwerk im Liegestuhl anschauen, doch der klappt ihm zusammen, dann steht er verkehrt herum, und dann steckt der Bär mit dem Kopf darin fest. Wütend wirft er ihn weg, da klappt der Stuhl im Flug von selbst auf, und die Maus legt sich gemütlich hinein."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "liegestuhl"
TITEL = "Der störrische Liegestuhl"
MODELL = "Opus 5.6"

NACHT = (20, 26, 92)
HOLZ, ROT, WEISS = (240, 176, 96), (240, 60, 90), (255, 250, 240)
BAER = [".bb....bb.", "bbbbbbbbbb", "bbkbbbbkbb", "bbbbnnbbbb", ".bbnkknbb.", ".bbbnnbbb.", "bbbbbbbbbb", "bbboooobbb", "bbboooobbb", ".bboooobb.", ".bbb..bbb."]
BF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34), "r": (255, 90, 80)}
MAUS = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "abbb.."]
MF = {"a": (255, 120, 160), "b": (200, 203, 228), "k": (16, 12, 30)}
SETZT, KRACH, RICHTET, KOPFUEBER, GRUEBELT, STECKT, WANKT, WIRFT, LANDET, MAUSK, LIEGT, ENDE = 22, 36, 58, 66, 90, 96, 122, 134, 152, 156, 186, 254
SX, ZX = 33, 48                                         # wo der Bär kämpft, wo der Stuhl landet


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((4, 3), (23, 1), (60, 3)):
            b.setze(x, y, (180, 190, 240))
    for n, (t, x, y) in enumerate(((LIEGT - 8, 34, 5), (LIEGT + 6, 6, 5), (LIEGT + 22, 35, 5), (LIEGT + 34, 6, 5), (LIEGT + 48, 35, 5))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 120), (110, 230, 140), (110, 180, 255), (255, 200, 60), (220, 120, 255))[n]), 5, NACHT, 26)


def stuhl(b, x, y, offen=1.0, dreh=0.0):
    """Liegestuhl von der Seite; offen = 0 (flach) bis 1, dreh = Winkel. (x, y) ist die Mitte unten."""
    h = 8 * offen
    punkte = {"fuss_v": (-6, 0), "fuss_h": (5, 0), "kopf": (7, -h), "knie": (-5, -h * 0.55), "sitz": (-1, -h * 0.3 - 0.6)}

    def p(n):
        px, py = punkte[n]
        py += 4                                         # um die Mitte drehen
        c, s = math.cos(dreh), math.sin(dreh)
        return round(x + px * c - py * s), round(y - 4 + px * s + py * c)

    def strich(a, c, farbe):
        (x0, y0), (x1, y1) = p(a), p(c)
        b.linie(x0, y0, x1, y1, farbe)

    strich("fuss_v", "kopf", HOLZ)
    strich("fuss_h", "knie", HOLZ)
    for a, c in (("knie", "sitz"), ("sitz", "kopf")):   # das gestreifte Tuch hängt durch
        (x0, y0), (x1, y1) = p(a), p(c)
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for k in range(n + 1):
            px, py = round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)
            f_ = ROT if (px // 2) % 2 else WEISS
            b.setze(px, py, f_)
            b.setze(px, py - 1, f_)


def baer(b, x, y, f, art=""):
    z = list(BAER)
    if zu(f, 48, 12) or art == "zu":
        z[2] = "bbnbbbbnbb"
    if art == "froh":
        z[5] = ".bbbkkbbb."
        if (f // 9) % 2:
            z[2] = "bbnbbbbnbb"
    if art == "wild":                                   # zornige Brauen
        z[1], z[2] = "bkkbbbbkkb", "bbkbbbbkbb"
        z[5] = ".bbkkkkbb."
    mal(b, x, y, z, BF)


def extra(bild, f, leer):
    if f < SETZT:                                       # er bringt den Stuhl und stellt ihn auf
        p = weich(f, 0, SETZT - 6)
        baer(bild, -8 + (SX - 13 + 8) * p, 13 - ((f // 4) % 2 if p < 1 else 0), f)
        stuhl(bild, SX, 13, weich(f, 8, SETZT - 4)) if f > 8 else None
    elif f < RICHTET:                                   # er setzt sich – krach
        p = weich(f, SETZT, KRACH - 6)
        x = SX - 13 + 14 * p
        if f < KRACH:
            stuhl(bild, SX, 13, 1)
            baer(bild, x, 13 - 1.5 * math.sin(p * math.pi) - 1.5 * p, f, "froh")
        else:
            u = f - KRACH
            stuhl(bild, SX, 13, 0.1)
            baer(bild, SX + 1, 13 - round(3 * abs(math.cos(min(u, 9) * math.pi / 9)) * (u < 9 and u > 4)), f, "zu" if u > 6 else "")
            for k in range(6):
                if u < 14:
                    s = -1 if k % 2 else 1
                    bild.setze(SX + 1 + s * (6 + u * 0.6 + k // 2), 13 - u * 0.8 + u * u * 0.07 - k // 2, (235, 240, 255))
            if 6 < u:                                   # Sternchen um den Kopf
                for k in range(3):
                    w = f * 0.25 + k * 2.1
                    bild.setze(SX + 1 + 7 * math.cos(w), 3 + 1.4 * math.sin(w), (255, 225, 80))
    elif f < STECKT:                                    # jetzt steht er verkehrt herum
        p = weich(f, RICHTET, KOPFUEBER)
        stuhl(bild, SX + 1, 13 - round(3 * math.sin(p * math.pi)), 0.1 + 0.9 * p, math.pi * p)
        baer(bild, SX - 15 * p, 13, f, "zu" if (f // 12) % 3 == 1 and f > GRUEBELT - 12 else "")
        if f > KOPFUEBER + 4:
            frage(bild, 7, 1)
    elif f < WIRFT:                                     # und jetzt steckt er mit dem Kopf im Tuch
        p = weich(f, STECKT, STECKT + 10)
        x = SX - 15 + 9 * p
        wankt = round(2 * math.sin((f - WANKT) * 0.6)) if f > STECKT + 10 else 0
        art = "wild" if f > STECKT + 14 else ""
        baer(bild, x + wankt, 13, f, art)
        if p < 1:
            stuhl(bild, SX + 1 - 6 * p, 13 - 3 * p, 1, math.pi)
        else:                                           # der Rahmen sitzt wie ein Kragen um den Hals
            cx = round(x + wankt)
            k = (f // 4) % 2
            bild.linie(cx - 9, 5 + k * 2, cx + 9, 8 - k * 2, HOLZ)
            bild.linie(cx - 9, 8 - k * 2, cx + 9, 5 + k * 2, HOLZ)
            for dx in range(-6, 7):
                c = ROT if (dx // 2) % 2 else WEISS
                bild.setze(cx + dx, 7, c)
                bild.setze(cx + dx, 8, c)
            ausruf(bild, cx - 12, 0)
    else:
        u = f - WIRFT
        bx = 27 - 8 * weich(f, WIRFT + 10, LANDET)
        if f < LANDET:                                  # weg damit – er klappt im Flug auf
            p = u / (LANDET - WIRFT)
            x, y = bogen(p, SX - 4, 10, ZX, 13, 1.5)
            stuhl(bild, x, y, 0.2 + 0.8 * p, -2 * math.pi * p * (1 if p < 1 else 0))
            baer(bild, bx, 13, f, "wild")
        else:
            stuhl(bild, ZX, 13, 1)
            if f < LIEGT + 10:
                baer(bild, bx, 13, f, "wild" if f < LANDET + 8 else "")
            else:
                baer(bild, bx, 13, f, "froh")
            if LANDET + 8 <= f < LIEGT:
                ausruf(bild, 28, 1) if (f // 20) % 2 == 0 else None
            # die Maus legt sich hinein
            z = list(MAUS)
            if zu(f, 44, 20) or f > LIEGT and (f // 14) % 3 == 1:
                z[2] = ".bbbba"
            if f < MAUSK:
                pass
            elif f < LIEGT - 8:
                q = weich(f, MAUSK, LIEGT - 10)
                mal(bild, 70 - 11 * q, 13 - (f // 3) % 2, z, MF, True)
            elif f < LIEGT:
                q = (f - LIEGT + 8) / 8
                x, y = bogen(q, 59, 13, ZX + 1, 9, 2)
                mal(bild, x, max(4, y), z, MF, True)
            else:
                mal(bild, ZX + 1, 9 - (1 if f % 40 < 3 else 0), z, MF, True)
                bild.rechteck(ZX - 4, 8, 3, 1, MF["b"])  # die Beine lang ausgestreckt
                bild.setze(ZX - 5, 7, MF["a"])
    if f > LIEGT + 16:
        herz(bild, 44, (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
