"""Mit verbundenen Augen sucht die Kuh die drei Mäuse, sie tappt nach links und nach rechts und findet nichts, denn alle drei sitzen längst auf ihrem Rücken. Da kichert die kleinste, die Kuh nimmt das Tuch ab, dreht den Kopf, und alle lachen."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "blindekuh"
TITEL = "Blindekuh"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (64, 128, 214), (236, 243, 255), (172, 192, 238)
LEIB = ["swwwkkkwwwwwwwwkkw", "swwwkkkkwwwwwwwkkk", "swwwwkkwwwwkkwwwww", ".wwwwwwwwwkkkkwwww", ".wwwwwwwwwwkkwwww.", ".wwwpp......wwww..", ".ww..........ww...", ".ww..........ww..."]
GEHT = LEIB[:6] + ["..ww........ww....", "..ww.........ww..."]
KOPF = ["h...h.", "wwwww.", "wkwkw.", "wwwwww", "pppppp", "pnppnp", ".pppp."]
BINDE = KOPF[:2] + ["ttttt.", "ttttt."] + KOPF[4:]
KF = {"w": (250, 250, 255), "k": (50, 44, 80), "h": (240, 200, 120), "p": (255, 160, 180), "n": (180, 70, 110), "s": (250, 250, 255), "t": (240, 45, 70)}
MAEUSE = (["a...a", ".bbb.", "bkbkb", ".bab.", "bbbbb"], ["a...a", ".bbb.", "bkbkb", "aabaa", ".bbb."])
FELL = ((200, 203, 226), (222, 180, 130), (170, 176, 214))
START, LINKS1, RECHTS1, LINKS2, HALT, KICHERT, AB, DREHT, LACHEN, ENDE = 12, 34, 84, 124, 146, 154, 176, 190, 202, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)
        for x, r in ((5, 4), (58, 5)):                  # zwei Schneehaufen, dahinter könnte jemand stecken
            for k in range(r):
                b.rechteck(x - r - 1 + k + (k > 1), 13 - k, 2 * (r + 1 - k - (k > 1)) + 1, 1, SCHNEE)


def ort(f):
    """(x, nach links?, läuft?)"""
    for t0, t1, a, b in ((0, START, 32, 32), (START, LINKS1, 32, 22), (LINKS1 + 14, RECHTS1, 22, 41), (RECHTS1 + 14, LINKS2, 41, 28), (LINKS2 + 8, HALT, 28, 32)):
        if t0 <= f < t1:
            return a + (b - a) * (f - t0) / (t1 - t0), b < a, a != b
    if f < START:
        return 32, False, False
    if f < LINKS1 + 14:
        return 22, True, False
    if f < RECHTS1 + 14:
        return 41, False, False
    if f < LINKS2 + 8:
        return 28, True, False
    return 32, False, False


def extra(bild, f, leer):
    x, links, laeuft = ort(f)
    x = round(x)
    s = -1 if links else 1
    tastet = (LINKS1 <= f < LINKS1 + 14 or RECHTS1 <= f < RECHTS1 + 14) and (f // 4) % 2
    lacht = f >= LACHEN
    # der Leib
    z = list(GEHT if laeuft and (f // 5) % 2 else LEIB)
    mal(bild, x - 3 * s, 13, z, KF, links=links)
    schwanz = (f // 6) % 2
    bild.rechteck(x - 3 * s - (10 if s > 0 else -9) - (schwanz if s > 0 else -schwanz), 9, 1, 2, (200, 170, 130))
    # der Kopf
    gedreht = f >= DREHT
    binde = f < AB
    kz = list(BINDE if binde else KOPF)
    if not binde and (zu(f, 40, 8) or lacht and (f // 8) % 2):
        kz[2] = "wwwww."
    if lacht:
        kz[6] = ".prrp."
    kopfx = x + 8 * s + (s if tastet else 0)
    kopf_y = 10 + (1 if tastet else 0) - (1 if gedreht else 0)
    if binde:                                           # die Zipfel des Tuchs flattern
        bild.rechteck(kopfx - 4 * s , 6 + (f // 5) % 2 + (1 if tastet else 0), 2, 1, KF["t"])
    mal(bild, kopfx, kopf_y, kz, {**KF, "r": (220, 40, 80)}, links=links != gedreht)
    if AB <= f < AB + 16:                               # das Tuch fällt in den Schnee
        u = f - AB
        bild.rechteck(kopfx + 4 + u // 5, min(13, 5 + u // 2), 4, 1, KF["t"])
    elif f >= AB:
        bild.rechteck(kopfx + 7, 13, 5, 1, KF["t"])
    # die drei Mäuse auf dem Rücken
    for n in range(3):
        mx = x - 4 * s + (n - 1) * 6 * s
        kichert = n == 2 and KICHERT <= f < AB
        duckt = binde and (LINKS1 - 4 <= f < LINKS1 + 14 or RECHTS1 - 4 <= f < RECHTS1 + 14 or LINKS2 - 2 <= f < LINKS2 + 8)
        z = list(MAEUSE[1] if duckt or n < 2 and KICHERT + 6 <= f < AB else MAEUSE[0])
        if zu(f, 42, 5 + 9 * n) or kichert and (f // 4) % 2 or lacht and (f // 7 + n) % 2:
            z[2] = "bbbbb"
        y = 5
        if laeuft and (f // 5 + n) % 2 or kichert and (f // 3) % 2 or lacht and (f // 4 + n) % 2:
            z = z[:4]                                   # sie wippen im Takt
        mal(bild, mx + 0.5, y, z, {"a": (255, 120, 160), "b": FELL[n], "k": (20, 14, 36)}, links=links)
    if LINKS1 + 2 <= f < LINKS1 + 14:
        frage(bild, 3, 2)
    if RECHTS1 + 2 <= f < RECHTS1 + 14:
        frage(bild, 59, 1)
    if KICHERT <= f < AB and (f // 5) % 2:              # hihi
        bild.setze(x + 6, 1, (255, 240, 130))
        bild.setze(x + 8, 0, (255, 240, 130))
        bild.setze(x + 8, 2, (255, 240, 130))
    if KICHERT + 8 <= f < AB:
        ausruf(bild, 47, 2)
    if lacht:
        herz(bild, 48, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
