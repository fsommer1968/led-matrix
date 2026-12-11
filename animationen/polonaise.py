"""Eine Polonaise hüpft durchs Wohnzimmer. Beim zweiten Mal ist sie viel länger: Rentier, Pinguin und Weihnachtsmann tanzen mit, und am Ende läuft der Hund hinterher."""
from szene import P, eff, fig, szene

NAME = "polonaise"
TITEL = "Die Polonaise"
MODELL = "Opus 5.5"

KURZ = ("kind_rot", "opa", "kind_gelb", "kind_pink")
LANG = ("kind_pink", "weihnachtsmann", "kind_gelb", "opa", "pinguin", "wichtel", "kind_rot", "engel", "hund")


def reihe(namen, t0, t1, rechts):
    weit = 80 + 9 * len(namen)
    aus = []
    for k, n in enumerate(namen):
        a = -8 - 9 * k
        b = a + weit
        if n == "hund":
            a, b = a - 5, b - 5
        aus.append(fig(n, P(t0, a if rechts else 63 - a, bewegung="huepfen"), P(t1, b if rechts else 63 - b)))
    return aus


bilder = szene("kammer", [*reihe(KURZ, 4, 92, True), *reihe(LANG, 98, 250, False)],
    [eff("konfetti", 20, 70, 14, 0), eff("konfetti", 20, 70, 50, 0), eff("konfetti", 110, 130, 12, 0), eff("konfetti", 110, 130, 52, 0),
     eff("note", 30, 30, 30, 2), eff("note", 120, 30, 32, 1), eff("note", 190, 30, 32, 1)])
