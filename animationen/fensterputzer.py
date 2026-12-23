"""Das große Fenster ist ganz grau vor Staub, und dahinter blitzt es nur trübe, da putzt die Maus Bahn für Bahn die Scheibe blank, und auf einmal strahlt das Feuerwerk hell und bunt herein. Beim letzten Streifen aber drückt sich von draußen das platte Gesicht des Katers an die Scheibe, und die Maus macht ihm auf."""

from basis import Bild
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _strahlen import strahlen
from _truhe import katersitzt

NAME = "fensterputzer"
TITEL = "Die Fensterputzerin"
MODELL = "Opus 5.6"

NACHT, STAUB, STAUB_H, STAUB_D = (8, 14, 66), (112, 104, 112), (150, 142, 150), (92, 84, 96)
HOLZ, HOLZ_D = (206, 124, 70), (140, 80, 56)
GESICHT = ["o.........o", "oo.......oo", "ooooooooooo", "ogggoooggoo", "ogkgoooggko", "ooooooooooo", "wwwwnnnwwww", "wwwwnnnwwww", "wwwwwkwwwww", ".owwwwwwwo.", "pp.......pp", "pp.......pp"]
GF = {"o": (255, 140, 40), "g": (120, 255, 120), "k": (20, 12, 36), "w": (255, 245, 230), "n": (255, 110, 150), "p": (255, 190, 200)}
ANFANG, TAKT, BAHN, STAUNT, MACHT_AUF, DRIN, ENDE = 14, 22, 12, 126, 146, 166, 254
KX = 56


def draussen(f, kater):
    b = Bild(NACHT)
    for t, x, y, c in ((-6, 9, 6, ((255, 90, 90), (255, 220, 90))), (18, 31, 6, ((90, 220, 255), (230, 250, 255))), (40, 13, 6, ((130, 240, 110), (255, 240, 120))),
                       (60, 40, 6, ((255, 110, 210), (255, 210, 240))), (84, 22, 6, ((255, 170, 50), (255, 90, 80))), (104, 9, 6, ((110, 180, 255), (240, 120, 255))),
                       (122, 35, 6, ((255, 220, 70), (255, 120, 60))), (144, 18, 6, ((255, 90, 120), (255, 200, 120))), (162, 34, 6, ((110, 240, 140), (250, 255, 170))),
                       (184, 10, 6, ((255, 120, 220), (255, 220, 250))), (200, 28, 6, ((255, 210, 60), (255, 100, 70))), (222, 14, 6, ((90, 210, 255), (240, 250, 255)))):
        strahlen(b, f, t, x, y, c, r=6, grund=NACHT)
    if kater:
        z = list(GESICHT)
        if f % 34 < 3:
            z[3] = z[4] = "ooooooooooo"
        mal(b, KX + 0.5, 13, z, GF)
    return b


def extra(bild, f, leer):
    aussen = draussen(f, f < MACHT_AUF + 6)
    # wie weit ist die Scheibe geputzt?
    bahn = (f - ANFANG) // TAKT
    unten = 1 + 12 * weich((f - ANFANG) % TAKT, 4, TAKT - 4) if f >= ANFANG else 0
    for y in range(1, 13):
        for x in range(1, 63):
            k = (x - 1) // BAHN
            k = min(4, k)
            sauber = k < bahn or k == bahn and y < unten
            c = aussen.px[y][x]
            if not sauber:
                hell = sum(c) > 330
                c = STAUB_H if hell else STAUB
                if (x * 5 + y * 7) % 23 == 0:
                    c = STAUB_D
            bild.px[y][x] = c
    # Rahmen und Fensterbrett
    for b in (bild, leer):
        if b is leer:
            b.rechteck(0, 0, 64, 16, STAUB)
        b.rechteck(0, 0, 64, 1, HOLZ)
        b.rechteck(0, 0, 1, 14, HOLZ)
        b.rechteck(63, 0, 1, 14, HOLZ)
        b.rechteck(0, 13, 64, 1, (240, 170, 110))
        b.rechteck(0, 14, 64, 2, HOLZ_D)
    offen = weich(f, MACHT_AUF, MACHT_AUF + 10)
    if f < MACHT_AUF:
        bild.rechteck(48, 1, 1, 12, HOLZ)               # der Flügel des Fensters
        bild.setze(49, 7, (255, 230, 100))
    else:
        bild.rechteck(48, 1, 1, 12, HOLZ)
        if offen < 1:
            bild.rechteck(62 - round(13 * (1 - offen)), 1, 1, 12, (240, 170, 110))
        bild.rechteck(61, 1, 2, 12, (240, 170, 110))
    # der Kater kommt herein
    if f >= MACHT_AUF + 6:
        froh = f > DRIN + 10
        katersitzt(bild, KX - 1, 12, f, augen="zu" if froh and (f // 14) % 3 == 0 else "links")
        if f < DRIN + 30:                               # er ist noch ganz verschneit
            bild.rechteck(KX - 3, 3, 5, 1, (255, 255, 255))
    # die Maus mit dem Wischer
    if f < ANFANG + 5 * TAKT:
        k = min(4, max(0, bahn))
        u = (f - ANFANG) % TAKT if f >= ANFANG else 0
        mx = 4 + BAHN * (k + (weich(u, TAKT - 4, TAKT) if k < 4 else 0)) + (1 if k == 4 else 0)
        wx = 1 + BAHN * k + BAHN // 2
        wy = unten if f >= ANFANG else 6
        bild.linie(round(mx) + 2, 10, wx, round(wy), (255, 225, 150))
        breit = BAHN if k < 4 else 13
        bild.rechteck(1 + BAHN * k, min(12, round(wy)), breit, 1, (120, 230, 255))
        maus(bild, mx, 12, f)
    else:
        mx = 53 - 11 * weich(f, STAUNT - 2, STAUNT + 8)
        schreck = STAUNT <= f < MACHT_AUF - 8
        maus(bild, mx, 12 - (huepft(f, 1, 8) if f > DRIN + 10 else 0), f, links=f > DRIN)
        if schreck:
            ausruf(bild, 44, 1, (255, 90, 90))
    if f >= DRIN + 14:
        herzen(bild, f, DRIN + 14, ((44, 4),), farbe=(255, 90, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 190)
