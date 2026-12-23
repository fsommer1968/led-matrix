"""Am Silvesterhimmel fehlen die Sterne, da nimmt der kleine Bär auf seiner Wolke den großen Streuer und schüttelt, und hier und da blinkt einer auf. Das geht ihm zu langsam, er schüttelt kräftiger, da fällt der Deckel ab, und alle Sterne purzeln auf einen Haufen, er erschrickt, doch da taucht die Maus aus der Wolke auf und pustet kräftig, und daraus wird die Milchstraße."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _truhe import Ausschnitt

NAME = "sternenstreuer"
TITEL = "Der Sternenstreuer"
MODELL = "Opus 5.6"

HIMMEL = (10, 14, 58)
WOLKE, WOLKE_D = (220, 230, 255), (140, 158, 214)
GOLD, HELL = (255, 214, 80), (255, 250, 210)
SX, SY = 19, 7                                          # hier rieselt es aus dem Streuer
STREUT, SCHNELL, AB, HAUFEN, PUSTET, STEHT, ENDE = 14, 84, 104, 130, 156, 196, 254
EINZEL = ((30, 3), (55, 5), (43, 2), (59, 11))
GROSS = ["..wwwwwwww....", ".wwwwwwwwwwww.", "wwwwwwwwwwwwww", ".dddddddddddd."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def stern(b, x, y, gross, an=True):
    b.setze(x, y, HELL if an else GOLD)
    if gross:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, y + dy, GOLD)


def band(k):
    """Ort des k-ten Sterns in der Milchstraße: ein schräges, unregelmäßiges Band."""
    x = 33 + (k * 29 / 41)
    quer = ((k * 7) % 5 - 2) * 0.9
    return x, 9 - (x - 33) * 0.21 + quer


def haufen(k):
    """Ort des k-ten Sterns im Haufen auf der unteren Wolke."""
    reihe = 0 if k < 15 else 1 if k < 27 else 2 if k < 36 else 3
    start = (0, 15, 27, 36)[reihe]
    breit = (15, 12, 9, 6)[reihe]
    return 41 - breit / 2 + (k - start), 11 - reihe


def streuer(b, x, y, wackelt, deckel, voll):
    """Streuer kopfüber, 7 breit und 7 hoch; unten der Deckel mit Löchern."""
    x, y = round(x), round(y + wackelt)
    b.rechteck(x - 2, y - 6, 5, 5, (120, 190, 240))
    b.rechteck(x - 2, y - 6, 5, 1, (200, 230, 255))
    if voll > 0:
        n = round(4 * voll)
        b.rechteck(x - 1, y - 1 - n, 3, n, GOLD)
    if deckel:
        b.rechteck(x - 2, y - 1, 5, 2, (214, 60, 90))
        b.setze(x - 1, y, (255, 250, 210))
        b.setze(x + 1, y, (255, 250, 210))


def extra(bild, f, leer):
    # die Wolken: links der Bär, unten rechts die Maus
    mal(bild, 9, 11, GROSS, {"w": WOLKE, "d": WOLKE_D})
    mal(bild, 34, 15, ["..wwwwwwwwwwwwwwwwwwww..", "wwwwwwwwwwwwwwwwwwwwwwww", ".wwwwwwwwwwwwwwwwwwwwww.", "..dddddddddddddddddddd.."], {"w": WOLKE, "d": WOLKE_D})
    # die ersten einzelnen Sterne
    for k, (zx, zy) in enumerate(EINZEL):
        t = STREUT + 6 + 16 * k
        if f >= t:
            x, y = bogen((f - t) / 14, SX, SY + 2, zx, zy, 0.7)
            stern(bild, x, y, k % 2 == 0, (f // 7 + k) % 3)
    # der Bär und sein Streuer
    schreck = AB + 4 <= f < PUSTET + 14
    froh = f >= STEHT
    baerchen(bild, 9, 7, f, staunt=schreck, froh=froh)
    schuettelt = STREUT <= f < AB
    tempo = 3 if f < SCHNELL else 1
    wackelt = -1 if schuettelt and (f // tempo) % 2 else 0
    voll = 1 - 0.25 * weich(f, STREUT, SCHNELL) - 0.75 * weich(f, AB, HAUFEN - 6)
    streuer(bild, SX, SY, wackelt, f < AB, voll)
    bild.rechteck(13, 5 + wackelt, 4, 1, (190, 114, 54))
    if f >= AB:                                         # der Deckel trudelt davon
        x, y = SX, SY + (f - AB) * 0.5
        if y < 18:
            bild.rechteck(round(x) - 2, round(y), 5, 2 if (f // 3) % 2 else 1, (214, 60, 90))
    # alle Sterne auf einmal: Haufen, dann Milchstraße
    for k in range(42):
        t = AB + 2 + k * 0.5
        if f < t:
            continue
        hx, hy = haufen(k)
        x, y = bogen((f - t) / 12, SX, SY + 1, hx, hy, 0.6)
        weg = PUSTET + 4 + (41 - k) * 0.4
        if f >= weg:
            bx, by = band(k)
            p = weich(f, weg, weg + 20)
            x, y = hx + (bx - hx) * p, hy + (by - hy) * p - 2 * math.sin(math.pi * p)
        funkelt = (f // 6 + k * 5) % 9 == 0
        stern(bild, x, y, f >= STEHT and k % 9 == 4, funkelt or k % 3 == 0)
    # die Maus taucht aus der unteren Wolke auf und pustet
    freut = f >= STEHT + 2
    auf = weich(f, HAUFEN, HAUFEN + 12)
    maus(Ausschnitt(bild, 0, 0, 63, 11), 26, 17 - 6 * auf - (huepft(f, 2, 8) if freut else 0), f, zu_=PUSTET <= f < PUSTET + 26 or freut and (f // 9) % 2)
    if PUSTET <= f < PUSTET + 26:
        for k in range(3):
            for q in range(4):
                bild.setze(30 + (f * 1.5 + 5 * k) % 9 + q, 7 + k - (q // 2), (190, 215, 255))
    if AB + 8 <= f < PUSTET - 4:
        ausruf(bild, 2, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
