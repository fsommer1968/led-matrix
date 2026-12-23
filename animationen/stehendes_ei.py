"""Der Bär stellt das Ei auf die Spitze, doch es kippt um, er stellt es noch einmal hin, und es kippt nach der anderen Seite, auch der Hase bekommt es nicht zum Stehen. Da klopft die Maus ganz sacht an die Schale, unten kommen zwei Füßchen heraus, und das Ei steht von allein und spaziert davon, und oben schaut ein Küken heraus."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import SCHATTEN, SCHNEE, draussen, huepft, weich
from _figurinen import hase
from _gestalten import maus
from _kabinett import baerseit
from _manege import herzen
from _raffen import gerafft

NAME = "stehendes_ei"
TITEL = "Das Ei, das stehen kann"
MODELL = "Opus 5.6"

HIMMEL = (76, 146, 236)
SCHALE, TUPFEN = (255, 250, 236), (255, 130, 160)
EX = 30
# (stellt auf, lässt los, liegt) je Versuch und die Richtung, in die es kippt
VERSUCHE = ((14, 34, 46, 1), (54, 72, 84, -1), (100, 118, 130, 1))
MAUS_DA, KLOPFT, STEHT, GEHT, SCHLUEPFT, ENDE = 146, 162, 180, 192, 206, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def lage(f):
    """Kippwinkel des Eis: 0 = steht auf der Spitze, ±pi/2 = liegt."""
    w = math.pi / 2
    if f >= MAUS_DA:
        return w * (1 - weich(f, MAUS_DA + 4, KLOPFT))
    for k, (a, b, c, s) in enumerate(VERSUCHE):
        vorher = 1 if k == 0 else VERSUCHE[k - 1][3]
        if f < a:
            return w * vorher
        if f < a + 12:
            return w * vorher * (1 - weich(f, a, a + 12))
        if f < b:
            return 0.1 * math.sin(f * 1.2)
        if f < c:
            return s * w * ((f - b) / (c - b)) ** 2
    return w


def ei(b, a, hoch=0, dx=0):
    rx, ry = 3.1, 4.3
    ex = math.hypot(ry * math.cos(a), rx * math.sin(a))
    cx, cy = EX + 3.4 * a + dx, 13.6 - ex - hoch
    for y in range(-2, 15):
        for x in range(int(cx) - 7, int(cx) + 8):
            u, v = x - cx, y - cy
            p, q = math.cos(a) * u + math.sin(a) * v, -math.sin(a) * u + math.cos(a) * v
            breit = rx * (1 + 0.12 * q / ry)
            if (p / breit) ** 2 + (q / ry) ** 2 <= 1.04:
                fleck = math.hypot(p + 1, q - 1.6) < 1 or math.hypot(p - 1.2, q + 1.4) < 0.9
                b.setze(x, y, TUPFEN if fleck else SCHALE)
    return cx, cy


def extra(bild, f, leer):
    a = lage(f)
    dx, hoch = 0, 0
    if f >= STEHT:
        hoch = 2
        dx = 9 * weich(f, GEHT, GEHT + 34) if f >= GEHT else 0
        dx = 0
    hopst = huepft(f, 1, 6) if f >= GEHT else 0
    # Füßchen
    if f >= STEHT - 4:
        lang = 1 if f < STEHT else 2
        s = (f // 4) % 2 if f >= GEHT else 0
        for k, x in enumerate((EX - 1, EX + 1)):
            hebt = 1 if s == k and f >= GEHT else 0
            bild.rechteck(x, 9, 1, 5 - hebt, (255, 140, 20))
            if lang > 1:
                bild.setze(x + (1 if k else -1), 13 - hebt, (255, 140, 20))
    cx, cy = ei(bild, 0 if f >= STEHT else a, hoch + hopst, dx)
    if f >= SCHLUEPFT:                                  # oben schaut das Küken heraus
        oben = round(cy - 4.3)
        q = round(3 * weich(f, SCHLUEPFT, SCHLUEPFT + 8))
        bild.rechteck(EX - 3, oben, 7, 3, HIMMEL)
        bild.rechteck(EX - 2, oben + 3 - q, 5, q, (255, 220, 50))
        if q > 1:
            bild.setze(EX - 1, oben + 4 - q, (30, 20, 40))
            bild.setze(EX + 1, oben + 4 - q, (30, 20, 40))
        if q > 2:
            bild.setze(EX, oben + 5 - q, (255, 120, 20))
        for x in range(-3, 4):                          # der gezackte Rand
            bild.setze(EX + x, oben + 3 - (x % 2 == 0 and q < 3), SCHALE)
        bild.rechteck(EX - 2, oben - q + 2, 5, 1, SCHALE)
        bild.rechteck(EX - 1, oben - q + 1, 3, 1, SCHALE)
    # der Bär
    bx = 15 + 3 * (weich(f, 6, 14) - weich(f, 34, 44) + weich(f, 48, 54) - weich(f, 70, 76)) - 3 * weich(f, 70, 78)
    baerseit(bild, bx, 13 - (huepft(f, 1, 8) if f > SCHLUEPFT + 6 else 0), f, froh=f > SCHLUEPFT + 6)
    for t0, t1 in ((14, 34), (54, 72)):
        if t0 <= f < t1 - 2:                            # die Pfote hält
            bild.rechteck(round(bx) + 4, 8, 25 - round(bx) - 3 - 1, 2, (190, 114, 54))
    # der Hase
    hx = 53 - 14 * (weich(f, 88, 98) - weich(f, 124, 138))
    huepf = huepft(f, 2, 5) if 88 <= f < 98 or 124 <= f < 138 else huepft(f, 2, 8) if f > SCHLUEPFT + 6 else 0
    hase(bild, hx, 13 - huepf, f, froh=f > SCHLUEPFT + 6)
    if 100 <= f < 116:
        bild.rechteck(34, 9, round(hx) - 3 - 34, 1, (246, 246, 255))
    # Fragezeichen nach jedem Fehlversuch
    if 46 <= f < 54:
        frage(bild, 23, 0, (255, 235, 120))
    if 84 <= f < 98:
        frage(bild, 21, 0, (255, 235, 120))
    if 134 <= f < 148:
        frage(bild, 43, 0, (255, 235, 120))
    # die Maus kommt aus dem Schnee und klopft
    if f >= MAUS_DA - 8:
        q = weich(f, MAUS_DA - 8, MAUS_DA)
        mx = 45 - 7 * weich(f, KLOPFT - 9, KLOPFT) + 3 * weich(f, STEHT, STEHT + 8)
        klopf = 1 if KLOPFT <= f < STEHT - 6 and (f // 3) % 2 else 0
        maus(bild, mx - klopf, 18 - 5 * q - (huepft(f, 1, 6) if f > SCHLUEPFT + 6 else 0), f, links=True, zu_=f > SCHLUEPFT + 6 and (f // 9) % 2 == 0)
        bild.rechteck(36, 14, 14, 1, SCHNEE)
        bild.rechteck(36, 15, 14, 1, SCHATTEN)
        if klopf:
            for dy in (-2, 0, 2):
                bild.setze(36 + abs(dy) // 2, 6 + dy, (255, 235, 120))
    if STEHT <= f < GEHT + 6:
        ausruf(bild, 22, 0, (255, 235, 120))
        ausruf(bild, 47, 0, (255, 235, 120))
    if f >= SCHLUEPFT + 14:
        herzen(bild, f, SCHLUEPFT + 14, ((44, 4),), farbe=(255, 40, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
