"""Auf der Eisscholle sitzt der Pinguin, da kommt der Seehund dazu und dann der dicke Bär, und mit jedem sinkt sie ein Stück tiefer, doch es geht gerade noch. Zuletzt hüpft die winzige Maus darauf, und blubb, ist die ganze Scholle weg, und als sie wieder auftaucht, sitzt nur noch die Maus darauf."""
from szene import szene
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF, baerchen
from _setzkasten import pingu
from _spielkiste import SEEHUND, SHF, seehund
from _wunderkiste import spritzer

NAME = "noch_einer"
TITEL = "Einer geht noch"
MODELL = "Opus 5.6"

HIMMEL, WASSER, TIEF, EIS, EIS_D = (92, 164, 244), (30, 100, 210), (20, 76, 176), (246, 250, 255), (176, 210, 250)
X0, X1 = 13, 48                                         # Ränder der Scholle
HUND, HDA, BAER, BDA, MAUS, MDA, WEG, UNTEN, AUF, OBEN, KOEPFE, ENDE = 34, 48, 74, 90, 122, 138, 144, 158, 166, 180, 178, 254
TIEFE = ((0, 9), (HDA, 9), (HDA + 8, 10), (BDA, 10), (BDA + 8, 12), (MDA + 4, 12), (UNTEN, 24), (AUF, 24), (OBEN, 9), (999, 9))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 4, WASSER)


def scholle(b, y, x0):
    b.rechteck(x0, y, X1 - X0 + 1, 1, EIS)
    b.rechteck(x0 + 1, y + 1, X1 - X0 - 1, 2, EIS_D)
    b.rechteck(x0 + 4, y + 3, X1 - X0 - 7, 1, EIS_D)


def extra(bild, f, leer):
    t = round(wegpunkt(f, TIEFE))
    x0 = X0 + (5 if f >= UNTEN + 4 else 0)              # unter Wasser ist sie ein Stück abgetrieben
    y = t - 1                                           # hier stehen die Füße
    fort = f >= UNTEN
    if not fort:
        pingu(bild, 24, y, f, schal=(255, 70, 90), staunt=MDA <= f)
        if f >= HUND:
            p = (f - HUND) / (HDA - HUND)
            x, yy = bogen(p, 66, 13, 34, y, 3) if p < 1 else (34, y)
            seehund(bild, x, yy, f, froh=HDA + 4 <= f < HDA + 20)
        if f >= BAER:
            p = (f - BAER) / (BDA - BAER)
            x, yy = bogen(p, 70, 12, 44, y, 3) if p < 1 else (44, y)
            baerchen(bild, x, max(7, yy), f, froh=BDA + 6 <= f < BDA + 20, staunt=MDA <= f)
        if f >= MAUS:
            p = (f - MAUS) / (MDA - MAUS)
            x, yy = bogen(p, -4, 11, 17, y, 2) if p < 1 else (17, y)
            maus(bild, x, yy, f, schal=(255, 225, 90))
    elif f >= AUF:                                      # nur die Maus taucht wieder mit auf
        froh = f >= KOEPFE + 14
        maus(bild, 35, y - (huepft(f, 2, 10) if froh else 0), f, schal=(255, 225, 90), zu_=froh and (f // 10) % 2 == 0)
    scholle(bild, t, x0)
    # das Wasser liegt vor der Scholle, was tiefer sinkt, verschwindet darin
    for x in range(64):
        for yy in range(12, 16):
            c = bild.px[yy][x]
            if x0 <= x <= x0 + X1 - X0 and t <= yy <= t + 3 and t < 15:
                bild.px[yy][x] = tuple((a * 3 + b2 * 2) // 5 for a, b2 in zip(c, WASSER))
            else:
                bild.px[yy][x] = WASSER if yy < 14 else TIEF
    for t0, kraft in ((HDA, 1.2), (BDA, 1.6)):          # links und rechts der Scholle spritzt es
        for x in (X0 - 4, X1 + 5):
            spritzer(bild, x, 12, f - t0, (230, 244, 255), 5, kraft)
    if UNTEN - 4 <= f < AUF + 4:                        # Blasen steigen auf
        for k in range(7):
            u = (f + 5 * k) % 14
            x = 18 + 5 * k
            if u < 9:
                bild.rechteck(x, 14 - u // 4, 2, 2, (190, 226, 255))
    # die drei anderen tauchen daneben auf und lachen
    if f >= KOEPFE:
        for n, x in enumerate((4, 12.5, 59)):
            h = round(5 * min(1, max(0, (f - KOEPFE - 5 * n) / 10)))
            lacht = (f // 10 + n) % 2 and f >= KOEPFE + 20
            if h < 1:
                continue
            if n == 0:
                z = ["..kkkk.", ".kkkkk.", ".kwwwoo" if lacht else ".kwewoo", "ksssssk", "kkwwwk."]
                mal(bild, x, 11, z[:h], {"k": (84, 104, 196), "w": (255, 255, 255), "e": (16, 14, 44), "o": (255, 150, 30), "s": (255, 70, 90)})
            elif n == 1:
                z = [r[:8] for r in SEEHUND[:4]]
                if lacht:
                    z[1] = z[1].replace("k", "g")
                mal(bild, x, 11, z[:min(4, h)], SHF, True)
            else:
                z = list(BAERCHEN[:5])
                if lacht:
                    z[2] = "bobbbob"
                mal(bild, x + 0.5, 11, z[:h], BCF)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
