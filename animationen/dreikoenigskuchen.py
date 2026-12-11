"""Im Dreikönigskuchen ist eine Figur versteckt, und wer sie findet, ist König. Stück für Stück verschwindet er – gefunden hat sie die Maus."""
import math

from basis import GELB, ROT
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "dreikoenigskuchen"
TITEL = "Der Dreikönigskuchen"
MODELL = "Opus 5.5"

STUECKE = [50, 84, 118, 152]
KRONE = ["y.y.y", "yyyyy"]


def hinten(bild, f, leer):
    for b in (bild, leer):                      # der Tisch
        b.rechteck(16, 11, 32, 1, (190, 110, 50))
        b.rechteck(19, 12, 2, 2, (130, 70, 28))
        b.rechteck(43, 12, 2, 2, (130, 70, 28))


def extra(bild, f, leer):
    weg = sum(f >= t for t in STUECKE)
    # der Kuchen: fünf Segmente, von außen verschwinden sie abwechselnd
    segmente = [(20, 5), (25, 5), (30, 5), (35, 5), (40, 4)]
    folge = [0, 4, 1, 3]
    fort = folge[:weg]
    for n, (x, b) in enumerate(segmente):
        if n in fort:
            continue
        if n == 2 and f >= 172:
            continue
        oben = 6 if n in (1, 2, 3) else 7
        bild.rechteck(x, oben, b, 11 - oben, (230, 150, 60))
        bild.rechteck(x, oben, b, 1, (255, 225, 150))
        bild.setze(x + 2, oben, (ROT, (0, 200, 90), (200, 60, 255), (0, 150, 255), ROT)[n])
        bild.rechteck(x, 10, b, 1, (170, 90, 30))
    for n, t in enumerate(STUECKE):             # das Stück wandert zum Kind
        u = f - t
        if 0 <= u < 26:
            links = n % 2 == 0
            von = segmente[folge[n]][0] + 2
            zu = 10 if links else 53
            p = min(1, u / 12)
            x = round(von + (zu - von) * p)
            if u < 14 or u % 8 < 5:
                bild.rechteck(x, 7, 3, 2, (230, 150, 60))
                bild.rechteck(x, 7, 3, 1, (255, 225, 150))
    if f >= 172:                                # im letzten Stück saß die Maus
        z, farben = gestalt("maeuschen")
        hopp = f // 6 % 2 if f >= 190 else 0
        bild.figur(28, 11 - len(z) - hopp, z, farben)
        bild.figur(29, max(0, 11 - len(z) - hopp - 2), KRONE, {"y": GELB})
        for k in range(6):
            bild.setze(24 + k * 3, 10, (230, 150, 60))


bilder = szene("kammer", [
    fig("kind_rot", P(4, -6, **R), P(34, 7, **R), P(58, 7, bewegung="wackeln", **R), P(76, 7, **R), P(126, 7, bewegung="wackeln", **R), P(144, 7, **R), P(204, 7, haltung="jubelt", bewegung="huepfen", **R), P(250, 7)),
    fig("kind_pink", P(4, 70, **L), P(34, 57, **L), P(92, 57, bewegung="wackeln", **L), P(110, 57, **L), P(160, 57, bewegung="wackeln", **L), P(172, 57, **L), P(204, 57, haltung="jubelt", bewegung="huepfen", **L), P(250, 57))],
    [eff("frage", 76, 16, 8, 0), eff("frage", 110, 16, 57, 0), eff("frage", 144, 16, 8, 0), eff("ausruf", 174, 18, 8, 0), eff("ausruf", 176, 18, 57, 0), eff("konfetti", 180, 50, 32, 0)], ende=250, hinten=hinten, extra=extra)
