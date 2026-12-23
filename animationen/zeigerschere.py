"""Vor dem neuen Jahr hängt ein langes rotes Band, Maus und Bär wollen es durchschneiden, doch keiner hat an die Schere gedacht, die Maus zieht daran, und der Bär beißt hinein, und es hält. Da schlägt es zwölf, die beiden Zeiger springen aus der Uhr und klappen auf und zu wie eine Schere, schnipp, das Band fällt, und dahinter beginnt das Feuerwerk."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _strahlen import strahlen

NAME = "zeigerschere"
TITEL = "Die Zeigerschere"
MODELL = "Opus 5.6"

NACHT = (16, 18, 80)
ROT, ROT_D = (240, 40, 70), (170, 16, 50)
GOLD, BLATT, STAHL = (255, 205, 60), (250, 250, 255), (90, 160, 255)
ZIEHT, BEISST, RATLOS, ZWOELF, SPRINGT, SCHERE, SENKT, SCHNIPP, HEIM, DA, ENDE = 18, 48, 76, 98, 112, 128, 152, 166, 178, 192, 254
CX, CY, R = 52, 6, 5.4                                  # die Uhr
SX = 35                                                 # hier wird geschnitten
MX, BX = 8, 21
BAND = 11


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for x, y in ((3, 3), (15, 1), (27, 3), (61, 1), (40, 1), (12, 6)):
        bild.setze(x, y, (150, 160, 230))
    # die Uhr auf ihrem Pfosten
    bild.rechteck(CX - 1, 10, 3, 4, (190, 120, 60))
    scheibe(bild, CX, CY, R, GOLD)
    scheibe(bild, CX, CY, R - 1.2, BLATT)
    for dx, dy in ((0, -4), (4, 0), (0, 4), (-4, 0)):
        bild.setze(CX + dx, CY + dy, (150, 160, 200))
    if f >= DA:
        farben = (((120, 230, 255), (255, 255, 255)), ((150, 255, 140), (255, 240, 130)), ((255, 150, 220), (255, 230, 250)))
        for k in range(3):
            strahlen(bild, f, DA + 21 * k, SX, 6, farben[k], 6, dauer=26)


def klinge(b, x0, y0, w, n, dick=True):
    for q in range(n * 2 + 1):
        x, y = x0 + q / 2 * math.cos(w), y0 + q / 2 * math.sin(w)
        b.setze(x, y, STAHL)
        if dick and q < n * 1.6:
            b.setze(x + (1 if math.cos(w) >= 0 else -1), y, (200, 226, 255))


def schere(b, x, y, auf):
    """Schere mit den Spitzen nach unten, Gelenk bei (x, y); auf = halber Winkel."""
    for s in (-1, 1):
        klinge(b, x, y, math.pi / 2 - s * auf, 7)
        gx, gy = x + s * (2.4 + 2.2 * auf), y - 3
        gx, gy = round(gx), round(gy)
        b.linie(round(x), round(y), gx, gy + 1, ROT)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    b.setze(gx + dx, gy + dy, ROT)
    b.setze(x, y, GOLD)


def zeiger(b, f):
    if f < SPRINGT or f >= DA:                          # sie sitzen in der Uhr
        p = min(1, f / ZWOELF)
        lang = -math.pi / 2 - 1.1 * (1 - p)
        kurz = -math.pi / 2 - 0.2 * (1 - p)
        if f >= DA:
            lang = -math.pi / 2 + 0.55
            kurz = -math.pi / 2
        for w, n in ((kurz, 2), (lang, 4)):
            b.linie(CX, CY, round(CX + n * math.cos(w)), round(CY + n * math.sin(w)), (40, 70, 190))
        return
    if f < SCHERE:                                      # sie springen heraus und wirbeln hinüber
        p = (f - SPRINGT) / (SCHERE - SPRINGT)
        x, y = bogen(p, CX, CY, SX, 4, 1)
        for s in (-1, 1):
            w = -math.pi / 2 - p * math.pi * 3 + s * 0.6 * p
            klinge(b, x - 3 * math.cos(w), y - 3 * math.sin(w), w, 6, False)
        return
    if f < HEIM:
        if f < SENKT:                                   # schnipp, schnapp in der Luft
            auf, y = 0.36 + 0.26 * math.cos((f - SCHERE) * 0.75), 4
        elif f < SCHNIPP:
            auf, y = 0.62, 4 + 1.6 * weich(f, SENKT, SCHNIPP - 4)
            if f >= SCHNIPP - 4:
                auf = 0.62 - 0.6 * (f - SCHNIPP + 4) / 4
        else:
            auf, y = 0.05, 5.6
        schere(b, SX, round(y), auf)
        return
    p = (f - HEIM) / (DA - HEIM)                        # und wieder zurück in die Uhr
    x, y = bogen(p, SX, 5, CX, CY, 1)
    for s in (-1, 1):
        w = math.pi / 2 - p * math.pi * 3 + s * 0.6 * (1 - p)
        klinge(b, x - 3 * math.cos(w), y - 3 * math.sin(w), w, 6 if p < 0.7 else 4, False)


def band(b, f):
    """Das Band zwischen den Pfosten; nach dem Schnitt rollen sich die Enden auf."""
    for x in (0, 62):
        b.rechteck(x, 8, 2, 6, GOLD)
        b.rechteck(x, 7, 2, 1, (255, 240, 170))
    if f < SCHNIPP:
        for x in range(2, 62):
            y = BAND
            if ZIEHT <= f < BEISST and (f // 6) % 2:    # die Maus zieht daran
                y -= max(0, round(3 - abs(x - 13) / 3))
            if BEISST <= f < RATLOS and (f // 6) % 2:
                y -= max(0, round(2 - abs(x - BX) / 4))
            b.setze(x, y, ROT)
            b.setze(x, y + 1, ROT_D if x % 4 == 0 else ROT)
        return
    p = weich(f, SCHNIPP, SCHNIPP + 14)
    for x0, s, n in ((2, 1, 33), (61, -1, 26)):         # beide Enden fallen und schnurren zusammen
        lang = round(n - (n - 4) * p)
        for k in range(lang):
            y = min(13, BAND + round(2 * p * min(1, k / 3)))
            b.setze(x0 + s * k, y, ROT)
            if y < 13:
                b.setze(x0 + s * k, y + 1, ROT_D if k % 4 == 0 else ROT)


def extra(bild, f, leer):
    froh = f >= DA
    zieht = ZIEHT <= f < BEISST and (f // 6) % 2
    beisst = BEISST <= f < RATLOS and (f // 6) % 2
    if beisst or f < SCHNIPP + 10 and not froh:
        baerchen(bild, BX, 13, f, zu_=bool(beisst), staunt=SPRINGT <= f < SCHNIPP + 10)
        band(bild, f)
        if beisst:                                      # das Band steckt in seinem Maul
            bild.rechteck(BX - 1, 10, 3, 1, (120, 40, 60))
    else:
        band(bild, f)
        baerchen(bild, BX, 13 - (huepft(f + 4, 2, 8) if froh else 0), f, froh=froh)
    maus(bild, MX - (1 if zieht else 0), 13 - (huepft(f, 2, 7) if froh else 0), f, zu_=bool(zieht) or froh and (f // 9) % 2 == 0)
    if zieht:
        for x, y in ((5, 6), (13, 5)):
            bild.setze(x, y, (150, 210, 255))
    if RATLOS <= f < ZWOELF + 4:
        frage(bild, MX, 2, (255, 225, 90))
        frage(bild, BX - 1, 0, (255, 225, 90))
    if ZWOELF <= f < SPRINGT:                           # es schlägt zwölf
        r = 7 + ((f - ZWOELF) % 5)
        for w in (0.35, -0.35, math.pi - 0.35, math.pi + 0.35, 0, math.pi):
            bild.setze(CX + r * math.cos(w), CY + r * 0.7 * math.sin(w), (255, 235, 140))
    zeiger(bild, f)
    if SCHNIPP <= f < SCHNIPP + 10:
        u = f - SCHNIPP
        for s in (-1, 1):
            for k in range(3):
                bild.setze(SX + s * (3 + u * 0.7), BAND - 1 + k - u * 0.2, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
