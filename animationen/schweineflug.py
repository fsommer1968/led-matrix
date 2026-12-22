"""Das Glücksschwein schaut den Vögeln nach und möchte auch fliegen, es bindet sich zwei große Kleeblätter als Flügel um, springt vom Schneehügel und plumpst auf den Bauch, noch einmal und wieder. Da fangen um Mitternacht die Kleeblätter an zu leuchten und zu schlagen, und es fliegt wirklich mitten durch das Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import wurf
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "schweineflug"
TITEL = "Wenn Schweine fliegen"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (20, 26, 96), (225, 232, 250), (120, 136, 192)
SCHWEIN = ["........d..d.", "p..pppppppppp", ".pppppppppkpp", "p.pppppppppnn", "..pppppppppnn", "..pppppppppp.", "..pp.pp.pp...", "..dd.dd.dd..."]
PF = {"p": (255, 150, 180), "d": (226, 96, 140), "k": (30, 16, 44), "n": (255, 100, 140)}
BAUCH = ["........d..d.", "p..pppppppppp", ".pppppppppkpp", "p.pppppppppnn", "..pppppppppnn", "ddppppppppppd"]
KLEE, KLEE_D, KLEE_H = (70, 220, 100), (30, 150, 70), (190, 255, 150)
HX = 9                                                  # Gipfel des Hügels
SCHAUT, HOLT, OBEN1, SPRUNG1, BAUCH1, OBEN2, SPRUNG2, BAUCH2, GLUEHT, HEBT, ENDE = 34, 54, 74, 80, 94, 122, 128, 142, 158, 170, 254


def huegel(x):
    """Oberste Schneezeile in Spalte x."""
    return round(14 - 3.6 * max(0, 1 - max(0, abs(x - 7) - 5) / 9) ** 1.2) if x < 24 else 14


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x in range(24):
            y = huegel(x)
            b.rechteck(x, y, 1, 15 - y, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x, y in ((30, 3), (61, 2)):
            b.setze(x, y, (180, 190, 240))
    for n in range(7):
        t = GLUEHT + 4 + 13 * n
        strahlen(bild, f, t, (52, 14, 36, 57, 24, 44, 10)[n], (4, 5, 8, 8, 4, 4, 5)[n], ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (255, 205, 60), (225, 120, 255))[n % 4]), 5, NACHT, 26)


def kleeblatt(b, x, y, hell=False, klein=0):
    """Vierblättriges Kleeblatt, 7 breit und 5 hoch (klein = Zeilen weniger, beim Flügelschlag)."""
    c = KLEE_H if hell else KLEE
    z = [".cc.cc.", "cccdccc", "..ddd..", "cccdccc", ".cc.cc."]
    if klein:
        z = [".cc.cc.", "cccdccc", ".cc.cc."]
    mal(b, x + 0.5, y, z, {"c": c, "d": KLEE if hell else KLEE_D})


def schwein(b, x, y, f, links=False, geht=False, bauch=False, fluegel=0, hell=False, froh=False):
    """Schwein, 13 breit und 8 hoch; fluegel: 0 = keine, 1 = oben, 2 = unten."""
    z = list(BAUCH if bauch else SCHWEIN)
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "p")
    if geht and (f // 4) % 2:
        z[-2], z[-1] = "...pp.pp.pp..", "...dd.dd.dd.."
    mal(b, x, y, z, PF, links)
    s = -1 if links else 1
    if fluegel == 1:
        kleeblatt(b, round(x) - 2 * s, round(y) - 7 + (2 if bauch else 0), hell, klein=0 if y > 11 else 2)
    elif fluegel == 2:
        kleeblatt(b, round(x) - 2 * s, round(y) - 3 + (1 if bauch else 0), hell, klein=2)


def extra(bild, f, leer):
    # drei Vögel ziehen vorbei
    if f < HOLT:
        for k in range(3):
            x = round(70 - 1.5 * f + 7 * k)
            y = 2 + (2 if k == 1 else 0)
            s = (f // 4 + k) % 2
            for d in (-2, -1, 1, 2):
                bild.setze(x + d, y - (1 if s and abs(d) == 2 else 0) + (1 if not s and abs(d) == 2 else 0), (240, 244, 255))
            bild.setze(x, y + 1, (240, 244, 255))
    # der Klee wächst rechts im Schnee
    if f < HOLT - 4:
        kleeblatt(bild, 56, 11)
        bild.rechteck(56, 12, 1, 2, KLEE_D)
    hat = 1 if f >= HOLT - 4 else 0
    if f < SCHAUT:
        schwein(bild, 38, 13 - (huepft(f, 1, 8) if 14 < f < SCHAUT - 6 else 0), f)
    elif f < HOLT:
        schwein(bild, 38 + 10 * weich(f, SCHAUT, HOLT - 5), 13, f, geht=True, fluegel=hat)
    elif f < OBEN1:                                     # hinauf auf den Hügel
        x = 48 - (48 - HX) * weich(f, HOLT, OBEN1 - 2)
        schwein(bild, x, huegel(x) - 1, f, links=True, geht=True, fluegel=1)
    elif f < SPRUNG1:
        schwein(bild, HX, huegel(HX) - 1, f, fluegel=1 + (f // 3) % 2)
    elif f < BAUCH1:
        x, y = wurf((f - SPRUNG1) / (BAUCH1 - SPRUNG1), HX, 9, 30, 13, 2)
        schwein(bild, x, max(8, y), f, fluegel=1 + (f // 2) % 2)
    elif f < BAUCH1 + 12:
        schwein(bild, 30, 13, f, bauch=True, fluegel=2)
    elif f < OBEN2:
        x = 30 - (30 - HX) * weich(f, BAUCH1 + 12, OBEN2 - 3)
        schwein(bild, x, huegel(x) - 1, f, links=f < OBEN2 - 3, geht=True, fluegel=1)
    elif f < SPRUNG2:
        schwein(bild, HX, huegel(HX) - 1, f, fluegel=1 + (f // 2) % 2)
    elif f < BAUCH2:
        x, y = wurf((f - SPRUNG2) / (BAUCH2 - SPRUNG2), HX, 9, 34, 13, 2)
        schwein(bild, x, max(8, y), f, fluegel=1 + (f // 2) % 2)
    elif f < HEBT:
        hell = f >= GLUEHT and (f // 4) % 2 == 0
        schwein(bild, 34, 13, f, bauch=True, fluegel=1 if hell else 2, hell=hell)
        if BAUCH2 + 4 <= f < GLUEHT:                    # eine Träne
            bild.setze(41, 11 + (f // 4) % 3, (140, 215, 255))
        if f >= GLUEHT:
            ausruf(bild, 45, 5)
    else:                                               # es fliegt!
        u = f - HEBT
        w = u * 0.075
        x = 34 + 6 * weich(f, HEBT, HEBT + 20) + 15 * math.sin(w)
        y = 13 - 3 * weich(f, HEBT, HEBT + 14) + 1.2 * math.sin(u * 0.15) * weich(f, HEBT + 8, HEBT + 20)
        schwein(bild, x, y, f, links=math.cos(w) < 0, fluegel=1 + (f // 3) % 2, hell=True, froh=True)
        for k in range(3):                              # grüner Glitzer hinterher
            q = u - 4 * k - 4
            if q > 0:
                gx = 40 + 15 * math.sin(q * 0.075) - (8 if math.cos(q * 0.075) > 0 else -8)
                bild.setze(gx, y - 2 + (k * 2 + f // 3) % 5, KLEE_H)
        if u > 14:
            herz(bild, 32 if abs(x - 32) > 12 else 5, 1 + (f // 10) % 2)
    for t, x in ((BAUCH1, 30), (BAUCH2, 34)):           # Schnee stiebt auf
        u = f - t
        if 0 <= u < 10:
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(x + s * (7 + u * 0.6 + k), 12 - u * 0.8 + 0.1 * u * u - k, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
