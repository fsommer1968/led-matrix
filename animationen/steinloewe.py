"""Auf dem Sockel sitzt ein steinerner Löwe, und davor deckt die Maus ihr Frühstück mit drei Keksen auf, jedes Mal wenn sie sich umdreht, fehlt einer, und der Löwe sitzt da wie immer. Beim dritten Mal dreht sie sich ganz schnell zurück, da hat er den Keks noch im Maul, und nun frühstücken sie zusammen."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import LOEWE, herzen
from _raffen import gerafft
from _wunderkiste import keks

NAME = "steinloewe"
TITEL = "Der steinerne Löwe"
MODELL = "Opus 5.6"

HIMMEL = (60, 124, 220)
STEIN = {"m": (116, 122, 170), "h": (150, 156, 200), "f": (200, 206, 236), "w": (232, 236, 255), "k": (40, 40, 90), "n": (100, 104, 150), "g": (110, 255, 130), "r": (255, 110, 120)}
LX = 47
KEKSE = (33, 27, 21)                                    # so nacheinander holt er sie
WEG = (30, 78, 126)                                     # die Maus dreht sich weg
DA = (54, 102, 142)                                     # und wieder zurück
LACHT, NEU, ENDE = 166, 182, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(LX - 7, 12, 15, 1, (176, 182, 220))
        b.rechteck(LX - 6, 13, 13, 1, (130, 136, 184))


def loewe(b, f, wach=False, kaut=False, grinst=False, schielt=False):
    z = list(LOEWE)
    if wach:
        z[3] = "mhfgfffgfhm"
    if schielt:                                         # er schaut zur Maus
        z[3] = "mhgkffgkfhm"
    if kaut and (f // 4) % 2:
        z[6] = ".mmfkkkfmm."
    if grinst:
        z[5], z[6] = "mhfkwwwkfhm", ".mmfkkkfmm."
    mal(b, LX + 0.5, 11, z, STEIN)


def extra(bild, f, leer):
    dreht = any(a <= f < b for a, b in zip(WEG, DA))
    holt = [(a + 6, a + 16) for a in WEG]
    # die rote Decke mit den Keksen
    for x in range(17, 38):
        bild.setze(x, 13, (240, 50, 70) if (x // 2) % 2 else (255, 255, 255))
    im_maul = DA[2] - 6 <= f < LACHT + 6
    kaut = any(b <= f < a + 24 for a, b in zip(WEG[:2], [h[1] for h in holt[:2]]))
    loewe(bild, f, wach=dreht and not kaut or f >= LACHT, kaut=kaut or f > NEU + 20, grinst=LACHT <= f < NEU, schielt=DA[2] <= f < LACHT)
    for k, x in enumerate(KEKSE):
        h0, h1 = holt[k]
        if f < h0:
            keks(bild, x, 10)
        elif f < h1:                                    # die Pfote angelt ihn
            q = weich(f, h0, h1)
            kx, ky = x + (LX - 1 - x) * q, 10 - 3 * q - 2 * math.sin(math.pi * q)
            bild.rechteck(round(kx) + 2, round(ky), max(0, LX - 4 - round(kx) - 2), 2, STEIN["h"])
            keks(bild, kx, ky)
        elif k == 2 and im_maul:
            keks(bild, LX, 8, 1)
    # neue Kekse für beide
    if f >= NEU:
        for k, x in enumerate((21, 27, 33)):
            q = weich(f, NEU + 4 * k, NEU + 4 * k + 10)
            if q > 0:
                keks(bild, 14 + (x - 14) * q, 10 - 3 * math.sin(math.pi * q))
    # die Maus
    froh = f >= LACHT
    maus(bild, 10, 13 - (huepft(f, 1, 7) if froh else 0), f, links=dreht, zu_=froh and (f // 9) % 2 == 0)
    if dreht:                                           # sie gießt sich Tee ein
        bild.rechteck(2, 11, 3, 3, (90, 230, 220))
        bild.setze(1, 12, (90, 230, 220))
        if (f // 4) % 2:
            bild.setze(3, 9, (230, 240, 255))
            bild.setze(2, 7, (230, 240, 255))
    else:
        bild.rechteck(2, 11, 3, 3, (90, 230, 220))
        bild.setze(1, 12, (90, 230, 220))
    for t in DA[:2]:
        if t <= f < t + 18:
            frage(bild, 13, 2, (255, 230, 100))
    if DA[2] <= f < LACHT:
        ausruf(bild, 14, 2, (255, 80, 90))
    if f >= LACHT:                                      # er wird rot
        for x in (LX - 4, LX + 4):
            bild.setze(x, 5, STEIN["r"])
    if f >= NEU + 20:
        herzen(bild, f, NEU + 20, ((36, 3),), farbe=(255, 90, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
