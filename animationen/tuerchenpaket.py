"""Der Kater sitzt vor dem winzigen Türchen in der Wand, da schiebt sich eine kleine Ecke Geschenkpapier heraus. Er zieht, und das Paket wird lang und dünn wie Gummi, und plopp, ist es draußen und größer als er selbst, und aus dem Türchen kommt der winzige Wichtel und winkt."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _raffen import gerafft
from _stell import platzer, zimmer, zu
from _truhe import Ausschnitt, kater

NAME = "tuerchenpaket"
TITEL = "Das Paket aus dem Türchen"
MODELL = "Opus 5.6"

WAND = (62, 70, 158)
TUER = 53                                               # Mitte des Türchens (50 bis 56)
ROT, ROT_D, GOLD = (236, 56, 76), (176, 34, 66), (255, 220, 90)
AUF, ECKE, PACKT, PLOPP, DA, WINKT, ENDE = 22, 34, 62, 132, 150, 160, 254
MINI = ["..r..", ".rrr.", "rrrrr", "hkhkh", "wwwww", ".www.", "ggggg", ".d.d."]
MINIF = {"r": (240, 50, 70), "h": (250, 206, 170), "k": (24, 16, 44), "w": (255, 255, 255), "g": (60, 200, 100), "d": (150, 96, 70)}


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))
    for b in (bild, leer):                              # der runde Rahmen des Türchens
        b.rechteck(TUER - 3, 8, 7, 6, (255, 190, 90))
        b.rechteck(TUER - 2, 7, 5, 1, (255, 190, 90))
        b.rechteck(TUER - 2, 8, 5, 6, (60, 170, 110))
        b.setze(TUER + 1, 11, (255, 230, 120))


def offen(b):
    b.rechteck(TUER - 2, 8, 5, 6, (40, 18, 60))
    b.rechteck(TUER + 4, 8, 2, 6, (60, 170, 110))      # der Türflügel ist aufgeklappt


def extra(bild, f, leer):
    if f >= AUF:
        offen(bild)
    if f >= WINKT:                                      # der winzige Wichtel winkt
        wx = TUER - 8 * weich(f, WINKT + 4, WINKT + 18)     # er kommt heraus und stellt sich vor die Tür
        z = list(MINI)
        if zu(f, 40, 5):
            z[3] = "hhhhh"
        drin = Ausschnitt(bild, 0, 8 if f < WINKT + 12 else 0, 55 if f < WINKT + 12 else 63, 13)
        mal(drin, wx + 0.5, 13, z, MINIF)
        if f >= WINKT + 18:
            h = 2 * ((f // 6) % 2)
            bild.rechteck(TUER - 11, 10 - h, 1, 2, MINIF["g"])
            bild.setze(TUER - 11, 9 - h, MINIF["h"])
    # Kater: sitzt da, packt zu, zieht rückwärts
    if f < PACKT - 12:
        kx, geht = 28, False
    elif f < PACKT:
        kx, geht = 28 + 13 * weich(f, PACKT - 12, PACKT), True
    elif f < PLOPP:
        q = (f - PACKT) / (PLOPP - PACKT)
        kx, geht = 41 - 27 * q ** 1.2 + zittern(f) * (q > 0.15), True
    elif f < DA:
        kx, geht = 14 - 3 * weich(f, PLOPP, PLOPP + 9), False
    else:
        kx, geht = 11, False
    augen, maul = "auf", "zu"
    if ECKE + 4 <= f < PACKT - 12 or PLOPP <= f < DA + 8:
        augen = "weit"
    elif PACKT <= f < PLOPP:
        augen = "zu"
    elif f >= DA + 14 and (f // 9) % 2:
        augen = "zu"
    # das Paket
    if ECKE <= f < PACKT:
        w = 1 + round(3 * weich(f, ECKE, ECKE + 16))
        bild.rechteck(TUER - 3 - w, 10, w + 3, 3, ROT)
        bild.rechteck(TUER - 3 - w, 11, w + 3, 1, GOLD)
    elif PACKT <= f < PLOPP:                            # lang und dünn wie Gummi
        x0 = round(kx) + 5
        q = (f - PACKT) / (PLOPP - PACKT)
        beule = TUER - 4 - (TUER - 4 - x0 - 8) * max(0, (q - 0.6) / 0.4)      # zum Schluss drängt der dicke Teil heraus
        for x in range(x0, TUER + 3):
            if x < x0 + 5 or x > TUER - 3:              # vorn und hinten sieht man das Päckchen
                bild.rechteck(x, 9, 1, 5, ROT)
            else:                                       # dazwischen ist es dünn gezogen
                d = 1 if q < 0.6 else 1 + round(max(0, 3.4 - abs(x - beule) * 0.55))
                bild.rechteck(x, 11 - min(d, 3), 1, 1 + min(d, 3) + min(d, 2), ROT)
            bild.setze(x, 11, GOLD)
        bild.rechteck(x0 + 2, 9, 1, 5, GOLD)
        bild.setze(x0 + 1, 8, GOLD)
        bild.setze(x0 + 3, 8, GOLD)
    elif f >= PLOPP:
        u = f - PLOPP
        wackelt = 3 * math.exp(-u / 7) * math.cos(u * 0.8)
        w = weich(u, -2, 6)                             # das Gummi schnurrt zusammen und wird dabei hoch
        breit, hoch = round(34 - 16 * w + wackelt * w), round(5 + 6 * w - wackelt * w)
        x0, y0 = round(36 - 6 * w) - breit // 2, 14 - hoch
        bild.rechteck(x0, y0, breit, hoch, ROT)
        bild.rechteck(x0, 13, breit, 1, ROT_D)
        m = x0 + breit // 2
        bild.rechteck(m - 1, y0, 3, hoch, GOLD)
        bild.rechteck(x0, y0 + hoch // 2, breit, 2, GOLD)
        for dx, dy in ((-3, -1), (-2, -2), (-1, -1), (0, 0), (1, -1), (2, -2), (3, -1), (-2, -1), (2, -1)):
            bild.setze(m + dx, y0 + dy, GOLD)
    kater(bild, kx, 13, f, geht=geht, augen=augen, maul=maul)
    platzer(bild, f, PLOPP, 30, 7, (255, 250, 210), r=11, dauer=9)
    if ECKE + 6 <= f < PACKT - 12:
        ausruf(bild, 38, 2)
    if f >= DA + 16:
        herz(bild, 17, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
