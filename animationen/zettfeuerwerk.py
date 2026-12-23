"""Der Bär verschläft die Silvesternacht im Schnee, und aus seiner Nase steigt ein großes buntes Z nach dem anderen auf und bleibt am Himmel stehen. Um Mitternacht platzen sie der Reihe nach als Feuerwerk, die Mäuse klatschen, und der Bär schnarcht einfach das nächste."""
import math

from szene import szene
from _buehne import draussen, weich
from _form import mal
from _fundgrube import BAERLIEGT, BLF
from _gestalten import huepft, maus
from _naehkaestchen import grosses_z
from _raffen import gerafft
from _sammelsurium import hut
from _strahlen import strahlen

NAME = "zettfeuerwerk"
TITEL = "Das geschnarchte Feuerwerk"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 88)
Z = ((58, 4, (255, 90, 110)), (47, 4, (90, 190, 255)), (36, 4, (255, 210, 60)), (25, 4, (120, 230, 130)))
AB, TAKT, FLUG, KNALL, PAUSE, ENDE = 12, 26, 40, 146, 16, 254
NASE = (20, 11)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 3), (11, 1), (18, 5), (62, 8)):
            b.setze(x, y, (140, 154, 216))


def extra(bild, f, leer):
    # schlafender Bär, der Kopf liegt rechts
    z = list(BAERLIEGT)
    if (f // 14) % 2:
        z[1] = ".bbbbbbbbb."
    mal(bild, 10, 13, z, BLF, links=True)
    bild.rechteck(1, 13, 5, 1, (225, 232, 250))          # ein wenig zugeschneit
    hut(bild, 13, 9, "schlaf")                          # mit Schlafmütze
    # ein Z nach dem anderen steigt auf
    for k, (x, y, c) in enumerate(Z):
        t, platz = AB + TAKT * k, KNALL + PAUSE * k
        if t <= f < platz:
            p = weich(f, t, t + FLUG)
            zx = NASE[0] + (x - NASE[0]) * p
            zy = NASE[1] - 1 + (y - NASE[1] + 1) * min(1, p * 2.6) ** 0.8     # erst hinauf, dann über die Mäuse hinweg
            if f >= t + FLUG:
                zy += 0.6 * math.sin((f + 9 * k) / 8)
            wackelt = (f // 2) % 2 if platz - 10 <= f else 0
            grosses_z(bild, zx + wackelt, zy, c, 1 if p < 0.22 else 2)
        strahlen(bild, f, platz, x, 3, ((255, 250, 210), c), r=3, grund=HIMMEL, dauer=34)      # zwei Zeilen über den Mäuseohren
    # und noch eins, als wäre nichts gewesen
    t = 212
    if f >= t:
        p = weich(f, t, t + FLUG)
        grosses_z(bild, NASE[0] + 12 * p, NASE[1] - 1 - 6 * min(1, p * 2) ** 0.8, (230, 120, 255), 1 if p < 0.22 else 2)
    # drei Mäuse schauen zu
    jubel = f >= KNALL
    for n, x in enumerate((34, 44, 54)):
        maus(bild, x, 13 - (huepft(f, 1, 10, 4 * n) if jubel else 0), f, links=not jubel and f < 90, versatz=9 * n, zu_=jubel and (f // 9 + n) % 2 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
