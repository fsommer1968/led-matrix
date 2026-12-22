"""Das Kind wünscht sich einen winzigen roten Ball und flüstert es der Maus ins Ohr, die sagt es dem Kater weiter und der dem Bären, und in jeder Denkblase ist der Ball ein Stück größer. Da rollt der Weihnachtsmann einen herein, der fast bis zur Decke reicht, und das Kind thront jubelnd obendrauf."""
import math

from szene import szene
from _beiwerk import baer, ausruf, kind_sitzt
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, kind
from _manege import blase, herzen
from _raffen import gerafft
from _requisiten import santa
from _stell import zimmer
from _truhe import katersitzt, mausvorn

NAME = "stille_post"
TITEL = "Der Wunsch, der immer größer wird"
MODELL = "Opus 5.6"

WAND = (40, 76, 150)
ROT, ROT_H, STREIF = (240, 40, 60), (255, 150, 150), (255, 235, 120)
KX, MX, CX, BX = 49, 39, 28, 6                          # Kind, Maus, Kater, Bär
# (Blase erscheint, Blase verschwindet, Mitte, Halbmesser des Balls, Ort des Kopfes)
BLASEN = ((10, 44, 58, 3, 0.8, (52, 7)), (44, 80, 39, 4, 1.7, (39, 9)), (80, 116, 39, 4, 2.7, (32, 6)), (116, 152, 17, 5, 3.8, (11, 8)))
FLUESTERT = ((28, 44, KX - 4, 10), (64, 80, MX - 4, 10), (100, 116, CX - 6, 6))
ROLLT, HOPST, OBEN, ENDE = 156, 172, 186, 254
BALL = 47


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 100, 70), (104, 60, 56), 14)


def ball(b, x, y, r, dreh=0.0):
    if r < 1:                                           # winzig klein
        b.rechteck(round(x), round(y), 2, 2, ROT)
        return
    scheibe(b, x, y, r, ROT)
    if r > 2:
        for k in range(-int(r), int(r) + 1):            # ein heller Streifen zeigt, wie er rollt
            b.setze(x + k * math.cos(dreh), y + k * math.sin(dreh), STREIF)
        b.setze(x - r * 0.5, y - r * 0.5, ROT_H)
    elif r > 1:
        b.setze(x - 1, y - 1, ROT_H)


def extra(bild, f, leer):
    # der Bär
    froh = f > OBEN
    schreck = 116 <= f < 132 or ROLLT <= f < ROLLT + 18
    baer(bild, BX, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh, schreck=schreck)
    # der Kater
    nah = 2 if 100 <= f < 116 else 0
    katersitzt(bild, CX - nah, 13 - (huepft(f + 4, 2, 9) if froh else 0), f, augen="weit" if 80 <= f < 94 or ROLLT <= f < ROLLT + 18 else "links" if nah else "zu" if froh and (f // 9) % 2 else "auf")
    # die Maus
    nah = 2 if 64 <= f < 80 else 0
    mausvorn(bild, MX - nah, 13 - (huepft(f + 7, 3, 9) if froh else 0), f, froh=froh, schreck=44 <= f < 58)
    # drei Pünktchen: geflüstert
    for t0, t1, x, y in FLUESTERT:
        if t0 <= f < t1:
            for k in range(3):
                if (f // 3) % 4 > k:
                    bild.setze(x - 1 - k, y - 1 + k % 2, (255, 255, 255))
    for k, (t0, t1, x, y, r, kopf) in enumerate(BLASEN):
        if t0 <= f < t1:
            p = min(1, (f - t0 + 1) / 6)
            blase(bild, x, y, max(1, (r + 2.4) * p), max(1, (r + 1.2) * p), nach=kopf if p == 1 else None)
            if p == 1:
                ball(bild, x, y, r)
    # der Ball rollt herein, der Weihnachtsmann schiebt
    if f >= ROLLT:
        x = 70 - (70 - BALL) * weich(f, ROLLT, OBEN)
        r = 4.5
        s = round(math.sin(f * 0.16)) if f > OBEN + 6 else 0
        if x < 62:
            santa(bild, x + 11.5, 13, f, links=True, geht=f < OBEN - 2, froh=froh)
        ball(bild, x + s, 9, r, (x + s) * 0.24)
        if f < HOPST:
            kind(bild, KX, 13, f, froh=False)
            if f < HOPST:
                ausruf(bild, KX, 1)
        elif f < OBEN:
            px, py = bogen((f - HOPST) / (OBEN - HOPST), KX, 13, BALL, 6, 3)
            kind_sitzt(bild, px, max(6, py), f)
        else:
            kind_sitzt(bild, BALL + 0.5 + s, 6, f, froh=True)
            if (f // 7) % 2:                            # die Arme hoch
                bild.setze(BALL - 3 + s, 2, (245, 200, 165))
                bild.setze(BALL + 4 + s, 2, (245, 200, 165))
    else:
        nah = 2 if 28 <= f < 44 else 0
        kind(bild, KX - nah, 13, f, links=nah > 0)
    if froh:
        herzen(bild, f, OBEN + 4, ((34, 4), (17, 4)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)
