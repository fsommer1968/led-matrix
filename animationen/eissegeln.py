"""Ein Eissegler saust über den gefrorenen See. Der Pinguin hängt sich hinten an und lässt sich ziehen."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "eissegeln"
TITEL = "Der Eissegler"
MODELL = "Opus 5.5"

BOOT = ["........g...........", ".......rg...........", "......rrg...........", ".....rrrgw..........", "....rrrrgww.........", "...rrrrrgwww........", "..rrrrrrgwwww.......", ".wwwwwwwgwwwww......", "........g...........", "bbbbbbbbbbbbbbbbbbb.", ".bbbbbbbbbbbbbbbbb..", "..k............k....", ".kkkk........kkkkk.."]
F = {"g": (150, 110, 60), "r": (255, 30, 60), "w": WEISS, "b": (0, 110, 220), "k": (190, 200, 220)}
T1, T2, T3 = (14, 66), (84, 146), (168, 240)


def boot(bild, f, t, rechts, gast=False, y=0):
    t0, t1 = t
    if not t0 <= f <= t1:
        return
    x = round(zwischen(f, t0, t1, -34, 70) if rechts else zwischen(f, t0, t1, 70, -44))
    bild.figur(x, y, BOOT, F, spiegeln=not rechts)
    heck = x - 1 if rechts else x + 20
    s = -1 if rechts else 1
    for k in range(5):                          # Eisstaub
        bild.setze(heck + s * (2 + k * 2), 12 - (f + k * 3) % (2 + k // 2), (215, 235, 255))
    if gast:
        z, farben = gestalt("pinguin", "rutscht" if "rutscht" in "rutscht" else "steht")
        px = heck + s * 9 if rechts is False else heck - 9 - len(z[0])
        bild.figur(px, 13 - len(z) - (f // 6 % 5 == 0), z, farben, spiegeln=not rechts)
        bild.linie(heck, 9, px + (len(z[0]) if rechts else 0), 10, (255, 200, 0))


def extra(bild, f, leer):
    boot(bild, f, T1, True)
    boot(bild, f, T2, False)
    boot(bild, f, T3, True, gast=True)


bilder = szene("eis", [
    fig("pinguin", P(0, 34, **R), P(34, 34, haltung="jubelt", bewegung="huepfen"), P(66, 34, **L), P(82, 46, **L), P(100, 46, bewegung="wackeln"), P(118, 40, **R), P(140, 20, **R), P(160, -10, **R))],
    [eff("ausruf", 30, 16, 35, 0), eff("frage", 60, 18, 35, 0), eff("ausruf", 92, 16, 46, 0), eff("herz", 206, 22, 22, 1)], ende=250, extra=extra)
