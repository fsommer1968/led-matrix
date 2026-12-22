"""Der Eisbär nimmt seine rote Mütze mit ins heiße Bad, das Wasser färbt sich, und heraus steigt ein rosaroter Bär. Der Pinguin lacht sich kringelig, da schüttelt sich der Bär, und nun sind beide rosa."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import draussen, weich

NAME = "rosa_baer"
TITEL = "Der rosarote Eisbär"
MODELL = "Opus 5.6"

HIMMEL, HOLZ, HOLZ_D, REIF, WASSER, DAMPF = (34, 60, 150), (170, 100, 50), (120, 66, 34), (225, 190, 90), (90, 200, 245), (110, 135, 205)
WEISS, ROSA, ROSA_D, GRAU, SCHWARZ, ROT = (248, 250, 255), (255, 130, 185), (215, 80, 145), (175, 188, 222), (20, 18, 40), (235, 25, 50)
BAER = ["...mmmmmm...", "..mmmmmmmm..", ".fuuuuuuuuf.", "ffffffffffff", ".fkkffffkkf.", ".ffffkkffff.", ".fffhkkhfff.", "..fhhhhhhf..", ".ffffffffff.", "ffffffffffff", "fdffffffffdf", ".ffffffffff.", ".fff....fff.", ".ddd....ddd."]
PING = ["..bbbbb..", ".bbbbbbb.", ".bwwbwwb.", ".bwkbkwb.", ".bwooowb.", "bbwwowwbb", "bbwwwwwbb", "bbwwwwwbb", ".bwwwwwb.", "..oo.oo.."]
ZL, ZR = 24, 45                                         # der Zuber
BX, PX = 9, 57                                          # Platz des Bären vorher, Platz des Pinguins
STEIGT, DRIN, FAERBT, ROSAROT, RAUS, STEHT, LACHT, SCHUETTELT, TRIFFT, BEIDE, ENDE = 26, 44, 60, 112, 122, 140, 146, 178, 190, 204, 250


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for n, x in enumerate((28, 35, 42)):                # Dampf über dem Zuber
        v = (f + 13 * n) % 36
        if v < 24:
            bild.rechteck(x + (1 if (v // 8) % 2 else 0), 5 - v // 6, 1, 2, DAMPF)


def zuber_vorn(bild, f):
    bild.rechteck(ZL, 9, ZR - ZL + 1, 5, HOLZ)
    for x in range(ZL + 3, ZR, 4):
        bild.rechteck(x, 9, 1, 5, HOLZ_D)
    bild.rechteck(ZL, 11, ZR - ZL + 1, 1, REIF)


def wasser(bild, f):
    p = round(6 * weich(f, FAERBT, ROSAROT)) / 6
    bild.rechteck(ZL, 7, ZR - ZL + 1, 1, HOLZ_D)
    bild.rechteck(ZL + 1, 8, ZR - ZL - 1, 1, mischen(WASSER, ROSA, p))
    bild.rechteck(ZL, 8, 1, 1, HOLZ)
    bild.rechteck(ZR, 8, 1, 1, HOLZ)


def baer(bild, f):
    if f < STEIGT:
        x, y = BX, 13
    elif f < DRIN:                                      # er steigt hinten in den Zuber
        x, y = BX + (35 - BX) * (f - STEIGT) / (DRIN - STEIGT), 13 + (f // 4) % 2
    elif f < RAUS:
        x, y = 35, 14 + ((f // 14) % 2)
    elif f < STEHT:
        x, y = 35 + (BX + 4 - 35) * (f - RAUS) / (STEHT - RAUS), 13 + (f // 4) % 2
    else:
        x, y = BX + 4, 13
        if f >= BEIDE + 8 and (f // 7) % 2:
            y += 1
    if SCHUETTELT <= f < TRIFFT + 6:
        x += (0, 1, 0, -1)[(f // 2) % 4]
    x, y = round(x), round(y)
    p = round(6 * weich(f, FAERBT, ROSAROT)) / 6
    fell = mischen(WEISS, ROSA, p) if f < RAUS else ROSA
    muetze = mischen(ROT, WEISS, p) if f < RAUS else WEISS
    c = {"f": fell, "d": GRAU if p < 1 else ROSA_D, "h": WEISS if p < 1 else (255, 185, 215), "k": SCHWARZ, "m": muetze, "u": (255, 255, 255) if p < 0.6 else (235, 235, 250)}
    z = list(BAER)
    im_wasser = DRIN <= f < RAUS
    if im_wasser and f > DRIN + 8 or f % 54 in (9, 10, 11):    # selig
        z[4] = ".fkkffffkkf."
    oben = y - len(z) + 1
    for dy, r in enumerate(z):
        yy = oben + dy
        if im_wasser and yy > 8:
            break
        bild.figur(x - 6, yy, [r], c)
    schaut = STEHT + 2 <= f < LACHT + 24
    if im_wasser or f >= BEIDE:
        pass
    elif 0 <= oben + 4 < 16:                            # offene Augen
        for ax in (x - 4, x + 2):
            bild.rechteck(ax, oben + 3, 2, 2, SCHWARZ)
            if schaut:                                  # verdutzt schaut er an sich herunter
                bild.rechteck(ax, oben + 2, 2, 1, (255, 255, 255))


def pinguin(bild, f):
    nass = f >= TRIFFT + 4
    lacht = LACHT <= f < SCHUETTELT + 4
    y = 13
    if lacht and (f // 4) % 2 or f >= BEIDE + 8 and (f // 7) % 2 == 0:
        y = 12
    x = PX + (1 if lacht and (f // 3) % 2 else 0)
    c = {"b": SCHWARZ, "w": WEISS, "k": SCHWARZ, "o": (255, 150, 0)}
    if nass:
        c.update(b=(200, 40, 115), w=(255, 180, 210))
    z = list(PING)
    if lacht:                                           # Augen zu vor Lachen, Schnabel weit auf
        z[2], z[3] = ".bwwbwwb.", ".bkkbkkb."
        z[5] = "bbwooowbb" if (f // 4) % 2 else z[5]
    bild.figur(x - 4, y - len(z) + 1, z, c)


def spritzer(bild, f):
    """Der Bär schüttelt sich, und die rosa Tropfen fliegen bis zum Pinguin."""
    u = f - SCHUETTELT
    if 0 <= u < 26:
        for k in range(9):
            t = u - k * 1.1
            if 0 <= t < 14:
                p = t / 14
                x = BX + 10 + (PX - 2 - BX - 10) * p + (k % 3) * 2
                y = 6 + (k % 4) + 1.5 * p - (14 + k % 3 * 4) * p * (1 - p)
                bild.rechteck(round(x), max(0, round(y)), 2 if k % 2 else 1, 1, ROSA)


def extra(bild, f, leer):
    wasser(bild, f)
    pinguin(bild, f)
    if STEIGT <= f < STEHT:
        baer(bild, f)
        zuber_vorn(bild, f)
    else:
        zuber_vorn(bild, f)
        baer(bild, f)
    u = f - DRIN
    if 0 <= u < 16:
        for s in (-1, 1):
            for k in range(4):
                bild.setze(35 + s * (6 + 2 * k + u * 0.4), 7 - (5 - k) * u * 0.25 + u * u * 0.07, WASSER)
    spritzer(bild, f)


bilder = szene("kammer", [], [eff("ausruf", STEHT + 4, 18, 25, 0), eff("ausruf", TRIFFT + 6, 14, 50, 0), eff("herz", BEIDE + 10, 26, 35, 4)], ende=ENDE, hinten=hinten, extra=extra)
