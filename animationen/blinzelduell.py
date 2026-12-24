"""Eule und Kater starren sich mit riesigen Augen an, wer zuerst blinzelt, hat verloren. Der Schnee setzt sich ihnen auf die Köpfe, dem Kater tränen die Augen, und endlich kneift er sie zu, doch die Eule jubelt gar nicht, denn sie schläft längst mit offenen Augen und schnarcht."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe
from _form import oval
from _raffen import gerafft
from _spielkiste import vieleck
from _naehkaestchen import grosses_z

NAME = "blinzelduell"
TITEL = "Wer zuerst blinzelt"
MODELL = "Opus 5.6"

NACHT, WEISS = (20, 34, 110), (250, 252, 255)
ORANGE, CREME, ROSA, DUNKEL = (255, 140, 40), (255, 240, 220), (255, 110, 150), (24, 14, 44)
BRAUN, HELL, SCHNABEL = (206, 126, 70), (255, 214, 160), (255, 180, 40)
KX, EX = 15, 49                                         # Mitte des Katers und der Eule
SCHNEIT, TRAENT, KNEIFT, AUF, SIEHT, SCHLAFT, MIT, ENDE = 20, 74, 122, 142, 146, 158, 206, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)


def schneehaube(b, x, breit, hoch):
    """Schnee auf dem Kopf, wächst nach oben."""
    for k in range(round(hoch)):
        w = breit - 2 * k
        b.rechteck(x - w, 3 - k, 2 * w + 1, 1, WEISS)


def extra(bild, f, leer):
    schnee = 2.6 * min(1, max(0, (f - SCHNEIT) / 100)) + 0.4 if f >= SCHNEIT + 14 else 0
    zittert = (f // 2) % 2 if TRAENT + 10 <= f < KNEIFT else 0
    # der Kater
    x = KX + zittert
    for s in (-1, 1):
        vieleck(bild, [(x + s * 11.4, -0.6), (x + s * 11.4, 8), (x + s * 3.4, 3)], ORANGE)
        vieleck(bild, [(x + s * 10, 2), (x + s * 9.6, 5), (x + s * 7, 3.6)], ROSA)
    oval(bild, x, 10, 12, 7.4, ORANGE)
    schneehaube(bild, x, 5, schnee)
    oval(bild, x, 14, 5, 2.4, CREME)
    zu_ = KNEIFT <= f < AUF or f >= MIT
    for s in (-1, 1):
        ex = x + s * 6
        if zu_ and f < AUF:                             # fest zugekniffen
            for k in range(3):
                bild.setze(ex + s * (1 - k), 7 + k, DUNKEL)
                bild.setze(ex + s * (1 - k), 11 - k, DUNKEL)
                bild.setze(ex + s * (2 - k), 7 + k, DUNKEL)
                bild.setze(ex + s * (2 - k), 11 - k, DUNKEL)
        elif zu_:
            bild.rechteck(ex - 2, 9, 5, 1, DUNKEL)
            bild.setze(ex - 3, 8, DUNKEL)
            bild.setze(ex + 3, 8, DUNKEL)
        else:
            scheibe(bild, ex, 8.5, 3.6, WEISS)
            scheibe(bild, ex, 8.5, 2.6, (110, 236, 120))
            schaut = 1 if f < SIEHT or f > SIEHT + 6 else 0
            bild.rechteck(ex + schaut, 7, 2, 4, DUNKEL)
            bild.setze(ex + schaut - 1, 7, WEISS)
            if TRAENT + 24 <= f < KNEIFT:               # die Lider werden schwer
                bild.rechteck(ex - 3, 5, 7, 2, ORANGE)
        if TRAENT <= f < AUF:                           # Tränen laufen über die Backen
            u = (f + 7 * (s > 0)) % 14
            bild.rechteck(ex + s, 11 + u // 3, 2, 2, (120, 210, 255))
    bild.rechteck(x - 1, 12, 3, 1, ROSA)
    bild.setze(x, 13, ROSA)
    staunt = SIEHT + 6 <= f < MIT
    if staunt:
        bild.rechteck(x - 1, 14, 3, 2, (150, 20, 60))
    else:
        bild.rechteck(x - 1, 14, 3, 1, (150, 90, 110))
    # die Eule: rührt sich nicht
    atmet = (f // 16) % 2 if f >= SCHLAFT else 0
    for s in (-1, 1):
        vieleck(bild, [(EX + s * 11.4, 0), (EX + s * 11.4, 7), (EX + s * 5, 3)], BRAUN)
    oval(bild, EX, 10, 12, 7.4, BRAUN)
    schneehaube(bild, EX, 5, schnee)
    for s in (-1, 1):
        ex = EX + s * 5.5
        scheibe(bild, ex, 8.5, 4.8, HELL)
        scheibe(bild, ex, 8.5, 3.9, WEISS)
        px = math.floor(ex) - 1
        bild.rechteck(px - 1, 7, 4, 4, DUNKEL)
        bild.rechteck(px, 6, 2, 6, DUNKEL)
        bild.setze(px, 7, WEISS)
    bild.rechteck(EX - 1, 10, 3, 2, SCHNABEL)
    bild.setze(EX, 12, SCHNABEL)
    if f >= SCHLAFT:                                    # Schnarchblase am Schnabel und ein großes Z
        r = 0.8 + 1.4 * abs(math.sin((f - SCHLAFT) / 32 * math.pi))
        scheibe(bild, EX, 13.4, r, (170, 226, 255))
        bild.setze(EX - 1, 13, WEISS)
        u = (f - SCHLAFT) % 40
        if u < 34:
            grosses_z(bild, 32 + u // 17, 7 - u // 10, (210, 224, 255), 2 if u > 8 else 1)
    # Schneeflocken
    if SCHNEIT <= f < MIT:
        for k in range(9):
            fx, fy = (k * 23 + 5) % 64, ((f - SCHNEIT) * 0.4 + k * 6.7) % 20 - 2
            if fy < (f - SCHNEIT) * 0.4 and bild.hole(fx, fy) == NACHT:
                bild.setze(fx, fy, (200, 214, 255))
    if SIEHT + 6 <= f < SCHLAFT - 2:
        ausruf(bild, 32, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 182)
