"""Das Kind leuchtet mit der Taschenlampe durch den stockdunklen Dachboden, erst funkeln zwei Augen, doch das ist nur der Kater, dann steht ein großes weißes Gespenst im Lichtkegel und wackelt. Der Kater zieht mutig am Zipfel, das Tuch rutscht herunter, und darunter leuchtet der vergessene Christbaum."""
import math

from basis import Bild, mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _figurinen import kind, zittern
from _raffen import gerafft
from _truhe import baumlicht, kater

NAME = "dachboden"
TITEL = "Das Gespenst auf dem Dachboden"
MODELL = "Opus 5.6"

DUNKEL, WAND, BALKEN, BODEN = (6, 8, 40), (92, 66, 128), (150, 96, 70), (150, 84, 40)
TUCH, TUCH_D = (240, 244, 255), (176, 188, 236)
KX, GEIST = 6, 50                                       # Kind und Gespenst
AUGEN, KATZE, WEITER, SPUKT, MUTIG, ZIEHT, HELL, ENDE = 12, 34, 62, 80, 116, 136, 160, 250


def raum(b):
    """Der Dachboden, wie er bei Licht aussieht."""
    b.rechteck(0, 0, 64, 14, WAND)
    b.rechteck(0, 0, 64, 1, BALKEN)
    b.rechteck(0, 14, 64, 1, BODEN)
    b.rechteck(0, 15, 64, 1, (84, 44, 20))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, DUNKEL)


def geist(b, f, faellt):
    """Weißes Tuch über dem Baum, 17 breit; faellt = 0 (hängt) bis 1 (liegt am Boden)."""
    w = round(math.sin(f * 0.45) * 1.2) if SPUKT <= f < ZIEHT else 0
    oben = 1 + round(12 * faellt)
    for y in range(oben, 14):
        halb = (1, 3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 8, 8)[y - oben] if faellt < 0.05 else 5 + round(4 * faellt * (y - oben) / 12) + (y == 13) * 2
        dx = round(w * (13 - y) / 9) - round(10 * faellt)
        for x in range(-halb, halb + 1):
            falte = (x + 20) % 5 == 0 and y > 7
            b.setze(GEIST + x + dx, y, TUCH_D if falte else TUCH)
    if faellt < 0.05:
        d = round(w * 0.8)
        for ex in (-2, 2):
            b.rechteck(GEIST + ex + d + (0 if ex > 0 else -1), 4, 2, 3, (20, 14, 50))
        b.rechteck(GEIST - 1 + d, 9, 3, 2, (20, 14, 50))


def extra(bild, f, leer):
    # die Szene bei vollem Licht, der Kegel schneidet daraus ein Stück aus
    voll = Bild()
    raum(voll)
    frei = f >= ZIEHT + 8
    baumlicht(voll, GEIST, 3, 12, f, an=frei, voll=f > HELL)
    voll.rechteck(GEIST - 1, 2, 3, 1, (255, 225, 80))
    voll.rechteck(GEIST, 1, 1, 3, (255, 225, 80))
    fall = weich(f, ZIEHT, ZIEHT + 16)
    if fall < 1:
        geist(voll, f, fall)
    kx = 28 + 5 * weich(f, MUTIG, ZIEHT - 6) - 4 * weich(f, ZIEHT, ZIEHT + 14)
    zieht = ZIEHT - 8 <= f < ZIEHT + 14
    schreck = SPUKT + 4 <= f < MUTIG - 8
    kater(voll, kx - (zittern(f) if zieht else 0), 13 - (huepft(f, 2, 9) if f > HELL + 14 else 0), f, geht=MUTIG < f < ZIEHT - 6, augen="weit" if schreck else "auf")
    if fall >= 1:                                       # das Tuch liegt als Häufchen neben dem Kater
        voll.rechteck(35, 13, 8, 1, TUCH_D)
        voll.rechteck(36, 12, 5, 1, TUCH)
    licht = weich(f, ZIEHT + 10, HELL)
    # wohin die Lampe zeigt: Zeile am Ende des Kegels und Reichweite
    ziel = 9 + 3 * math.sin(f * 0.13) if f < KATZE - 8 else 8
    weit = 8 if f < KATZE - 8 else 8 + 26 * weich(f, KATZE - 8, KATZE) + 26 * weich(f, WEITER, SPUKT)
    if SPUKT <= f < SPUKT + 24:
        ziel += zittern(f) * 0.6
    lx, ly = KX + 5, 10
    for y in range(16):
        for x in range(64):
            c = voll.px[y][x]
            d = x - lx
            im = d >= 0 and d <= weit and abs(y - (ly + (ziel - ly) * d / 44)) <= 1 + d * (0.2 if f < WEITER else 0.17)
            if im:
                bild.px[y][x] = c
            elif licht > 0:
                bild.px[y][x] = mischen(DUNKEL, c, round(licht * 8) / 8)
    if AUGEN <= f < KATZE:                              # erst nur zwei Augen im Dunkeln
        if f % 26 > 3:
            for ex in (28, 32):
                bild.rechteck(ex, 8, 1, 2, (120, 255, 120))
    # das Kind mit der Taschenlampe
    erschrickt = AUGEN + 4 <= f < KATZE or SPUKT + 2 <= f < SPUKT + 26
    kind(bild, KX - (zittern(f) if erschrickt else 0), 13 - (huepft(f, 2, 9) if f > HELL + 10 else 0), f, froh=KATZE + 6 < f < WEITER or f > HELL + 10)
    if f < HELL + 10:
        bild.rechteck(KX + 3, 9, 2, 2, (255, 90, 60))
        bild.rechteck(KX + 5, 9, 1, 3, (255, 250, 190))
    if AUGEN + 4 <= f < KATZE - 6:
        ausruf(bild, 12, 1)
    if SPUKT + 2 <= f < SPUKT + 26:
        ausruf(bild, 12, 1)
    if f > HELL + 18:
        herz(bild, 16, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
