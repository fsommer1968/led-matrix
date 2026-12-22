"""Der Hund wartet vor drei Schneehügeln auf den Maulwurf, der schaut immer gerade aus dem heraus, vor dem der Hund nicht steht. Als dem Hund ganz schwindelig ist, kommt der Maulwurf unter ihm hervor und trägt ihn auf dem Kopf."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _raffen import gerafft
from _stell import platzer, zu

NAME = "maulwurfjagd"
TITEL = "Die Maulwurfjagd"
MODELL = "Opus 5.6"

HIMMEL = (36, 60, 156)
HUEGEL, HUEGEL_D, ERDE = (240, 246, 255), (170, 188, 236), (150, 90, 60)
MAUL = [".bbbbb.", "bbbbbbb", "bkbbbkb", "bbbnbbb", "bbwwwbb", "pbbbbbp"]
MF = {"b": (112, 100, 176), "k": (14, 10, 30), "n": (255, 120, 150), "w": (255, 255, 255), "p": (255, 170, 180)}
LAEUFT = [".........bb..", "a.......aaaa.", "a......baakaa", ".aaaaaabaaaak", ".aaaaaaaaa...", ".aaaaaaaa....", ".a.a...a.a..."]
SITZT = ["...bb...", "..aaaa..", ".baakaa.", ".baaaaak", "..aaaa..", ".aaaaa..", "aaaaaaa.", "aaa.a.a."]
HF = {"a": (255, 214, 150), "b": (176, 96, 48), "k": (24, 18, 44)}
ORTE = (9, 32, 55)
# wann der Maulwurf aus welchem Hügel schaut (Beginn, Hügel, Dauer)
SCHAUT = ((16, 1, 22), (46, 0, 20), (74, 2, 18), (98, 0, 15), (119, 1, 13), (138, 2, 12))
# wo der Hund dann hinläuft: (Bild, x)
WEG = ((0, -8), (12, 13), (28, 13), (40, 33), (56, 33), (68, 13), (80, 13), (94, 51), (103, 51), (117, 12), (123, 12), (134, 33), (142, 33), (154, 51), (160, 51), (172, 33))
SITZT_T, HEBT, OBEN, ENDE = 172, 192, 208, 250


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def huegel(bild, x, h=3, offen=False):
    for k in range(h):
        b = 3 + k
        bild.rechteck(x - b, 14 - h + k, 2 * b + 1, 1, HUEGEL if k < h - 1 else HUEGEL_D)
    if offen:
        bild.rechteck(x - 2, 14 - h, 5, 1, ERDE)


def hund_ort(f):
    for (t0, a), (t1, b) in zip(WEG, WEG[1:]):
        if t0 <= f < t1:
            p = weich(f, t0, t1) if a != b else 0
            return a + (b - a) * p, a != b, b < a
    return WEG[-1][1], False, False


def extra(bild, f, leer):
    # der Maulwurf steckt in einem Hügel, die Hügel stehen davor
    offen = [False] * 3
    for t, n, d in SCHAUT:
        if t <= f < t + d:
            u = f - t
            hoch = min(1, u / 4, (d - u) / 4)
            z = list(MAUL)
            if zu(f, 23, 9):
                z[2] = "bbbbbbb"
            if d // 2 - 4 < u < d // 2 + 4 and (f // 3) % 2:    # streckt die Zunge heraus
                z[4] = "bbbnnbb"
            k = max(1, round(6 * hoch))
            for y, r in enumerate(z[:k]):
                for x, c in enumerate(r):
                    if c != ".":
                        bild.setze(ORTE[n] - 3 + x, 11 - k + y, MF[c])
            offen[n] = True
    if f < HEBT:
        for n, x in enumerate(ORTE):
            huegel(bild, x, offen=offen[n])
        for t, n, d in SCHAUT:                          # Schnee spritzt beim Auftauchen
            platzer(bild, f, t, ORTE[n], 9, HUEGEL, 6, 6)
    x, geht, links = hund_ort(f)
    if f < SITZT_T:
        z = list(LAEUFT)
        if geht and (f // 2) % 2:
            z[-1] = "..aa...aa...."
        if not geht and (f // 4) % 2:                   # wedelt gespannt
            z[1] = "." + z[1][1:]
        # er schaut dorthin, wo der Maulwurf gerade war
        blick = links
        if not geht:
            blick = any(t <= f < t + d and ORTE[n] < x for t, n, d in SCHAUT)
        mal(bild, x, 13 - (1 if geht and (f // 3) % 2 else 0), z, HF, links=blick)
        return
    # schwindelig setzt er sich auf den mittleren Hügel, und der Hügel wächst
    p = weich(f, HEBT, OBEN)
    for n in (0, 2):
        huegel(bild, ORTE[n])
    hoch = round(2 + 4 * p)
    if p > 0:
        for y, r in enumerate(MAUL):
            for k, c in enumerate(r):
                if y < hoch + 1 and c != ".":
                    if f > OBEN and (f // 12) % 2 and c == "k":
                        c = "b"
                    bild.setze(29 + k, 13 - hoch + y, MF[c])
    huegel(bild, 32, 1 if p > 0.4 else 2)
    if p > 0.4:
        for s in (-1, 1):
            bild.rechteck(32 + s * 5 - 1, 12, 3, 2, HUEGEL)
    kreist = SITZT_T <= f < HEBT + 4
    z = list(SITZT)
    if kreist or f > OBEN + 14 and (f // 12) % 2:
        z[2] = z[2].replace("k", "a")
    y = 12 - hoch
    wippt = (f // 6) % 2 if f > OBEN else 0
    mal(bild, 32.5, max(7, y - wippt), z, HF)
    if kreist:                                          # Sternchen kreisen um den Kopf
        for k in range(3):
            w = f * 0.4 + k * 2.1
            bild.setze(32 + 6 * math.cos(w), 3 + 1.4 * math.sin(w), (255, 230, 90))


bilder = gerafft(szene("kammer", [], [eff("ausruf", 18, 10, 17, 1), eff("ausruf", 76, 10, 14, 1), eff("frage", 128, 12, 17, 1), eff("ausruf", HEBT + 2, 12, 43, 1), eff("herz", OBEN + 10, 24, 44, 5)], ende=ENDE, hinten=hinten, extra=extra), 232)
