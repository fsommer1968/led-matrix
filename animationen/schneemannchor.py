"""Drei Schneemänner singen im Dorf ein Adventslied – der dritte kommt mit jedem Ton zu spät. Die anderen drehen sich um, dann klappt es gemeinsam."""
from szene import L, P, R, eff, fig, szene

NAME = "schneemannchor"
TITEL = "Der Schneemannchor"
MODELL = "Opus 5.5"

TOENE = (12, 36, 60, 84)
CHOR = (172, 196, 220)
noten = [eff("note", t, 22, x, 1) for t in TOENE for x in (27, 41)]
noten += [eff("note", t + 12, 22, 55, 1) for t in TOENE] + [eff("note", 128, 26, 55, 1)]
noten += [eff("note", t, 22, x, 1) for t in CHOR for x in (27, 41, 55)]

bilder = szene("dorf", [
    fig("schneemann", P(0, 20), P(120, 20), P(126, 20, **R), P(160, 20, **R), P(166, 20, **L), P(240, 20, **L)),
    fig("schneemann", P(0, 34), P(120, 34), P(126, 34, **R), P(160, 34, **R), P(166, 34, **L), P(240, 34, **L)),
    fig("schneemann", P(0, 48, **L), P(140, 48, **L), P(141, 48, bewegung="wackeln", **L), P(160, 48, **L), P(240, 48, **L))],
    noten + [eff("frage", 136, 18, 20, 0), eff("frage", 138, 18, 34, 0), eff("herz", 224, 30, 34, 1)],
    wetter="schnee", ende=240)
