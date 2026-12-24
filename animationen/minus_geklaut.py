"""Auf der großen Anzeige steht minus 8, und die Maus braucht einen Schlitten. Da nimmt sie einfach das Minus herunter und saust darauf den Hang hinab, doch nun steht dort 8, und der Schnee schmilzt, und Blumen gehen auf, und sie steckt im Gras fest. Schnell bringt sie es zurück, und es schneit wieder."""
import math

from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import mischen

NAME = "minus_geklaut"
TITEL = "Das geklaute Minus"
MODELL = "Opus 5.6"

KALT, WARM = (60, 84, 170), (112, 196, 255)
SCHNEE, WIESE, SCHNEE_D, ERDE = (244, 248, 255), (90, 206, 80), (160, 184, 236), (52, 150, 70)
BLAU, ROT, TAFEL, RAND = (110, 220, 255), (255, 110, 50), (24, 28, 70), (214, 224, 250)
ACHT = [".xxx.", "x...x", "x...x", ".xxx.", "x...x", "x...x", ".xxx."]
IDEE, NIMMT, HAT, FAHRT, UNTEN, TAUT, GRUEN, HOCH, OBEN, HAENGT, KALTN, ENDE = 16, 26, 40, 48, 80, 66, 104, 124, 164, 178, 196, 254
BLUMEN = ((36, (255, 90, 120)), (31, (255, 220, 70)), (24, (255, 130, 220)), (18, (255, 160, 60)), (5, (255, 90, 120)), (1, (255, 255, 255)))


def hang(x):
    """Zeile des Bodens: oben rechts die Tafel, nach links geht es hinunter."""
    if x >= 41:
        return 9
    if x <= 17:
        return 14
    p = (41 - x) / 24
    return round(9 + 5 * p * p * (3 - 2 * p))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, KALT)
        for x in range(64):
            h = hang(x)
            b.rechteck(x, h, 1, 16 - h, SCHNEE_D)
            b.setze(x, h, SCHNEE)


def minus(b, x, y, neigung=0.0):
    """Das Minus als Schlitten: 7 breit, 2 hoch, Mitte bei x."""
    for k in range(-3, 4):
        b.rechteck(round(x) + k, round(y + k * neigung) - 1, 1, 2, BLAU)


def extra(bild, f, leer):
    warm = wegpunkt(f, ((TAUT, 0), (GRUEN, 1), (HAENGT + 4, 1), (KALTN + 10, 0)))
    w = round(warm * 6) / 6
    if w > 0:
        bild.rechteck(0, 0, 64, 9, mischen(KALT, WARM, w))
        for x in range(64):
            h = hang(x)
            bild.rechteck(x, 0, 1, h, mischen(KALT, WARM, w))
            # der Schnee schmilzt fleckig den Hang hinauf weg
            weg = warm > 0.1 + 0.8 * x / 63 
            bild.rechteck(x, h, 1, 1, WIESE if weg else SCHNEE)
            bild.rechteck(x, h + 1, 1, 15 - h, ERDE if weg else SCHNEE_D)
        for x, c in BLUMEN:                             # Blumen wachsen
            g = min(1, max(0, (warm - 0.75) * 4))
            if g > 0:
                n = round(3 * g)
                h = hang(x)
                bild.rechteck(x, h - n, 1, n, (40, 160, 70))
                if g > 0.7:
                    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                        bild.setze(x + dx, h - n - 1 + dy, c if dx or dy else (255, 250, 180))
    if f < TAUT or f >= KALTN:                          # es schneit
        for k in range(12):
            x, y = (k * 17 + 5 + round(math.sin((f + k * 9) / 9))) % 64, (f * 0.35 + k * 5.3) % 17 - 1
            if y < hang(x) and (f < TAUT or y < (f - KALTN) * 0.5):
                bild.setze(x, y, (255, 255, 255))
    # die Tafel mit der Acht
    bild.rechteck(43, 0, 21, 9, RAND)
    bild.rechteck(44, 1, 19, 7, TAFEL)
    c = mischen(BLAU, ROT, w)
    bild.figur(53, 1, ACHT, {"x": c})
    for dx, dy in ((0, 0), (1, 0), (2, 0), (0, 1), (2, 1), (0, 2), (1, 2), (2, 2)):  # das Gradzeichen
        bild.setze(59 + dx, 1 + dy, c)
    if f < HAT or f >= HAENGT:
        blink = f >= HAENGT and f < HAENGT + 16 and (f // 4) % 2
        zerrt = (f // 2) % 2 if HAT - 8 <= f < HAT else 0
        bild.rechteck(45 - zerrt, 4, 7, 2, (255, 255, 255) if blink else BLAU)
    elif (f // 8) % 2 and f > UNTEN:                    # hier fehlt etwas
        for x in (45, 47, 49, 51):
            bild.rechteck(x, 4, 1, 2, (110, 130, 210))
    # die Maus: springt hoch, nimmt das Minus, saust, steckt fest, trägt es zurück
    schal = (255, 225, 90)
    if f < NIMMT:
        maus(bild, 38, hang(38) - 1, f, schal=schal)
        if IDEE - 6 <= f < NIMMT:
            ausruf(bild, 33, 2)
    elif f < HAT:                                       # sie hängt am Rand der Tafel und zerrt
        q = min(1, (f - NIMMT) / 6)
        maus(bild, 38 + 2 * q - ((f // 2) % 2 if f >= HAT - 8 else 0), hang(38) - 1 - 2 * q, f, schal=schal)
    elif f < FAHRT:                                     # das Minus fällt heraus und sie sitzt darauf
        q = (f - HAT) / (FAHRT - HAT)
        minus(bild, 45 - 9 * q, 5 + 3 * q)
        maus(bild, 40 - 4 * q, 6, f, links=True, schal=schal)
    elif f < HOCH:
        p = min(1, (f - FAHRT) / (UNTEN - FAHRT))
        x = 36 - 24 * p
        n = (hang(x + 3) - hang(x - 3)) / 6
        y = hang(x) - 1
        rutscht = f < UNTEN
        minus(bild, x, y, n)
        maus(bild, x, y - 2, f, links=True, schal=schal, zu_=rutscht and (f // 5) % 3 == 0)
        if rutscht:
            for k in range(3):
                bild.rechteck(round(x) + 6 + 2 * k + f % 3, y - 5 + 2 * k, 3, 1, (255, 255, 255))
        if GRUEN - 4 <= f < HOCH - 6:
            frage(bild, 12, 1, (230, 40, 70))
    elif f < HAENGT:                                    # sie trägt es über dem Kopf den Hang hinauf
        x = wegpunkt(f, ((HOCH, 12), (OBEN, 38), (HAENGT, 38)))
        y = hang(x) - 1
        if f < OBEN:
            minus(bild, x, y - 5)
            tropfen(bild, f, x - 5, y - 4, weit=-1)
        else:
            q = (f - OBEN) / (HAENGT - OBEN)
            minus(bild, 38 + 10 * q, 3 + 2 * q)
        maus(bild, x, y, f, schal=schal)
    else:
        froh = f >= KALTN
        maus(bild, 38, hang(38) - 1 - (huepft(f, 1, 9) if froh else 0), f, links=froh, schal=schal, zu_=froh and (f // 10) % 2 == 0)
        if f >= KALTN + 14:
            herzchen(bild, 28, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
