"""Der Fuchs läuft durch die dunkle Winternacht, und wo sein buschiger Schwanz den Schnee streift, steigen Funken auf und werden am Himmel zu grünem Nordlicht. Da läuft das Fuchskind hinterher, und sein kleiner Schwanz malt ein rosa Herz dazu."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _form import mal
from _stell import stell, zu

NAME = "fuchsfeuer"
TITEL = "Das Fuchsfeuer"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (6, 10, 40), (170, 190, 235), (90, 110, 170)
GRUEN = ((90, 255, 170), (30, 200, 130), (14, 120, 96), (8, 60, 66))
ROSA = ((255, 190, 225), (255, 90, 170), (190, 40, 130))
KIND = ["......a.a", ".cc..aaaa", ".aaa.akan", "..aaaaacc", "..aaaaa..", "..d.d.d.."]
KIND_SITZT = [".....a.a.", ".....aaaa", ".....akan", "...aaacc.", "caaaaa...", ".aaad.d.."]
KF = {"a": (255, 125, 20), "c": (255, 255, 255), "k": (20, 10, 20), "n": (40, 20, 30), "d": (170, 70, 10)}
HERZ = [".xx...xx.", "xxxx.xxxx", "xxxxxxxxx", "xxxxxxxxx", ".xxxxxxx.", "..xxxxx..", "...xxx...", "....x...."]
HX, HY = 34, 1                                          # Mitte und oberste Zeile des Herzens
LAUF, WEG_, KLEIN, HALT, HERZT, ZURUECK, SITZT, ENDE = 12, 82, 92, 150, 110, 160, 190, 254


def fuchs_x(f):
    return -10 + 86 * min(1, max(0, (f - LAUF) / (WEG_ - LAUF)))


def klein_x(f):
    u = min(1, max(0, (f - KLEIN) / (HALT - KLEIN)))
    return -7 + 25 * u


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        for x, y in ((6, 9), (21, 11), (43, 10), (59, 8)):
            b.setze(x, y, (120, 130, 180))
    # das Nordlicht wächst hinter dem Fuchs her
    schwanz = fuchs_x(f) - 9
    t = f // 5
    for x in range(64):
        alt = (schwanz - x) / 14 if f < WEG_ else 9
        if alt <= 0:
            continue
        hell = min(1, alt)
        oben = 1.6 + 1.5 * math.sin(x * 0.17 + t * 0.12) + 0.8 * math.sin(x * 0.41 - t * 0.09)
        lang = round((5 + 1.4 * math.sin(x * 0.29 + t * 0.15)) * hell)
        for k in range(lang):
            c = GRUEN[min(3, int(4 * k / max(1, lang)))]
            if oben + k < 13:
                bild.setze(x, round(oben) + k, c)
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def funken(bild, f, x, farben, stark):
    for k in range(stark):
        p = ((f * 0.9 + 5 * k) % 20) / 20
        bild.setze(x - 9 * p + 1.4 * math.sin(p * 9 + k), 13 - 10 * p, farben[min(2, int(p * 3))])


def extra(bild, f, leer):
    # das rosa Herz im Nordlicht
    p = weich(f, HERZT + 18, HALT + 14)
    if p > 0:
        for dy, zeile in enumerate(HERZ):
            for dx, c in enumerate(zeile):
                x, y = dx - 4, dy - 3.5
                if math.hypot(x, y) > 6.2 * p:
                    continue
                rand = c == "." and any(0 <= dy + b < 8 and 0 <= dx + a < 9 and HERZ[dy + b][dx + a] == "x" for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                if c == "x":
                    innen = 0 < dx < 8 and 0 < dy < 7 and all(HERZ[dy + b][dx + a] == "x" for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                    bild.setze(HX + x, HY + dy, ROSA[0 if innen and (f // 12) % 3 == 0 and dy < 4 else 1])
                elif rand:
                    bild.setze(HX + x, HY + dy, NACHT)
        if p > 0.9:
            for y in range(9):                          # dunkler Saum, damit es sich abhebt
                for x in (-5, 5):
                    if y < 5:
                        bild.setze(HX + x, HY + y, NACHT)
    # der große Fuchs
    if f < WEG_ + 4:
        if f >= LAUF:
            x = fuchs_x(f)
            funken(bild, f, x - 9, GRUEN, 7)
            stell(bild, "fuchs", x, 13 - (f // 4) % 2, "geht", f // 4)
    elif f >= ZURUECK:
        q = weich(f, ZURUECK, SITZT)
        x = 74 - 23 * q
        if q < 1:
            stell(bild, "fuchs", x, 13 - (f // 4) % 2, "geht", f // 4, True)
        else:
            stell(bild, "fuchs", x, 13, "sitzt", 0, True)
    # das Fuchskind
    if f >= KLEIN:
        x = klein_x(f)
        if f < HALT:
            z = list(KIND)
            y = 13 - round(2 * abs(math.sin(f * 0.35)))
            if (f // 3) % 2:
                z[-1] = ".d..d..d."
            if f >= HERZT:
                for k in range(10):                     # rosa Funken fliegen vom Schwanz zum Herzen
                    q = ((f * 0.9 + 3 * k) % 30) / 30
                    if f - HERZT > 30 * q:
                        bild.setze(x - 5 + (HX - x + 5) * q, 10 - 6 * q - 5 * math.sin(math.pi * q) * (0.3 + 0.7 * (k % 2)), ROSA[k % 2])
        else:
            z = list(KIND_SITZT)
            y = 13 - (huepft(f, 1, 8) if f > SITZT else 0)
        if zu(f, 50):
            z[2] = z[2].replace("k", "d")
        mal(bild, x, y, z, KF)


bilder = szene("kammer", [], [eff("ausruf", KLEIN - 14, 12, 8, 7), eff("herz", SITZT + 14, 24, 24, 10)], ende=ENDE, hinten=hinten, extra=extra)
