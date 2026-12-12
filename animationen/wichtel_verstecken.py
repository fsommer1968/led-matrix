"""Drei Wichtel verstecken sich hinter großen Geschenken, der Weihnachtsmann sucht. Zwei sind gut versteckt – beim dritten schaut die Zipfelmütze heraus."""
from szene import L, P, R, eff, fig, szene

NAME = "wichtel_verstecken"
TITEL = "Verstecken in der Werkstatt"
MODELL = "Opus 5.5"

bilder = szene("kammer", [
    fig("wichtel", P(0, -4), P(30, 14), P(165, 14), P(176, 9, y=13, bogen=7, haltung="jubelt"), P(240, 9, haltung="jubelt")),
    fig("wichtel", P(0, -10), P(38, 32), P(170, 32), P(181, 32, y=4, bogen=4, haltung="jubelt"), P(240, 32, y=4, haltung="jubelt")),
    fig("wichtel", P(0, -16), P(46, 50, y=10), P(143, 50, y=10), P(153, 58, y=13, bogen=6, haltung="jubelt"), P(240, 58, haltung="jubelt")),
    fig("geschenk", P(0, 14), P(240, 14)),
    fig("geschenk", P(0, 32), P(240, 32)),
    fig("geschenk", P(0, 50), P(240, 50)),
    fig("weihnachtsmann", P(55, 70, **L), P(78, 21, **L), P(98, 21, **L), P(108, 26, **R), P(124, 26, **R), P(136, 26, **R), P(160, 30, haltung="jubelt", bewegung="wackeln", **R), P(240, 30, haltung="jubelt", **R))],
    [eff("frage", 82, 16, 21, 0), eff("frage", 112, 16, 26, 0), eff("ausruf", 132, 14, 50, 0),
     eff("herz", 186, 30, 32, 0), eff("herz", 196, 30, 14, 1), eff("herz", 206, 30, 54, 1)],
    ende=240)
