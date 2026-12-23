"""Der Widder will mit dem Kopf durch die Wand, er nimmt Anlauf, und bums, sieht er Sterne, er nimmt noch mehr Anlauf, und bums, sind es noch mehr Sterne. Da kommt die Maus und macht einfach die Tür in der Wand auf, genau als er zum dritten Mal angesaust kommt, er rennt hindurch und steckt drüben bis zum Bauch im Schneehaufen."""
import math

from szene import szene
from _buehne import SCHNEE, draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _kramladen import benommen
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "kopf_durch_wand"
TITEL = "Mit dem Kopf durch die Wand"
MODELL = "Opus 5.6"

HIMMEL = (92, 158, 240)
WIDDER = ["........hhhh...", "..www..hh..hf..", ".wwwwwwh.hhhfff", "wwwwwwwh.h.fkff", "wwwwwwwhhh.ffnn", "wwwwwwwwwwwfff.", ".wwwwwwwwww....", "..ddwwwwdd.....", "..dd....dd....."]
WF = {"w": (246, 246, 255), "h": (255, 190, 60), "f": (232, 190, 150), "k": (24, 16, 40), "n": (200, 90, 110), "d": (150, 120, 130), "i": (232, 190, 150)}
STEIN, STEIN_D, FUGE = (206, 84, 70), (160, 54, 50), (236, 170, 150)
TUERE, TUERE_D = (90, 200, 110), (40, 140, 70)
A1, B1, A2, B2, AUF, HUEPFT, A3, STECKT, RAUS, ENDE = 20, 32, 74, 84, 128, 134, 152, 170, 214, 254
WAND = 33                                               # linke Spalte der Wand, 5 breit
HM = 53                                                 # Mitte des Schneehaufens


def haufen(x):
    u = abs(x - HM) / 11
    return 0 if u >= 1 else 7.6 * (1 - u ** 2.2)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def widder(b, x, y, f, links=False, geht=False, gesenkt=0, zu_=False):
    z = [r for r in WIDDER]
    for n in (2, 3):
        z[n] = z[n].replace("h.h", "hih") if n == 2 else z[n]
    z[1] = z[1].replace("hh..h", "hhiih")
    z[3] = "wwwwwwwhihifkff"
    z[4] = "wwwwwwwhhhiffnn"
    if zu_ or zu(f, 50, 10):
        z[3] = z[3].replace("k", "n" if zu_ else "f")
    if geht and (f // 2) % 2:
        z[-2], z[-1] = "...ddwwdd......", "....dd.dd......"
    mal(b, x, y, z, WF, links)


def extra(bild, f, leer):
    offen = f >= AUF
    # die Mauer, oben mit Schnee
    for y in range(1, 14):
        for x in range(WAND, WAND + 5):
            fuge = y % 3 == 0 or (x + (2 if (y // 3) % 2 else 0)) % 5 == 0
            bild.setze(x, y, FUGE if fuge else STEIN if x < WAND + 4 else STEIN_D)
    bild.rechteck(WAND - 1, 0, 7, 1, (255, 255, 255))
    if not offen:                                       # die Tür in der Mauer
        bild.setze(WAND + 5, 9, (255, 230, 90))         # von hier sieht man nur die Klinke
        bild.setze(WAND + 5, 10, (255, 230, 90))
    else:                                               # offen: man schaut hindurch, das Türblatt steht drüben
        bild.rechteck(WAND, 4, 5, 10, HIMMEL)
        bild.rechteck(WAND + 5, 4, 2, 10, TUERE)
        bild.rechteck(WAND + 6, 4, 1, 10, TUERE_D)
        bild.setze(WAND + 7, 9, (255, 230, 90))
    # der Widder
    ruhe = 11
    zurueck = 8
    x, y, geht, zu_ = ruhe, 13, False, False
    vorn = WAND - 8                                     # hier berührt die Nase die Wand
    if A1 <= f < B1:
        x, geht = ruhe + (vorn - ruhe) * ((f - A1) / (B1 - A1)) ** 1.6, True
    elif B1 <= f < A2:
        p = weich(f, B1, B1 + 8)
        x, zu_ = vorn - 6 * p, f < B1 + 24
        if f >= B1 + 26:
            x = vorn - 6 - (vorn - 6 - zurueck) * weich(f, B1 + 26, A2 - 6)
            geht = f < A2 - 6
    elif A2 <= f < B2:
        x, geht = zurueck + (vorn - zurueck) * ((f - A2) / (B2 - A2)) ** 1.6, True
    elif B2 <= f < A3:
        p = weich(f, B2, B2 + 8)
        x, zu_ = vorn - 9 * p, f < B2 + 30
        if f >= B2 + 32:
            x = vorn - 9 - (vorn - 9 - zurueck) * weich(f, B2 + 32, A3 - 8)
            geht = f < A3 - 8
    elif f >= A3:
        x, geht = zurueck + (HM - 6 - zurueck) * min(1, (f - A3) / (STECKT - A3)), f < STECKT
        if f >= STECKT:
            geht = f < RAUS and (f // 6) % 2 == 0
        if f >= RAUS:
            x = HM - 6
    scharrt = A1 - 14 <= f < A1 or A2 - 6 <= f < A2 or A3 - 8 <= f < A3
    widder(bild, x, y, f, geht=geht or scharrt and (f // 3) % 2 == 0, zu_=zu_)
    if scharrt:
        for k in range(3):
            bild.setze(x - 7 - k - f % 3, 12 - (f + k) % 3, (255, 255, 255))
    for t, n in ((B1, 2), (B2, 4)):
        if t <= f < t + 6:                              # bums
            for k in range(6):
                w = 1.7 + k * 0.6
                bild.setze(WAND - 1 + (3 + f - t) * math.cos(w), 7 - (3 + f - t) * math.sin(w) * 0.8, (255, 230, 90))
        if t + 5 <= f < t + 28:
            benommen(bild, f, x + 3, 2, n, 5 + (n > 2))
    # der Schneehaufen drüben
    stoss = 1 if STECKT <= f < STECKT + 10 and (f // 2) % 2 else 0
    for px in range(HM - 11, 64):
        h = round(haufen(px))
        if h > 0:
            bild.rechteck(px + stoss, 14 - h, 1, h, SCHNEE)
            if px > HM + 3 and h > 2:
                bild.rechteck(px + stoss, 15 - h, 1, h - 1, (186, 200, 238))
    if STECKT <= f < STECKT + 14:
        u = f - STECKT
        for k in range(7):
            w = 0.5 + k * 0.36
            bild.setze(HM - 6 + (4 + u) * math.cos(w), 6 - (4 + u) * math.sin(w) * 0.6 + 0.04 * u * u, (255, 255, 255))
    # die Maus macht die Tür auf und springt auf den Haufen
    if f >= B2 + 14:
        if f < HUEPFT:
            mx = HM - 2 + 20 * (1 - weich(f, B2 + 14, B2 + 30)) if f < B2 + 30 else HM - 2 - 9 * weich(f, B2 + 30, AUF - 6)
            my = 13 - (round(haufen(mx)) if mx > HM - 11 else 0)
            links = True
        else:
            mx, my = bogen((f - HUEPFT) / 12, HM - 11, 13, HM + 2, 13 - round(haufen(HM + 2)), 2)
            links = f > HUEPFT + 12
        if f >= STECKT:
            my -= huepft(f, 1, 6)
        maus(bild, mx, my, f, links=links, zu_=f >= STECKT + 10 and (f // 8) % 2 == 0)
    if f >= RAUS - 20:
        herzen(bild, f, RAUS - 20, ((44, 2),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
