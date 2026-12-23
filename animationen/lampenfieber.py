"""Die kleine Stehlampe soll zum ersten Mal auf der Bühne leuchten, und alle Mäuse schauen zu, da bekommt sie Lampenfieber, sie zittert und wird ganz rot, und das Thermometer neben ihr steigt und steigt. Eine Maus klettert zu ihr hinauf und hält sie fest, sie holt tief Luft, und auf einmal strahlt sie so hell, dass die ganze Bühne golden wird."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import laufweg
from _schelme import buehne
from _stell import mischen, zu

NAME = "lampenfieber"
TITEL = "Lampenfieber"
MODELL = "Opus 5.6"

WAND = (34, 40, 116)
HINTERKOPF = ["a...a", "aabaa", ".bbb.", "bbbbb"]
HKF = {"a": (240, 120, 160), "b": (150, 156, 196)}
KOMMT, HAELT, LUFT, STRAHLT, ENDE = 92, 122, 140, 156, 254
CX = 32


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)
    q = weich(f, STRAHLT, STRAHLT + 8) * (1 - weich(f, ENDE - 12, ENDE - 2))
    q = round(q * 4) / 4
    if q > 0:                                           # die Bühne wird golden
        for y in range(13):
            for x in range(4, 60):
                d = math.hypot(x - CX, (y - 6) * 1.4)
                c = (255, 214, 110) if d < 13 else (236, 164, 60) if d < 21 else (190, 110, 50)
                bild.setze(x, y, mischen(WAND, c, q))
        bild.rechteck(4, 13, 56, 1, mischen((206, 128, 76), (255, 230, 150), q))


def extra(bild, f, leer):
    fieber = weich(f, 22, 84) * (1 - weich(f, HAELT, LUFT + 6))
    fieber = round(fieber * 5) / 5
    zittert = (f // 2) % 2 if 24 < f < HAELT + 6 else 0
    an = f >= STRAHLT and f < ENDE - 6
    dx = CX + zittert
    # Fuß und Stange
    bild.rechteck(CX - 3, 12, 7, 1, (120, 220, 200))
    bild.rechteck(dx, 7, 1, 5, (120, 220, 200))
    # der Schirm mit Gesicht
    farbe = mischen((150, 156, 206), (255, 60, 60), fieber)
    if an:
        farbe = (255, 246, 170)
    gross = 1 if LUFT <= f < STRAHLT else 0
    hoch = huepft(f, 1, 8) if f > STRAHLT + 20 else 0
    for k, breit in enumerate((5, 5, 7, 9, 9, 11)):
        bild.rechteck(dx - breit // 2 - gross, 1 + k - hoch, breit + 2 * gross, 1, farbe)
    bild.rechteck(dx - 5 - gross, 6 - hoch, 11 + 2 * gross, 1, mischen(farbe, (255, 150, 40), 0.5) if an else mischen(farbe, (60, 50, 120), 0.4))
    auge = (40, 24, 70)
    y = 3 - hoch
    if zu(f, 48, 12) or LUFT <= f < STRAHLT:
        bild.rechteck(dx - 3, y, 2, 1, auge)
        bild.rechteck(dx + 2, y, 2, 1, auge)
    else:
        bild.rechteck(dx - 2, y - 1, 1, 2, auge)
        bild.rechteck(dx + 2, y - 1, 1, 2, auge)
    if an:
        bild.rechteck(dx - 1, y + 2, 3, 1, auge)
        bild.setze(dx - 2, y + 1, auge)
        bild.setze(dx + 2, y + 1, auge)
    elif 24 < f < HAELT + 6:                            # der Mund bibbert
        for k in range(-2, 3):
            bild.setze(dx + k, y + 1 + (k + f // 3) % 2, auge)
    else:
        bild.rechteck(dx - 1, y + 1, 3, 1, auge)
    if 40 < f < HAELT:
        tropfen(bild, f, CX + 7, 2)
        tropfen(bild, f + 4, CX - 7, 2, weit=-1)
    # das Thermometer
    tx = 48
    bild.rechteck(tx - 1, 1, 3, 9, (235, 240, 255))
    bild.rechteck(tx - 2, 9, 5, 3, (235, 240, 255))
    bild.rechteck(tx - 1, 9, 3, 2, (240, 40, 60))
    h = round(1 + 7 * fieber)
    bild.rechteck(tx, 10 - h, 1, h, (240, 40, 60))
    # die Maus klettert auf die Bühne und hält die Lampe fest
    mx, geht, links = laufweg(f, (KOMMT, 6), (HAELT - 4, CX - 4))
    if f >= KOMMT:
        maus(bild, mx, 12 - (huepft(f, 1, 4) if geht else huepft(f, 1, 8) if f > STRAHLT + 20 else 0), f, zu_=HAELT <= f < STRAHLT)
    # die Zuschauer von hinten
    for k, x in enumerate((9, 20, 40, 56)):
        jubelt = huepft(f + 5 * k, 2, 8) if f > STRAHLT + 10 else 0
        mal(bild, x + 0.5, 16 - jubelt, HINTERKOPF, HKF)
        if jubelt:
            bild.rechteck(x - 2, 16 - jubelt + 1, 5, jubelt, HKF["b"])
    if f > STRAHLT + 24:
        herzen(bild, f, STRAHLT + 24, ((11, 6), (55, 5)), farbe=(255, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
