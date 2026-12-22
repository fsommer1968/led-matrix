"""Die Kuh muss niesen, und alle schwarzen Flecken fliegen ihr vom Fell und bleiben am weißen Schneemann kleben, verdutzt schaut sie an sich hinunter. Da niest der Schneemann zurück, und nun trägt sie lauter schwarze Herzen."""
from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _gestalten import wurf
from _stell import zu

NAME = "kuhflecken"
TITEL = "Die fliegenden Flecken"
MODELL = "Opus 5.6"

HIMMEL = (46, 104, 206)
WEISS, WEISS_D, SCHWARZ, ROSA, ROSA_D, HORN = (252, 252, 255), (190, 205, 240), (22, 20, 40), (255, 165, 185), (200, 80, 110), (240, 215, 150)
# Flecken: Ort auf der Kuh, Größe, Ort auf dem Schneemann
FLECKEN = [((5, 6), 3, 2, (48, 11)), ((11, 8), 3, 2, (53, 12)), ((16, 5), 3, 2, (50, 7)), ((7, 9), 2, 2, (54, 9)), ((20, 3), 2, 2, (52, 3)), ((13, 5), 2, 1, (47, 8))]
HERZ = ["x.x", "xxx", ".x."]
HERZEN = [(5, 6), (10, 8), (15, 6)]
SX = 51                                                 # Mitte des Schneemanns
KITZELT, NIEST, KLEBT, STAUNT, HOLT, ZURUECK, DA, FREUT, ENDE = 24, 54, 72, 82, 118, 140, 158, 170, 238


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def kuh(bild, f):
    dx, kopf = 0, 0
    if KITZELT <= f < NIEST:                            # hoch mit der Nase
        kopf = -round(weich(f, KITZELT, NIEST - 4))
        dx = -round(1.4 * weich(f, KITZELT + 8, NIEST - 2))
    elif NIEST <= f < NIEST + 10:
        dx, kopf = 1, 1
    elif STAUNT <= f < HOLT:                            # sie schaut an sich hinunter
        kopf = 2 if (f // 16) % 2 else 0
    hoch = 0
    if f >= FREUT:
        hoch = 1 if (f // 7) % 2 else 0
    x, y = 2 + dx, -hoch
    bild.rechteck(x + 1, y + 4, 18, 6, WEISS)           # Leib
    bild.rechteck(x + 2, y + 3, 16, 1, WEISS)
    bild.rechteck(x, y + 4, 1, 5, WEISS_D)              # Schwanz
    bild.rechteck(x, y + 9, 1, 1, SCHWARZ)
    for bx in (2, 5, 14, 17):
        bild.rechteck(x + bx, y + 10, 2, 4, WEISS if bx in (2, 14) else WEISS_D)
        bild.rechteck(x + bx, y + 13, 2, 1, (110, 80, 80))
    bild.rechteck(x + 8, y + 10, 4, 1, ROSA)            # Euter
    if f < NIEST:
        for (fx, fy), b, h, _ in FLECKEN[:4] + FLECKEN[5:]:
            bild.rechteck(x + fx - 1, y + fy, b, h, SCHWARZ)
    if f >= DA:
        for hx, hy in HERZEN:
            bild.figur(x + hx - 2, y + hy - 1, HERZ, {"x": SCHWARZ})
    ky = y + kopf + 1                                   # der Kopf
    bild.rechteck(x + 17, ky + 1, 8, 6, WEISS)
    bild.rechteck(x + 18, ky - 1, 1, 2, HORN)
    bild.rechteck(x + 23, ky - 1, 1, 2, HORN)
    bild.rechteck(x + 16, ky + 1, 1, 2, ROSA)
    bild.rechteck(x + 25, ky + 1, 1, 2, ROSA)
    if f < NIEST:
        bild.rechteck(x + 17, ky + 1, 3, 3, SCHWARZ)
    zugekniffen = NIEST - 10 <= f < NIEST + 10 or f >= FREUT and (f // 9) % 2 or zu(f, 48, 6)
    for k, ax in enumerate((x + 18, x + 22)):
        if zugekniffen:
            bild.rechteck(ax, ky + 3, 2, 1, (150, 150, 190) if f < NIEST and k == 0 else SCHWARZ)
        else:
            bild.rechteck(ax, ky + 2, 2, 2, (255, 255, 255) if f < NIEST and k == 0 else (205, 220, 250))
            bild.setze(ax + 1, ky + (3 if STAUNT <= f < HOLT else 2), (90, 60, 160) if f < NIEST and k == 0 else SCHWARZ)
    bild.rechteck(x + 17, ky + 5, 9, 3, ROSA)
    bild.setze(x + 19, ky + 6, ROSA_D)
    bild.setze(x + 23, ky + 6, ROSA_D)
    if f >= FREUT or NIEST <= f < NIEST + 10:
        bild.rechteck(x + 20, ky + 7, 3, 1, ROSA_D)


def schneemann(bild, f):
    dx = 0
    if HOLT <= f < ZURUECK:
        dx = round(1.4 * weich(f, HOLT, ZURUECK - 4))
    elif ZURUECK <= f < ZURUECK + 10:
        dx = -1
    if f >= FREUT:
        dx = 1 if (f // 7) % 2 else 0
    x = SX + dx
    scheibe(bild, x, 10, 4, WEISS)
    scheibe(bild, x, 4, 2.7, WEISS)
    bild.rechteck(x - 3, 14, 7, 1, WEISS_D)
    bild.rechteck(x - 3, 7, 7, 1, (235, 50, 60)) # Schal
    bild.rechteck(x - 2, 1, 5, 1, (235, 50, 60)) # Mütze
    bild.rechteck(x - 1, 0, 3, 1, (235, 50, 60))
    zukneift = HOLT + 10 <= f < ZURUECK + 10 or f >= FREUT and (f // 9) % 2
    for ax in (x - 2, x + 1):
        bild.rechteck(ax, 3, 1 if not zukneift else 2, 1, SCHWARZ)
    bild.rechteck(x - 5, 4, 4, 1, (255, 140, 30))            # Möhre zur Kuh hin
    bild.setze(x, 6, (190, 40, 70) if f >= FREUT or STAUNT <= f < HOLT else WEISS_D)
    if KLEBT <= f < ZURUECK:                            # die Flecken kleben an ihm
        for _, b, h, (zx, zy) in FLECKEN:
            bild.rechteck(zx + dx, zy, b, h, SCHWARZ)


def flug(bild, f):
    if NIEST <= f < KLEBT:
        for n, ((fx, fy), b, h, (zx, zy)) in enumerate(FLECKEN):
            p = min(1, max(0, (f - NIEST - n) / (KLEBT - NIEST - 6)))
            x, y = wurf(p, 2 + fx, fy, zx, zy, 1.5 + 0.5 * (n % 3))
            bild.rechteck(round(x), max(0, round(y)), b, h, SCHWARZ)
    elif ZURUECK <= f < DA:
        for n, (hx, hy) in enumerate(HERZEN):
            p = min(1, max(0, (f - ZURUECK - 2 * n) / (DA - ZURUECK - 4)))
            zx, zy = FLECKEN[n][3]
            x, y = wurf(p, zx - 3, zy - 2, hx, hy - 1, 2 + n)
            bild.figur(round(x), max(0, round(y)), HERZ, {"x": SCHWARZ})
    for t, x0, s in ((NIEST, 29, 1), (ZURUECK, 43, -1)):    # hatschi
        u = f - t
        if 0 <= u < 10:
            for k in range(3):
                bild.rechteck(x0 + s * (2 * u + 2 * k), 5 + 2 * k, 2, 1, (225, 240, 255))


def extra(bild, f, leer):
    kuh(bild, f)
    schneemann(bild, f)
    flug(bild, f)
    if KITZELT - 14 <= f < NIEST - 6:                   # eine Flocke setzt sich ihr auf die Nase
        p = min(1, (f - KITZELT + 14) / 14)
        kopf = -round(weich(f, KITZELT, NIEST - 4))
        dx = -round(1.4 * weich(f, KITZELT + 8, NIEST - 2))
        bild.rechteck(23 + dx + round(6 * (1 - p)), round(5 * p) + kopf, 2, 1, (255, 255, 255))


bilder = szene("kammer", [], [eff("frage", STAUNT + 4, 20, 34, 2), eff("ausruf", DA + 2, 12, 34, 2), eff("herz", FREUT + 6, 30, 35, 4)], ende=ENDE, hinten=hinten, extra=extra)
