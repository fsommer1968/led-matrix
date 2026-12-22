"""Die Maus versinkt im tiefen Schnee bis zu den Ohren, da bindet sie sich zwei große Kekse unter die Füße und stapft stolz obendrauf dahin. Doch dann bekommt sie Hunger, knabbert erst am einen, dann am anderen Keks und sinkt langsam wieder ein."""
import math

from szene import eff, szene
from _buehne import weich
from _stell import stell, weg

NAME = "keksschuhe"
TITEL = "Die Keksschuhe"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D, TIEF = (18, 36, 110), (240, 245, 255), (175, 190, 232), (120, 138, 200)
KEKS, KEKS_D, SCHOKO = (225, 145, 55), (165, 90, 25), (90, 35, 10)
OBEN = 10                                               # Oberkante des tiefen Schnees
VERSINKT, IDEE, HOLT, BINDET, STAPFT, HUNGER, BISS1, BISS2, SINKT, ENDE = 20, 52, 58, 82, 96, 150, 160, 184, 204, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, OBEN, HIMMEL)


def schnee(bild):
    """Der tiefe Schnee liegt vor der Maus."""
    bild.rechteck(0, OBEN, 64, 1, SCHNEE)
    bild.rechteck(0, OBEN + 1, 64, 2, SCHNEE_D)
    bild.rechteck(0, OBEN + 3, 64, 3, TIEF)


def keks_rund(bild, x, y):
    """Großer Keks von vorn, 6×6."""
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 3, 4, 6, KEKS)
    bild.rechteck(x - 3, y - 2, 6, 4, KEKS)
    bild.rechteck(x - 2, y + 2, 4, 1, KEKS_D)
    for dx, dy in ((-2, -1), (0, -2), (1, 0), (-1, 1)):
        bild.setze(x + dx, y + dy, SCHOKO)


def keks_flach(bild, x, y, breit):
    """Keks unter dem Fuß, von der Seite: zwei Zeilen hoch."""
    if breit <= 0:
        return
    x, y = round(x), round(y)
    bild.rechteck(x, y, breit, 1, KEKS)
    bild.rechteck(x, y + 1, breit, 1, KEKS_D)
    for k in range(1, breit, 3):
        bild.setze(x + k, y, SCHOKO)


def ort(f):
    return weg(f, [(0, -6), (VERSINKT, 12), (STAPFT, 12), (HUNGER, 44), (ENDE, 44)])


def extra(bild, f, leer):
    x, laeuft, _ = ort(f)
    if f < VERSINKT:                                    # Schritt für Schritt tiefer
        y = OBEN - 1 + 5 * weich(f, 4, VERSINKT)
        stell(bild, "maeuschen", x, y, "geht", f // 4)
        schnee(bild)
        schnee(leer)
        return
    schnee(leer)
    if f < BINDET:                                      # nur noch die Ohren und die Augen
        strampelt = VERSINKT + 6 <= f < IDEE - 6
        y = 14 - (2 * abs(math.sin(f * 0.4)) if strampelt else 0)
        if f >= HOLT:                                   # sie stemmt zwei Kekse aus dem Schnee
            p = weich(f, HOLT, HOLT + 14)
            for dx in (-7, 7):
                keks_rund(bild, x + dx, 14 - 8 * p)
            y = 14 - 1 * p
        stell(bild, "maeuschen", x, y, "schreck", 0)
        schnee(bild)
        return
    oben = OBEN - 1
    if f < STAPFT:                                      # hopp, die Kekse unter die Füße
        p = weich(f, BINDET, STAPFT - 4)
        for s in (-1, 1):
            if p < 0.6:
                keks_rund(bild, x + s * 7 - s * 4 * p, 6 + 1 * p)
        stell(bild, "maeuschen", x, 14 - 7 * p - 8 * p * (1 - p), "schreck" if p < 0.6 else "steht")
        schnee(bild)
        if p >= 0.6:
            keks_flach(bild, x - 7, oben - 1, 6)
            keks_flach(bild, x + 1, oben - 1, 6)
        return
    # sie steht auf den Keksen; später fehlt Bissen um Bissen
    rest1 = 6 - 2 * sum(f >= BISS1 + 7 * k for k in range(3))
    rest2 = 6 - 2 * sum(f >= BISS2 + 7 * k for k in range(3))
    if f < BISS1 - 6:
        hebt = (f // 5) % 2 if laeuft else 2
        stell(bild, "maeuschen", x, oben - 2 - (1 if laeuft and (f // 5) % 2 else 0), "geht" if laeuft else "steht", f // 5)
        schnee(bild)
        keks_flach(bild, x - 7, oben - 1 - (1 if hebt == 0 else 0), 6)
        keks_flach(bild, x + 1, oben - 1 - (1 if hebt == 1 else 0), 6)
        return
    if f < SINKT:                                       # erst der eine Keks, dann der andere
        in_hand, rest = (1, rest1) if f < BISS2 - 6 else (2, rest2)
        tief = weich(f, BISS1, BISS2 - 6) * 2 + weich(f, BISS2, SINKT) * 2
        kaut = (f // 3) % 2
        stell(bild, "maeuschen", x, oben - 2 + tief + kaut * 0.6, "steht")
        schnee(bild)
        if in_hand == 1:
            keks_flach(bild, x - 7, oben - 1 + round(tief), 6)
        if rest > 0:                                    # den Keks hält sie vor die Nase
            kx, ky = x + 6, oben - 6 + tief
            for dy in range(5):
                for dx in range(rest):
                    if (dx + dy) and not (dy in (0, 4) and dx == rest - 1):
                        bild.setze(kx + 6 - rest + dx, ky + dy, SCHOKO if (dx * 2 + dy) % 5 == 2 else KEKS)
        if kaut:                                        # Krümel
            bild.setze(x + 5, oben - 1, KEKS)
            bild.setze(x + 8, oben, KEKS_D)
        return
    p = weich(f, SINKT, SINKT + 14)                     # … und schon steckt sie wieder drin
    stell(bild, "maeuschen", x, oben + 2 + 3 * p, "schreck")
    schnee(bild)


bilder = szene("kammer", [], [eff("ausruf", IDEE - 4, 14, 20, 1), eff("herz", BISS1 + 4, 24, 36, 2), eff("ausruf", SINKT + 6, 14, 52, 2)], ende=ENDE, hinten=hinten, extra=extra)
