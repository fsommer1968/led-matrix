"""Ein müder Stern plumpst in der Silvesternacht ins Meer und legt sich auf den Grund schlafen. Da klettert der orange Seestern an der Ankerkette hinauf, springt an den Himmel und leuchtet bis zum Morgen an seiner Stelle."""
import math

from basis import mischen
from szene import eff, schnarchen, szene
from _buehne import weich
from _stell import bluete, zu

NAME = "sterntausch"
TITEL = "Der Sterntausch"
MODELL = "Opus 5.6"

HIMMEL, WASSER, TIEF, SCHAUM, SAND, SAND_D = (12, 18, 78), (10, 92, 160), (8, 66, 130), (130, 210, 250), (225, 180, 100), (170, 125, 60)
GELB, ORANGE, AUGE = (255, 225, 60), (255, 120, 40), (30, 16, 30)
BOOT, BOOT_H, MAST, KETTE = (220, 50, 50), (255, 255, 255), (190, 120, 60), (170, 180, 200)
STERN = ["...g...", "..ggg..", "ggggggg", ".ggggg.", ".ggggg.", ".gg.gg.", "gg...gg"]
SPITZE, PLATZ, KX = 7, (50, 6), 30                      # Wasserlinie, Platz am Himmel (Mitte, unten), Kette
MUEDE, FAELLT, PLATSCH, LIEGT, SCHAUT, GEHT, KETTE_AN, OBEN, SPRUNG, DA, ENDE = 14, 44, 56, 74, 82, 96, 114, 142, 150, 164, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, SPITZE, HIMMEL)
        b.rechteck(0, SPITZE + 1, 64, 3, WASSER)
        b.rechteck(0, SPITZE + 4, 64, 3, TIEF)
        b.rechteck(0, SPITZE, 64, 1, SCHAUM)
        b.rechteck(0, 14, 64, 1, SAND)
        b.rechteck(0, 15, 64, 1, SAND_D)


def boot(bild, f):
    w = round(0.6 * math.sin(f * 0.1))
    bild.rechteck(KX, 0, 1, 5 + w, MAST)
    bild.rechteck(KX + 1, 0, 4, 2, (255, 255, 255))
    bild.rechteck(KX + 1, 2, 3, 1, (255, 255, 255))
    bild.rechteck(KX - 9, 4 + w, 16, 1, BOOT_H)
    bild.rechteck(KX - 8, 5 + w, 14, 2, BOOT)
    bild.rechteck(KX - 6, 7 + w, 10, 1, BOOT)
    for y in range(8, 14):                              # die Ankerkette
        bild.setze(KX - 3 + y % 2, y, KETTE)
    bild.rechteck(KX - 5, 13, 6, 1, KETTE)


def stern(bild, x, y, farbe, augen="auf", laecheln=True, kipp=0):
    """Ein Stern mit Gesicht, x = Mitte, y = unterste Zeile."""
    x, y = round(x), round(y)
    z = STERN
    if kipp:
        z = [r[1:] + "." if kipp < 0 and k < 3 else "." + r[:-1] if kipp > 0 and k < 3 else r for k, r in enumerate(STERN)]
    bild.figur(x - 3, y - 6, z, {"g": farbe})
    dx = kipp
    if augen == "auf":
        bild.setze(x - 1, y - 4, AUGE)
        bild.setze(x + 1, y - 4, AUGE)
    else:
        bild.rechteck(x - 2, y - 4, 2, 1, AUGE)
        bild.rechteck(x + 1, y - 4, 2, 1, AUGE)
    if laecheln:
        bild.setze(x, y - 3, (200, 40, 50))


def muder_stern(bild, f):
    x, y = PLATZ
    if f < FAELLT:                                      # er gähnt und nickt immer tiefer
        nickt = MUEDE <= f
        y += (f - MUEDE) // 10 % 2 if nickt else 0
        stern(bild, x, y, GELB if f < MUEDE + 12 else mischen(GELB, (150, 120, 60), 0.35), "zu" if nickt and (f - MUEDE) % 14 > 4 or f > FAELLT - 10 else "auf", True, 1 if nickt and (f // 10) % 2 else 0)
        if MUEDE + 4 <= f < MUEDE + 14:
            bild.rechteck(x - 1, y - 3, 3, 2, (170, 40, 50))
    elif f < PLATSCH:
        p = (f - FAELLT) / (PLATSCH - FAELLT)
        stern(bild, x, 6 + 5 * p * p, mischen(GELB, (150, 120, 60), 0.35), "zu", False)
    else:
        p = weich(f, PLATSCH, LIEGT)
        stern(bild, x + 2 * math.sin(p * 9) * (1 - p), 11 + 3 * p, mischen(GELB, (150, 120, 60), 0.35), "zu", True)
        if f >= LIEGT:
            schnarchen(bild, f, x + 5, 9, (200, 230, 255))
        elif (f // 3) % 2:
            for k in range(3):                          # Blasen
                bild.setze(x - 3 + 3 * k, 9 - (f + k) % 3, SCHAUM)
    if PLATSCH - 4 <= f < PLATSCH + 6:                  # platsch
        u = f - PLATSCH + 4
        for s in (-1, 1):
            for k in range(3):
                bild.rechteck(x + s * (3 + k + u // 2), SPITZE - 1 - round(4 * math.sin(math.pi * min(1, u / 9)) * (1 - 0.3 * k)), 1, 2, SCHAUM)


def seestern(bild, f):
    farbe = ORANGE
    augen = "zu" if zu(f, 50) else "auf"
    kipp = 0
    if f < GEHT:
        x, y = 9, 14
        if f >= SCHAUT:
            y -= (f // 5) % 2
    elif f < KETTE_AN:
        x, y = 9 + (KX - 3 - 9) * (f - GEHT) / (KETTE_AN - GEHT), 14 - (f // 3) % 2
        kipp = 1 if (f // 3) % 2 else 0
    elif f < OBEN:                                      # Arm über Arm hinauf
        x, y = KX - 3 + (3 * weich(f, OBEN - 12, OBEN)), 14 - 8 * (f - KETTE_AN) / (OBEN - KETTE_AN)
        kipp = 1 if (f // 4) % 2 else -1
    elif f < SPRUNG:
        x, y = KX, 6 + (1 if f > SPRUNG - 4 else 0)
    elif f < DA:
        p = (f - SPRUNG) / (DA - SPRUNG)
        x, y = KX + (PLATZ[0] - KX) * p, 6 - 3 * p * (1 - p)
    else:                                               # und nun leuchtet er
        x, y = PLATZ
        farbe = mischen(ORANGE, (255, 215, 70), (0.25, 0.75)[(f // 8) % 2])
        augen = "zu" if (f // 16) % 4 == 3 else "auf"
        if f < DA + 16 or (f // 8) % 2:
            for dx, dy in ((-6, -3), (6, -3), (-5, -6), (5, -6)):
                bild.setze(x + dx, y + dy + 1, (255, 230, 130))
    stern(bild, x, y, farbe, augen, True, kipp)
    if f < DA:                                          # Punkte auf dem Rücken
        bild.setze(round(x), round(y) - 5, (255, 190, 120))


def extra(bild, f, leer):
    for t, x, y, c in ((2, 10, 3, (255, 90, 120)), (30, 18, 3, (120, 230, 140)), (DA + 6, 12, 3, (255, 90, 120)), (DA + 22, 20, 3, (110, 200, 255)), (DA + 40, 9, 3, (255, 215, 80)), (DA + 50, 60, 3, (120, 230, 140))):
        if f < SPRUNG or t > SPRUNG:
            bluete(bild, f, t, x, y, c, HIMMEL, 3)
    boot(bild, f)
    muder_stern(bild, f)
    seestern(bild, f)


bilder = szene("kammer", [], [eff("ausruf", LIEGT, 14, 15, 8)], ende=ENDE, hinten=hinten, extra=extra)
