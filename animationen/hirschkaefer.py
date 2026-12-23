"""Das Rentier hat Schnupfen und liegt mit dem Schal im Stroh, und der Weihnachtsmann sitzt ratlos in seinem Schlitten. Da kommt ein winziger Hirschkäfer mit einem prächtigen Geweih gelaufen und spannt sich davor, der Weihnachtsmann schüttelt den Kopf, doch der Käfer klappt die Flügel aus, brummt los und fliegt mit dem ganzen Schlitten zwischen die Sterne."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import NACHT, SCHATTEN, SCHNEE, weich
from _figurinen import stern
from _form import mal
from _fundus import faden
from _klimperkasten import kaefer, schlitten
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _stell import zu
from _tiere import RENTIER, RENTIERF

NAME = "hirschkaefer"
TITEL = "Der Hirschkäfer vor dem Schlitten"
MODELL = "Opus 5.6"

KOMMT, DA, NEIN, BRUMMT, HEBT, FLIEGT, ENDE = 34, 78, 92, 124, 138, 164, 254
SX, KX = 33, 54
STERNE = ((6, 3), (24, 2), (47, 4), (60, 2), (70, 6), (86, 3), (102, 7), (118, 2), (133, 5))


def hinten(bild, f, leer):
    tief = 7 * weich(f, HEBT, FLIEGT)                   # der Boden sinkt weg
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        t = tief if b is bild else 0
        b.rechteck(0, 14 + round(t), 64, 1, SCHNEE)
        b.rechteck(0, 15 + round(t), 64, 1, SCHATTEN)
    s = 60 * max(0, (f - HEBT) / (ENDE - HEBT)) ** 1.3
    for k, (x, y) in enumerate(STERNE):
        q = round(x - s) % 134 if f >= HEBT else x
        if q < 64:
            bild.setze(q, y, (255, 230, 140) if (f // 16 + k) % 4 else (150, 140, 110))


def haus(b, x, y, farbe):
    """Verschneites Dach mit hellem Fenster tief unter dem Schlitten."""
    b.rechteck(x + 1, y, 5, 1, SCHNEE)
    b.rechteck(x, y + 1, 7, 1, SCHNEE)
    b.rechteck(x + 1, y + 2, 5, 2, farbe)
    b.rechteck(x + 3, y + 2, 1, 1, (255, 220, 110))


def weihnachtsmann(b, x, y, f, blick):
    """Nur Kopf und Schultern; blick = -1 nach links."""
    z = list(SANTA[:9])
    if zu(f, 50, 20):
        z[4] = z[4].replace("k", "h")
    mal(b, x, y, z, SANTAF, blick < 0)


def extra(bild, f, leer):
    # das kranke Rentier im Stroh bleibt unten zurück
    tief = 7 * weich(f, HEBT, FLIEGT) + 6 * weich(f, FLIEGT - 8, FLIEGT + 10)
    ry = 12 + tief
    if ry < 24:
        z = [r for r in RENTIER[:10]]
        if (f // 26) % 3 == 1 or zu(f, 56, 22):
            z[4] = z[4].replace("wk", "bb")
        niest = 14 <= f % 60 < 18 and f < BRUMMT
        mal(bild, 9 + (1 if niest else 0), ry, z, {**RENTIERF, "n": (255, 70, 80)}, True)
        bild.rechteck(9, round(ry) - 2, 5, 2, (70, 170, 255))    # der Schal
        bild.rechteck(9, round(ry), 2, 1, (70, 170, 255))
        for k in range(18):
            bild.rechteck(k, round(ry) + 1 - (k % 3 == 1), 1, 1 + (k % 3 == 1), (255, 205, 90) if k % 2 else (220, 150, 60))
        if niest:
            for k in range(3):
                bild.setze(17 + 2 * k + f % 60 - 14, round(ry) - 5 + k, (200, 235, 255))
    if f >= FLIEGT:                                     # das Dorf zieht unter ihnen vorbei
        s = 0.8 * (f - FLIEGT)
        for k in range(5):
            x = round(66 + 17 * k - s)
            if -8 < x < 64:
                haus(bild, x, 13 + k % 2, ((130, 60, 130), (60, 80, 170), (150, 70, 80))[k % 3])
    # der Schlitten
    hebt = 1.6 * weich(f, HEBT, HEBT + 14)
    if f >= HEBT + 14:
        hebt += 0.5 * math.sin((f - HEBT - 14) * 0.16)
    sy = 13 - hebt
    blick = 1
    if f < KOMMT:
        blick = -1 if (f // 14) % 2 == 0 else 1
    elif NEIN <= f < BRUMMT - 8:                        # er schüttelt den Kopf
        blick = 1 if ((f - NEIN) // 5) % 2 else -1
    wackelt = 1 if BRUMMT + 6 <= f < HEBT and f % 4 < 2 else 0
    schlitten(bild, SX + wackelt, sy, lambda b: weihnachtsmann(b, SX - 1 + wackelt, sy - 3, f, blick))
    if 6 <= f < KOMMT:
        frage(bild, SX + 9, 2)
    # der Hirschkäfer
    if f >= KOMMT:
        kx = 72 + (KX - 72) * weich(f, KOMMT, DA)
        fliegt = f >= BRUMMT
        ky = 13 - 4 * weich(f, HEBT - 6, FLIEGT - 8) - (0.6 * math.sin(f * 0.2) if f >= FLIEGT - 8 else 0)
        zittert = f % 2 if BRUMMT <= f < HEBT else 0
        if f >= DA + 6:                                 # die Leine zum Schlitten
            faden(bild, SX + 7, sy - 3, kx - 5, ky - 2, (255, 225, 130))
        kaefer(bild, kx + zittert, ky, f, links=f < DA, geht=f < DA, fliegt=fliegt)
        if BRUMMT <= f < HEBT:
            ausruf(bild, SX + 9, 1)
    if f >= FLIEGT + 12:
        for k in range(3):                              # Sternenstaub hinter den Kufen
            u = (f + 6 * k) % 18
            stern(bild, SX - 12 - u, sy - 4 + k + u // 9, (255, 225, 110), gross=False) if u < 14 and SX - 12 - u > 1 else None


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
