"""Um Mitternacht regnet es Luftballons. Dann kommt der Igel vorbei und lässt einen nach dem anderen platzen."""
import math

from basis import GELB, ROT, WEISS, klein_text
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "ballonregen"
TITEL = "Der Ballonregen"
MODELL = "Opus 5.5"

AUF, LOS, AN = 44, 118, 218
FARBEN = [(255, 30, 30), (255, 200, 0), (0, 200, 80), (40, 120, 255), (255, 60, 220), (255, 120, 0), (0, 210, 220)]
BALLONS = [(8, 0), (16, 10), (25, 4), (33, 14), (42, 2), (50, 12), (57, 6)]
IGEL = [["...s.s.s...", "..sbsbsbs..", ".sbsbsbsbs.", "sbsbsbsbhh.", "sbbbbbbhhah", ".bbbbbbhhhn", "..f..f.f..."], ["...s.s.s...", "..sbsbsbs..", ".sbsbsbsbs.", "sbsbsbsbhh.", "sbbbbbbhhah", ".bbbbbbhhhn", "...ff.f.f.."]]
FI = {"s": (205, 170, 120), "b": (95, 55, 25), "h": (235, 190, 140), "a": (10, 10, 10), "n": (30, 10, 10), "f": (180, 120, 80)}


def igel_x(f):
    return round(zwischen(f, LOS, AN, -14, 66))


def ballon(bild, x, y, c, faden=True):
    bild.rechteck(x - 1, y - 2, 3, 5, c)
    bild.rechteck(x - 2, y - 1, 5, 3, c)
    bild.setze(x - 1, y - 1, WEISS)
    if faden:
        bild.setze(x, y + 3, c)


def extra(bild, f, leer):
    if f < AUF + 4:                             # das Netz unter der Decke
        for k, (x, v) in enumerate(BALLONS):
            bild.rechteck(x - 2, 0, 5, 2, FARBEN[k])
        for x in range(4, 62):
            bild.setze(x, 2, (190, 190, 205) if x % 2 else (110, 110, 130))
    ix = igel_x(f)
    for k, (x, v) in enumerate(BALLONS):
        t = AUF + v
        u = f - t
        if u < 0:
            if f >= AUF + 4:
                ballon(bild, x, 0, FARBEN[k], False)
            continue
        boden = 10
        fall = min(u * 0.22, boden)
        y = fall
        if fall >= boden:                       # hüpft leise nach
            w = u - boden / 0.22
            y = boden - abs(math.sin(w / 5)) * max(0, 3 - w * 0.08)
        xx = x + (math.sin(u / 7 + k) * 1.5 if fall < boden else math.sin(boden / 0.22 / 7 + k) * 1.5)
        xx = round(xx)
        # wann ist der Igel da?
        knall = next((g for g in range(LOS, AN) if igel_x(g) + 10 >= xx - 2), AN)
        if f < knall:
            ballon(bild, xx, round(y), FARBEN[k])
        elif f < knall + 9:
            r = 2 + (f - knall) * 0.5
            for j in range(8):
                bild.setze(xx + r * math.cos(j * math.pi / 4), 10 + r * math.sin(j * math.pi / 4), FARBEN[k] if j % 2 else WEISS)
    if LOS <= f < AN:
        bild.figur(ix, 7, IGEL[f // 5 % 2], FI)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 20, **R), P(AUF, 20, haltung="jubelt", bewegung="huepfen", **R), P(LOS - 6, 20, **R), P(LOS + 8, 20, **L), P(LOS + 50, 20, bewegung="wackeln", **R), P(AN - 4, 20, **R), P(250, 20)),
    fig("kind_pink", P(0, 46, **L), P(AUF, 46, haltung="jubelt", bewegung="huepfen", **L), P(LOS - 6, 46, **L), P(LOS + 40, 46, bewegung="wackeln", **L), P(LOS + 70, 46, **R), P(250, 46))],
    [eff("ausruf", LOS + 18, 16, 20, 0), eff("ausruf", LOS + 46, 16, 46, 0), eff("frage", AN + 2, 24, 20, 0), eff("frage", AN + 6, 24, 46, 0)], ende=250, extra=extra)
