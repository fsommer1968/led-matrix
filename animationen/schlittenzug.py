"""Drei Kinder hängen ihre Schlitten aneinander, das Pferd zieht den langen Zug übers Feld. Auf dem Rückweg jubeln alle und winken."""
from szene import L, P, R, eff, fig, szene

NAME = "schlittenzug"
TITEL = "Der Schlittenzug"
MODELL = "Opus 5.5"

WENDE = 120
KINDER = (("kind_rot", 14), ("kind_gelb", 26), ("kind_pink", 38))



def zug(versatz, haltung=None):
    """Weg eines Gliedes: hinter dem Pferd um versatz Pixel."""
    hin = [P(0, -10 - versatz, **R), P(WENDE - 20, 80 - versatz, **R)]
    zur = [P(WENDE, 80 + versatz, **L), P(236, -16 + versatz, **L)]
    return hin, zur


teile = []
hin, zur = zug(0)
teile.append(fig("pferd", *[P(p["t"], p["x"], haltung="zieht", blick=p["blick"]) for p in hin + zur]))
for i, (kind, d) in enumerate(KINDER):
    h, z = zug(d)
    teile.append(fig(kind, *[P(p["t"], p["x"], y=10, haltung="winkt" if p["t"] >= WENDE else "jubelt", blick=p["blick"]) for p in h + z]))
    teile.append(fig("schlitten", *[P(p["t"], p["x"], blick=p["blick"]) for p in h + z]))

bilder = szene("schneefeld", teile, [eff("herz", WENDE + 40, 30, 40, 1), eff("note", 40, 30, 20, 1), eff("note", WENDE + 60, 30, 30, 1)],
               wetter="schnee", ende=240)
