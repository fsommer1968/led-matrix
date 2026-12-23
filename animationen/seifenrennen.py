"""Beim großen Rennen sitzt der Kater in seinem roten Rennwagen und die Maus auf einem Stück Seife, und natürlich braust er davon. Doch die Straße ist nass, und die Seife wird schneller und schneller und schäumt an ihm vorbei, er gerät auf ihre glitschige Spur und dreht sich wie ein Kreisel, und die Maus fährt als Erste durchs Ziel."""
from szene import szene
from _buehne import weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _requisiten import katerkopf
from _schelme import fahrtwind
from _stell import weg

NAME = "seifenrennen"
TITEL = "Das Seifenrennen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, STRASSE, STRICH = (90, 170, 240), (236, 242, 255), (74, 80, 130), (150, 160, 214)
GRUEN, SEIFE, HOLT, VORBEI, DREHT, ZIEL, HALT, ENDE = 26, 62, 104, 132, 146, 186, 206, 254
WAGEN = ["rr..............", "rrr....rr.......", "rrrrrrrrrrrrrr..", "rrwwrrrrrrrrrrrr", ".kkk.rrrrr.kkk..", ".kgk.......kgk.."]
WF = {"r": (240, 40, 56), "w": (255, 255, 255), "k": (24, 20, 50), "g": (190, 196, 220)}


def weit(f):
    """Wie weit die Straße schon vorbeigezogen ist."""
    s = 0.0
    for k in range(f):
        s += 0.9 * weich(k, GRUEN, GRUEN + 20) * (1 + weich(k, SEIFE + 6, HOLT)) * (1 - weich(k, HALT - 12, HALT + 4))
    return s


STRECKE = [weit(f) for f in range(ENDE + 1)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 9, HIMMEL)
        b.rechteck(0, 9, 64, 1, SCHNEE)
        b.rechteck(0, 10, 64, 6, STRASSE)
    s = STRECKE[f] if f <= ENDE else 0
    for k in range(-1, 6):                              # Mittelstreifen
        bild.rechteck(round(12 * k - s % 12), 12, 5, 1, STRICH)


def fahne(b, x):
    """Torbogen mit Schachbrett, 5 breit."""
    b.rechteck(x, 0, 1, 11, SCHNEE)
    for dy in range(6):
        for dx in range(6):
            b.setze(x + 1 + dx, dy, (255, 255, 255) if (dx // 2 + dy // 2) % 2 else (30, 26, 60))


def wagen(b, x, y, f, links=False, augen=0, zu_=False):
    katerkopf(b, x + (0.5 if not links else -0.5), y - 3, blick=-1 if links else augen, zu_=zu_)
    z = list(WAGEN)
    if (f // 2) % 2:
        z[-1] = ".kkg.......kkg.."
    mal(b, x, y, z, WF, links)


def extra(bild, f, leer):
    s = STRECKE[f]
    zx = round(46 + STRECKE[HALT + 4] - s)              # das Ziel
    if zx < 66:
        fahne(bild, zx)
    if f < GRUEN + 40:                                  # die Ampel am Start
        ax = round(23 - s)
        if ax > -5:
            bild.rechteck(ax, 0, 5, 7, (40, 36, 70))
            bild.rechteck(ax + 2, 7, 1, 3, (40, 36, 70))
            an = f >= GRUEN
            bild.rechteck(ax + 1, 1, 3, 2, (90, 30, 50) if an else (255, 60, 70))
            bild.rechteck(ax + 1, 4, 3, 2, (90, 255, 110) if an else (30, 80, 60))
    mx = weg(f, [(0, 13), (SEIFE, 13), (HOLT, 13), (VORBEI + 8, 46), (ZIEL, 46), (HALT, 52)])[0]
    schnell = weich(f, SEIFE, HOLT)
    faehrt = f < HALT + 2
    if f >= SEIFE:                                      # Seifenblasen und Fahrtwind hinter ihr
        for k in range(4):
            u = (f + 9 * k) % 36
            x, y = mx - 7 - u * 0.8, 11 - u * 0.18 - (k % 2) * 2
            if faehrt and u < 30 and x > 0 and schnell > 0.5:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, (230, 248, 255))
        if schnell > 0.6 and faehrt:
            fahrtwind(bild, f, round(mx) - 5, 9, zeilen=2, weit=7)
    # der Kater in seinem Rennwagen
    kx = weg(f, [(0, 38), (GRUEN + 4, 38), (GRUEN + 34, 78), (HOLT, 78), (VORBEI, 34), (DREHT, 30), (ZIEL, -14), (HALT + 8, -14), (HALT + 28, 14)])[0]
    if -12 < kx < 74:
        dreht = DREHT - 4 <= f < ZIEL
        links = dreht and ((f - DREHT) // 5) % 2 == 0
        wagen(bild, kx, 11, f, links=links, zu_=dreht and (f // 5) % 2 or f > HALT + 28 and f % 40 < 4)
        if GRUEN <= f < GRUEN + 26:
            fahrtwind(bild, f, round(kx) - 10, 5, zeilen=3, weit=8)
        if f > HALT + 20:                               # er ist voller Schaum
            x = round(kx)
            bild.rechteck(x - 2, 3, 5, 2, (255, 255, 255))
            bild.rechteck(x - 1, 2, 3, 1, (255, 255, 255))
            bild.rechteck(x + 4, 7, 3, 1, (255, 255, 255))
            bild.rechteck(x - 8, 5, 3, 1, (255, 255, 255))
    # die Maus auf der Seife, vorn auf der Straße
    if f >= SEIFE:                                      # ihre Schaumspur
        n = 3 + round(9 * schnell)
        for k in range(n):
            x = mx - 6 - 3.4 * k - s % 3.4
            if faehrt and x > -2 and (k < 9 or f > HOLT):
                bild.rechteck(round(x), 14 + (k % 2), 3, 1, (255, 255, 255) if k % 3 else (255, 200, 226))
    hebt = huepft(f, 2, 9) if f > HALT + 6 else 0
    maus(bild, mx, 12 - hebt, f, zu_=f > HALT + 6 and (f // 9) % 2)
    x = round(mx)
    bild.rechteck(x - 5, 13, 11, 3, (255, 130, 190))
    bild.rechteck(x - 5, 13, 11, 1, (255, 200, 226))
    bild.rechteck(x - 2, 14, 5, 1, (230, 90, 160))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
