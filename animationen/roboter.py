"""Der neue Roboter rührt sich nicht. Opa holt die Batterien aus der Fernbedienung, und der Roboter tanzt durchs Zimmer."""
from basis import GELB
from szene import L, P, R, eff, fig, szene

NAME = "roboter"
TITEL = "Batterien fehlen"
MODELL = "Opus 5.5"

RUHT = ["....r....", "....s....", ".sssssss.", ".skkskks.", ".sssssss.", "...sss...", "sSSSSSSSs", "s.SrygS.s", "s.SSSSS.s", "..SS.SS..", "..ss.ss.."]
TANZ1 = ["....r....", "....s....", ".sssssss.", ".seesees.", "ssswwwss.", "s..sss...", "sSSSSSSSs", "..SrygS.s", "..SSSSS.s", "..SS.SS..", ".ss...ss."]
TANZ2 = ["....y....", "....s....", ".sssssss.", ".seesees.", ".sswwwsss", "...sss..s", "sSSSSSSSs", "s.SygrS..", "s.SSSSS..", "..SS.SS..", "..ss.ss.."]
FARBEN = {"s": (165, 175, 200), "S": (70, 100, 190), "k": (25, 25, 40), "e": (0, 255, 120), "w": (255, 255, 255), "r": (255, 30, 30), "y": GELB, "g": (0, 220, 80)}
AN = 138


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Fernseher links
        b.rechteck(0, 4, 11, 8, (70, 72, 90))
        b.rechteck(1, 5, 9, 6, (0, 60, 130) if f < 100 else (10, 10, 18))
        b.rechteck(2, 12, 7, 2, (110, 55, 14))
    if f < 100:
        bild.rechteck(2 + f // 5 % 6, 7, 2, 2, (255, 220, 120))


def extra(bild, f, leer):
    dx = 1 if 56 <= f < 74 and f // 2 % 2 else 0
    if f < AN:
        bild.figur(34 + dx, 3, RUHT, FARBEN)
    else:
        u = f - AN
        weg = (0, 3, 6, 9, 6, 3, 0, -3, -6, -3)[u // 8 % 10] if f < 240 else 0
        bild.figur(34 + weg, 3 - (u // 4 % 2), (TANZ1, TANZ2)[u // 8 % 2], FARBEN)
    if 104 <= f < AN:                           # die Batterie
        x = round(16 + (30 - 16) * min(1, (f - 104) / 24))
        bild.rechteck(x + 2, 6, 2, 1, GELB)
        bild.rechteck(x + 2, 7, 2, 3, (0, 170, 70))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 56, **L), P(AN + 4, 56, haltung="jubelt", bewegung="huepfen", **L), P(240, 56, **L), P(254, 56)),
    fig("opa", P(0, 24, **R), P(54, 24, **R), P(56, 28, **R), P(74, 28, **R), P(80, 28, **L), P(100, 14, **L), P(104, 16, **R), P(128, 28, **R), P(AN, 28, **R), P(AN + 8, 20, bewegung="huepfen", **R), P(240, 20, **R), P(254, 20))],
    [eff("frage", 14, 24, 52, 1), eff("frage", 34, 18, 24, 0), eff("ausruf", 84, 14, 24, 0), eff("ausruf", AN, 14, 50, 1), eff("note", 150, 28, 14, 2), eff("note", 176, 28, 60, 1), eff("note", 204, 28, 14, 2), eff("konfetti", 160, 70, 52, 0)], hinten=hinten, extra=extra)
