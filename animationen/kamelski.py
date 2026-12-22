"""Das Kamel mit den drei Königen versinkt bei jedem Schritt tiefer im Schnee und kommt nicht voran, da bekommt es lange Skier unter die Füße. Es saust den Hang hinunter, fliegt über die Schanze und kommt genau vor der Krippe zum Stehen."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import weich
from _figurinen import stern
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _zutaten import puff

NAME = "kamelski"
TITEL = "Das Kamel auf Skiern"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (20, 28, 96), (226, 234, 252), (124, 142, 204)
KAMEL = ["y.y.y.y.y.y......", "yyy.yyy.yyy......", "hhk.iik.jjk..cc..", "rrr.bbb.ggg..ckcc", "rrrcbbbcggg..cccc", ".cccccccccc.ccc..", "cccccccccccccc...",
         "cccccccccccc.....", ".cc.cc..cc.cc....", ".cc.cc..cc.cc...."]
KF = {"y": (255, 215, 60), "h": (245, 200, 165), "i": (170, 108, 66), "j": (225, 170, 125), "k": (20, 14, 36), "r": (240, 50, 70), "b": (80, 150, 255), "g": (70, 205, 105), "c": (232, 180, 108)}
SKI = (255, 90, 170)
KX = 20                                                 # Bildspalte des Kamels
STECKT, BRINGT, ANGESCHNALLT, LOS, ABSPRUNG, LANDET, HALT, ENDE = 54, 62, 92, 104, 166, 190, 208, 254
FLACH, SCHANZE, KRIPPE, TAL = 40, 150, 226, 30                   # Orte auf der langen Bühne


def grund(x):
    """Zeile des Schnees an der Stelle x der Bühne (nach unten wachsend)."""
    if x < FLACH:
        return 0
    if x < SCHANZE:
        return 0.2 * (x - FLACH)
    if x < SCHANZE + 10:                                # die Schanze biegt sich nach oben
        return 22 - 0.35 * (x - SCHANZE)
    return TAL


def ort(f):
    """Ort und Höhe des Kamels auf der Bühne; Höhe None = steht auf dem Schnee."""
    if f < LOS:
        return 14 * min(1, f / STECKT), None
    if f < ABSPRUNG:
        p = (f - LOS) / (ABSPRUNG - LOS)
        return 14 + (SCHANZE + 6 - 14) * p ** 1.5, None
    if f < LANDET:
        p = (f - ABSPRUNG) / (LANDET - ABSPRUNG)
        return SCHANZE + 6 + 26 * p, 20 + (TAL - 20) * p - 16 * p * (1 - p)
    p = min(1, (f - LANDET) / (HALT - LANDET))
    return SCHANZE + 32 + (KRIPPE - 34 - SCHANZE - 32) * p * (2 - p), None


def stall(b, x, y, f):
    """Kleiner Stall mit Krippe; Mitte bei x, Boden auf Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 8, y - 6, 17, 7, (120, 66, 44))
    for k in range(3):
        b.rechteck(x - 4 - 2 * k, y - 9 + k, 9 + 4 * k, 1, (206, 130, 70))
    b.rechteck(x - 8, y - 6, 1, 7, (206, 130, 70))
    b.rechteck(x + 8, y - 6, 1, 7, (206, 130, 70))
    b.rechteck(x - 3, y - 1, 7, 1, (255, 215, 90))
    b.rechteck(x - 2, y, 5, 1, (206, 130, 70))
    b.rechteck(x - 2, y - 2, 2, 1, (245, 200, 165))
    b.rechteck(x, y - 2, 3, 1, (250, 250, 255))
    b.setze(x - 2, y - 3, (245, 200, 165))
    stern(b, x, y - 11, gross=False)


def hinten(bild, f, leer):
    kx, ky = ort(f)
    cam_x = kx - KX
    if ky is None:
        cam_y = grund(kx) - 13 - weich(f, LOS, LOS + 14) + weich(f, ABSPRUNG - 10, ABSPRUNG)
    else:                                               # im Flug bleibt der Blick beim Kamel
        cam_y = ky - 13 + 1.6 * math.sin(math.pi * (f - ABSPRUNG) / (LANDET - ABSPRUNG))
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    for x in range(64):
        y = round(grund(x + cam_x) - cam_y)
        if y < 16:
            bild.rechteck(x, y, 1, 1, SCHNEE)
            bild.rechteck(x, y + 1, 1, 15 - y, SCHATTEN)
    leer.rechteck(0, 13, 64, 1, SCHNEE)
    leer.rechteck(0, 14, 64, 2, SCHATTEN)
    for x, y in ((9, 2), (40, 1), (57, 4)):
        for b in (bild, leer):
            if b.hole(x, y) == NACHT:
                b.setze(x, y, (180, 190, 235))
    for tx in (70, 104, 136):                           # Tannen am Hang
        x, y = tx - cam_x, grund(tx) - cam_y
        for k in range(6):
            bild.rechteck(round(x) - k // 2, round(y) - 6 + k, 2 * (k // 2) + 1, 1, (240, 246, 255) if k == 0 else (0, 130, 80))
    if f >= LANDET - 14:
        stall(bild, KRIPPE - cam_x, TAL - cam_y - 1, f)
    neig = 0
    if LOS + 14 <= f < ABSPRUNG - 4:
        neig = 1
    elif ABSPRUNG - 4 <= f < ABSPRUNG + 12:
        neig = -1
    y = (grund(kx) if ky is None else ky) - cam_y - 1
    if f >= ANGESCHNALLT:                               # die Maus steigt hinten auf
        mx = 46 - (46 - KX + 12) * weich(f, ANGESCHNALLT, LOS + 2)
        maus(bild, mx, y - 1 - (2 if neig > 0 and f > LOS + 2 else 0) + (2 if neig < 0 else 0), f, links=f < LOS)
    kamel(bild, f, KX, y, neig)
    if f < ANGESCHNALLT:                                # der Schnee geht ihm bis zum Bauch
        for x in range(64):
            bild.setze(x, 13, SCHNEE)
        bild.rechteck(0, 14, 64, 2, SCHATTEN)
    # die Maus bringt die Skier
    if BRINGT <= f < ANGESCHNALLT:
        mx = 72 - 26 * weich(f, BRINGT, ANGESCHNALLT - 6)
        bild.rechteck(round(mx) - 15, 12, 12, 1, SKI)
        bild.rechteck(round(mx) - 14, 11, 12, 1, (255, 170, 210))
        maus(bild, mx, 12 - ((f // 3) % 2 if f < ANGESCHNALLT - 6 else 0), f, links=True)
    if ANGESCHNALLT - 2 <= f < ANGESCHNALLT + 10:
        puff(bild, KX, 12, f - ANGESCHNALLT + 2, 12, (240, 245, 255), 9)
    if STECKT - 2 <= f < STECKT + 20:
        frage(bild, 32, 0)
    if ABSPRUNG <= f < LANDET - 4:
        ausruf(bild, 38, 1)
    if LANDET <= f < LANDET + 10:
        for k in range(5):
            u = f - LANDET
            bild.setze(KX - 15 - k * 2 - u // 2, 11 - (k * 3 + u) % 5, (240, 246, 255))
    if LOS + 24 <= f < ABSPRUNG:                        # Schnee stiebt hinter den Skiern
        for k in range(3):
            u = (f + 3 * k) % 8
            bild.setze(KX - 14 - u, y - (u + 2 * k) % 5, (240, 246, 255))
    if f >= HALT + 6:
        herz(bild, 34, 2 + (f // 10) % 2)
        glanz(bild, f, KRIPPE - cam_x + 11, 4)


def kamel(b, f, x, y, neig):
    z = list(KAMEL)
    ski = f >= ANGESCHNALLT
    if not ski:                                         # stapft und sinkt mit jedem Schritt tiefer
        y += 1 + round(4 * min(1, f / STECKT)) - (1 if f < STECKT and (f // 5) % 2 else 0)
        if (f // 5) % 2 and f < STECKT:
            z[8] = z[9] = "cc..cc.cc..cc...."
    froh = f >= HALT
    if froh:
        y -= round(1.5 * abs(math.sin((f - HALT) * 0.3))) if f > HALT + 4 else 0
        if (f // 9) % 2:
            z[2], z[3] = "hhh.iii.jjj..cc..", "rrr.bbb.ggg..cccc"
    if f % 60 in (20, 21, 22):
        z[3] = "rrr.bbb.ggg..cccc"
    if neig == 0:
        mal(b, x, y - (1 if ski else 0), z, KF)
    else:                                               # am Hang kippt es ein wenig: Spalten verschieben sich
        x0 = round(x - 8.5)
        for sx in range(17):
            d = round(neig * (sx - 8) * 0.2)
            for k, zeile in enumerate(z):
                if zeile[sx] != ".":
                    b.setze(x0 + sx, round(y) - 10 + k + d, KF[zeile[sx]])
    if ski:
        for k in range(-15, 12):
            d = round(neig * (k + 0.5) * 0.2)
            b.setze(round(x) + k, round(y) + d, SKI)
        b.setze(round(x) + 12, round(y) - 1 + round(neig * 12 * 0.2), SKI)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 220)
