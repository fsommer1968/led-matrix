"""Im Nebel gleitet ein langer Hals mit drei Buckeln über den See, Maus und Hase am Ufer zittern, da kommt das Ungeheuer näher, und es ist nur der badende Elefant, der den Rüssel aus dem Wasser streckt, und hinter ihm drei Nilpferde. Alle lachen, da schaut hinter ihnen ein echtes Seeungeheuer heraus und winkt."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, scheibe, weich
from _figurinen import hase
from _form import mal
from _gestalten import maus
from _manege import NILF, NILKOPF, herzen
from _raffen import gerafft
from _stell import zu

NAME = "seeungeheuer"
TITEL = "Das Ungeheuer im See"
MODELL = "Opus 5.6"

HIMMEL, NEBEL, SEE, WELLE, TIEF = (54, 70, 146), (104, 120, 184), (30, 74, 160), (110, 156, 226), (20, 50, 124)
UFER, UFER_D = (236, 242, 255), (160, 178, 224)
WZ = 11
UX = 49                                                 # hier beginnt das Ufer
KOMMT, DA, HEBT, ZEIGT, LACHT, ECHT, WINKT, SEHEN, ENDE = 6, 84, 92, 110, 124, 164, 184, 196, 254
ELKOPF = ["..bbbbbb.....", ".bbbbbbbb....", "bbeeebbbbb...", "beeeeebwkbbbb", "beeeeebbbbbbb", "bbeeebbbbbbb.", "bbbebbbbzz..."]
EF = {"z": (255, 255, 235), "b": (150, 170, 222), "e": (236, 165, 200), "w": (255, 255, 255), "k": (15, 15, 40)}
MONSTER = ["...gg.g...", "..gggggg..", ".gwkgggggg", ".gggggmmmm", ".ggggggggg", "..gggg....", "..gggy....", "...ggg....", "...gggy...", "...ggg....", "...gggy...", "...ggg...."]
MF = {"g": (70, 215, 120), "y": (255, 215, 80), "w": (255, 255, 255), "k": (16, 30, 30), "m": (190, 40, 80)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, WZ, HIMMEL)
        b.rechteck(0, WZ, 64, 1, WELLE)
        b.rechteck(0, WZ + 1, 64, 2, SEE)
        b.rechteck(0, 14, 64, 2, TIEF)
        b.rechteck(UX, WZ + 2, 15, 1, UFER)
        b.rechteck(UX - 1, WZ + 3, 16, 2, UFER_D)


def nebel(b, f, dicht):
    if dicht > 0:
        for x, y, w in ((0, 3, 26), (20, 6, 24), (2, 9, 34), (36, 2, 28)):
            x += round(3 * math.sin(f * 0.03 + y))
            for xx in range(max(0, x), min(64, x + w)):
                b.setze(xx, y, mischen(b.hole(xx, y), NEBEL, dicht))


def extra(bild, f, leer):
    nah = weich(f, KOMMT, DA)
    klar = weich(f, HEBT, ZEIGT)
    froh = f >= LACHT
    ex = -4 + 48 * nah                                  # vorn der Rüssel, dahinter drei Buckel
    dunkel = (34, 44, 88)
    # das echte Ungeheuer ganz hinten
    if f >= ECHT:
        p = weich(f, ECHT, WINKT)
        mx, my = 20, WZ + 11 - round(11 * p) + round(0.8 * math.sin(f * 0.15))
        z = list(MONSTER)
        if zu(f, 40, 10) or f > SEHEN + 20 and (f // 9) % 2:
            z[2] = ".gggggggg"
        mal(bild, mx, my, z[: 12 - max(0, my - WZ)] if my > WZ else z, MF)
        if p == 1:                                      # es winkt mit der Flosse
            s = (f // 6) % 2
            bild.rechteck(mx - 7, 2 - s, 2, 4, MF["g"])
            bild.rechteck(mx - 8 + s, 1 - s, 3, 2, MF["g"])
    # die Nilpferde
    for k in range(3):
        x = ex - 18 - 11 * k
        wippt = 1 if (f // 9 + k) % 2 else 0
        if klar < 0.5:
            scheibe(bild, x, WZ + 1 - wippt * 0.5, 3.6, dunkel)
        else:
            h = round(4 * weich(f, HEBT + 6 + 5 * k, ZEIGT + 5 * k))
            z = list(NILKOPF)
            if zu(f, 48, 9 * k) or froh and (f // 9 + k) % 2:
                z[2] = "..hhhhhhh.."
            if froh and (f // 9 + k) % 2:
                z[5] = ".mmmrrrmmm."
            if h < 2:
                scheibe(bild, x, WZ + 1, 3.6, NILF["h"])
            else:
                mal(bild, x + 0.5, WZ - 1 + (4 - h) - (huepft(f + 5 * k, 1, 9) if froh else 0), z, NILF)
    # der Rüssel sieht aus wie ein langer Hals
    c = mischen(dunkel, EF["b"], 1 if klar >= 0.5 else 0)
    hoch = 8 + round(math.sin(f * 0.12))
    if klar < 0.5:
        x = round(ex)
        for k in range(hoch):
            bild.rechteck(x + round(1.2 * math.sin(k * 0.5 + f * 0.08)), WZ - k, 2, 1, c)
        sx = x + round(1.2 * math.sin(hoch * 0.5 + f * 0.08))
        bild.rechteck(sx, WZ - hoch - 1, 5, 2, c)
        bild.setze(sx + 2, WZ - hoch - 1, (255, 225, 90))     # das vermeintliche Auge
    else:
        h = round(7 * weich(f, HEBT + 8, ZEIGT))
        x = round(ex)
        z = list(ELKOPF)
        if zu(f, 50, 14) or froh and (f // 9) % 2:
            z[3] = "beeeeebbbbbbb"
        mal(bild, x - 4.5, WZ + 6 - h, z, EF)
        # der Rüssel ragt vorn aus dem Gesicht nach oben
        s = round(math.sin(f * 0.2))
        for k in range(7):
            bild.rechteck(x + (s if k > 5 else 0), WZ - 4 - k + (3 if h < 4 else 0), 2, 1, EF["b"])
        if froh and (f // 14) % 2:                      # er prustet Wasser
            for dx, dy in ((-1 + s, 1), (2 + s, 1), (-2 + s, 2), (3 + s, 2)):
                bild.setze(x + dx, dy - 1, (200, 230, 255))
    # alles unter der Wasserlinie
    bild.rechteck(0, WZ, UX, 1, WELLE)
    bild.rechteck(0, WZ + 1, UX, 2, SEE)
    bild.rechteck(0, 14, UX - 1, 2, TIEF)
    for k in range(4):
        bild.setze((7 + 13 * k + f // 6) % (UX - 1), WZ + 2, WELLE)
    nebel(bild, f, 0.8 * (1 - klar))
    # am Ufer
    zittert = (f // 2) % 2 if 24 < f < ZEIGT or SEHEN <= f < SEHEN + 18 else 0
    h = huepft(f, 2, 8) if LACHT <= f < SEHEN or f > SEHEN + 24 else 0
    maus(bild, 53 + zittert, WZ + 1 - h, f, links=True)
    hase(bild, 60 + zittert, WZ + 1 - (huepft(f + 5, 2, 8) if LACHT <= f < SEHEN or f > SEHEN + 24 else 0), f, froh=LACHT + 4 < f < SEHEN)
    if 30 < f < 60 or SEHEN <= f < SEHEN + 18:
        ausruf(bild, 53, 0)
        ausruf(bild, 60, 0)
    if f > SEHEN + 24:
        herzen(bild, f, SEHEN + 24, ((52, 3), (3, 2)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
