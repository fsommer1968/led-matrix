"""Zwei kleine Schneemänner stehen weit auseinander und schauen sich sehnsüchtig an, denn laufen können sie nicht. Da kommt die Sonne und macht sie zu zwei Pfützen, und die Pfützen fließen aufeinander zu, bis sie sich in der Mitte treffen. In der Nacht schneit es wieder, und am Morgen stehen die beiden Arm in Arm nebeneinander."""
from szene import szene
from _form import mal
from _gestalten import huepft
from _krimskrams import himmelsfarbe, sonnengesicht, wegpunkt
from _raffen import gerafft
from _rumpelkammer import TAG
from _schatulle import sparblende
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _stell import zu

NAME = "pfuetzen_finden_sich"
TITEL = "Wie zwei Schneemänner zueinander fanden"
MODELL = "Opus 5.6"

GRUEN, BLAU, WASSER, HELL = (30, 170, 80), (150, 60, 220), (70, 160, 250), (170, 220, 255)
SEUFZT, SONNE, TAUT, FLACH, TREFFEN, ABEND, NACHT, SCHNEIT, MORGEN, TAGHELL, ENDE = 14, 44, 62, 98, 134, 140, 152, 154, 194, 206, 262
MANN = ["..www..", ".wwwww.", ".wkwkw.", ".wwoww.", "..sss..", ".wwwww.", "wwwkwww", "wwwwwww", ".wwwww."]
STUFEN = [TAG, (110, 100, 190), (16, 24, 88)]


def himmel(f):
    if f < ABEND:
        return TAG
    if f < MORGEN:
        return himmelsfarbe(STUFEN, (f - ABEND) / (NACHT - ABEND))
    return himmelsfarbe(STUFEN, 1 - (f - MORGEN) / (TAGHELL - MORGEN))


def hinten(bild, f, leer):
    for b, c in ((bild, himmel(f)), (leer, TAG)):
        b.rechteck(0, 0, 64, 14, c)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def mann(b, x, f, schal, zeilen, blick, froh=False):
    """Kleiner Schneemann, 7 breit; zeilen = so viele Zeilen von oben schauen noch heraus."""
    if zeilen <= 0:
        return
    z = list(MANN)
    if blick:
        z[2] = ".kwkww." if blick < 0 else ".wwkwk."
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[2] = ".wwwww."
    mal(b, x + 0.5, 13, z[:zeilen], {"w": (252, 253, 255), "k": (30, 22, 60), "o": (255, 130, 24), "s": schal})


def augen(b, x, s, f):
    """Zwei Augen schauen aus der Pfütze, sie blicken nach s."""
    if f % 44 > 2:
        for e in (-3, 1):
            b.rechteck(round(x) + e, 12, 2, 2, (255, 255, 255))
            b.setze(round(x) + e + (s > 0), 13, (30, 22, 60))


def pfuetze(b, x, halb, f, schal):
    """Flache Pfütze, in der noch etwas Licht glänzt."""
    x = round(x)
    b.rechteck(x - halb, 14, 2 * halb + 1, 1, WASSER)
    b.rechteck(x - halb + 1, 13, 2 * halb - 1, 1, HELL)
    b.rechteck(x - halb + 2, 13, 2, 1, (255, 255, 255))


def extra(bild, f, leer):
    links, rechts = 10, 54
    # die Sonne kommt und geht
    if SONNE - 20 <= f < ABEND + 12:
        sy = wegpunkt(f, ((SONNE - 20, -9), (SONNE, 5), (ABEND - 8, 5), (ABEND + 10, -9)))
        sonnengesicht(bild, 32, sy, f)
    if f < FLACH:
        weg = round(9 * max(0, (f - TAUT) / (FLACH - TAUT)))
        for x, c, bl in ((links, GRUEN, 1), (rechts, BLAU, -1)):
            if weg:
                pfuetze(bild, x, 3 + weg // 2, f, c)
            mann(bild, x, f, c, 9 - weg, bl)
            if weg >= 5:
                bild.rechteck(x - 2, 14, 5, 1, c)
            if weg >= 8:
                augen(bild, x, bl, f)
        if SEUFZT <= f < SONNE:
            herzchen(bild, 19, 5 - (f // 10) % 2, (240, 40, 90))
            herzchen(bild, 45, 5 - (f // 10 + 1) % 2, (240, 40, 90))
    elif f < SCHNEIT + 40:                              # zwei Pfützen auf dem Weg zueinander
        p = wegpunkt(f, ((FLACH, 0), (TREFFEN, 1)))
        gefroren = f >= NACHT
        for x, s, c in ((links + 16.5 * p, 1, GRUEN), (rechts - 16.5 * p, -1, BLAU)):
            pfuetze(bild, x, 7, f, c)
            x = round(x)
            if f < SCHNEIT + 6:
                bild.rechteck(x - 2, 14, 5, 1, c)       # der Schal schwimmt mit
            if not gefroren:
                augen(bild, x, s, f)
        if ABEND + 4 <= f and not gefroren:
            herzchen(bild, 32, 6, (240, 40, 90))
    # Nacht: es schneit, und die beiden wachsen wieder
    if ABEND + 8 <= f < MORGEN + 6:
        for sx, sy in ((6, 3), (19, 6), (45, 2), (58, 5)):
            bild.setze(sx, sy, (220, 226, 255))
    if SCHNEIT <= f < MORGEN + 4:
        for k in range(9):
            x = (7 * k + 4 + (f // 10 + k) % 2) % 62
            y = ((f - SCHNEIT) * 0.5 + 5 * k) % 14
            if (f - SCHNEIT) * 0.5 + 5 * k > 5:
                bild.rechteck(x, round(y), 2 if k % 3 == 0 else 1, 1, (255, 255, 255))
    if f >= SCHNEIT + 6:
        n = max(1, min(9, round((f - SCHNEIT - 6) / 3.6)))
        froh = f >= TAGHELL
        hop = 1 if froh and (f // 8) % 2 else 0
        if n >= 9 or f >= SCHNEIT + 40:
            bild.rechteck(12, 13, 41, 1, himmel(f))
            bild.rechteck(12, 14, 41, 1, SCHNEE)
        for x, c, bl in ((27, GRUEN, 1), (37, BLAU, -1)):
            mal(bild, x + 0.5, 13, MANN[9 - n:], {"w": (252, 253, 255), "k": (30, 22, 60) if n == 9 else (252, 253, 255), "o": (255, 130, 24) if n == 9 else (252, 253, 255), "s": c}) if n < 9 else mann(bild, x, f, c, 9, bl, froh)
        if n == 9:                                      # Arm in Arm
            bild.rechteck(30, 10, 5, 1, (120, 70, 50))
            bild.linie(20, 8 + hop, 23, 10, (120, 70, 50))
            bild.linie(41, 10, 44, 8 + hop, (120, 70, 50))
        if froh and f > TAGHELL + 6:
            herzchen(bild, 32, 0 + (f // 10) % 2, (240, 40, 90))


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210))
