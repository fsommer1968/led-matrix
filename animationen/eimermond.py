"""Der Hase sieht den Mond im Wassereimer und will ihn herausholen, doch er greift hinein, und der Mond zerfließt in lauter Wellen. In der kalten Nacht gefriert das Wasser, da hebt er eine leuchtende runde Scheibe heraus und trägt seinen Mond nach Hause."""
import math

from basis import mischen
from szene import schnarchen, szene
from _buehne import huepft, scheibe, weich
from _form import mal, oval
from _raffen import gerafft
from _stell import zu

NAME = "eimermond"
TITEL = "Der Mond im Eimer"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (20, 28, 98), (226, 234, 252), (130, 148, 208)
MOND, MOND_H = (255, 226, 110), (255, 246, 190)
WASSER, WASSER_H, EIS, EIS_H = (30, 110, 220), (120, 200, 255), (170, 224, 255), (235, 250, 255)
HOLZ, HOLZ_H, REIFEN = (205, 125, 65), (235, 165, 95), (110, 116, 168)
HASE = [".w..w.", ".p..p.", ".wwww.", ".kwwk.", ".wppw.", "wwwwww", ".wwww.", ".w..w."]
ARME = ["......", "w.ww.w", "w.pp.w", "wwwwww", ".kwwk.", ".wppw.", ".wwww.", ".wwww.", ".w..w."]
SCHLAEFT = ["......", "......", "......", ".w..w.", ".pwwp.", ".kwwk.", "wwppww", "wwwwww"]
HF = {"w": (250, 250, 255), "p": (255, 150, 180), "k": (24, 16, 44)}
EX = 38                                                 # Mitte des Eimers
G1, G2, TRAUR, SCHLAF, FRIERT, FEST, WACHT, HEBT, TRAEGT, ZUHAUSE, ENDE = 44, 72, 98, 112, 122, 146, 162, 174, 190, 222, 254


def eis(f):
    return weich(f, FRIERT, FEST)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        scheibe(b, 55, 4, 3.3, MOND)                    # der echte Mond
        b.setze(54, 3, MOND_H)
        b.setze(56, 5, (240, 200, 90))
        oval(b, 5, 13, 8, 6, (112, 130, 200))                    # der Hasenbau: ein Schneehügel mit runder Tür
        b.rechteck(0, 14, 14, 1, SCHNEE)
        b.rechteck(2, 7, 7, 1, SCHNEE)
    hell = f >= ZUHAUSE
    scheibe(bild, 5, 11, 2.3, (176, 96, 50) if hell else (24, 26, 74))
    scheibe(leer, 5, 11, 2.3, (24, 26, 74))
    for b, h in ((bild, hell), (leer, False)):
        b.rechteck(3, 13, 5, 1, (176, 96, 50) if h else (24, 26, 74))


def eimer(bild, f):
    """Eimer schräg von oben: Man sieht hinein aufs Wasser."""
    for k in range(6):
        h = (7, 7, 6, 6, 5, 5)[k]
        bild.rechteck(EX - h, 8 + k, 2 * h + 1, 1, REIFEN if k in (2, 5) else HOLZ)
        if k not in (2, 5):
            for x in (-4, 0, 4):
                bild.setze(EX + x, 8 + k, HOLZ_H)
    oval(bild, EX, 6, 7, 3, HOLZ_H)
    e = eis(f)
    leer_ = f >= HEBT
    oval(bild, EX, 6, 6, 2.1, mischen(WASSER, EIS, e) if not leer_ else (90, 50, 40))
    if leer_:
        return
    # das Spiegelbild: ruhig, in Wellen zerflossen oder festgefroren
    wellen = max((max(0, 1 - (f - t) / 22) for t in (G1, G2) if f >= t), default=0)
    if wellen > 0.15:
        for y in range(4, 9):
            v = 2.4 * wellen * math.sin(f * 0.6 + y * 1.9)
            for x in range(-2, 3):
                if (x + y + f // 4) % 2:
                    px = EX + x * (1 + wellen) + v
                    if abs(px - EX) < 5 and abs(y - 6) < 2.5:
                        bild.setze(px, y, MOND)
        for s in (-1, 1):
            bild.rechteck(EX + s * round(3 + (f % 12) / 4) - 1, 5 + (f // 6) % 3, 2, 1, WASSER_H)
    else:
        oval(bild, EX, 6, 2.6, 2, MOND)
        bild.setze(EX - 1, 5, MOND_H)
        if e == 1 and (f // 8) % 3 == 0:                # das Eis glitzert
            bild.setze(EX + 4, 6, (255, 255, 255))
            bild.setze(EX - 5, 5, (255, 255, 255))


def hase(bild, x, y, f, muster=HASE, zu_=False):
    z = list(muster)
    if zu_ or zu(f, 50, 20):
        z = [q.replace("k", "w") if "k" in q else q for q in z]
    mal(bild, x, y, z, HF)


def extra(bild, f, leer):
    eimer(bild, f)
    x, y, z, zu_ = 27, 13, HASE, False
    if f < 26:                                          # kommt aus dem Bau gehoppelt
        x = 9 + 18 * weich(f, 4, 26)
        y = 13 - (huepft(f, 3, 7) if f > 4 else 0)
    if f < G1 and f >= 30:
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):   # er ist verliebt in den Mond
            bild.setze(26 + dx, 2 - (f - 30) // 7 + dy, (255, 60, 110))
    for t in (G1, G2):
        if t - 8 <= f < t + 10:                         # er beugt sich vor und greift hinein
            x = 27 + 3 * math.sin(math.pi * (f - t + 8) / 18)
            bild.rechteck(round(x) + 2, 8, 4, 1, HF["w"])
            if f >= t:
                for k in range(-2, 3):                  # es spritzt
                    u = f - t
                    bild.setze(EX - 3 + k * (1 + u * 0.25), 5 - 4 * math.sin(math.pi * min(1, u / 9)) + abs(k), WASSER_H)
    if TRAUR <= f < WACHT:
        z, zu_ = SCHLAEFT, f >= SCHLAF
        if f < SCHLAF:
            bild.setze(29, 11 + (f % 9) // 3, (130, 210, 255))
    if FRIERT - 6 <= f < FEST + 6:                      # klirrende Kälte: Eiskristalle fallen
        for k in range(4):
            u = (f + 7 * k) % 30
            bild.setze((k * 17 + 6) % 60, u // 2, (190, 225, 255))
    if WACHT <= f < HEBT:
        x, z = 27 + 2 * weich(f, WACHT + 4, HEBT), HASE
    traegt = f >= HEBT
    if traegt and f < ZUHAUSE:
        z = ARME
        x = 29 - 1 * weich(f, HEBT, HEBT + 6)
        if f >= TRAEGT:
            x = 28 - 22 * min(1, (f - TRAEGT) / (ZUHAUSE - TRAEGT))
            y = 13 - huepft(f, 1, 7)
        p = weich(f, HEBT, HEBT + 10)                   # die leuchtende Scheibe wandert über seinen Kopf
        sx, sy = EX + (x - EX) * p, 6 - 2 * p
        scheibe(bild, sx, max(3, sy - 1), 3.0, EIS_H)
        scheibe(bild, sx, max(3, sy - 1), 2.1, MOND)
        bild.setze(round(sx) - 1, max(3, round(sy) - 1) - 1, MOND_H)
        if (f // 5) % 2:
            for s in (-1, 1):
                bild.setze(sx + 5 * s, max(3, sy - 1), MOND_H)
    if f < ZUHAUSE:
        hase(bild, x, y, f, z, zu_)
    else:                                               # der Eismond leuchtet als Lampe auf dem Hügel, der Hase schläft in der Tür
        scheibe(bild, 5, 4, 3.0, EIS_H)
        scheibe(bild, 5, 4, 2.1, MOND)
        bild.setze(4, 3, MOND_H)
        if (f // 7) % 2:
            for dx, dy in ((-5, 0), (5, 0), (-4, -3), (4, -3)):
                bild.setze(5 + dx, 4 + dy, MOND_H)
        h = [".w.w.", ".www.", "wkwkw", ".wpw."]
        if (f // 12) % 2 or f > ZUHAUSE + 12:
            h[2] = "wwwww"
        mal(bild, 5.5, 13, h, HF)
        if f > ZUHAUSE + 6:
            schnarchen(bild, f, 14, 7, (200, 210, 255))
    if SCHLAF + 4 <= f < WACHT - 4:
        schnarchen(bild, f, 21, 5, (200, 210, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
