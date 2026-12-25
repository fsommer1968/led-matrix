"""An der großen Kuckucksuhr geht das Türchen auf, und der Kuckuck ist blau vor Kälte und zittert. Beim nächsten Mal fliegt er mit seinem Köfferchen davon, der Sonne entgegen. Und beim dritten Mal geht das Türchen auf, und da steht ein Pinguin und schlägt vergnügt mit den Flügeln, denn ihm ist es gerade recht."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _manege import note
from _raffen import gerafft
from _rappelkiste import lachsonne
from _setzkasten import pingu

NAME = "pinguin_vertritt_den_kuckuck"
TITEL = "Der Pinguin vertritt den Kuckuck"
MODELL = "Opus 5.6"

HIMMEL = (24, 44, 128)
HOLZ, HOLZ_D, LADEN, WEISS, GOLD = (176, 98, 48), (120, 60, 34), (60, 170, 90), (255, 255, 255), (255, 206, 60)
UX = 17                                                 # Mitte der Uhr
VOGEL = ["..bbb...", ".bbbbb..", ".bwkbyy.", "bbbbb...", "blllbb..", ".llll...", "..y.y..."]
VF = {"b": (96, 150, 255), "l": (200, 224, 255), "k": (16, 12, 40), "w": (255, 255, 255), "y": (255, 170, 50)}
FLIEGT_Z = ["w.......", ".bbbbb..", ".bwkbyy.", "bbbbb...", ".llll..."]
AUF1, ZU1, AUF2, LOS, WEG, ZU2, AUF3, ENDE = 22, 84, 98, 114, 176, 184, 204, 300


def uhr(b, f, offen):
    for k, h in enumerate((2, 5, 8, 11, 13)):           # Dach mit Schnee
        b.rechteck(UX - h, k - 1, 2 * h + 1, 1, WEISS)
    b.rechteck(UX - 10, 3, 21, 11, HOLZ)
    b.rechteck(UX - 13, 4, 27, 1, HOLZ_D)
    b.rechteck(UX - 10, 13, 21, 1, HOLZ_D)
    # kleines Zifferblatt links, das Türchen rechts
    zx, zy = UX - 6, 9
    for dy, w in ((-3, 1), (-2, 2), (-1, 3), (0, 3), (1, 3), (2, 2), (3, 1)):
        b.rechteck(zx - w, zy + dy, 2 * w + 1, 1, WEISS)
    w = f * 0.05
    b.setze(zx, zy, HOLZ_D)
    for q in (1, 2):
        b.setze(zx + q * math.sin(w), zy - q * math.cos(w), (40, 24, 60))
    b.setze(zx, zy - 1, (230, 40, 60))
    if offen:
        b.rechteck(UX - 1, 5, 11, 9, (50, 26, 60))
        b.rechteck(UX + 10, 5, 2, 9, LADEN)
    else:
        b.rechteck(UX - 1, 5, 11, 9, LADEN)
        b.rechteck(UX - 1, 5, 11, 1, (30, 116, 70))
        b.rechteck(UX + 4, 5, 1, 9, (30, 116, 70))
        b.setze(UX + 3, 9, GOLD)
        b.setze(UX + 5, 9, GOLD)


def kuckuck(b, x, y, f, fliegt=False, koffer=False, zu_=False):
    z = list(VOGEL) if not fliegt else list(FLIEGT_Z)
    if zu_:
        z[2] = z[2].replace("wk", "kk")
    mal(b, x, y, z, VF)
    x, y = round(x), round(y)
    if fliegt:                                          # Flügelschlag
        if (f // 4) % 2:
            b.rechteck(x - 5, y - 5, 3, 1, (160, 200, 255))
            b.rechteck(x - 5, y - 4, 4, 1, (160, 200, 255))
            b.rechteck(x - 4, y - 3, 4, 1, (160, 200, 255))
        else:
            b.rechteck(x - 4, y - 1, 4, 1, (160, 200, 255))
            b.rechteck(x - 5, y, 4, 1, (160, 200, 255))
    if koffer:
        kx, ky = (x, y + 1) if fliegt else (x + 3, y - 2)
        b.rechteck(kx, ky, 4, 3, (240, 60, 80))
        b.rechteck(kx + 1, ky - 1, 2, 1, GOLD)


def extra(bild, f, leer):
    winternacht(bild, leer, ((38, 2), (44, 4), (62, 1)), HIMMEL)
    offen = AUF1 <= f < ZU1 or AUF2 <= f < ZU2 or f >= AUF3
    # die Sonne, zu der er fliegt
    p = wegpunkt(f, ((AUF2, 0), (LOS + 10, 1), (WEG, 1), (ZU2 + 16, 0)))
    if p > 0:
        lachsonne(bild, 57 + 14 * (1 - p), 6, f)
    uhr(bild, f, offen)
    if AUF1 <= f < ZU1:
        z = (f // 2) % 2 if f > AUF1 + 8 else 0
        kuckuck(bild, UX + 4 + z, 13, f, zu_=(f // 16) % 3 == 2)
        if f > AUF1 + 8 and (f // 5) % 2:               # er zittert vor Kälte
            for y in (7, 9, 11):
                bild.setze(UX + (y // 2) % 2, y, WEISS)
                bild.setze(UX + 8 + (y // 2) % 2, y, WEISS)
    elif AUF2 <= f < LOS:
        kuckuck(bild, UX + 4, 13, f, koffer=True)
    elif LOS <= f < WEG:
        x = wegpunkt(f, ((LOS, UX + 4), (WEG, 76)))
        y = 9 - 3.6 * wegpunkt(f, ((LOS, 0), (LOS + 22, 1))) + 0.5 * math.sin(f * 0.16)
        kuckuck(bild, x, y, f, fliegt=True, koffer=True)
    elif f >= AUF3:
        froh = f >= AUF3 + 12
        pingu(bild, UX + 4.5, 13 - (huepft(f, 1, 9) if froh else 0), f, froh=froh, schal=(255, 70, 100))
        if froh:
            note(bild, UX + 17, 5 + (f // 10) % 2, GOLD)
            note(bild, UX + 23, 8 - (f // 10) % 2, (255, 130, 200))
    # es schneit ein wenig
    for k in range(7):
        y = (f * 0.3 + 5.3 * k) % 15
        x = 34 + (k * 11) % 30 + (f // 12 + k) % 2
        if y < 14 and p < 0.3:
            bild.setze(x, y, WEISS)
    # die Maus schaut zu
    hop = huepft(f, 3, 11) if f >= AUF3 + 12 else 0
    links = not LOS + 14 <= f < WEG
    maus(bild, 50, 13 - hop, f, links=links, schal=(255, 214, 60))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
