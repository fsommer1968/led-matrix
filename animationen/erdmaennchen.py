"""Fünf Erdmännchen mit Schals schauen alle gleichzeitig nach links und dann nach rechts, nur das kleinste schaut jedes Mal falsch herum. Genau deshalb sieht es als Einziges den Schneeball kommen und duckt sich."""
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import mal

NAME = "erdmaennchen"
TITEL = "Das falsche Erdmännchen"
MODELL = "Opus 5.6"

HIMMEL = (26, 46, 134)
FELL, BAUCH, DUNKEL, NASE = (222, 160, 96), (255, 224, 176), (110, 62, 40), (40, 20, 40)
SCHALS = ((240, 50, 70), (255, 200, 50), (90, 220, 120), (90, 180, 255), (225, 110, 240))
KOPF = [".ffff....", "ffffff...", "dffdkfff.", "fffffffnn", ".fffbb..."]    # schaut nach rechts
KOPF_V = ["..ffff..", ".ffffff.", "dfkffkfd", ".fbnnbf.", "..bbbb.."]
RUMPF = ["sssss", "ffbbf", "ffbbf", "ffbbf", "dd.dd"]
ORTE = (6, 18, 31, 44, 56)
KLEIN = 2                                               # das kleinste steht in der Mitte
# (Bild, Blick aller anderen): -1 links, 1 rechts, 0 nach vorn
BLICKE = ((0, 0), (14, -1), (38, 1), (62, -1), (84, 1), (106, 1), (196, -1), (214, 1), (228, 0))
WURF, TRIFFT, LACHT, ENDE = 112, 124, 150, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def blick(f):
    b = 0
    for t, r in BLICKE:
        if f >= t:
            b = r
    return b


def eines(bild, n, f):
    x = ORTE[n]
    klein = n == KLEIN
    b = blick(f)
    unten = 13
    if klein:
        b = -b if f < LACHT + 40 else b                 # immer verkehrt herum
        if f >= 106 and f < TRIFFT:
            b = -1
        unten += round(6 * (weich(f, WURF + 6, WURF + 11) - weich(f, TRIFFT + 26, TRIFFT + 34)))
        if LACHT + 14 <= f < LACHT + 42:
            b = 0
            unten -= huepft(f, 2, 7)
    getroffen = TRIFFT + 3 * n if not klein else 999
    voll = getroffen <= f < LACHT + 40
    if voll and f > getroffen + 6:
        b = 0
    rumpf = RUMPF[:2] + RUMPF[4:] if klein else RUMPF
    farben = {"f": FELL, "b": BAUCH, "d": DUNKEL, "k": NASE, "n": NASE, "s": SCHALS[n]}
    hoch = len(rumpf)
    mal(bild, x, unten, rumpf, farben)
    # das Schalende weht
    bild.rechteck(x + (2 if b <= 0 else -4), unten - hoch + 2, 1, 2, SCHALS[n])
    ky = unten - hoch
    if b == 0:
        z = list(KOPF_V)
        if f % 50 < 3:
            z[2] = z[2].replace("k", "d")
        mal(bild, x, ky, z, farben)
    else:
        z = list(KOPF)
        if (f + 9 * n) % 50 < 3:
            z[2] = z[2].replace("k", "d")
        mal(bild, x + 1.5 * b, ky, z, farben, b < 0)
    if voll:                                            # der ganze Kopf voller Schnee
        w = (255, 255, 255)
        bild.rechteck(x - 3, ky - 5, 6, 1, w)
        bild.rechteck(x - 4, ky - 4, 8, 2, w)
        bild.rechteck(x - 3, ky - 2, 6, 1, w)
        if f > getroffen + 14:
            bild.setze(x - 2, ky - 2, NASE)
            bild.setze(x + 1, ky - 2, NASE)
        if f > LACHT + 26 and (f // 2) % 2:             # schüttelt sich
            for s in (-1, 1):
                bild.setze(x + s * 5, ky - 3 + (f // 4) % 3, w)


def extra(bild, f, leer):
    for n in range(5):
        eines(bild, n, f)
    # die Bälle kommen von links, während alle nach rechts schauen
    for n in range(5):
        if n == KLEIN:
            continue
        t0, t1 = WURF - 2 + 3 * n - 2 * n, TRIFFT + 3 * n
        if t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            x = -4 + (ORTE[n] - 2) * p + 4 * p
            y = 5 - 8 * p * (1 - p) * (1 + 0.1 * n) + (n % 2)
            bild.rechteck(round(x) - 1, round(max(1, y)) - 1, 3, 3, (255, 255, 255))
        elif t1 <= f < t1 + 8:
            for s in (-1, 0, 1):
                bild.setze(ORTE[n] + s * (2 + (f - t1) // 2), 2 - (f - t1) // 3 + abs(s), (255, 255, 255))


bilder = szene("kammer", [], [eff("ausruf", 104, 12, ORTE[KLEIN] - 5, 1)], ende=ENDE, hinten=hinten, extra=extra)
