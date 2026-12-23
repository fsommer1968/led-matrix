"""Der goldene Löwe an der Haustür hält den Türklopfer im Maul, und jedes Mal, wenn jemand anklopft, brummt ihm der Schädel, erst kommt das Kind, dann der Wichtel, und der arme Löwe kneift die Augen zu und sieht Sterne. Da steigt die Maus auf die Leiter und bindet ihm ein weiches rotes Kissen unter den Ring, und als der Weihnachtsmann klopft, macht es nur noch puff, und der Löwe lächelt."""
import math

from szene import szene
from _buehne import draussen, weich
from _figurinen import kind, wichtel
from _form import mal
from _gestalten import maus
from _manege import LOEWE, LOEWEF, herzen
from _raffen import gerafft
from _requisiten import santa
from _stell import zu

NAME = "tuerloewe"
TITEL = "Der Löwe an der Tür"
MODELL = "Opus 5.6"

WAND, FUGE, TUER, TUER_D, RAHMEN = (92, 78, 176), (70, 58, 146), (0, 112, 124), (0, 78, 100), (230, 236, 255)
RING, KISSEN, KISSEN_H = (190, 222, 255), (240, 50, 80), (255, 130, 150)
K1, KLOPF1, WEG1, K2, KLOPF2, WEG2, M, STEIGT, BINDET, STREICHT, RUNTER, S, KLOPF3, ENDE = 6, 26, 50, 60, 80, 104, 112, 128, 138, 150, 164, 174, 196, 254
LX = 32


def hinten(bild, f, leer):
    draussen(bild, leer, WAND)
    for b in (bild, leer):
        for y in (3, 7, 11):
            b.rechteck(0, y, 64, 1, FUGE)
        b.rechteck(LX - 13, 0, 27, 14, RAHMEN)
        b.rechteck(LX - 12, 0, 25, 14, TUER)
        b.rechteck(LX - 12, 0, 1, 14, TUER_D)
        b.rechteck(LX + 12, 0, 1, 14, TUER_D)


def schlag(f, t, bis):
    """Klopfen: 0 = Ring hängt, 1 = gehoben; knall = schlägt gerade auf."""
    if not t <= f < bis:
        return 0, False
    u = (f - t) % 8
    return (1 if u < 4 else 0), u in (4, 5)


def extra(bild, f, leer):
    h, knall = 0, False
    for t in (KLOPF1, KLOPF2, KLOPF3):
        a, k = schlag(f, t, t + 24)
        h, knall = max(h, a), knall or k
    kissen = f >= BINDET + 6
    weh = any(t + 4 <= f < t + 34 for t in (KLOPF1, KLOPF2))
    dx = (1 if (f // 2) % 2 else -1) if knall and not kissen else 0
    # der Löwenkopf
    z = [r.ljust(11, ".") for r in LOEWE[:8]]
    froh = f >= STREICHT
    if weh:                                             # Augen zugekniffen
        z[2], z[3] = "mmkfffffkmm", "mhfkfffkfhm"
        z[4] = "mhkfwnwfkhm"
    elif froh and (f // 14) % 3 or zu(f, 48, 6):
        z[3] = z[3].replace("k", "f")
        if froh:                                        # lachende Augen und rote Backen
            z[2], z[3], z[4] = "mmfkfffkfmm", "mhkfkfkfkhm", "mhpfwnwfphm"
    elif froh:
        z[4] = "mhpfwnwfphm"
    mal(bild, LX + 0.5 + dx, 8, z, {**LOEWEF, "p": (255, 130, 130)})
    if f >= KLOPF2 + 10 and f < STREICHT + 6:           # eine Beule
        bild.rechteck(LX - 1 + dx, 0, 3, 1, (255, 90, 110))
        bild.setze(LX + dx, 0, (255, 170, 170))
    elif f >= STREICHT + 6:                             # und ein Pflaster
        bild.rechteck(LX - 1, 0, 3, 1, (255, 255, 255))
    if weh:                                             # er sieht Sterne
        for k in range(3):
            w = f * 0.22 + k * 2 * math.pi / 3
            sx, sy = LX + 9.5 * math.cos(w), 3 + 2.4 * math.sin(w)
            for ax, ay in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(sx + ax, sy + ay, (255, 230, 90))
    elif KLOPF2 + 34 <= f < STREICHT:                   # eine Träne
        u = f % 18
        if u < 12:
            bild.setze(LX - 3, 5 + u // 3, (170, 230, 255))
    # das Kissen
    if kissen:
        platt = 1 if knall else 0
        bild.rechteck(LX - 4 - platt, 10, 9 + 2 * platt, 4, KISSEN)
        bild.rechteck(LX - 4, 10, 9, 1, KISSEN_H)
        for s in (-5, 5):
            bild.setze(LX + s, 10, KISSEN_H)
            bild.setze(LX + s, 13, KISSEN_H)
    # der Ring
    y = 8 - 2 * h
    bild.rechteck(LX - 2, y, 5, 1, RING)
    bild.rechteck(LX - 3, y + 1, 1, 3, RING)
    bild.rechteck(LX + 3, y + 1, 1, 3, RING)
    bild.rechteck(LX - 2, y + 4, 5, 1, RING)
    if knall:
        if kissen:                                      # nur ein weiches Puff
            for s in (-1, 1):
                bild.rechteck(LX + 7 * s - (s < 0), 11, 2, 2, (255, 220, 230))
        else:
            for s in (-1, 1):
                for a, b in ((5, 10), (6, 9), (6, 12), (5, 11)):
                    bild.setze(LX + s * a, b, (255, 250, 210))
    # die Besucher
    for wer, t, k, w, von, x0 in ((kind, K1, KLOPF1, WEG1, -1, 23), (wichtel, K2, KLOPF2, WEG2, 1, 41)):
        if t <= f < w + 16:
            aus = x0 + von * 28
            x = aus + (x0 - aus) * weich(f, t, k - 2) if f < w else x0 + von * 30 * weich(f, w, w + 15)
            geht = f < k - 2 or f > w
            zurueck = f > w
            wer(bild, x, 13, f, links=(von > 0) != zurueck, geht=geht)
            if k <= f < k + 24:                         # die Hand am Ring
                bild.linie(round(x) - von * 3, 11, LX + von * 4, y + 3, (245, 200, 165))
    # die Maus mit Leiter und Kissen
    if M <= f < RUNTER + 16:
        geht = weich(f, M, STEIGT) if f < RUNTER else 1 - weich(f, RUNTER + 4, RUNTER + 16)
        lx = 70 - 29 * geht
        for yy in range(4, 14):
            bild.setze(lx - 1, yy, (255, 200, 110))
            bild.setze(lx + 2, yy, (255, 200, 110))
        for yy in (5, 7, 9, 11):
            bild.rechteck(round(lx), yy, 2, 1, (255, 200, 110))
        hoch = 3 * weich(f, STEIGT, BINDET) + 3 * weich(f, BINDET + 8, STREICHT) - 6 * weich(f, RUNTER - 8, RUNTER)
        maus(bild, lx + (0 if hoch > 0.5 else 4 * (1 - min(1, hoch))), 13 - hoch, f, links=f < RUNTER)
        if f < BINDET + 6:
            p = weich(f, BINDET, BINDET + 6)
            kx = lx - 3 + (LX - lx - 1) * p
            bild.rechteck(round(kx) - 3, round(10 - hoch + 3 * p) - 1, 7, 3, KISSEN)
            bild.rechteck(round(kx) - 3, round(10 - hoch + 3 * p) - 1, 7, 1, KISSEN_H)
        if STREICHT <= f < RUNTER - 8:
            bild.rechteck(LX + 3, 1 + (f // 5) % 2, 5, 1, (255, 150, 180))
    # der Weihnachtsmann
    if f >= S:
        x = -8 + 29 * weich(f, S, KLOPF3 - 2)
        santa(bild, x, 13, f, geht=f < KLOPF3 - 2, froh=f > KLOPF3 + 26)
        if KLOPF3 <= f < KLOPF3 + 24:
            bild.linie(round(x) + 4, 10, LX - 4, y + 3, (245, 200, 165))
        herzen(bild, f, KLOPF3 + 14, ((49, 4), (55, 8)), farbe=(255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
