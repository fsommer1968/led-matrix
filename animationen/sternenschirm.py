"""Um Mitternacht fallen Sterne vom Himmel, und die Maus spannt schnell ihren Schirm auf, von dem sie abprallen. Dann hat sie eine bessere Idee, dreht den Schirm um und fängt sie darin auf, bis er randvoll ist, und nun leuchtet er wie eine große Lampe, und alle setzen sich dazu."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _gestalten import huepft, maus
from _naehkaestchen import funkelstern
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import haeschen

NAME = "sternenschirm"
TITEL = "Ein Schirm voller Sterne"
MODELL = "Opus 5.6"

HIMMEL, WARM = (14, 22, 82), (54, 48, 110)
SCHNEE, SCHATTEN = (225, 232, 250), (120, 136, 192)
SX = 32                                                 # Mitte des Schirms
AUF, PRALLT, IDEE, DREHT, FAENGT, VOLL, KOMMEN, DA, ENDE = 26, 34, 88, 98, 114, 178, 172, 208, 254
ABPRALL = ((36, -3), (47, 4), (58, 0), (69, -5), (80, 3))          # Bild des Aufpralls, Spalte neben der Mitte
FALL = tuple((FAENGT + 6 + 9 * k, (-3, 2, 0, -2, 3, -1, 1)[k]) for k in range(7))
LAGE = ((-2, 5), (2, 5), (0, 4), (-3, 3), (3, 3), (-1, 2), (1, 2))  # wo sie im Schirm liegen bleiben


def hinten(bild, f, leer):
    glanz = round(weich(f, VOLL - 40, VOLL + 6) * 6) / 6
    for b, p in ((bild, glanz), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(HIMMEL, WARM, p * 0.35))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x, y in ((4, 3), (15, 1), (50, 2), (60, 5)):
            b.setze(x, y, (150, 164, 224))
    if glanz > 0:                                       # warmer Schein im Schnee
        r = 24 * glanz
        for x in range(64):
            if abs(x - SX) < r:
                bild.setze(x, 14, (255, 236, 170))


def schirm(b, kipp, zu_=False, unten=12):
    """Schirm um die Mitte SX: kipp 0 = aufgespannt nach oben, 1 = umgedreht als Schale."""
    rot, hell = (240, 60, 90), (255, 160, 180)
    if zu_:
        b.rechteck(SX, 3, 1, unten - 2, (255, 214, 120))
        for k in range(5):
            b.rechteck(SX - (k > 0) - (k > 3), 4 + k, 1 + 2 * (k > 0) + 2 * (k > 3), 1, rot if k % 2 else hell)
        return
    b.rechteck(SX, 4, 1, unten - 3, (255, 214, 120))
    for dx in range(-7, 8):
        h = 3.4 * math.sqrt(max(0, 1 - (dx / 7.4) ** 2))
        c = hell if abs(dx) in (2, 3, 6, 7) else rot
        s = 1 - 2 * kipp                                # Wölbung klappt um
        oben = 6 - h * s if s > 0 else 4 - h * s
        n = max(1, round(abs(h * s)))
        if s > 0:
            b.rechteck(SX + dx, round(6 - h * s), 1, n if abs(dx) < 7 else 1, c)
        else:
            y = round(4 - kipp - h * s)                 # die Schale hängt frei über dem Kopf der Maus
            b.rechteck(SX + dx, y, 1, 2, c)
    if kipp == 0:
        b.setze(SX, 2, (255, 214, 120))


def extra(bild, f, leer):
    kipp = weich(f, DREHT, FAENGT)
    # Sterne fallen im Hintergrund vorbei
    for k in range(6):
        t = 20 + 27 * k
        u = f - t
        x = (7, 55, 14, 49, 5, 58)[k]
        if 0 <= u < 26 and f < VOLL:
            funkelstern(bild, x + (u * 0.12 if x < 32 else -u * 0.12), -1 + u * 0.55)
            bild.setze(x, -4 + u * 0.55, (170, 160, 130))
        elif 26 <= u < 60 and f < VOLL:
            bild.setze(x + (3 if x < 32 else -3), 13, (255, 226, 120))
    # die gefangenen Sterne
    if kipp >= 1:
        for (t, dx), (lx, ly) in zip(FALL, LAGE):
            if f >= t:
                funkelstern(bild, SX + lx, ly, (255, 214, 70) if (f // 7 + lx) % 3 else (255, 240, 150))
            elif f >= t - 14:
                p = (f - t + 14) / 14
                funkelstern(bild, SX + dx + (lx - dx) * p, -2 + (ly + 2) * p * p)
    # der Schirm
    if f < AUF - 8:                                     # sie bringt ihn zugeklappt mit
        x = round(24 + 5 * weich(f, 8, AUF - 9)) + 4
        bild.rechteck(x, 5, 1, 9, (255, 214, 120))
        bild.setze(x + 1, 13, (255, 214, 120))
        for k in range(5):
            bild.rechteck(x - (k > 0), 6 + k, 1 + 2 * (k > 0), 1, (240, 60, 90) if k % 2 else (255, 160, 180))
    else:
        schirm(bild, kipp, zu_=f < AUF, unten=13 if f >= VOLL else 12)
    # abprallende Sterne
    for t, dx in ABPRALL:
        u = f - t
        ziel = 6 - 3.4 * math.sqrt(1 - (dx / 7.4) ** 2) - 2
        if -12 <= u < 0:
            q = (u + 12) / 12
            funkelstern(bild, SX + dx, -2 + (ziel + 2) * q * q)
        elif 0 <= u < 22:
            s = 1 if dx >= 0 else -1
            y = ziel - 0.55 * u + 0.055 * u * u
            funkelstern(bild, SX + dx + s * u * 0.85, min(12, y))
    # die Maus hält den Schirm, später steckt er im Schnee und sie sitzt daneben
    if f < AUF - 8:
        mx, links = 24 + 5 * weich(f, 8, AUF - 9), False
    elif f < VOLL:
        mx, links = 29, False
    else:
        mx, links = 29 - 4 * weich(f, VOLL, VOLL + 14), False
    schwer = weich(f, FAENGT + 30, VOLL) * (1 - weich(f, VOLL, VOLL + 6))
    hoch = huepft(f, 1, 11) if f >= DA else 0
    maus(bild, mx + (1 if schwer > 0.4 and (f // 3) % 2 else 0), 13 - hoch, f, links=links, zu_=f >= DA and (f // 9) % 2 == 0)
    if IDEE - 8 <= f < IDEE + 8:
        ausruf(bild, 22, 7)
    # Hase und Bär setzen sich dazu
    if f >= KOMMEN:
        p = weich(f, KOMMEN, DA)
        laeuft = f < DA
        haeschen(bild, -6 + 21 * p, 13 - (huepft(f, 2, 8) if laeuft else 0), f, froh=not laeuft)
        baerchen(bild, 71 - 28 * p, 13, f, geht=laeuft, froh=not laeuft)
    if f >= DA + 8:
        herz(bild, 20, 2 + (f // 10) % 2)
        herz(bild, 45, 2 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
