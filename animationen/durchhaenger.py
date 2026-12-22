"""Maus und Hase schweben im Sessellift gemütlich über den Schnee, da setzt sich der dicke Bär in den Sessel dazwischen, und das Seil hängt durch bis auf den Boden. Die beiden anderen Sessel rutschen das schräge Seil hinunter, bis alle drei ganz eng beieinander sitzen und lachen."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import hase
from _form import mal
from _raffen import gerafft
from _stell import zu
from _truhe import mausvorn

NAME = "durchhaenger"
TITEL = "Der Bär im Sessellift"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (70, 140, 226), (244, 248, 255), (178, 198, 242)
SEIL, SITZ = (40, 44, 90), (240, 70, 80)
BAER = [".bb....bb.", "bbbbbbbbbb", "bbkbbbbkbb", "bbbbnnbbbb", ".bbnkknbb.", ".bbbnnbbb.", "bbbbbbbbbb", "bbboooobbb", "bbboooobbb", ".bboooobb.", "bbb....bbb"]
BF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34)}
MITTE = 32
HAELT, KOMMT, SITZT, UNTEN, RUTSCHT, ZUSAMMEN, WEITER, ENDE = 48, 52, 84, 94, 104, 128, 150, 254


def fahrt(f):
    """Wie weit die Landschaft vorbeigezogen ist."""
    s = 0.5 * min(f, HAELT)
    if f > WEITER:
        s += 0.4 * (f - WEITER)
    return s


def durchhang(f):
    if f < SITZT:
        return 0
    if f < UNTEN:
        return 4 * weich(f, SITZT, UNTEN)
    return 4 - (1 if f < UNTEN + 10 and (f // 3) % 2 else 0)


def seil_y(x, f):
    d = durchhang(f)
    return 1 + d * (1 - abs(x - MITTE) / 32)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)
    s = fahrt(f)
    for k in range(4):                                  # kleine Tannen ziehen vorbei
        x = round((k * 27 + 100 - s) % 108) - 10
        for i in range(4):
            bild.rechteck(x - i, 9 + i, 2 * i + 1, 1, (40, 140, 90))
        bild.setze(x, 9, SCHNEE)
        bild.setze(x, 13, (120, 74, 50))


def sessel(b, x, f, breit=7):
    """Sitz am Bügel; liefert die Zeile, auf der man sitzt."""
    x = round(x)
    y = round(seil_y(x, f))
    b.rechteck(x - breit // 2 - 1, y, 1, 9, SEIL)
    b.rechteck(x - breit // 2 - 1, y + 9, breit + 2, 1, SITZ)
    return y + 8


def extra(bild, f, leer):
    # das Seil
    for x in range(64):
        bild.setze(x, round(seil_y(x, f)), SEIL)
    p = weich(f, RUTSCHT, ZUSAMMEN)
    lacht = f >= ZUSAMMEN + 6
    mx, hx = 11 + 11 * p, 53 - 11 * p
    my = sessel(bild, mx, f, 5)
    hy = sessel(bild, hx, f, 6)
    # der Bär kommt gelaufen und springt hinein
    z = list(BAER)
    if zu(f, 50, 20) or lacht and (f // 9) % 2:
        z[2] = "bbnbbbbnbb"
    if lacht:
        z[5] = ".bbbkkbbb."
    bx, by = None, 13
    if KOMMT <= f < SITZT - 12:
        bx = 74 - 30 * (f - KOMMT) / (SITZT - 12 - KOMMT)
        by = 13 - (f // 4) % 2
    elif SITZT - 12 <= f < SITZT:
        q = (f - SITZT + 12) / 12
        bx, by = 44 - 12 * q, max(10, 13 - 3 * q - 4 * 2 * q * (1 - q))
    elif f >= SITZT:
        bx = MITTE
        by = max(10, 9 + round(durchhang(f)))
    if f < SITZT:
        sessel(bild, MITTE, f, 9)
    if bx is not None:
        if f >= SITZT:                                  # Bügel links und rechts vom Bären, der Sitz unter ihm
            for s in (-6, 6):
                bild.rechteck(MITTE + s, round(seil_y(MITTE + s, f)), 1, by + 1 - round(seil_y(MITTE + s, f)), SEIL)
            bild.rechteck(MITTE - 6, by + 1, 13, 1, SITZ)
        mal(bild, bx, by, z, BF)
    wippt = 1 if lacht and (f // 5) % 2 else 0
    mausvorn(bild, mx, my - wippt, f, froh=lacht, schreck=SITZT <= f < ZUSAMMEN)
    hase(bild, hx, hy - (1 - wippt if lacht else 0), f, froh=lacht, versatz=9)
    if UNTEN <= f < UNTEN + 10 or f > WEITER:           # der Schnee stiebt unter ihm
        for k in range(6):
            u = (f + 3 * k) % 10
            s = 1 if k % 2 or f > WEITER else -1
            bild.setze(MITTE + s * (7 + u), 13 - (u * (10 - u)) // 9, SCHNEE)
    if SITZT + 2 <= f < RUTSCHT + 10:
        ausruf(bild, 5, 3)
        ausruf(bild, 60, 3)
    if lacht:
        herz(bild, 8, 3 + (f // 10) % 2)
        herz(bild, 56, 3 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
