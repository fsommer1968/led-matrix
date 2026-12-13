"""Das Kind will nicht mehr bis Mitternacht warten und schiebt heimlich den Zeiger der Wanduhr vor. Opa bemerkt es und schiebt ihn zurück – doch dann ist wirklich zwölf, und alle jubeln."""
from szene import P, R, L, eff, fig, szene
import math

NAME = "zeiger_schieben"
TITEL = "Der vorgestellte Zeiger"
MODELL = "Opus 5.5"

MX, MY = 32, 5
SCHIEBT, OPA, ZWOELF = 50, 110, 190
RAND, ZIFFERBLATT, ZEIGER = (150, 100, 55), (245, 240, 220), (30, 30, 35)


def minute(f):
    """Minutenstand der Uhr (60 = Mitternacht)."""
    echt = 48 + f * 12 / ZWOELF
    if SCHIEBT <= f < OPA + 10:
        return min(60, echt + (f - SCHIEBT) // 2)
    return min(60, echt)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for dy in range(-5, 6):
            w = round(math.sqrt(max(0, 25.5 - dy * dy)))
            b.rechteck(MX - w, MY + dy, 2 * w + 1, 1, RAND)
        for dy in range(-4, 5):
            w = round(math.sqrt(max(0, 16.5 - dy * dy)))
            b.rechteck(MX - w, MY + dy, 2 * w + 1, 1, ZIFFERBLATT)
    m = minute(f)
    w = m / 60 * 2 * math.pi
    for r in range(4):
        bild.setze(MX + round(r * math.sin(w)), MY - round(r * math.cos(w)), ZEIGER)
    wh = (11 + m / 60) / 12 * 2 * math.pi
    for r in range(3):
        bild.setze(MX + round(r * math.sin(wh)), MY - round(r * math.cos(wh)), (200, 30, 30))


bilder = szene("stube", [
    fig("kind_gelb", P(0, -4, **R), P(SCHIEBT - 10, 26, **R), P(SCHIEBT, 26, haltung="jubelt", **R), P(SCHIEBT + 25, 26, haltung="jubelt", **R), P(SCHIEBT + 40, 14, **L), P(ZWOELF, 14, **R), P(ZWOELF + 2, 14, haltung="jubelt", **R), P(240, 14, haltung="jubelt", **R)),
    fig("opa", P(OPA - 30, 70, **L), P(OPA, 38, **L), P(OPA + 25, 38, **L), P(OPA + 35, 46, **L), P(240, 46, **L))],
    [eff("ausruf", OPA, 15, 38, 0), eff("frage", OPA + 15, 20, 14, 0), eff("konfetti", ZWOELF, 40, 32, 0), eff("stern", ZWOELF, 15, 32, 0)],
    ende=240, hinten=hinten)
