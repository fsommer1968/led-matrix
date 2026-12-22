"""Die Maus mit der Augenklappe folgt einer gestrichelten Linie im Schnee bis zu einem roten Kreuz und gräbt eine schwere Truhe aus. Der Deckel springt auf, und statt Gold fliegt ein ganzes Feuerwerk heraus, und ganz unten liegt noch ein Stück Käse."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen, zittern
from _form import mal
from _pfad import pfad
from _stell import bluete, platzer, zu

NAME = "schatzkiste"
TITEL = "Die Schatzkiste"
MODELL = "Opus 5.6"

HIMMEL, KANTE, SCHNEE = (16, 24, 92), (238, 243, 255), (176, 192, 234)
MAUS = ["aa...aa", "aarrraa", ".rrrrr.", ".bkbKK.", ".bbabb.", "a.bbb..", ".ab.b.."]      # von vorn, mit Kopftuch und Augenklappe
MC = {"a": (255, 100, 150), "b": (146, 138, 196), "k": (20, 16, 40), "K": (20, 16, 40), "r": (235, 45, 60)}
KAES = ["....yyy", "..yyyoy", "yyyyyyy", "yoyyyyy", "yyyyoyy"]
HOLZ, HOLZ_D, GOLD = (205, 120, 55), (130, 70, 34), (255, 210, 70)
WEG = [(0, 4, 13), (24, 12, 11), (48, 20, 14), (72, 29, 11), (88, 35, 13)]
KX, KY = 44, 12                                         # das Kreuz
ANKUNFT, GRAEBT, HEBT, DA, AUF, KAESE, ENDE = 88, 98, 124, 142, 154, 218, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 9, HIMMEL)
        b.rechteck(0, 9, 64, 1, KANTE)
        b.rechteck(0, 10, 64, 6, SCHNEE)
        for x, y in ((6, 3), (27, 1), (50, 4)):
            b.setze(x, y, (170, 180, 230))
    if f >= AUF:
        for n, (x, y, c) in enumerate(((14, 4, (255, 90, 130)), (56, 4, (255, 215, 70)), (30, 3, (110, 230, 255)), (8, 5, (140, 250, 130)), (50, 3, (220, 140, 255)), (20, 4, (255, 160, 60)))):
            t = AUF + 4 + 9 * n
            u = f - t
            if 0 <= u < 10:
                p = u / 10
                sx, sy = KX + (x - KX) * p, 7 + (y - 7) * p - 2 * math.sin(math.pi * p)
                bild.setze(sx, max(0, sy), (255, 255, 255))
                bild.setze(sx - (x - KX) * 0.06, max(0, sy) + 1, (255, 200, 60))
            bluete(bild, f, t + 10, x, y, c, HIMMEL, 4)
    bild.rechteck(0, 9, 64, 1, KANTE)                   # Funken fallen nicht auf den Schnee
    bild.rechteck(0, 10, 64, 6, SCHNEE)
    # die gestrichelte Linie, hinter der Maus schon weggelaufen
    if f < DA + 10:
        for k in range(0, 46):
            t = k * 2
            if t > 80 or (k // 2) % 2:
                continue
            x, y = pfad(t, WEG)
            if t > f:
                bild.rechteck(round(x) + 1, round(y) + 1, 2, 1, (225, 40, 60))
    if f < HEBT:                                        # das Kreuz
        for k in range(-2, 3):
            bild.setze(KX + k, KY + 1 + k * 0.8, (225, 30, 50))
            bild.setze(KX + k, KY + 1 - k * 0.8, (225, 30, 50))
            bild.setze(KX + k + 1, KY + 1 + k * 0.8, (225, 30, 50))
            bild.setze(KX + k + 1, KY + 1 - k * 0.8, (225, 30, 50))


def truhe(bild, y, f, deckel=0.0, zeilen=8):
    """Truhe, 13 breit; y = unterste Zeile, deckel 1 = ganz offen."""
    zittert = zittern(f) if DA + 2 <= f < AUF else 0
    x = KX - 6 + zittert
    teile = []
    if deckel < 0.3:                                    # geschlossen: gewölbter Deckel
        teile += [(1, 0, 11, 1, HOLZ), (0, 1, 13, 2, HOLZ), (0, 3, 13, 1, GOLD)]
    else:                                               # der Deckel steht hinten hoch
        teile += [(1, -2, 11, 1, HOLZ), (0, -1, 13, 2, HOLZ_D), (0, 1, 13, 1, GOLD), (1, 2, 11, 2, (60, 24, 40))]
    teile += [(0, 4, 13, 4, HOLZ), (0, 7, 13, 1, HOLZ_D), (2, 4, 1, 4, HOLZ_D), (10, 4, 1, 4, HOLZ_D), (5, 3 if deckel < 0.3 else 4, 3, 2, GOLD)]
    oben = round(y) - 7
    for dx, dy, b, h, c in teile:
        for r in range(h):
            if oben + dy + r <= 14:
                bild.rechteck(x + dx, oben + dy + r, b, 1, c)
    if deckel < 0.3:
        for dx in (2, 10):
            for r in (0, 1, 2):
                if oben + r <= 14:
                    bild.setze(x + dx, oben + r, HOLZ_D)


def extra(bild, f, leer):
    # die Truhe hebt sich aus dem Schnee
    if f >= HEBT:
        p = weich(f, HEBT, DA)
        offen = 1.0 if f >= AUF else 0.0
        truhe(bild, 21 - 7 * p, f, offen)
        if f >= AUF and f < KAESE - 10:                 # drinnen leuchtet es
            for k in range(5):
                if (f // 3 + k) % 3 == 0:
                    bild.rechteck(KX - 4 + 2 * k, 8 + (f + k) % 2, 1, 1, ((255, 240, 150), (255, 140, 180), (150, 230, 255))[k % 3])
        bild.rechteck(KX - 7, 15, 15, 1, SCHNEE)
        if p < 1:
            bild.rechteck(KX - 7, 14, 15, 1, KANTE)
        if f >= KAESE:                                  # ganz unten lag noch ein Käse – der ist für sie
            kx, ky = bogen((f - KAESE) / 16, KX, 9, 33, 13, 3)
            mal(bild, kx, max(5, ky), KAES, {"y": (255, 224, 80), "o": (220, 140, 30)})
    # die Maus mit Kopftuch und Augenklappe
    x, y = pfad(f, WEG)
    if f < ANKUNFT:
        y -= (f // 4) % 2
    elif GRAEBT <= f < HEBT + 8:                        # sie gräbt, dass der Schnee fliegt
        x, y = 37 + (f // 3) % 2, 13
        for k in range(5):
            q = ((f + 5 * k) % 15) / 15
            sx, sy = bogen(q, 40, 12, 28 - 3 * k, 13, 4 + k)
            bild.setze(sx, sy, (255, 255, 255))
    elif f >= HEBT + 8:
        x, y = 35 - 10 * weich(f, AUF - 2, AUF + 8), 13
        if f > AUF + 12:
            y -= huepft(f, 2)
        if AUF <= f < AUF + 8:
            y -= 2
    z = list(MAUS)
    if (f // 4) % 2 and (f < ANKUNFT or GRAEBT <= f < HEBT + 8):
        z[6] = ".a.b.b."
    if zu(f, 50, 20) or f > AUF + 12 and (f // 10) % 2:
        z[3] = z[3].replace("k", "b")
    mal(bild, x, y, z, MC)
    platzer(bild, f, AUF, KX, 5, GOLD, 9, 12)


bilder = szene("kammer", [], [eff("ausruf", ANKUNFT - 4, 14, 43, 2), eff("herz", KAESE + 14, 20, 32, 4)], ende=ENDE, hinten=hinten, extra=extra)
