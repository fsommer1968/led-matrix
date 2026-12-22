"""Auf der dunklen Baustelle stehen zwei Bagger, um Mitternacht gehen ihre Lichter an, sie verneigen sich voreinander, drehen sich und tanzen Ballett auf ihren Ketten. Und als sich zuletzt ihre beiden Arme treffen, leuchtet darunter ein großes Herz, und über ihnen geht das Feuerwerk auf."""
import math

from basis import mischen
from szene import szene
from _beiwerk import note
from _buehne import draussen, weich
from _form import strich
from _raffen import gerafft
from _strahlen import strahlen

NAME = "baggerballett"
TITEL = "Das Ballett der Bagger"
MODELL = "Opus 5.6"

NACHT = (18, 24, 86)
FARBEN = (((255, 190, 30), (190, 120, 10)), ((255, 90, 130), (180, 40, 90)))
KETTE, KETTE_H = (90, 96, 146), (170, 178, 220)
WACH, NEIGT, TANZT, HERZ, FEST, ENDE = 22, 40, 72, 160, 178, 254
# Stellungen des Arms: Knick und Schaufel, vom Drehpunkt aus (nach vorn, nach oben)
RUHE, TIEF, HOCH, WEIT, BOGEN = ((6, 4), (9, -3)), ((8, 1), (10, -4)), ((3, 7), (8, 7)), ((8, 5), (13, 2)), ((5, 7), (10, 6))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, (150, 120, 96), (96, 72, 66))
    for b in (bild, leer):
        for x, y in ((4, 2), (22, 4), (43, 3), (60, 1)):
            b.setze(x, y, (180, 190, 240))
    for n, (t, x, y) in enumerate(((FEST, 6, 5), (FEST + 8, 58, 5), (FEST + 26, 7, 5), (FEST + 34, 57, 5), (FEST + 50, 6, 5))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 120), (110, 230, 140), (110, 180, 255), (255, 200, 60), (220, 120, 255))[n]), 5, NACHT, 26)


def arm(f, n):
    """Knick und Schaufel zum Bild f, weich von Stellung zu Stellung."""
    plan = [(0, RUHE), (NEIGT, RUHE), (NEIGT + 12, TIEF), (NEIGT + 20, TIEF), (TANZT, HOCH)]
    plan.append((TANZT + 52, HOCH))                     # beim Drehen bleibt der Arm eng am Bagger
    t = TANZT + 52
    k = 0
    while t + 12 < HERZ:
        t += 12
        plan.append((t, (WEIT, HOCH, WEIT)[k % 3]))
        k += 1
    plan.append((HERZ, HOCH))
    plan.append((FEST - 4, BOGEN))
    for (t0, a), (t1, b) in zip(plan, plan[1:]):
        if t0 <= f < t1:
            p = weich(f, t0, t1)
            return tuple((u[0] + (v[0] - u[0]) * p, u[1] + (v[1] - u[1]) * p) for u, v in zip(a, b))
    return plan[-1][1]


def bagger(b, x, f, n, dreh, an, neigt=0):
    """Bagger, 12 breit; dreh = 1 schaut nach rechts, -1 nach links, dazwischen dreht sich der Aufbau."""
    farbe, dunkel = FARBEN[n]
    if not an:
        farbe, dunkel = mischen(farbe, NACHT, 0.45), mischen(dunkel, NACHT, 0.45)
    x = round(x)
    b.rechteck(x - 6, 11, 13, 1, KETTE_H)
    b.rechteck(x - 7, 12, 15, 1, KETTE)
    b.rechteck(x - 6, 13, 13, 1, KETTE_H)
    for k in range(4):
        b.setze(x - 5 + 3 * k + (x + 1) % 2, 12, (230, 234, 255))
    s = 1 if dreh >= 0 else -1
    # Aufbau und Kabine
    b.rechteck(x - 5, 8, 11, 3, farbe)
    b.rechteck(x - 5, 10, 11, 1, dunkel)
    kx = x - 3 if s > 0 else x - 2
    b.rechteck(kx, 4 + neigt, 6, 5 - neigt, farbe)
    licht = (255, 246, 170) if an else (50, 60, 120)
    b.rechteck(kx + 1, 5 + neigt, 4, 2, licht)
    if an:                                              # die Fenster sind seine Augen
        auf = (f + 17 * n) % 48 > 3
        for dx in (1, 3):
            b.rechteck(kx + dx + (1 if s > 0 else 0), 5 + neigt + (0 if auf else 1), 1, 2 if auf else 1, (40, 30, 80))
    # der Arm
    (ax, ay), (sx, sy) = arm(f, n)
    dx0, dy0 = x + 4 * dreh, 8
    e = (dx0 + ax * dreh, dy0 - ay)
    z = (dx0 + sx * dreh, dy0 - sy)
    strich(b, [(dx0, dy0), e], farbe, 2)
    strich(b, [e, z], dunkel, 2)
    q = -1 if dreh < 0 else 1
    b.rechteck(round(z[0]) - 1, round(z[1]) + 1, 4, 2, KETTE_H)
    b.setze(round(z[0]) + (2 if q > 0 else -1), round(z[1]) + 3, KETTE_H)


def extra(bild, f, leer):
    an = f >= WACH and not (WACH <= f < WACH + 8 and (f // 2) % 2)
    fest = f >= FEST
    if fest:                                            # das Herz glüht zwischen den Armen
        gross = (f // 8) % 2
        z = [".rr.rr.", "rrrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."]
        for dy, r in enumerate(z):
            for dx, c in enumerate(r):
                if c == "r":
                    bild.setze(29 + dx, 7 + dy - gross, (255, 60, 110) if dy or dx % 3 else (255, 170, 200))
    for n, s in ((0, 1), (1, -1)):
        x = 32 - s * 19
        dreh = s
        if TANZT <= f < HERZ:
            u = f - TANZT
            if u < 56:                                  # zum Drehen rücken sie zur Mitte, damit die Arme Platz haben
                x += s * round(5 * min(weich(u, 0, 12), 1 - weich(u, 48, 56)))
            else:
                x += s * round(2 * math.sin((u - 56) * math.pi / 16))
            w = math.cos(max(0, u - 12) * 2 * math.pi / 38) if 12 <= u < 50 else 1
            dreh = s * w
        elif f >= HERZ:
            x += s * 3 * weich(f, HERZ, FEST - 6)
        neigt = 2 if NEIGT + 8 <= f < NEIGT + 24 else 0
        bagger(bild, x, f, n, dreh, an, neigt)
    if TANZT <= f < HERZ:
        note(bild, f, 31, 2, (255, 235, 120), 22)
        if TANZT + 20 <= f < TANZT + 44:
            note(bild, f + 11, 25, 4, (130, 220, 255), 22)
            note(bild, f + 6, 37, 4, (255, 150, 210), 22)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)
