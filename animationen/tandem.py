"""Maus und Bär radeln auf dem Tandem zum Silvesterfest den Berg hinauf, die Maus vorn strampelt und schwitzt, denn hinten schläft der Bär. Da platzt die erste Rakete, der Bär wacht auf und tritt so kräftig in die Pedale, dass das Tandem abhebt und mitten durch das Feuerwerk fliegt."""
import math

from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _zutaten import zett

NAME = "tandem"
TITEL = "Der Bär auf dem Tandem"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHNEE_D = (16, 24, 92), (230, 238, 255), (146, 164, 224)
BAER = ["..bb....", ".bbbbbb.", ".bbbbkb.", ".bbbbnnk", ".bbbbnn.", "bbbbbb..", "bbbbbbb.", "bbbbbb.."]
BF = {"b": (196, 118, 58), "n": (248, 212, 160), "k": (20, 12, 32)}
MAUS = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", ".bbb.."]
MF = {"a": (255, 120, 160), "b": (200, 203, 228), "k": (16, 12, 30)}
ROT, SPEICHE, REIFEN = (255, 60, 80), (150, 160, 210), (214, 220, 250)
KNALL, WACH, TRITT, HEBT, OBEN, ENDE = 96, 104, 122, 146, 170, 254
BUNT = ((255, 90, 120), (255, 200, 60), (100, 230, 130), (90, 170, 255), (220, 110, 255))


def weg(f):
    """Wie weit der Hang schon vorbeigezogen ist: erst mühsam, dann rasend schnell."""
    s = 0.22 * min(f, TRITT)
    if f > TRITT:
        u = f - TRITT
        s += 0.22 * u + 0.022 * u * u
    return s


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    s = weg(f)
    for k in range(6):
        x = (k * 13 + 5 - s * 0.15) % 66
        bild.setze(x, (k * 5) % 8, (170, 180, 236))
    for b in (bild, leer):                              # der Hang steigt nach rechts an
        t = f if b is bild else 0
        tief = 26 * weich(t, HEBT, OBEN + 10)
        for x in range(64):
            y = round(14.5 - 3 * x / 63 + tief)
            if y < 16:
                b.rechteck(x, y, 1, 1, SCHNEE)
                b.rechteck(x, y + 1, 1, 15 - y, SCHNEE_D)
    if f < HEBT + 20:                                   # kleine Tannen am Weg
        tief = 26 * weich(f, HEBT, OBEN + 10)
        for k in range(2):
            x = round((k * 46 + 50 - s) % 92) - 12
            y = round(14.5 - 3 * x / 63 + tief)
            for i, h in enumerate((0, 1, 1, 2, 2, 3)):
                bild.rechteck(x - h, y - 7 + i, 2 * h + 1, 1, (30, 130, 90))
            bild.rechteck(x, y - 1, 1, 1, (150, 90, 60))
    for n, (t, x, y, r) in enumerate(((KNALL, 54, 5, 5), (OBEN - 4, 10, 5, 5), (OBEN + 10, 56, 6, 5), (OBEN + 26, 8, 9, 5), (OBEN + 38, 52, 10, 5), (OBEN + 52, 11, 5, 5), (OBEN + 60, 57, 5, 5))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), BUNT[n % 5]), r, NACHT, 28)


def rad(b, x, y, w):
    for dx, dy in ((-1, -2), (0, -2), (1, -2), (-1, 2), (0, 2), (1, 2), (-2, -1), (-2, 0), (-2, 1), (2, -1), (2, 0), (2, 1)):
        b.setze(x + dx, y + dy, REIFEN)
    b.setze(x, y, (255, 215, 80))
    q = round(math.cos(w)), round(math.sin(w))
    b.setze(x + q[0], y + q[1], SPEICHE)
    b.setze(x - q[0], y - q[1], SPEICHE)


def extra(bild, f, leer):
    s = weg(f)
    w = s * 0.5
    fliegt = f >= HEBT
    hoch = 1.5 * weich(f, HEBT, OBEN) + (round(0.8 * math.sin(f * 0.18)) if f > OBEN else 0)
    neig = -3 / 63 * 1.4 if not fliegt else -0.07
    x0 = 30 + (0.6 * math.sin(f * 0.6) if f < KNALL else 0)
    y0 = 12 - hoch + (1 if fliegt else 0)

    def yy(dx):
        return round(y0 + neig * dx - 0.2)

    hx, vx = round(x0) - 9, round(x0) + 9
    yh, yv = yy(-9), yy(9)
    # Rahmen
    bild.linie(hx, yh, hx + 4, yh - 4, ROT)
    bild.linie(hx + 4, yh - 4, vx - 2, yv - 4, ROT)
    bild.linie(hx + 4, yh, vx - 6, yv, ROT)
    bild.linie(hx, yh, hx + 4, yh, ROT)
    bild.linie(vx - 6, yv, vx - 6, yv - 4, ROT)
    bild.linie(vx, yv, vx - 2, yv - 4, ROT)
    rad(bild, hx, yh, w)
    rad(bild, vx, yv, w)
    bild.rechteck(vx - 2, yv - 6, 1, 2, ROT)            # Lenker der Maus
    bild.rechteck(vx - 2, yv - 6, 3, 1, REIFEN)
    # der Bär hinten
    schlaeft = f < WACH
    z = list(BAER)
    if schlaeft or zu(f, 44, 14) or fliegt and (f // 10) % 3 == 2:
        z[2] = ".bbbbbb."
    if f >= TRITT:
        z[4] = ".bbbbkk."
    nick = (f // 15) % 2 if schlaeft else (f // 2) % 2 if TRITT <= f < HEBT + 20 else 0
    by = yh - 5
    mal(bild, hx + 3, by, z[5:], BF)
    mal(bild, hx + 3 + (1 if schlaeft and nick else 0), by - 3 + (nick if schlaeft else 0), z[:5], BF)
    if schlaeft:                                        # die Füße hat er bequem hochgelegt
        bild.rechteck(hx + 5, by, 6, 1, BF["b"])
        bild.rechteck(hx + 10, by - 1, 1, 2, BF["b"])
    else:
        t = w * 1.3
        bild.linie(hx + 5, by, round(hx + 6 + 1.5 * math.cos(t)), round(yh - 1 + 1.4 * math.sin(t)), BF["b"])
        bild.linie(hx + 5, by, round(hx + 6 - 1.5 * math.cos(t)), round(yh - 1 - 1.4 * math.sin(t)), (150, 84, 40))
    # die Maus vorn
    z = list(MAUS)
    if zu(f, 40, 6) or fliegt and (f // 9) % 2:
        z[2] = ".bbbba"
    my = yv - 5 - ((f // 5) % 2 if f < WACH else 0)
    mal(bild, vx - 6, my, z, MF)
    bild.rechteck(vx - 4, yv - 7, 2, 1, MF["b"])
    t = w * 1.3 + 1
    if f < TRITT:
        bild.linie(vx - 6, yv - 4, round(vx - 6 + 1.5 * math.cos(t)), round(yv - 1 + 1.3 * math.sin(t)), MF["b"])
    else:                                               # ihr fliegen die Füße von den Pedalen
        bild.rechteck(vx - 5, yv - 3, 2, 1, MF["b"])
        bild.setze(vx - 4, yv - 2, MF["a"])
    if schlaeft:
        zett(bild, f, hx - 8, 2)
        if f > 10:
            tropfen(bild, f, vx - 1, 2)
            tropfen(bild, f + 4, vx - 8, 1, weit=-1)
    if WACH <= f < TRITT:
        ausruf(bild, hx - 4, 1)
    if TRITT <= f < HEBT + 8:                           # Schnee stiebt vom Hinterrad
        for k in range(5):
            u = (f + 3 * k) % 9
            bild.setze(hx - 3 - 1.4 * u, yh + 2 - (u * (9 - u)) // 6, SCHNEE)
    if f > OBEN:                                        # bunte Funken als Schweif
        for k in range(6):
            u = (f + 4 * k) % 16
            bild.setze(hx - 4 - u, yh - 1 + round(1.5 * math.sin(u + k)), BUNT[k % 5])
    if f > OBEN + 16:
        herz(bild, 45, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 202)
