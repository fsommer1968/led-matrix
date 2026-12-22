"""Dem Stern auf dem Christbaum geht das Licht aus. Müde klettert er herunter, steckt sein Kabel in die Steckdose und lädt sich auf, bis der Balken voll ist, dann hüpft er strahlend an seinen Platz zurück."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "stern_laedt"
TITEL = "Der Stern lädt auf"
MODELL = "Opus 5.6"

WAND, LEISTE, BODEN, BODEN_D = (62, 40, 120), (110, 84, 175), (205, 150, 105), (160, 105, 75)
GRUEN, GRUEN_H, STAMM = (14, 125, 55), (45, 175, 80), (130, 75, 35)
STERN = ["....s....", "...sss...", "sssssssss", ".sssssss.", "..sssss..", ".sss.sss."]
AUGE, WEISS, KABEL, STECKER = (40, 24, 50), (255, 255, 255), (240, 240, 250), (255, 120, 60)
KUGELN = [((12, 7), (255, 60, 70)), ((15, 9), (70, 170, 255)), ((10, 10), (255, 210, 60)), ((13, 11), (255, 110, 210)), ((17, 12), (255, 60, 70)), ((8, 13), (70, 170, 255))]
MX = 13                                                 # Mitte des Baums
DOSE = 59
FLACKERT, AUS, RUNTER, BODEN_DA, STECKT, LAEDT, VOLL, ZURUECK, OBEN, ENDE = 18, 40, 54, 78, 108, 114, 176, 184, 212, 248


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, LEISTE)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        for k, h in enumerate((0, 1, 2, 1, 3, 4, 3, 5, 6, 5, 7)):   # der Baum, seine Spitze steckt hinter dem Stern
            b.rechteck(MX - h, 3 + k, 2 * h + 1, 1, GRUEN_H if k in (2, 5, 8) else GRUEN)
        b.rechteck(MX - 1, 14, 3, 1, STAMM)
        b.rechteck(DOSE - 3, 6, 7, 6, (235, 238, 250))  # die Steckdose
        b.rechteck(DOSE - 2, 7, 5, 4, (190, 196, 220))
        b.setze(DOSE - 1, 9, (40, 40, 70))
        b.setze(DOSE + 1, 9, (40, 40, 70))


def ladung(f):
    if f < FLACKERT:
        return 1.0
    if f < AUS:
        return 0.75 if (f // 4) % 2 else 0.35
    if f < LAEDT:
        return 0.0
    return min(1, (f - LAEDT) / (VOLL - LAEDT))


def ort(f):
    """Mitte und unterste Zeile des Sterns."""
    if f < RUNTER:
        return MX, 5
    if f < BODEN_DA:                                    # plumps, vom Baum herunter
        p = (f - RUNTER) / (BODEN_DA - RUNTER)
        return MX + 19 * p, 5 + 8 * p * p - 3 * abs(math.sin(p * 2 * math.pi)) * (1 - p)
    if f < STECKT:
        p = (f - BODEN_DA) / (STECKT - BODEN_DA)
        return 32 + 8 * p, 13
    if f < ZURUECK:
        return 40, 13
    if f < OBEN:                                        # in einem hohen Satz zurück
        p = (f - ZURUECK) / (OBEN - ZURUECK)
        return 40 + (MX - 40) * p, 13 - 8 * p - 5 * math.sin(math.pi * p) * (1 - p)
    return MX, 5


def lichter(bild, f):
    an = f < FLACKERT or f >= OBEN
    for n, ((x, y), c) in enumerate(KUGELN):
        hell = an and (f // 8 + n) % 3
        bild.setze(x, y, c if hell or an else tuple(v // 3 for v in c))


def extra(bild, f, leer):
    lichter(bild, f)
    x, y = ort(f)
    x, y = round(x), max(5, round(y))
    q = ladung(f)
    farbe = (255, 215, 40) if q >= 0.99 else (225, 175, 50) if q > 0.6 else (180, 130, 70) if q > 0.3 else (120, 120, 155)
    laeuft = BODEN_DA <= f < STECKT
    kipp = (f // 6) % 2 if laeuft else 0
    ox, oy = x - 4, y - 5
    if BODEN_DA - 4 <= f < ZURUECK:                     # das Kabel
        if f < STECKT:
            for k in range(7):
                bild.setze(x + 4 + k, 12 + (1 if k < 4 else 0), KABEL)
            bild.rechteck(x + 11, 11, 2, 2, STECKER)
        else:
            for k in range(x + 4, DOSE - 3):
                p = (k - x - 4) / (DOSE - 3 - x - 4)
                bild.setze(k, 11 + 2 * math.sin(math.pi * p) - 2 * p, KABEL)
            bild.rechteck(DOSE - 3, 8, 4, 2, STECKER)
            if LAEDT <= f < VOLL:                       # der Strom läuft durchs Kabel
                for m in range(3):
                    p = 1 - ((f - LAEDT) * 0.05 + m / 3) % 1
                    bild.setze(x + 4 + p * (DOSE - 7 - x), 11 + 2 * math.sin(math.pi * p) - 2 * p, (90, 230, 255))
    z = STERN
    if LAEDT <= f < VOLL:                               # er wird von unten nach oben wieder golden
        voll = round(6 * q)
        for dy, r in enumerate(z):
            bild.figur(ox, oy + dy, [r], {"s": (255, 215, 40) if dy >= 6 - voll else (120, 120, 155)})
    else:
        bild.figur(ox, oy - kipp, z, {"s": farbe})
    ay = oy + 2 - kipp
    muede = AUS <= f < LAEDT + 20
    for ax in (ox + 2, ox + 5):
        if muede or f % 60 in (3, 4):
            bild.rechteck(ax, ay + 1, 2, 1, AUGE)
        else:
            bild.rechteck(ax + (0 if ax == ox + 5 else 1), ay, 1, 2, AUGE)
    if not muede:
        bild.rechteck(ox + 4, ay + 2, 1, 1, (220, 60, 60))
    if STECKT <= f < ZURUECK + 6:                       # der Ladebalken
        bild.rechteck(24, 1, 18, 5, (235, 238, 250))
        bild.rechteck(42, 2, 1, 3, (235, 238, 250))
        bild.rechteck(25, 2, 16, 3, (30, 26, 70))
        n = 1 + int(q * 4)
        if f < LAEDT and (f // 3) % 2:
            n = 0
        c = (255, 60, 60) if n <= 1 else (255, 190, 40) if n <= 3 else (70, 225, 90)
        for k in range(min(5, n)):
            bild.rechteck(26 + 3 * k, 2, 2, 3, c)
    strahlt = f < FLACKERT or f >= VOLL
    if strahlt and (f // 7) % 2:
        for dx, dy in ((-6, 0), (6, 0), (-6, 4), (6, 4)):
            bild.setze(x + dx, y - 5 + dy, (255, 245, 170))


bilder = szene("kammer", [], [eff("frage", AUS + 2, 12, 22, 0), eff("herz", OBEN + 8, 26, 28, 5)], ende=ENDE, hinten=hinten, extra=extra)
