"""Ein Tiger sieht zum ersten Mal Schnee. Er schnuppert vorsichtig, tatzt hinein – und wälzt sich dann vor Vergnügen darin."""
from szene import P, R, L, eff, fig, szene

NAME = "tiger_schnee"
TITEL = "Der Tiger im Schnee"
MODELL = "Opus 5.5"

bilder = szene("schneefeld", [
    fig("tiger", P(0, -10, **R), P(40, 22, **R), P(50, 22, haltung="buckel", **R), P(80, 22, haltung="buckel", **R), P(90, 28, **R), P(110, 32, haltung="ruht", **R), P(130, 32, haltung="ruht", bewegung="wackeln", **L), P(160, 34, haltung="ruht", bewegung="wackeln", **R), P(180, 34, haltung="ruht", **R), P(190, 34, haltung="sitzt", **R), P(240, 34, haltung="sitzt", **R))],
    [eff("frage", 50, 25, 22, 2), eff("ausruf", 92, 15, 28, 2), eff("herz", 185, 40, 34, 3)],
    wetter="schnee", ende=240)
