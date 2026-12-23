"""Eule und Hahn teilen sich ein Bett, geht die Sonne auf, so steht er auf und sie legt sich hinein, geht der Mond auf, so ist es umgekehrt, und nie haben sie sich gesehen. In der Silvesternacht aber weckt das Feuerwerk den Hahn, da steht sie vor ihm, und die beiden staunen sich an und schauen zusammen vom Bett aus zu."""
from szene import szene
from _allerlei import sonne
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import bogen
from _flohmarkt import EULE, EULEF, eule, hahn
from _form import mal
from _raffen import gerafft
from _stell import bluete, mischen
from _zutaten import zett

NAME = "schichtwechsel"
TITEL = "Eule und Hahn teilen sich ein Bett"
MODELL = "Opus 5.6"

NACHT, TAG = (24, 28, 96), (92, 166, 250)
HOLZ, HOLZ_D, DECKE, DECKE_H = (226, 146, 84), (160, 92, 60), (250, 70, 90), (255, 150, 150)
KOPF_H = [".r.r..", ".rrr..", "wwwww.", "wwkkoo", "wwwwr."]
KHF = {"r": (240, 45, 60), "w": (255, 250, 240), "k": (90, 80, 110), "o": (255, 175, 40)}
MORGEN, H_AUF, E_REIN, KRAEHT, ABEND, E_AUF, H_REIN, KNALL, WACH, HOPS, ENDE = 34, 46, 60, 74, 94, 108, 122, 150, 158, 184, 254


def tag(f):
    return round(6 * (weich(f, MORGEN, MORGEN + 16) - weich(f, ABEND, ABEND + 16))) / 6


def himmel(f):
    return mischen(NACHT, TAG, tag(f))


def hinten(bild, f, leer):
    c = himmel(f)
    for b, q in ((bild, c), (leer, NACHT)):
        b.rechteck(0, 0, 64, 14, q)
        b.rechteck(0, 14, 64, 1, (225, 232, 250))
        b.rechteck(0, 15, 64, 1, (120, 136, 192))
    # Sonne und Mond ziehen über dem Bett vorbei
    if MORGEN < f < ABEND + 20:
        sonne(bild, 45, 24 - 20 * weich(f, MORGEN, MORGEN + 18) + 20 * weich(f, ABEND, ABEND + 18), f, r=2.6)
    m = 4 + 18 * weich(f, MORGEN - 8, MORGEN + 10) if f < 70 else 22 - 18 * weich(f, ABEND + 8, ABEND + 24)
    if m < 18:
        scheibe(bild, 45, m, 3, (255, 240, 180))
        scheibe(bild, 47, m - 1, 2.4, c)
    bild.rechteck(0, 14, 64, 1, (225, 232, 250))
    bild.rechteck(0, 15, 64, 1, (120, 136, 192))
    if tag(f) < 0.2:
        for x, y in ((3, 1), (32, 3), (55, 2)):
            bild.setze(x, y, (170, 180, 230))
    for t, x, y, fb in ((KNALL, 6, 5, (255, 90, 110)), (KNALL + 20, 6, 6, (110, 230, 255)), (KNALL + 42, 57, 5, (255, 220, 80)), (KNALL + 54, 6, 5, (255, 120, 220)), (KNALL + 66, 56, 6, (130, 240, 140)), (KNALL + 80, 6, 6, (255, 170, 60))):
        bluete(bild, f, t, x, y, fb, NACHT, 4)


def bett(b, belegt):
    b.rechteck(12, 4, 2, 10, HOLZ)
    b.rechteck(12, 3, 2, 1, HOLZ_D)
    b.rechteck(37, 7, 2, 7, HOLZ)
    b.rechteck(12, 12, 27, 1, HOLZ_D)
    b.rechteck(14, 9, 7, 3, (255, 255, 255))
    b.rechteck(20, 8 if belegt else 10, 17, 4 if belegt else 2, DECKE)
    b.rechteck(20, 8 if belegt else 10, 2, 4 if belegt else 2, DECKE_H)
    if belegt:
        for x in (26, 31):
            b.rechteck(x, 9, 2, 2, DECKE_H)


def extra(bild, f, leer):
    hahn_bett = f < H_AUF or H_REIN + 10 <= f < WACH
    eule_bett = E_REIN + 12 <= f < E_AUF
    bett(bild, hahn_bett or eule_bett)
    if hahn_bett:
        mal(bild, 17, 9, KOPF_H, KHF)
        zett(bild, f, 22, 3, (200, 210, 255))
    if eule_bett:
        z = list(EULE[:6])
        z[2], z[3] = "ewwewwe", "ekkokke"
        mal(bild, 17.5, 9, z, EULEF)
        zett(bild, f, 22, 3, (240, 246, 255))
    # der Hahn
    if H_AUF <= f < H_REIN + 10:
        if f < H_AUF + 12:
            x, y = bogen((f - H_AUF) / 12, 18, 9, 5, 13, 1)
        elif f < H_REIN:
            x, y = 5, 13
        else:
            x, y = bogen((f - H_REIN) / 10, 5, 13, 17, 9, 1)
        kraeht = KRAEHT <= f < KRAEHT + 8 or KRAEHT + 14 <= f < KRAEHT + 22
        hahn(bild, x, y, f, links=f < H_REIN, kraeht=kraeht, zu_=f >= H_REIN - 14)
    elif f >= WACH:                                     # er sitzt aufrecht im Bett
        hahn(bild, 19, 11 - (1 if (f // 9) % 2 and f > HOPS + 14 else 0), f, kraeht=WACH <= f < WACH + 18)
        bild.rechteck(20, 9, 17, 3, DECKE)
        bild.rechteck(20, 9, 2, 3, DECKE_H)
        for x in (26, 31):
            bild.rechteck(x, 10, 2, 1, DECKE_H)
    # die Eule
    if f < E_REIN + 12 or f >= E_AUF:
        zu_, weit, blick = False, False, 0
        if f < E_REIN:
            x, y = 57, 13
            zu_ = f > E_REIN - 16
        elif f < E_REIN + 12:
            x, y = bogen((f - E_REIN) / 12, 57, 13, 17, 9, 2)
            zu_ = True
        elif f < E_AUF + 12:
            x, y = bogen((f - E_AUF) / 12, 17, 9, 57, 13, 2)
        elif f < HOPS:
            x, y = 57, 13
            weit = WACH + 2 <= f
        else:                                           # jetzt schauen sie zusammen
            x, y = bogen((f - HOPS) / 12, 57, 13, 32, 8, 1)
            blick = 1
        eule(bild, x, y, f, zu_=zu_, weit=weit, blick=blick, froh=f > HOPS + 14)
    if WACH + 2 <= f < HOPS - 4:
        ausruf(bild, 27, 1, (255, 230, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
