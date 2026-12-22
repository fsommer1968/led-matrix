"""Der Kuckuck in der großen Uhr hat Halsweh und bringt keinen Ton heraus, gleich ist Mitternacht, da setzt sich die Maus einen gelben Schnabel auf und klettert an der Kette hinauf. Die Klappe springt auf, und sie piepst aus voller Kehle, der Kater unten reibt sich die Augen, und der Kuckuck klatscht dazu."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _gestalten import MAUS as MAUSBILD, MF
from _stell import zimmer, zu
from _strahlen import strahlen
from _truhe import katersitzt

NAME = "kuckucksmaus"
TITEL = "Die Maus vertritt den Kuckuck"
MODELL = "Opus 5.6"

WAND = (44, 34, 110)
HOLZ, HOLZ_D, DACH, INNEN = (196, 112, 60), (140, 74, 50), (226, 60, 70), (40, 20, 50)
KUCKUCK = [".bbb...", "bbkbb..", "bbbbyyy", ".sssss.", "bbbbbb.", "wwbbbb.", ".bbbb.."]
KF = {"b": (110, 190, 255), "k": (20, 14, 40), "y": (255, 205, 60), "s": (255, 90, 110), "w": (70, 140, 230), "r": (200, 40, 70)}
UX, TX, DX, DY = 12, 15, 38, 8                          # Uhr, Klappe, Zifferblatt
AUF1, KRAECHZ1, KRAECHZ2, ZU1, SCHNABEL, KLETTERT, DRIN, ZWOELF, RUFT2, RUFT3, KLATSCHT, ENDE = 12, 20, 36, 54, 66, 78, 102, 114, 152, 180, 206, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (110, 60, 60), (64, 34, 44))
    for n in range(5):                                  # Mitternacht: links neben der Uhr funkelt es
        strahlen(bild, f, ZWOELF + 6 + 26 * n, 4, (6, 8, 5, 7, 6)[n], ((255, 250, 210), ((255, 90, 120), (120, 235, 140), (255, 205, 60), (110, 190, 255), (225, 120, 255))[n]), 3, WAND, 26)
    for b in (bild, leer):
        b.rechteck(UX, 3, 34, 11, HOLZ)                 # das Uhrenhaus
        b.rechteck(UX, 13, 34, 1, HOLZ_D)
        for k in range(3):
            b.rechteck(UX - 2 + 2 * k, 2 - k, 38 - 4 * k, 1, DACH)
        scheibe(b, DX, DY, 4.4, (255, 248, 225))
        for dx, dy in ((0, -4), (4, 0), (0, 4), (-4, 0)):
            b.setze(DX + dx, DY + dy, (150, 90, 60))


def zeiger(b, f):
    p = weich(f, 0, ZWOELF)
    for lang, von, bis, c in ((3.4, -50, 0, (40, 30, 80)), (2.2, -14, 0, (220, 40, 70))):
        w = math.radians(von + (bis - von) * p - 90)
        strich(b, [(DX, DY), (DX + lang * math.cos(w), DY + lang * math.sin(w))], c)
    b.setze(DX, DY, (40, 30, 80))


def note(b, x, y, c):
    x, y = round(x), round(y)
    b.rechteck(x + 1, y, 1, 4, c)
    b.setze(x + 2, y, c)
    b.setze(x, y + 3, c)


def kuckuck(b, x, y, f, schnabel=False):
    z = list(KUCKUCK)
    if zu(f, 40, 5) or schnabel:
        z[1] = "bbbbb.."
    if schnabel:
        z[1], z[2] = "bbbbbyy", "bbbbrr."
        z[3] = ".ssssyy"
    mal(b, x, y, z, KF)


def maus(b, x, y, f, schnabel=False, ruft=False, zu_=False):
    z = list(MAUSBILD)
    if zu_ or zu(f, 44, 8):
        z[2] = ".bbbba"
    mal(b, x, y, z, MF)
    if schnabel:                                        # gelber Papierschnabel, er klappt beim Rufen auf
        x, y = round(x), round(y)
        if ruft:
            b.rechteck(x + 2, y - 3, 3, 1, KF["y"])
            b.rechteck(x + 2, y - 2, 2, 1, KF["r"])
            b.rechteck(x + 2, y - 1, 3, 1, KF["y"])
        else:
            b.rechteck(x + 2, y - 2, 3, 1, KF["y"])
            b.rechteck(x + 2, y - 1, 2, 1, KF["y"])


def extra(bild, f, leer):
    zeiger(bild, f)
    # die Klappe: geschlossen aus Holz, offen dunkel dahinter
    offen = AUF1 <= f < ZU1 or KLETTERT + 18 <= f < DRIN + 4 or f >= ZWOELF
    bild.rechteck(TX - 1, 4, 16, 9, HOLZ_D)
    bild.rechteck(TX, 5, 14, 8, INNEN if offen else (222, 146, 84))
    if not offen:
        bild.rechteck(TX + 6, 5, 1, 8, HOLZ_D)
        bild.setze(TX + 5, 9, KF["y"])
        bild.setze(TX + 8, 9, KF["y"])
    # der Kuckuck krächzt
    if AUF1 <= f < ZU1:
        p = weich(f, AUF1, AUF1 + 5)
        kraechzt = KRAECHZ1 <= f < KRAECHZ1 + 9 or KRAECHZ2 <= f < KRAECHZ2 + 9
        kuckuck(bild, TX + 6 + p, 12 + (1 if f >= ZU1 - 8 else 0), f, schnabel=kraechzt)
        for t in (KRAECHZ1, KRAECHZ2):                  # nur graue Krümel statt Tönen
            u = f - t - 2
            if 0 <= u < 12:
                for k in range(3):
                    bild.setze(TX + 12 + k + u // 3, 8 + k + u * u // 26, (150, 150, 170))
    # die Kette links an der Uhr
    for y in range(3, 14):
        bild.setze(8, y, (255, 205, 60) if y % 2 else (180, 120, 40))
    # die Maus
    ruft = any(t <= f < t + 14 for t in (ZWOELF + 2, RUFT2, RUFT3)) or f > KLATSCHT and (f // 12) % 2
    hat = f >= SCHNABEL
    if f < KLETTERT:
        x, y = 3, 13
        if ZU1 <= f < SCHNABEL + 8:
            y -= huepft(f, 1, 6)
        x += 3 * weich(f, KLETTERT - 6, KLETTERT)
        maus(bild, x, y, f, schnabel=hat)
        if ZU1 + 2 <= f < SCHNABEL:                     # der Schnabel fällt ihr ein
            ausruf(bild, 3, 1)
    elif f < DRIN:
        p = weich(f, KLETTERT, KLETTERT + 18)
        q = weich(f, KLETTERT + 18, DRIN)
        maus(bild, 6 + 12 * q, 13 - 4 * p + 3 * q + (f // 3) % 2 * (p < 1), f, schnabel=True)
    elif f >= ZWOELF:
        vor = 2 * weich(f, ZWOELF, ZWOELF + 5) + (1 if ruft else 0)
        if f < KLATSCHT - 6:
            maus(bild, TX + 7 + vor, 12, f, schnabel=True, ruft=ruft)
        for k, t in enumerate((ZWOELF + 2, RUFT2, RUFT3)):
            for m in range(2):
                u = f - t - 6 * m
                if 0 <= u < 26:
                    note(bild, 48 + 3 * m - (u // 7) % 2, 9 - u * 0.33, ((255, 235, 120), (255, 140, 190), (130, 230, 255))[(k + m) % 3])
    # der Kuckuck schaut wieder heraus und klatscht
    if f >= KLATSCHT - 6 and f >= ZWOELF:
        p = weich(f, KLATSCHT - 6, KLATSCHT + 2)
        z = list(KUCKUCK)
        if (f // 5) % 2:
            z[4], z[5] = "bbbbbww", "bbbbww."
        if zu(f, 40, 5):
            z[1] = "bbbbb.."
        mal(bild, TX + 3.5, 12, z[: 7 - round(6 * (1 - p))], KF)       # er taucht links in der Klappe auf
        maus(bild, TX + 11 + (1 if ruft else 0), 12, f, schnabel=True, ruft=ruft)
    # der Kater staunt
    staunt = ZWOELF + 4 <= f < KLATSCHT
    katersitzt(bild, 57, 13 - (huepft(f, 1, 9) if f > KLATSCHT + 10 else 0), f, augen="links" if f < ZWOELF + 4 else "zu" if staunt and (f // 7) % 4 == 1 else "weit" if staunt else "auf")
    if ZWOELF + 28 < f < RUFT2 or RUFT2 + 28 < f < RUFT3:
        frage(bild, 50, 0)
    if f > KLATSCHT + 14:
        herz(bild, 50, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
