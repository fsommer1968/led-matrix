"""Das Kind wirft einen Schneeball ins Eisloch und lacht, da kommt ein Arm heraus, der auch einen Schneeball hält, dann noch einer und noch einer, bis der Krake mit allen Armen zugleich wirft. Und als er fertig ist, steht da ein Schneemann, dem er vergnügt eine Möhre ansteckt."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, kind
from _form import strich
from _raffen import gerafft
from _stell import platzer

NAME = "krakenball"
TITEL = "Schneeballschlacht mit dem Kraken"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D, WASSER = (60, 130, 220), (240, 246, 255), (170, 196, 240), (18, 60, 150)
KRAKE, KOPF, KRAKE_H, NAPF = (150, 40, 170), (226, 96, 214), (255, 170, 240), (255, 190, 240)
KX, LOCH = 11, 47                                       # Kind, Mitte des Eislochs
WIRFT, TRIFFT, ARME, SCHLACHT, FERTIG, MOEHRE, ENDE = 22, 36, 54, 116, 168, 190, 254
SPITZEN = ((31, 7), (37, 3), (43, 1), (52, 1), (58, 3), (62, 7))        # Enden der sechs Arme


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCH_D)
        b.rechteck(LOCH - 9, 13, 19, 3, WASSER)


def ball(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, (252, 253, 255))
    bild.setze(x + 1, y + 1, (190, 206, 240))


def arm(bild, n, f, p, ziel=None):
    """Fangarm Nr. n, zu p (0 bis 1) aus dem Loch gestreckt; liefert den Ort der Spitze."""
    zx, zy = ziel or SPITZEN[n]
    fuss = LOCH - 6 + 2.4 * n
    zx += (1.2 * math.sin(f * 0.16 + n)) if not ziel else 0
    punkte = []
    for k in range(6):
        q = k / 5 * p
        x = fuss + (zx - fuss) * q ** 1.3 + 1.2 * math.sin(q * 6 + f * 0.12 + n) * q * (0 if ziel else 1)
        y = 13 + (zy - 13) * math.sin(q * math.pi / 2)
        punkte.append((x, y))
    strich(bild, punkte, KRAKE, 2)
    for k in (1, 3):
        x, y = punkte[k]
        bild.setze(round(x), round(y), NAPF)
    return punkte[-1]


def kopf(bild, y, f, froh):
    """Der Krake schaut aus dem Wasser."""
    scheibe(bild, LOCH, y, 4.5, KOPF)
    bild.rechteck(LOCH - 2, y - 4, 2, 1, KRAKE_H)
    if froh and (f // 9) % 2:
        for s in (-2, 2):
            bild.rechteck(LOCH + s - 1, y, 2, 1, (40, 14, 60))
    else:
        for s in (-2, 2):
            bild.rechteck(LOCH + s - 1, y - 1, 2, 2, (255, 255, 255))
            bild.setze(LOCH + s - 1, y, (30, 14, 50))
    if froh:
        bild.rechteck(LOCH - 1, y + 3, 2, 1, (90, 20, 90))
        bild.setze(LOCH - 2, y + 2, (90, 20, 90))
        bild.setze(LOCH + 1, y + 2, (90, 20, 90))


def wuerfe():
    """(Startbild, Arm) jedes Schneeballs der großen Schlacht."""
    return [(SCHLACHT + 4 * k, k % 6) for k in range(11)]


def extra(bild, f, leer):
    # der Krake
    if f >= ARME:
        froh = f >= FERTIG
        ky = 18 - round(9 * weich(f, SCHLACHT - 26, SCHLACHT - 10))
        for n, k in enumerate((0, 5, 2, 3, 1, 4)):      # ein Arm nach dem anderen
            t = ARME + 7 * n
            if f < t:
                continue
            p = weich(f, t, t + 10)
            ziel = None
            letzter = max([s for s, a in wuerfe() if a == k and f >= s], default=-99)
            holt = 0 <= f - letzter < 6
            if holt:                                    # der Arm schnellt nach vorn
                ziel = (SPITZEN[k][0] - 6, SPITZEN[k][1] + 1)
            if k == 0 and f >= FERTIG:                  # steckt dem Schneemann die Möhre an
                q = weich(f, FERTIG + 4, MOEHRE) - weich(f, MOEHRE + 4, MOEHRE + 20)
                ziel = (31 - 12 * q, 7)
            x, y = arm(bild, k, f, p, ziel)
            offen = [s for s, a in wuerfe() if a == k and s > f]
            if offen and p > 0.5 and not holt:
                ball(bild, x, max(1, y - 1))
            if k == 0 and FERTIG + 2 <= f < MOEHRE + 2:
                bild.rechteck(round(x) - 3, round(y), 3, 1, (255, 140, 30))
                bild.rechteck(round(x) - 1, round(y) + 1, 1, 1, (255, 140, 30))
        if ky < 17:
            kopf(bild, ky - (huepft(f, 1, 8) if froh else 0), f, froh)
    bild.rechteck(LOCH - 9, 14, 19, 2, WASSER)
    if f >= ARME and (f // 5) % 2:                      # kleine Wellen
        bild.rechteck(LOCH - 8, 14, 3, 1, (90, 160, 240))
        bild.rechteck(LOCH + 5, 14, 3, 1, (90, 160, 240))
    # das Kind, das nach und nach zum Schneemann wird
    treffer = sum(f >= s + 11 for s, _ in wuerfe())
    froh = TRIFFT + 2 <= f < ARME
    if f < FERTIG - 4:
        kind(bild, KX, 12 - (huepft(f, 2, 7) if froh else 0), f, froh=froh)
        if treffer:                                     # Schnee wächst an ihm hoch
            h = min(8, treffer)
            for k in range(h):
                halb = 4 if k < 5 else 3
                bild.rechteck(KX - halb, 12 - k, 2 * halb, 1, (252, 253, 255))
    else:
        w = (f // 2) % 2 if MOEHRE <= f < MOEHRE + 6 else 0
        scheibe(bild, KX + w, 9, 3.6, (252, 253, 255))
        scheibe(bild, KX + w, 4, 2.6, (252, 253, 255))
        bild.rechteck(KX - 3 + w, 12, 7, 1, (252, 253, 255))
        bild.rechteck(KX - 2 + w, 1, 5, 1, (235, 45, 60))
        bild.rechteck(KX - 1 + w, 0, 3, 1, (235, 45, 60))
        zu_ = (f // 12) % 4 == 0
        for dx in (-1, 1):
            bild.setze(KX + dx + w, 4, (24, 20, 50) if not zu_ else (190, 206, 240))
        bild.setze(KX + w, 8, (90, 100, 150))
        bild.setze(KX + w, 10, (90, 100, 150))
        if f >= MOEHRE:
            bild.rechteck(KX + 1 + w, 5, 4, 1, (255, 140, 30))
    if f < WIRFT:                                       # holt aus
        ball(bild, KX + 4, 6 - (1 if f > WIRFT - 8 else 0))
    elif f < TRIFFT:
        x, y = bogen((f - WIRFT) / (TRIFFT - WIRFT), KX + 4, 5, LOCH, 13, 4)
        ball(bild, x, max(1, y))
    if TRIFFT <= f < TRIFFT + 10:                       # platsch
        u = f - TRIFFT
        for k in range(-2, 3):
            bild.setze(LOCH + k * (1 + u * 0.4), 13 - 5 * math.sin(math.pi * u / 10) + abs(k), (200, 230, 255))
    if ARME + 8 <= f < SCHLACHT - 4 and (f // 6) % 4:
        ausruf(bild, KX, 0, (255, 240, 110))
    for n, (s, k) in enumerate(wuerfe()):               # und jetzt kommen sie alle
        if s <= f < s + 11:
            x0, y0 = SPITZEN[k]
            x, y = bogen((f - s) / 11, x0 - 3, max(2, y0), KX + 2, 6 + n % 4, 2)
            ball(bild, x, max(1, y))
        if f < s + 15:
            platzer(bild, f, s + 11, KX, 6 + n % 4, (255, 255, 255), 5, 7)
    if f >= MOEHRE + 14:
        herz(bild, 25, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
