"""Ein Ufo zieht mit seinem Lichtstrahl erst die Maus und dann das Huhn hinauf, bei der dicken Kuh aber ächzt und wackelt es, und statt dass die Kuh hinaufschwebt, wird das Ufo heruntergezogen und landet auf ihrem Rücken. Da geht die Klappe auf, und alle feiern mit dem kleinen grünen Gast."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "ufokuh"
TITEL = "Die Kuh ist zu schwer"
MODELL = "Opus 5.6"

NACHT = (20, 26, 92)
HUHN = ["....r.", "...www", "w..wkwo", "wwwwwr.", ".wwww..", "..o.o.."]
HF = {"w": (255, 250, 235), "r": (240, 50, 60), "k": (24, 14, 34), "o": (255, 170, 40)}
KUH = ["...........h.h.", "...........www.", "w.........wwkww", "wwwkkwwwwwwwppp", "wwkkkkwwkkwwppp", "wwwkkwwwkkww...", ".wwwwwwwwwww...", ".ww.pp..ww.....", ".ww.....ww....."]
KF = {"w": (250, 250, 255), "k": (56, 48, 84), "h": (240, 200, 120), "p": (255, 160, 180)}
GAST = [".g...g.", "..ggg..", ".gkgkg.", ".ggggg.", "..ggg.."]
MX, UX, KX = 9, 25, 48                                  # Maus, Huhn, Kuh
STRAHL1, OBEN1, STRAHL2, OBEN2, STRAHL3, AECHZT, SINKT, SITZT, AUF, FEST, ENDE = 22, 40, 60, 78, 98, 108, 134, 154, 166, 180, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((3, 6), (17, 8), (33, 7), (61, 5)):
            b.setze(x, y, (180, 190, 240))
    for n, (t, x, y) in enumerate(((FEST, 14, 4), (FEST + 12, 30, 5), (FEST + 28, 14, 4), (FEST + 40, 30, 5), (FEST + 54, 14, 4))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 120), (110, 230, 140), (110, 180, 255), (255, 200, 60), (220, 120, 255))[n]), 4, NACHT, 26)


def ufo(b, x, y, f, gast=False, muehe=False):
    """Untertasse, 15 breit und 5 hoch, Unterseite auf Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 4, 5, 1, (150, 230, 255))
    b.rechteck(x - 3, y - 3, 7, 1, (150, 230, 255))
    if not gast:                                        # hinter der Scheibe schaut der Gast heraus
        b.rechteck(x - 1, y - 3, 3, 1, (100, 230, 110))
        b.setze(x - 1 + (1 if muehe else 0), y - 3, (10, 40, 20))
        b.setze(x + 1, y - 3, (10, 40, 20))
    b.rechteck(x - 5, y - 2, 11, 1, (200, 206, 235))
    b.rechteck(x - 7, y - 1, 15, 1, (150, 158, 200))
    b.rechteck(x - 4, y, 9, 1, (110, 116, 164))
    for k in range(5):
        c = ((255, 80, 90), (255, 220, 70), (90, 230, 120), (90, 170, 255), (255, 120, 220))[(k + f // (3 if muehe else 6)) % 5]
        b.setze(x - 6 + 3 * k, y - 1, c)


def strahl(b, x, y0, y1, f):
    for y in range(round(y0) + 1, y1 + 1):
        h = 3 + (y - round(y0)) // 3
        for dx in range(-h, h + 1):
            c = b.hole(x + dx, y)
            if c is not None:
                b.setze(x + dx, y, mischen(c, (255, 250, 150), 0.42 if (y + f // 2) % 4 else 0.58))


def extra(bild, f, leer):
    froh = f >= FEST
    uy = 5 + (round(0.7 * math.sin(f * 0.14)) if f < STRAHL3 else 0)
    muehe = AECHZT <= f < SITZT
    if f < STRAHL1:
        ux = -12 + (MX + 12) * weich(f, 2, STRAHL1 - 2)
    elif f < STRAHL2:
        ux = MX + (UX - MX) * weich(f, OBEN1 + 4, STRAHL2 - 2)
    else:
        ux = UX + (KX - 4 - UX) * weich(f, OBEN2 + 4, STRAHL3 - 2)
    if muehe:
        ux += (f // 2) % 2
        uy = 5 + (f // 3) % 2 * (1 if f < SINKT else 0)
    # Rücken der Kuh auf Zeile 8: dort landet das Ufo
    uy = uy + (7 - 5) * weich(f, SINKT, SITZT) if f >= SINKT else uy
    # Kuh
    z = list(KUH)
    if zu(f, 46, 14) or froh and (f // 9) % 2:
        z[2] = "w.........wwwww"
    ky = 13 - (1 if AECHZT + 4 <= f < SINKT and (f // 6) % 2 else 0)
    if froh:
        z[5] = "wwwkkwwwkkwwr.."
    mal(bild, KX, ky, z, {**KF, "r": (220, 50, 90)})
    w = (f // 6) % 2
    bild.rechteck(KX - 8 - w, ky - 5, 1, 3, KF["w"])
    # Maus und Huhn stehen unten, bis der Strahl sie holt
    drin = []
    for x, t0, t1, wer in ((MX, STRAHL1, OBEN1, "maus"), (UX, STRAHL2, OBEN2, "huhn")):
        if f >= t1:
            drin.append(wer)
            continue
        y = 13 - 8 * weich(f, t0 + 2, t1)
        s = (f // 2) % 2 if t0 <= f else 0
        if wer == "maus":
            maus(bild, x + s, y, f)
        else:
            zz = list(HUHN)
            if s:
                zz[-1] = ".o...o."
            mal(bild, x + s, y, zz, HF)
    for t0, t1, x in ((STRAHL1, OBEN1, MX), (STRAHL2, OBEN2, UX)):
        if t0 <= f < t1:
            strahl(bild, x, uy, 13, f)
    if STRAHL3 <= f < SITZT - 6:
        strahl(bild, KX - 4, uy, 13, f)
    ufo(bild, ux, uy, f, gast=f >= AUF, muehe=muehe)
    if AECHZT + 4 <= f < SITZT:
        tropfen(bild, f, round(ux) + 6, 1)
        tropfen(bild, f + 4, round(ux) - 6, 1, weit=-1)
    if SITZT <= f < AUF + 6:
        ausruf(bild, 31, 2)
    if f >= AUF:                                        # alle steigen aus und feiern
        gy = 4 - (huepft(f, 1, 8) if froh else 0)
        g = list(GAST)
        if (f // 12) % 3 == 1:
            g[2] = ".ggggg."
        mal(bild, round(ux) + 0.5, max(4, gy + 1), g, {"g": (110, 240, 120), "k": (10, 30, 30)})
        p = min(1, (f - AUF) / 14)
        for n, wer in enumerate(drin):
            x1 = (7, 21)[n]
            x = ux - 6 + (x1 - ux + 6) * p
            y = 7 + 6 * p - 8 * p * (1 - p) - (huepft(f + 5 * n, 2, 8) if froh else 0)
            if wer == "maus":
                maus(bild, x, y, f, zu_=froh and (f // 9) % 2 == 1)
            else:
                mal(bild, x, y, HUHN, HF)
    if froh:
        herz(bild, 61, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
