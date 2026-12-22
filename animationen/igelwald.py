"""Die Maus findet auf einem Hügel lauter kahle spitze Bäumchen und hängt an jedes eine bunte Kugel. Da bebt der Boden, der Hügel macht ein Auge auf und ist ein riesiger Igel, der sich über seinen Schmuck freut und mit der Maus auf der Nase davonspaziert."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft

NAME = "igelwald"
TITEL = "Der Wald auf dem Hügel"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (22, 34, 104), (228, 235, 252), (140, 156, 214)
STACHEL, STACHEL_H, FELL, FELL_D, KOPF = (190, 120, 70), (240, 190, 124), (150, 86, 54), (110, 60, 46), (250, 214, 166)
KUGELN = ((255, 60, 80), (255, 210, 50), (80, 180, 255), (255, 120, 210), (110, 230, 110), (255, 150, 40))
CX, HALB, HOCH = 25, 20, 7                              # Mitte, halbe Breite und Höhe des Hügels
KX = 47                                                 # Mitte des Kopfes
BAEUME = (10, 16, 22, 28, 34, 40)
HOPP = 19                                               # so lange braucht die Maus von Baum zu Baum
BEGINN, BEBT, AUGE, STEHT, FREUT, GEHT, ENDE = 14, 138, 158, 178, 192, 212, 254
IGELKOPF = ["..ff........", ".fcccc......", ".cccccc.....", "ccccwkcc....", "cccckkccccc.", "cccccccccckk", "ccccccccccck", ".ccrrccc...."]


def kuppe(x):
    """Zeilen über dem Boden an der Spalte x."""
    d = (x - CX) / HALB
    return HOCH * math.sqrt(1 - d * d) if abs(d) < 1 else 0


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, SCHNEE, SCH_D)
    for b in (bild, leer):
        for x, y in ((3, 2), (50, 3), (60, 1)):
            b.setze(x, y, (170, 180, 235))
    huegel(leer, 0, 0)


def huegel(b, dx, dy, fell=False):
    """Der Hügel: erst verschneit, dann kommen Fell und Stacheln zum Vorschein."""
    for x in range(CX - HALB, KX + 8):
        h = round(kuppe(x))
        if not fell and x > CX + 12:                    # unter dieser Schneewehe liegt der Kopf
            h = max(h, round(5 * math.sqrt(max(0, 1 - ((x - KX) / 9) ** 2))))
        if h > 0:
            b.rechteck(x + dx, 14 - h - dy, 1, h, FELL if fell else SCHNEE)
    if fell:
        for k in range(17):                             # ringsum lauter Stacheln, alle nach hinten gelegt
            x = CX - HALB + 2 + 2 * k
            y = 14 - round(kuppe(x)) - dy
            b.setze(x + dx - 1, y - 1, STACHEL_H)
            b.setze(x + dx, y, STACHEL_H)
            if kuppe(x) > 5:
                b.setze(x + dx, y + 4, STACHEL_H)
                b.setze(x + dx + 1, y + 5, STACHEL_H)
    for x in BAEUME:                                    # die kahlen Bäumchen
        fuss = 14 - round(kuppe(x)) - dy
        b.rechteck(x + dx - 1, fuss - 1, 3, 1, STACHEL)
        b.rechteck(x + dx, fuss - 3, 1, 2, STACHEL_H)


def extra(bild, f, leer):
    bebt = BEBT <= f < STEHT and (f // 2) % 2
    fell = f >= BEBT + 14
    hoch = round(1 * weich(f, STEHT - 8, STEHT + 6))
    weg = 12 * weich(f, GEHT, ENDE + 30) if f >= GEHT else 0
    dx = round(weg) + (1 if bebt else 0)
    schritt = (f // 6) % 2 if f >= GEHT else 0
    dy = hoch + (schritt if f >= GEHT else huepft(f, 1, 8) if f >= FREUT else 0)
    if fell and hoch:
        for n, x in enumerate((CX - 12, CX - 4, CX + 7, CX + 14)):
            v = (1 if (n % 2) == schritt else -1) if f >= GEHT else 0
            bild.rechteck(x + dx + v, 14 - hoch - 1, 3, hoch + 1, KOPF)
    huegel(bild, dx, dy, fell)
    if fell:                                            # der Kopf mit der spitzen Schnauze
        z = list(IGELKOPF)
        if f < AUGE or f >= FREUT and (f // 10) % 2:
            z[3] = "cccccccc...."
        if f < FREUT:
            z[7] = ".ccccccc...."
        mal(bild, KX + dx, 13 - dy, z, {"f": FELL_D, "c": KOPF, "w": (255, 255, 255), "k": (30, 18, 44), "r": (230, 70, 90)})
    if BEBT <= f < BEBT + 26:                           # der Schnee rutscht herunter
        u = f - BEBT
        for k in range(7):
            x = 6 + 6 * k
            y = 14 - kuppe(x) + (u - 8) * 0.5 + k % 3
            if u > 6 and y < 13:
                bild.rechteck(round(x), round(y), 3, 1, SCHNEE)
    # die Kugeln
    for n, x in enumerate(BAEUME):
        if f >= BEGINN + HOPP * n + 9:
            fuss = 14 - round(kuppe(x)) - dy
            w = round(math.sin(f * 0.5 + n)) if f < BEGINN + HOPP * n + 22 or bebt else 0
            c = KUGELN[n]
            if f >= FREUT and (f // 6 + n) % 4 == 0:    # jetzt leuchten sie
                c = tuple(min(255, k + 90) for k in c)
            bild.rechteck(x + dx + w, fuss - 5, 2, 2, c)
    # die Maus hüpft von Baum zu Baum
    n = min(5, max(0, (f - BEGINN) // HOPP))
    if f < BEGINN:
        x = -5 + 8 * f / BEGINN
        y = 13 - round(kuppe(x)) - (f // 3) % 2
    elif f < BEBT - 9:
        u = (f - BEGINN) % HOPP
        x0 = BAEUME[n] - 4
        x = x0 + 6 * weich(u, 11, HOPP)
        y = 13 - round(kuppe(x)) - (round(2 * math.sin(math.pi * (u - 4) / 8)) if 4 <= u < 12 else 0)
    elif f < STEHT:                                     # wackelt und staunt
        x, y = BAEUME[5] - 4 + dx, 13 - round(kuppe(BAEUME[5] - 4)) - dy
    elif f < FREUT:                                     # hüpft ihm auf die Nase
        p = weich(f, STEHT, FREUT)
        x = 36 + 16 * p + dx
        y = 7 + 2 * p - 2 * math.sin(math.pi * p) - dy
    else:
        x, y = 52 + dx, 9 - dy
    maus(bild, x, max(4, y), f, schal=(255, 80, 110), zu_=f >= FREUT and (f // 9) % 2 == 1)
    if BEBT + 4 <= f < AUGE + 14:
        ausruf(bild, 49, 0)
    if FREUT + 4 <= f < GEHT + 14:
        herz(bild, 59 + dx // 3, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
