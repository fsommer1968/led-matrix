"""Es schneit auf die beiden Häuschen von Maus und Bär, der Schnee steigt über die Türen und über die Fenster und über die Dächer, bis nur noch die beiden Schornsteine herausschauen. Da schaut aus dem linken die Maus und aus dem rechten der Bär. Sie klettert heraus und läuft über den Schnee zu ihm hinüber, denn der Schornstein ist jetzt die Haustür."""
import math

from szene import szene
from _form import anteil
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import herzchen

NAME = "schornstein_wird_haustuer"
TITEL = "Die Haustür ist oben"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (40, 62, 140), (228, 236, 255), (168, 188, 240)
WAND, WAND2, TUER, LICHT = (230, 120, 90), (90, 150, 220), (150, 70, 60), (255, 226, 110)
DACH, ZIEGEL, ZIEGEL_H = (246, 249, 255), (206, 84, 80), (255, 150, 130)
ML, BL = 15, 47                                         # Mitte vom Haus der Maus und vom Haus des Bären
STEIGT, VOLL, MAUS, BAER, RAUS, DRUEBEN, FROH, ENDE = 20, 124, 136, 150, 178, 212, 220, 290


def haus(b, x, wand):
    """Häuschen auf Zeile 15 mit Tür, zwei Fenstern, verschneitem Dach und dickem Schornstein."""
    b.rechteck(x - 8, 11, 17, 5, wand)
    b.rechteck(x - 1, 12, 3, 4, TUER)
    for s in (-1, 1):
        b.rechteck(x + 5 * s - 1, 12, 3, 2, LICHT)
    for k, h in enumerate((9, 8, 7, 6)):
        b.rechteck(x - h, 10 - k, 2 * h + 1, 1, DACH if k else SCHNEE_D)
    b.rechteck(x - 3, 5, 7, 2, ZIEGEL)
    b.rechteck(x - 4, 5, 9, 1, ZIEGEL_H)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 15, HIMMEL)
        b.rechteck(0, 15, 64, 1, SCHNEE)
    # wer im Schornstein auftaucht, ist hinter dem Rand
    oben = 15 - round(8 * wegpunkt(f, ((STEIGT, 0), (VOLL, 1))))   # oberste Zeile vom Schnee
    froh = f >= FROH
    raus = f >= RAUS
    hop = huepft(f, 1, 9) if froh else 0
    if MAUS <= f < RAUS:
        n = min(4, (f - MAUS) // 2 + 1)
        maus(bild, ML + 0.5, 4 + 5 - n, f, schal=(255, 214, 60))
    if f >= BAER:
        n = min(5, (f - BAER) // 2 + 1)
        baerchen(bild, BL, 4 + 7 - n, f, froh=froh)
    if f < VOLL - 20:                                   # aus beiden Schornsteinen steigt Rauch
        for m in (ML, BL):
            for k in range(2):
                u = (f + 14 * k + m) % 28
                if u < 24:
                    bild.rechteck(m - 1 + round(1.2 * math.sin(u / 5)), 4 - u // 5, 3 if 6 < u < 18 else 2, 1, (150, 164, 214))
    haus(bild, ML, WAND)
    haus(bild, BL, WAND2)
    # der Schnee
    bild.rechteck(0, oben, 64, 16 - oben, SCHNEE)
    for x in range(0, 64, 9):                           # sanfte Wellen auf der Schneedecke
        if oben < 15 and not any(abs(x + 2 - m) < 7 for m in (ML, BL)):
            bild.rechteck(x, oben, 4, 1, SCHNEE_D)
    if 6 <= f < VOLL:                                   # dicke Flocken
        for k in range(12):
            y = (f * 0.4 + 4.7 * k) % 17 - 1
            x = (k * 23 + 5 * (k % 3)) % 64 + (f // 11 + k) % 2
            if y < oben:
                bild.setze(x, y, (255, 255, 255))
    if raus:                                            # sie klettert heraus und läuft hinüber
        x = wegpunkt(f, ((RAUS, ML), (RAUS + 10, ML + 7), (DRUEBEN, BL - 8)))
        p = anteil(f, RAUS, RAUS + 10)
        y = 5 + p - 0.8 * math.sin(math.pi * p) if p < 1 else 6
        geht = RAUS + 10 <= f < DRUEBEN
        maus(bild, x, y - ((f // 3) % 2 if geht else hop), f, schal=(255, 214, 60))
        for k in range(ML + 8, round(x) - 3, 4):        # ihre Spur
            bild.rechteck(k, 7, 2, 1, SCHNEE_D)
    if f >= FROH + 8:
        herzchen(bild, 31, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
