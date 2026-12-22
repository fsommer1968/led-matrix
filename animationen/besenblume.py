"""Der Schornsteinfeger steckt seinen runden Besen in den ersten Schornstein und zieht ihn als rote Feuerwerksblume heraus, aus dem zweiten kommt er blau, aus dem dritten golden. Und auf dem Besen im vierten sitzt die verschlafene Eule und blinzelt."""
import math

from szene import szene
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "besenblume"
TITEL = "Die Besenblume"
MODELL = "Opus 5.6"

NACHT, DACH, SCHNEE = (30, 42, 130), (150, 56, 56), (232, 238, 255)
ZIEGEL, STIEL, BESEN = (226, 120, 84), (240, 190, 110), ((150, 140, 190), (214, 206, 240))
HUT = ["..kkkk.", "..kkkk.", ".kkkkkk"]
FEGER = ["..hhhh.", "..hehe.", "..hhhh.", ".rrrrr.", ".kkkkk.", ".kkgkk.", ".kkkkk.", "..k.k.."]
SF = {"k": (12, 10, 26), "h": (245, 205, 170), "e": (20, 16, 40), "r": (240, 50, 70), "g": (255, 215, 70)}
EULE = ["b.....b", "bbbbbbb", "bwwbwwb", "bwkokwb", "bbbbbbb", ".byyyb."]
EF = {"b": (196, 126, 80), "w": (255, 255, 255), "k": (20, 16, 40), "o": (255, 160, 40), "y": (246, 214, 160)}
SCHLOTE = (13, 28, 43, 58)                              # Mitte der vier Schornsteine
BLUMEN = (((255, 60, 80), (255, 170, 180)), ((60, 160, 255), (190, 235, 255)), ((255, 205, 50), (255, 250, 200)))
START, TAKT, ENDE = 10, 52, 254
# Ablauf je Schornstein: hingehen 0–10, Besen hinein 12–20, stochern bis 28, herausziehen 28–36, die Blume steigt


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        for x, y in ((2, 3),):
            b.setze(x, y, (150, 162, 230))
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, DACH)


def schlot(b, x):
    b.rechteck(x - 2, 9, 5, 5, ZIEGEL)
    b.rechteck(x - 3, 8, 7, 1, SCHNEE)


def blume(bild, x, y, farben, r, f):
    """Der Besen als Feuerwerksblume: acht kräftige Strahlen mit hellem Kern, die Spitzen glitzern abwechselnd."""
    x, y, r = round(x), round(y), int(r)
    for k, (dx, dy) in enumerate(((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))):
        lang = r if k % 2 == 0 else max(1, r - 1)
        for q in range(1, lang + 1):
            bild.setze(x + q * dx, y + q * dy, farben[1] if q == lang and (k // 2 + f // 8) % 2 else farben[0])
    bild.rechteck(x - 1, y - 1, 3, 3, farben[1])


def extra(bild, f, leer):
    n = min(3, max(0, (f - START) // TAKT))
    u = f - START - n * TAKT
    # fertige Blumen stehen am Himmel
    for k in range(3):
        v = f - START - k * TAKT - 28
        if v >= 0:
            p = weich(v, 0, 16)
            y = 9 - 4.6 * p
            blume(bild, SCHLOTE[k], y, BLUMEN[k], 1 + 4 * min(1, v / 12), f)
    # Schornsteinfeger geht von Schornstein zu Schornstein
    ziel = SCHLOTE[n] - 7
    von = SCHLOTE[n - 1] - 7 if n else -8
    p = weich(u, -10 if n == 0 else 0, 10) if f >= 2 else 0
    x = von + (ziel - von) * p
    geht = 0 < p < 1
    hoch = (f // 3) % 2 if geht else 0
    if n == 3 and u >= 46:
        hoch = huepft(f, 1, 9)
    staunt = n == 3 and 32 <= u < 46
    cx = SCHLOTE[n]
    fertig = u >= 32 and n < 3 or n == 3 and u >= 30
    if geht or u < 11:                                  # der Besen über der Schulter
        bild.linie(round(x) - 1, 10 - hoch, round(x) - 5, 3 - hoch, STIEL)
        blume(bild, x - 5, 2 - hoch, BESEN, 2, 0)
    elif not fertig:                                    # von oben in den Schornstein, stochern, wieder heraus
        tief = 8 * weich(u, 11, 19) - 9 * weich(u, 27, 34)
        if 19 <= u < 27:
            tief += 1.4 * math.sin((u - 19) * 1.6)
        kopf = round(3 + tief)
        bild.rechteck(cx, max(0, kopf - 9), 1, 9, STIEL)
        if u < 19:
            blume(bild, cx, kopf, BESEN, 2, 0)
        bild.rechteck(round(x) + 3, 7, cx - round(x) - 3, 1, SF["k"])       # der Arm hält den Stiel
        bild.rechteck(cx - 1, 6 + (u // 3) % 2, 1, 2, SF["h"])
    if n == 3 and u >= 28:                              # hier sitzt die Eule auf dem Besen
        q = weich(u, 28, 38)
        y = 14 - 7 * q
        z = list(EULE)
        if u < 50 and (u // 6) % 2 == 0 or zu(f, 41):
            z[2], z[3] = "bbbbbbb", "bkkokkb"
        mal(bild, cx + 0.5, y, z, EF)
    for sx in SCHLOTE:
        schlot(bild, sx)
    if 20 <= u < 29:                                    # es rumpelt und funkelt
        for k in range(3):
            c = BLUMEN[min(n, 2)][0] if n < 3 else (170, 160, 190)
            bild.setze(cx + 2 + k, 6 - (f + k * 2) % 4, c)
    z = list(FEGER)
    if geht and (f // 4) % 2:
        z[-1] = "...k..."
    if zu(f, 53) and not staunt:
        z[1] = "..hhhh."
    mal(bild, x + 0.5, 13 - hoch, z, SF)
    lupf = 2 if staunt and u < 40 else 0                # vor Staunen hebt es ihm den Zylinder
    mal(bild, x + 0.5, 5 - hoch - lupf, HUT, SF)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 240)
