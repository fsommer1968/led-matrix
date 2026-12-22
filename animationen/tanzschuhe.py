"""Zwei rote Schuhe tanzen in der Silvesternacht ganz allein durch den Schnee, der Hund schlüpft neugierig hinein, und sie tanzen mit ihm davon, dass die Ohren fliegen. Erschöpft plumpst er heraus, da schlüpfen zwei kleine Mäuse hinein, jede in einen, und tanzen miteinander."""
import math

from szene import szene
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "tanzschuhe"
TITEL = "Die Tanzschuhe"
MODELL = "Opus 5.6"

NACHT = (22, 26, 100)
SCHUH, SCHUH_H, SOHLE = (255, 40, 60), (255, 170, 180), (255, 220, 90)
HUND = ["dd.wwww.dd", "ddwwwwwwdd", "ddwkwwkwdd", ".dwwkkwwd.", "..wwrrww..", "..wwwwww..", ".wwwwwwww.", "w.wwwwww.w", "..ww..ww.."]
FLIEGT = ["d..wwww..d", "ddwwwwwwdd", ".dwkwwkwd.", "..wwkkww..", "w.wwrrww.w", ".wwwwwwww.", "..wwwwww..", "..wwwwww..", "..ww..ww.."]
SITZT = ["...wwww...", ".dwwwwwwd.", "ddwswwswdd", "ddwwkkwwdd", "d.wwrrww.d", ".wwwwwwww.", "wwwwwwwwww", "ww.wwww.ww"]
HF = {"w": (250, 236, 208), "d": (196, 118, 62), "k": (28, 18, 44), "r": (255, 110, 130), "s": (28, 18, 44)}
SOLO, KOMMT, DRIN, RAUS, SITZ, MAEUSE, PAAR, ENDE = 6, 44, 74, 146, 158, 166, 188, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def schuh(bild, x, y, links=False):
    """Roter Schuh, 5 breit und 3 hoch, Spitze nach rechts (oder links); Sohle auf Zeile y."""
    x, y, r = round(x), round(y), -1 if links else 1
    for k, zeile in enumerate(("rr...", "rrrhr", "yyyyy")):
        for i, c in enumerate(zeile):
            if c != ".":
                bild.setze(x + r * (i - 2), y - 2 + k, {"r": SCHUH, "h": SCHUH_H, "y": SOHLE}[c])


def note(bild, x, y, c):
    x, y = round(x), round(y)
    bild.rechteck(x, y + 2, 2, 2, c)
    bild.rechteck(x + 1, y, 1, 3, c)
    bild.setze(x + 2, y, c)


def tanz(f):
    """(Mitte, Höhe links, Höhe rechts, Drehung) der beiden Schuhe beim Tanzen."""
    x = 32 + 13 * math.sin((f - DRIN) * 0.087)
    a = abs(math.sin(f * math.pi / 8))
    return x, a


def extra(bild, f, leer):
    # Feuerwerk hinter allem
    for t, x, y, c in ((DRIN + 6, 6, 4, 0), (DRIN + 26, 58, 4, 1), (DRIN + 46, 6, 4, 2), (PAAR + 4, 41, 3, 1), (PAAR + 22, 5, 3, 0), (PAAR + 40, 41, 3, 2)):
        strahlen(bild, f, t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[c], 4 if t < RAUS else 3, NACHT, 26)
    # Musik liegt in der Luft
    if f < RAUS or f >= PAAR:
        for k, c in enumerate(((255, 220, 80), (110, 230, 255), (255, 140, 220))):
            u = (f + 22 * k) % 66
            if 6 < u < 40 and f > 10:
                note(bild, (16, 45, 31)[k] + 2 * math.sin(u * 0.3), 7 - u // 6 if u // 6 < 7 else 0, c)
    a = math.sin(f * math.pi / 8)
    hl, hr = 2.5 * max(0, a), 2.5 * max(0, -a)          # abwechselnd steppt links und rechts
    if f < DRIN:                                        # die Schuhe tanzen allein
        x = -8 + 40 * weich(f, SOLO, KOMMT) if f < KOMMT else 32
        if f >= KOMMT + 6:                              # sie halten an und warten
            hl = hr = 0
            if f % 14 < 5:
                hr = 1
        dreht = 20 < f < 30
        schuh(bild, x - 4, 13 - hl, links=dreht)
        schuh(bild, x + 4, 13 - hr, links=dreht)
        # der Hund kommt neugierig näher und springt hinein
        if f >= KOMMT - 14:
            if f < DRIN - 10:
                hx, y, z = 74 - 26 * weich(f, KOMMT - 14, DRIN - 12), 13 - (f // 4) % 2, HUND
            else:
                hx, y = bogen((f - DRIN + 10) / 10, 48, 13, 32, 11, 2)
                z = FLIEGT
            mal(bild, hx, y, z, HF)
        return
    if f < RAUS:                                        # der Hund tanzt, ob er will oder nicht
        x, _ = tanz(f)
        wild = f > DRIN + 30
        sprung = 1.5 * abs(math.sin(f * math.pi / 16)) if wild else 0
        dreht = (f // 9) % 4 == 3
        schuh(bild, x - 3, 13 - hl - sprung, links=not dreht)
        schuh(bild, x + 4, 13 - hr - sprung, links=dreht)
        z = list(FLIEGT if (f // 4) % 2 else HUND)
        if wild and (f // 8) % 2:
            z[2] = z[2].replace("k", "w")
        kipp = round(1.4 * math.sin(f * math.pi / 8))
        mal(bild, x + 0.5 + kipp * 0.5, 11 - sprung, z, HF, links=dreht)
        return
    # herausgeplumpst sitzt er da, ihm dreht sich alles
    x0, _ = tanz(RAUS)
    px = 52
    if f < SITZ:
        hx, y = bogen((f - RAUS) / (SITZ - RAUS), x0, 11, px, 13, 2)
        mal(bild, hx, y, FLIEGT, HF)
    else:
        z = list(SITZT)
        mal(bild, px + (0 if f > PAAR else (f // 5) % 2), 13, z, HF)
        if f < PAAR + 16:
            for k in range(3):
                w = f * 0.22 + k * 2.1
                bild.setze(px + 6 * math.cos(w), 3 + 1.5 * math.sin(w), (255, 235, 90))
    # die Schuhe rutschen auseinander, in jeden springt eine Maus
    q = weich(f, RAUS, SITZ)
    ax, bx = x0 - 3 + (17 - x0 + 3) * q, x0 + 4 + (29 - x0 - 4) * q
    if f >= PAAR:                                       # Paartanz: aufeinander zu, auseinander, im Kreis
        d = 6 + 3 * math.cos((f - PAAR) * 0.13)
        m = 23 + 3 * math.sin((f - PAAR) * 0.065)
        ax, bx = m - d, m + d
        ha, hb = 2 * abs(math.sin(f * math.pi / 9)), 2 * abs(math.sin(f * math.pi / 9 + 0.8))
    else:
        ha = hb = 0
    schuh(bild, ax, 13 - ha)
    schuh(bild, bx, 13 - hb, links=True)
    if f >= MAEUSE:
        p = (f - MAEUSE) / 16
        if p < 1:
            x1, y1 = bogen(p, -4, 13, 16, 10, 2)
            x2, y2 = bogen(p, 40, 13, 30, 10, 1.5) if p > 0.05 else (40, 13)
        else:
            x1, y1, x2, y2 = ax - 1, 10 - ha, bx + 1, 10 - hb
        maus(bild, x1, y1, f, schal=(110, 230, 140))
        maus(bild, x2, y2, f, links=True, schal=(120, 190, 255), versatz=9)
    if f >= PAAR + 12:                                  # ein Herz über dem Paar
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            bild.setze(m - 1 + dx, 0 + dy + (f // 12) % 2, (255, 60, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
