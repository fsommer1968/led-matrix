"""In der Silvesternacht steigen die Raketen über dem Dorf auf. Genau um Mitternacht beginnt es zu schneien, und das Feuerwerk leuchtet durch die tanzenden Flocken."""
from szene import P, R, L, fig, szene, blume

NAME = "silvesterschnee"
TITEL = "Schnee um Mitternacht"
MODELL = "Opus 5.5"

SCHNEE = 100
RAKETEN = ((30, 20, 4, (255, 60, 60)), (60, 44, 3, (80, 200, 255)), (95, 30, 4, (255, 210, 0)), (130, 50, 4, (200, 90, 255)),
           (160, 16, 3, (80, 255, 120)), (190, 40, 4, (255, 255, 255)))


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:
        if t - 14 <= f < t:
            bild.setze(x, y + (t - f) // 2 + 1, (255, 220, 150))
        blume(bild, f, t, x, y, farbe)
    for k in range(max(0, min(18, (f - SCHNEE) // 4))):
        bild.setze((k * 23 + (f // 8) * (1 if k % 2 else -1)) % 64, (k * 5 + f // 3 + k * k) % 14, (235, 240, 255))


J = dict(haltung="jubelt")
bilder = szene("dorf", [
    fig("kind_rot", P(0, -4, **R), P(40, 24, **R), P(SCHNEE, 24, **R), P(SCHNEE + 2, 24, **J), P(240, 24, **J)),
    fig("kind_pink", P(10, 70, **L), P(50, 40, **L), P(SCHNEE, 40, **L), P(SCHNEE + 4, 40, **J), P(240, 40, **J))],
    ende=240, extra=extra)
