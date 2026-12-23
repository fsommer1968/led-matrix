"""Der Kater trägt ein goldenes Glöckchen um den Hals, und sooft er sich an die Mäuse und ihren Käse anschleicht, klingelt es, und alle verschwinden im Loch, auch auf Zehenspitzen hilft es nichts. Traurig setzt er sich hin, da kommt die kleinste Maus heraus, stupst das Glöckchen an und tanzt dazu, und nun klingelt er im Takt, und alle Mäuse tanzen um ihn herum."""
from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, scheibe, weich
from _gestalten import maus
from _manege import herzen, note
from _raffen import gerafft
from _requisiten import kaese
from _stell import zimmer
from _truhe import kater, katersitzt, mausvorn

NAME = "glockenkater"
TITEL = "Das Glöckchen am Kater"
MODELL = "Opus 5.6"

WAND, LOCH = (40, 60, 146), (12, 12, 44)
GOLD, BAND = (255, 215, 60), (240, 40, 90)
S1, K1, FORT1, S2, K2, FORT2, SITZT, STUPST, TANZ, ENDE = 14, 38, 54, 74, 104, 118, 132, 164, 188, 254
LX = 56                                                 # das Mauseloch


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (216, 140, 84), (146, 88, 64))
    for b in (bild, leer):
        scheibe(b, LX, 11, 4, (190, 110, 80))
        scheibe(b, LX, 11, 3, LOCH)
        b.rechteck(LX - 4, 14, 9, 1, (216, 140, 84))
        b.rechteck(LX - 4, 15, 9, 1, (146, 88, 64))
        b.rechteck(LX - 3, 12, 7, 2, LOCH)
        b.rechteck(LX - 4, 12, 1, 2, (190, 110, 80))
        b.rechteck(LX + 4, 12, 1, 2, (190, 110, 80))


def glocke(b, x, y, f, klingelt):
    """Goldenes Glöckchen, 3 breit; beim Klingeln schwingt es und wirft Klangbögen."""
    x = round(x) + ((1 if (f // 3) % 2 else -1) if klingelt else 0)
    b.rechteck(x - 1, y, 3, 2, GOLD)
    b.setze(x, y - 1, GOLD)
    b.setze(x, y + 2, (255, 250, 210))


def klang(b, f, x, y):
    for s in (-1, 1):
        for r in (1, 2):
            if (f // 4 + r) % 2:
                for dy in (-1, 0, 1):
                    b.setze(x + s * (4 + 2 * r - abs(dy)), y + dy, (255, 240, 130))


def extra(bild, f, leer):
    # der Käse
    kaese(bild, 42, 13)
    # die Mäuse: beim Klingeln ins Loch, danach vorsichtig wieder heraus
    if f < K1:
        da = 1
    elif f < K2:
        da = 1 - weich(f, K1 + 2, K1 + 12) + weich(f, FORT1 + 10, FORT1 + 22)
    elif f < STUPST - 22:
        da = 1 - weich(f, K2 + 2, K2 + 12)
    else:
        da = 0
    fliehen = K1 + 2 <= f < K1 + 13 or K2 + 2 <= f < K2 + 13
    if f < SITZT:
        for n, x in enumerate((36, 48)):
            px = x + (LX - x) * (1 - da)
            if da > 0.02:
                maus(bild, px, 13 - ((f // 2) % 2 if fliehen else 0), f, links=(n == 1) if not fliehen else False, versatz=9 * n)
    if K1 + 2 <= f < K1 + 10 or K2 + 2 <= f < K2 + 10:
        ausruf(bild, 42, 2)
    # Augen im Loch
    if da < 0.05 and f < STUPST - 22 or SITZT <= f < STUPST - 20:
        if f % 40 > 4:
            for dx in (-2, 1):
                bild.setze(LX + dx, 11, (255, 255, 255))
                bild.setze(LX + dx, 13, (255, 255, 255)) if f > SITZT else None
    # der Kater schleicht zweimal heran
    if f < SITZT:
        if f < S2:
            x = 8 + 15 * weich(f, S1, K1) - 15 * weich(f, FORT1 + 4, S2 - 4)
            links, spitz = FORT1 + 4 <= f < S2 - 4, 0
        else:
            x = 8 + 16 * weich(f, S2, K2)
            links, spitz = False, 1 if f < K2 else 0
        geht = S1 <= f < K1 or FORT1 + 4 <= f < S2 - 4
        klingelt = K1 - 6 <= f < FORT1 or K2 - 4 <= f < FORT2
        if spitz:                                       # auf Zehenspitzen
            geht = (f // 8) % 2
            bild.rechteck(round(x) - 6, 13, 1, 1, (255, 140, 40))
            bild.rechteck(round(x) - 2, 13, 1, 1, (255, 140, 40))
        kater(bild, x, 13 - spitz, f, links=links, geht=bool(geht), augen="weit" if klingelt else "auf")
        gx = round(x) + (1 if not links else -1)
        bild.rechteck(gx - 3, 10 - spitz, 7, 1, BAND)
        glocke(bild, gx + (2 if not links else -2), 11 - spitz, f, klingelt)
        if klingelt:
            klang(bild, f, gx + 2, 11 - spitz)
            note(bild, round(x) + 7, 1 + (f // 4) % 2, GOLD)
        if spitz and (f // 12) % 2:
            tropfen(bild, f, round(x) + 6, 3, (190, 230, 255))
        return
    # er sitzt traurig da
    kx = 24
    tanz = f >= TANZ
    klingelt = STUPST <= f < STUPST + 12 or tanz
    wippt = huepft(f, 1, 8) if tanz else 0
    katersitzt(bild, kx, 13 - wippt, f, augen="zu" if f < STUPST - 6 and (f // 16) % 2 or tanz and (f // 12) % 2 else "auf", maul="zunge" if tanz else "zu")
    bild.rechteck(kx - 3, 10 - wippt, 7, 1, BAND)
    glocke(bild, kx, 11 - wippt, f, klingelt)
    if f < STUPST - 8:                                  # eine Träne
        u = f % 16
        if u < 11:
            bild.setze(kx - 3, 6 + u // 3, (150, 220, 255))
    if klingelt:
        klang(bild, f, kx, 11 - wippt)
    # die kleinste Maus traut sich heraus
    x = LX - (LX - 33) * weich(f, STUPST - 26, STUPST - 2)
    if STUPST - 26 <= f < TANZ:
        maus(bild, x - (2 if STUPST <= f < STUPST + 6 else 0), 13 - (huepft(f, 2, 7) if f >= STUPST + 6 else 0), f, links=True)
    if tanz:                                            # alle tanzen
        for n, (x0, von) in enumerate(((33, LX), (14, 14), (49, LX), (6, 6))):
            p = weich(f, TANZ + 6 * n, TANZ + 6 * n + 14)
            if n and p <= 0:
                continue
            px = von + (x0 - von) * p if n and von == LX else x0
            if von != LX and n:                         # die anderen kommen von links herein
                px = -6 + (x0 + 6) * p
            h = huepft(f + 5 * n, 2, 8) if p == 1 or n == 0 else 0
            mausvorn(bild, px, 13 - h, f, versatz=6 * n, froh=True)
        for n, (nx, c) in enumerate(((13, (150, 230, 255)), (36, (255, 235, 120)))):
            if (f // 12 + n) % 2:
                note(bild, nx, 2 + (f // 6) % 2, c)
        herzen(bild, f, TANZ + 20, ((49, 4),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
