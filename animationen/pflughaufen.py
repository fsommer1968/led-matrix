"""Der Schneepflug schiebt den Schnee der ganzen Straße zu einem Riesenhaufen. Kaum ist er weg, sind die Kinder mit dem Schlitten oben und sausen hinunter."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "pflughaufen"
TITEL = "Der Riesenhaufen"
MODELL = "Opus 5.5"

WEG = 80


def hoehe(x, f):
    voll = min(1, f / WEG)
    return max(0, round(voll * (7 - abs(x - 52) * 0.6)))


def extra(bild, f, leer):
    if f < WEG:                                         # Schnee vor dem Pflug
        x0 = round(-12 + (40 + 12) * f / WEG) + 10
        bild.rechteck(x0, 10, 3, 3, (235, 240, 255))
    for x in range(40, 64):
        h = hoehe(x, f)
        if h:
            bild.rechteck(x, 13 - h, 1, h, (230, 235, 250) if x % 3 else WEISS)


def fahrt(t, farbe, ende):
    kind, schlitten = [], []
    for a, b in ((t, (-6, 13)), (t + 30, (46, 9)), (t + 36, (52, 7)), (t + 44, (52, 7)), (t + 58, (ende + 6, 13)), (t + 66, (ende, 13))):
        kind.append(P(a, b[0], y=b[1] - 3 if a >= t + 44 else b[1], haltung="jubelt" if a >= t + 44 else None, **(L if a >= t + 44 else R)))
        schlitten.append(P(a, b[0] + (0 if a >= t + 44 else -6), y=b[1], **(L if a >= t + 44 else R)))
    kind.append(P(240, ende, y=10, haltung="jubelt", **L))
    schlitten.append(P(240, ende, **L))
    return [fig(farbe, *kind), fig("schlitten", *schlitten)]


bilder = szene("strasse", [fig("schneepflug", P(0, -12, **R), P(WEG, 40, **R), P(WEG + 6, 40, **L), P(WEG + 40, -14, **L))] + fahrt(WEG + 20, "kind_rot", 12) + fahrt(WEG + 60, "kind_gelb", 28),
               [eff("ausruf", WEG + 22, 16, 4, 0), eff("herz", 200, 30, 20, 1)],
               wetter="schnee", ende=240, extra=extra)
