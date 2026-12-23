"""Der Pinguin nimmt sein Partyhütchen ab und dreht es um, da plumpst ein Schneeball hinein, und es ist eine Eistüte. Bär und Maus machen es ihm nach, und der Schneeball der Maus ist größer als sie selbst, um Mitternacht regnet es buntes Konfetti als Streusel darauf, und alle drei schlecken."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen
from _figurinen import bogen, pinguin
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import bluete, zu

NAME = "huetchen_eis"
TITEL = "Partyhütchen mit Eis"
MODELL = "Opus 5.6"

HIMMEL = (34, 40, 132)
HUT = ["..a..", ".aaa.", ".bbb.", "aaaaa"]
FARBEN = ({"a": (255, 90, 120), "b": (255, 225, 90)}, {"a": (90, 210, 130), "b": (255, 240, 170)}, {"a": (255, 160, 50), "b": (255, 240, 170)})
KUGEL = [".www.", "wwwww", "wwwww"]
GROSS = ["..www..", ".wwwww.", "wwwwwww", "wwwwwww", ".wwwww."]
ORTE = (10, 31, 50)                                     # Pinguin, Bär, Maus
TUETE = (18, 39, 58)
DREHT = (22, 60, 92)
KNALL, SCHLECKT, ENDE = 140, 172, 256
BUNT = ((255, 70, 90), (255, 215, 60), (80, 190, 255), (255, 130, 220), (120, 235, 120))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for k, (x, y, c) in enumerate(((25, 4, (255, 90, 110)), (45, 3, (110, 230, 255)), (6, 3, (255, 220, 80)), (26, 3, (255, 130, 220)), (46, 4, (130, 240, 140)))):
        bluete(bild, f, KNALL + 13 * k, x, y, c, HIMMEL, 3)


def extra(bild, f, leer):
    # ein paar dicke Schneeflocken
    if f < KNALL:
        for k in range(5):
            y = (f * 0.25 + 7 * k) % 18 - 2
            if y < 13:
                bild.setze((13 * k + 3 + round(math.sin(f * 0.08 + k))) % 64, y, (220, 230, 255))
    for n in range(3):
        x, t = ORTE[n], DREHT[n]
        froh = f > KNALL + 4
        schleckt = f >= SCHLECKT and (f // 8 + n) % 2
        oben = (13 - 8, 13 - 7, 13 - 5)[n]              # Zeile über dem Kopf
        y = 13 - (1 if t + 26 <= f < t + 34 and (f // 3) % 2 else 0)
        dx = 1 if schleckt else 0
        if n == 0:
            pinguin(bild, x + dx, y, f, froh=froh)
        elif n == 1:
            z = list(BAERCHEN)
            if zu(f, 50, 14) or froh and (f // 9) % 2:
                z[2] = "bobbbob"
            mal(bild, x + dx + 0.5, y, z, BCF)
        else:
            maus(bild, x + dx, y, f, zu_=froh and (f // 9) % 2 == 0)
        if schleckt:                                    # die Zunge am Eis
            bild.rechteck(TUETE[n] - 4 + (n == 2), (7, 9, 10)[n], 2, 1, (255, 90, 130))
        # das Hütchen: auf dem Kopf, im Bogen herunter, umgedreht in der Pfote
        zx, zy = TUETE[n], 12
        if f < t:
            mal(bild, x + 0.5 + (n == 0), oben, HUT, FARBEN[n])
        elif f < t + 10:
            q = (f - t) / 10
            hx, hy = bogen(q, x + (n == 0), oben, zx, zy, 2)
            mal(bild, hx + 0.5, max(3, hy), HUT if q < 0.5 else HUT[::-1], FARBEN[n])
        else:
            mal(bild, zx + 0.5, zy, HUT[::-1], FARBEN[n])
        # der Schneeball
        ball = KUGEL if n < 2 else GROSS
        an = t + 26
        if t + 14 <= f:
            u = min(1, (f - t - 14) / 12)
            by = -2 + 10 * u * u
            stauch = 1 if an <= f < an + 3 else 0
            z = list(ball)
            if f > SCHLECKT + 10:                       # es wird kleiner geschleckt
                weg = min(len(z) - 2, (f - SCHLECKT - 10) // (28 if n < 2 else 16))
                z = z[max(0, weg):]
            mal(bild, zx + 0.5, by + stauch, z, {"w": (255, 255, 255)})
            if f >= an:
                hoch = len(z)
                breit = 2 if n < 2 else 3
                # Streusel bleiben kleben
                menge = min(7 if n == 2 else 4, max(0, (f - KNALL - 8) // 5))
                for k in range(menge):
                    sx, sy = ((-1, 0), (1, 1), (0, 1), (2, 0), (-2, 1), (0, 3), (2, 2))[k]
                    if sy < hoch and abs(sx) <= breit:
                        bild.setze(zx + sx, 8 - sy, BUNT[(k + n) % 5])
        if t + 26 <= f < t + 40 and n < 2:              # die anderen staunen
            ausruf(bild, 26 if n == 0 else 46, 3)
    # Konfetti
    if KNALL + 2 <= f < ENDE - 4:
        for k in range(10):
            y = (f - KNALL - 2) * 0.42 - 1.6 * k
            y = y % 17 - 1 if y >= 0 else -9
            if 0 <= y < 13:
                x = (k * 19 + 4 + round(math.sin(f * 0.15 + k))) % 64
                bild.setze(x, y, BUNT[k % 5])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
