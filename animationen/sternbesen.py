"""Der Stall ist bis zum Dach zugeschneit, und das Schaf findet ihn nicht. Da kommt der große Stern herunter und fegt mit seinem langen goldenen Schweif den Schnee beiseite, und dahinter liegt das Kind in der warm leuchtenden Krippe."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import stern
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "sternbesen"
TITEL = "Der Sternbesen"
MODELL = "Opus 5.6"

HIMMEL = (12, 18, 74)
SCHNEE, BODEN_D = (240, 244, 255), (130, 146, 204)
HOLZ, HOLZ_D, LICHT, LICHT_H = (176, 100, 48), (112, 58, 28), (150, 72, 30), (255, 176, 70)
GOLD, GOLD_H, GOLD_D = (255, 205, 60), (255, 245, 170), (220, 140, 30)
MX = 43                                                 # Mitte des Stalls
KOMMT, FEGT, ZURUECK, FERTIG, OBEN, ENDE = 52, 76, 112, 152, 172, 250
SCHAF = [".wwww....", "wwwwwwff.", "wwwwwfkff", "wwwwwwff.", ".wwwww...", ".d..d...."]
SF = {"w": (250, 250, 255), "f": (120, 100, 140), "k": (15, 10, 25), "d": (110, 90, 130)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        for x, y in ((5, 3), (14, 1), (60, 2), (22, 5)):
            b.setze(x, y, (150, 160, 215))


def stall(bild, f):
    """Dach, Pfosten, warmes Licht und die Krippe mit dem Kind."""
    for k in range(4):                                  # Dach
        bild.rechteck(MX - 5 - 4 * k, 5 + k, 11 + 8 * k, 1, HOLZ)
    bild.rechteck(MX - 13, 9, 27, 5, LICHT)
    r = 9 + (f // 14) % 2
    for y in range(9, 14):                              # Lichtschein um die Krippe
        b = round(math.sqrt(max(0, 1 - ((y - 11) / 3.4) ** 2)) * r)
        bild.rechteck(MX - b, y, 2 * b + 1, 1, LICHT_H)
    for x in (MX - 14, MX + 13):
        bild.rechteck(x, 9, 2, 5, HOLZ_D)
    # Krippe
    bild.rechteck(MX - 4, 11, 9, 2, HOLZ_D)
    bild.setze(MX - 4, 13, HOLZ_D)
    bild.setze(MX + 4, 13, HOLZ_D)
    bild.rechteck(MX - 4, 10, 9, 1, (255, 235, 120))
    bild.rechteck(MX - 3, 8, 3, 3, (250, 210, 175))     # Kopf
    auge = (150, 90, 90) if zu(f, 50) else (40, 24, 50)
    bild.setze(MX - 3, 9, auge)
    bild.setze(MX - 1, 9, auge)
    bild.rechteck(MX, 9, 4, 2, (90, 170, 255))          # Decke


def huegel(x):
    """Höhe des Schneebergs über dem Boden in Spalte x."""
    d = abs(x - MX) / 21
    return 0 if d >= 1 else 10.6 * (1 - d ** 2.6) + 0.5 * math.sin(x * 0.9)


def besen(f):
    """Ort des Sterns und Neigung des Schweifs."""
    if f < FEGT:
        p = weich(f, KOMMT, FEGT)
        return -6 + 24 * p, 1 + 2 * p, -0.9 + 0.9 * p
    if f < ZURUECK:                                     # erster Strich nach rechts
        p = (f - FEGT) / (ZURUECK - FEGT)
        return 18 + 44 * p, 3, 0.75 * math.sin(p * math.pi * 5)
    if f < FERTIG:                                      # zweiter Strich zurück nach links
        p = (f - ZURUECK) / (FERTIG - ZURUECK)
        return 62 - 42 * p, 3, 0.75 * math.sin(p * math.pi * 5)
    p = weich(f, FERTIG, OBEN)
    return 20 + (MX - 20) * p, 3 - p, 0


def schnee(bild, f):
    """Der erste Strich nimmt die obere Hälfte mit, der zweite den Rest."""
    sx = besen(f)[0]
    for x in range(MX - 21, MX + 22):
        h = huegel(x)
        if FEGT <= f < ZURUECK and x < sx or f >= ZURUECK:
            h *= 0.64
        if f >= FERTIG or ZURUECK <= f < FERTIG and x > sx:
            h = 0
        h = round(h)
        if h > 0:
            bild.rechteck(x, 14 - h, 1, h, SCHNEE)


def extra(bild, f, leer):
    if f >= FEGT:
        stall(bild, f)
        if f < ZURUECK:                                 # rechts vom Besen ist noch alles verschneit
            for x in range(round(besen(f)[0]), 64):
                for y in range(14):
                    bild.px[y][x] = leer.px[y][x]
    schnee(bild, f)
    # das Schaf sucht
    if f < KOMMT + 6:
        w = ((0, -6, False), (20, 12, False), (32, 12, True), (46, 12, False), (999, 12, False))
        x, links = -6, False
        for (t0, a, l), (t1, b, _) in zip(w, w[1:]):
            if t0 <= f < t1:
                x, links = a + (b - a) * (f - t0) / (t1 - t0), l
        y = 13 - ((f // 4) % 2 if f < 20 else 0)
    elif f < OBEN + 6:
        x, links, y = 12 - 4 * weich(f, KOMMT + 6, FEGT), False, 13
    else:
        p = weich(f, OBEN + 6, OBEN + 34)
        x, links = 8 + 25 * p, False
        y = 13 - ((f // 4) % 2 if p < 1 else huepft(f, 1, 10))
    z = list(SCHAF)
    if zu(f, 47):
        z[2] = z[2].replace("k", "d")
    mal(bild, x, y, z, SF, links)
    # der Stern mit seinem Schweif
    if f >= KOMMT:
        x, y, n = besen(f)
        lang = 10 if f < FERTIG else 10 - 10 * weich(f, FERTIG, OBEN)
        for k in range(1, round(lang) + 1):             # der Schweif wird nach unten breiter wie ein Besen
            br = 0.8 + 0.32 * k
            mx = x + n * k * 0.55
            for q in range(-3, 4):
                w = q / 3
                if abs(w * br) <= br:
                    farbe = (GOLD, GOLD_H, GOLD_D)[q % 3]
                    if y + 1 + k < 14.5:
                        bild.setze(mx + w * br, y + 1 + k, farbe)
        bild.setze(x, max(2, y) + 1, GOLD)
        stern(bild, x, max(2, y), kern=(255, 255, 255))
        if FEGT <= f < FERTIG:                          # der Schnee stiebt davon
            s = 1 if f < ZURUECK else -1
            for k in range(7):
                g = ((f * 1.3 + 4 * k) % 14) / 14
                bild.rechteck(round(x + s * (4 + 11 * g)), round(13 - (3 + k % 4) * 4 * g * (1 - g) - k % 3), 2 if k % 2 else 1, 1, SCHNEE)
    if f >= OBEN:                                       # Strahlen über dem Dach
        for k in range(8):
            w = k * math.pi / 4
            if (f // 10 + k) % 2 and 2 + 4 * math.sin(w) >= 0:
                bild.setze(MX + 4.5 * math.cos(w), 2 + 4 * math.sin(w), GOLD_H)


bilder = gerafft(szene("kammer", [], [eff("frage", 22, 26, 10, 2), eff("ausruf", KOMMT + 8, 12, 24, 2), eff("herz", OBEN + 40, 26, 33, 2)], ende=ENDE, hinten=hinten, extra=extra), 241)
