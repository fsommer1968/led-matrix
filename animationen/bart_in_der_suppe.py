"""Der Weihnachtsmann rührt in seinem großen Suppentopf und merkt nicht, dass sein langer Bart hineinhängt. Der Bär kostet und findet ein Haar in der Suppe, er zieht daran und zieht und zieht, und drüben beugt sich der Weihnachtsmann immer tiefer über den Topf, bis es platsch macht, da bindet er sich den Bart mit einer roten Schleife hoch."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import strich
from _kabinett import baerseit
from _manege import herzen
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _stell import zimmer, zu
from _wunderkiste import geneigt, spritzer

NAME = "bart_in_der_suppe"
TITEL = "Der Bart in der Suppe"
MODELL = "Opus 5.6"

WAND = (30, 96, 120)
TOPF, TOPF_H, SUPPE = (96, 112, 190), (160, 180, 240), (255, 150, 40)
WEISS = (255, 255, 255)
KOSTET, HAAR, ZIEHT, PLATSCH, HOCH, SCHLEIFE, ENDE = 34, 56, 72, 142, 158, 184, 254
SX0 = 53


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def extra(bild, f, leer):
    # der Weihnachtsmann beugt sich vor
    p = weich(f, ZIEHT + 6, PLATSCH)
    ruck = 0.5 * math.sin(f * 0.9) if ZIEHT < f < PLATSCH else 0
    zurueck = weich(f, HOCH, HOCH + 12)
    SX = SX0 - 7 * p * (1 - zurueck)                    # er wird bis an den Topf gezogen
    weit = (-4 * p + ruck) * (1 - zurueck)
    tief = (1.5 * p + 1.5 * weich(f, PLATSCH - 3, PLATSCH + 2)) * (1 - zurueck)
    z = list(SANTA)
    auge = f >= PLATSCH + 8 and f < HOCH
    if zu(f, 50, 20) or auge or f > SCHLEIFE + 14 and (f // 11) % 2:
        z[4] = z[4].replace("k", "h")
    if f >= HOCH:                                       # die Suppe hängt im Bart
        z[7] = "rrwwwwr."
    # Kochlöffel zum Rühren
    if f < ZIEHT:
        r = 2 * math.sin(f * 0.3)
        strich(bild, [(SX - 4, 8), (36 + r, 5)], (236, 170, 96))
    geneigt(bild, SX, 13, z, SANTAF, weit, tief, links=True)
    # Topf
    bild.rechteck(24, 6, 17, 1, SUPPE)
    bild.rechteck(23, 7, 19, 1, TOPF_H)
    bild.rechteck(24, 8, 17, 5, TOPF)
    bild.rechteck(25, 13, 15, 1, (66, 76, 140))
    bild.rechteck(26, 9, 1, 3, TOPF_H)
    for k in range(3):                                  # es blubbert
        if (f // 7 + k) % 3 == 0:
            bild.setze(28 + 4 * k, 5, SUPPE)
    # der Bart hängt vom Kinn über den Rand in die Suppe
    kinn = (SX - 4 + weit * 0.42, 7 + tief * 0.45)
    if f < PLATSCH:
        strich(bild, [kinn, (min(kinn[0] - 1, 42), 5 + tief * 0.4), (min(38, kinn[0] - 2), 6)], WEISS, 2 if f < ZIEHT + 20 else 1)
    elif f >= HOCH + 4:
        n = 2 if f < SCHLEIFE else 0
        if n:
            strich(bild, [(SX - 4, 8), (SX - 5, 11)], WEISS, 2)
            strich(bild, [(SX - 5, 11), (SX - 5, 12)], SUPPE, 2)
        else:                                           # hochgebunden
            bild.rechteck(SX - 5, 7, 3, 2, WEISS)
            bild.rechteck(SX - 5, 10, 2, 2, WEISS)      # der Zopf unter der Schleife
            for dx, dy in ((-7, 8), (-7, 9), (-7, 10), (-6, 9), (-5, 9), (-4, 9), (-3, 8), (-3, 9), (-3, 10)):
                bild.setze(SX + dx, dy, (255, 40, 70))
    # der Bär kostet und zieht
    zug = weich(f, ZIEHT, PLATSCH - 6)
    bx = 13 - 6 * zug + 4 * weich(f, HOCH + 14, HOCH + 28)
    baerseit(bild, bx, 13, f, geht=ZIEHT < f < PLATSCH - 6, zu_=PLATSCH <= f < PLATSCH + 6, froh=f > SCHLEIFE)
    hand = (bx + 5, 8)
    if KOSTET <= f < ZIEHT:                             # Löffel mit Haar daran
        q = weich(f, KOSTET, KOSTET + 10) - weich(f, KOSTET + 14, HAAR)
        strich(bild, [hand, (hand[0] + 5, 7 + q - 2 * (1 - q))], (230, 230, 250))
    if HAAR <= f < ZIEHT:
        strich(bild, [(hand[0] + 5, 5), (25, 6)], WEISS)
    elif ZIEHT <= f < PLATSCH:                          # das Haar wird immer länger
        w = 0.5 * math.sin(f * 0.8)
        strich(bild, [(hand[0], 8), ((hand[0] + 24) / 2, 7 + w), (24, 5), (25, 6)], WEISS)
        for k in range(round(5 * zug)):                 # und liegt schon in Locken am Boden
            bild.rechteck(1 + round(bx) - 4 + 2 * k, 13 - k % 2, 2, 1, WEISS)
    if HAAR <= f < ZIEHT + 4:
        ausruf(bild, 22, 0, (255, 225, 90))
    for k in range(3):
        spritzer(bild, 32 + 3 * (k - 1), 6, f - PLATSCH - 2 * k, SUPPE, n=7, kraft=2.2 + 0.4 * k)
    if f >= SCHLEIFE + 14:
        herzen(bild, f, SCHLEIFE + 14, ((30, 3),), farbe=(255, 90, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
