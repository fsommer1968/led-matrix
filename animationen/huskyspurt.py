"""In der Silvesternacht ziehen zwei Huskys das Kind im Schlitten den Hügel hinauf, damit es das Feuerwerk von oben sehen kann. Doch oben ist das Feuerwerk schon vorbei, und gerade da steigt eine letzte, riesige Rakete nur für die drei in den Himmel."""
import math

from szene import blume, eff, gestalt, szene
from basis import mischen
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "huskyspurt"
TITEL = "Die letzte Rakete"
MODELL = "Opus 5.5"

SCHNEE, KANTE, SEIL = (200, 215, 240), (240, 245, 255), (255, 0, 40)
OBEN, DREHT, STEIGT, KNALL = 118, 128, 150, 172
SCHLITTEN = [(0, -30, 0), (OBEN, 28, 0), (240, 28, 0)]  # linke Kante des Schlittens
FERN = ((8, 22, 2, (255, 0, 160), 2), (28, 34, 3, (0, 200, 255), 2), (46, 12, 2, (255, 210, 0), 2),
        (66, 26, 2, (0, 220, 90), 2), (88, 8, 3, (255, 90, 0), 2))


def boden(x):
    """Zeile der Füße am Hang: unten flach, dann ansteigend, oben die Kuppe."""
    return 13 if x < 12 else 9 if x >= 32 else 13 - (x - 12) // 5


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x in range(12, 64):
            y = boden(x) + 1
            b.rechteck(x, y, 1, 16 - y, SCHNEE)
            b.setze(x, y, KANTE)


def rakete(bild, f):
    """Die große Rakete steigt aus dem Tal auf und platzt zu einer riesigen Blüte."""
    u = f - STEIGT
    if 0 <= u < KNALL - STEIGT:
        p = u / (KNALL - STEIGT)
        x, y = 10 + 4 * p, 15 - 9 * p
        for k in range(4):
            bild.setze(round(x - 0.3 * k), round(y + k), mischen((0, 0, 0), (255, 180, 60), 1 - k * 0.25))
    u = f - KNALL
    if 0 <= u < 60:
        hell = 1 if u < 26 else 0.6 if u < 40 else 0.3
        r = min(8, 1 + u * 0.6)
        sinkt = max(0, u - 20) * 0.08
        for k in range(12):
            w = k * math.pi / 6
            farbe = ((255, 0, 160), (255, 210, 0), (0, 200, 255))[k % 3]
            for a in (r, r - 2):
                if a > 0:
                    bild.setze(round(14 + a * math.cos(w)), round(6 + a * 0.75 * math.sin(w) + sinkt * a),
                               mischen((0, 0, 0), farbe, hell))
        if u < 8:
            bild.rechteck(13, 5, 3, 3, (255, 255, 230))


def extra(bild, f, leer):
    for t, x, y, farbe, r in FERN:                  # fernes Feuerwerk über dem Tal, wird weniger
        blume(bild, f, t, x, y, farbe, r)
    rakete(bild, f)
    sx = round(pfad(f, SCHLITTEN)[0])
    faehrt = f < OBEN
    lauf = (f // 4) % 2 if faehrt else 0
    # zwei Huskys vor dem Schlitten
    for i, hx in enumerate((sx + 13, sx + 23)):
        y = boden(hx + 4)
        if faehrt:
            zeilen, farben = gestalt("husky", "geht", lauf)
            bild.figur(hx, y - 5, zeilen, farben)
        else:
            zeilen, farben = gestalt("husky", "sitzt", 0)
            bild.figur(hx, y - 5, zeilen, farben, spiegeln=f >= DREHT + 6 + 4 * i)
    # Seil vom Schlitten zum ersten Husky und weiter
    sy = boden(sx + 5)
    hoehe = 2 if faehrt else 1                      # beim Sitzen hängt das Seil durch
    for x in list(range(sx + 11, sx + 14)) + list(range(sx + 21, sx + 23)):
        bild.setze(x, boden(x) - hoehe, SEIL)
    # Kind im Schlitten: sitzt, dreht sich oben zum Tal um, jubelt beim Knall
    zeilen, farben = gestalt("kind_rot", "jubelt" if f >= KNALL + 4 and (f // 8) % 2 else "steht")
    bild.figur(sx + 3, sy - 8, zeilen[:5], farben, spiegeln=f >= DREHT)
    zeilen, farben = gestalt("schlitten")
    bild.figur(sx, sy - 5, zeilen, farben)


bilder = szene("kammer", [],
    [eff("frage", DREHT + 4, 18, 38, 0), eff("ausruf", STEIGT + 4, 12, 38, 0), eff("herz", KNALL + 30, 40, 48, 1)],
    ende=240, hinten=hinten, extra=extra)
