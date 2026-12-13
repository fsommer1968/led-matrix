"""Der Fuchs jagt den Schneehasen übers Feld. Der Hase schlägt einen Haken, der Fuchs schießt vorbei und landet kopfüber im Schnee – der Hase macht Männchen."""
from szene import L, P, R, eff, fig, szene

NAME = "hase_haken"
TITEL = "Der Haken"
MODELL = "Opus 5.5"

HAKEN = 80

bilder = szene("schneefeld", [
    fig("hase", P(20, -8, haltung="satz", **R), P(HAKEN, 44, haltung="satz", **R), P(HAKEN + 6, 40, haltung="satz", bogen=4, **L), P(HAKEN + 30, 22, **L),
        P(HAKEN + 36, 22, haltung="maennchen", **R), P(HAKEN + 80, 22, haltung="maennchen", bewegung="wackeln", **R), P(HAKEN + 100, 22, haltung="maennchen", **R), P(210, 22, haltung="satz", **L), P(240, -10, haltung="satz", **L)),
    fig("fuchs", P(30, -16, **R), P(HAKEN + 6, 40, **R), P(HAKEN + 14, 52, haltung="absprung", **R), P(HAKEN + 20, 56, y=13, haltung="kopfueber", **R), P(HAKEN + 50, 56, haltung="strampelt", **R),
        P(HAKEN + 80, 56, haltung="schuettelt", **L), P(HAKEN + 100, 56, haltung="traurig", **L), P(200, 56, haltung="traurig", **L), P(240, 80, haltung="trottet", **R))],
    [eff("funken", HAKEN + 20, 20, 56, 9), eff("ausruf", HAKEN + 8, 12, 40, 0), eff("frage", HAKEN + 84, 24, 56, 0), eff("herz", HAKEN + 60, 30, 22, 0)],
    ende=240)
