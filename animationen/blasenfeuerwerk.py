"""Das Kind pustet statt Raketen Seifenblasen in die Silvesternacht, und hoch oben zerplatzt jede als kleines buntes Feuerwerk. Nur die letzte schnappt sich der Hund, und dann muss er selbst kleine bunte Blasen aufstoßen."""
import math

from szene import eff, gestalt, szene
from basis import mischen

NAME = "blasenfeuerwerk"
TITEL = "Seifenblasen zu Silvester"
MODELL = "Opus 5.6"

KIND = [gestalt("kind_rot", "steht")[0], gestalt("kind_rot", "winkt")[0]]
JUBELT, KF = gestalt("kind_rot", "jubelt")
SITZT, HF = gestalt("hund", "sitzt")
HF = dict(HF, b=(120, 60, 15))
STEHT, _ = gestalt("hund", "steht")
GOLD = (255, 200, 60)
PINK, BLAU, GRUEN, GELB, LILA = (255, 60, 180), (0, 200, 255), (0, 230, 90), (255, 210, 0), (190, 90, 255)
KX = 3                                              # linke Kante des Kindes, die Hand ist bei KX + 6
RING = (10, 8)                                      # Mitte des Rings
PUSTET = 14                                         # so lange wächst eine Blase am Ring
# Blase: Beginn, Ziel x, Ziel y, Flugdauer, Farbe
BLASEN = ((14, 24, 4, 30, PINK), (58, 40, 4, 34, BLAU), (102, 30, 3, 30, GRUEN))
LETZTE = (142, 43, 6, 36, LILA)
SCHNAPP = LETZTE[0] + PUSTET + LETZTE[3]
HICKS = (SCHNAPP + 11, SCHNAPP + 22)


def blase(bild, x, y, d, farbe):
    """Seifenblase mit Durchmesser d (2 bis 5): heller Rand, ein Glanzpunkt."""
    x, y = round(x), round(y)
    rand = mischen(farbe, (255, 255, 255), 0.35)
    if d <= 2:
        bild.rechteck(x, y, 2, 2, rand)
        return
    r = d // 2
    for k in range(-r + 1, r):
        for px, py in ((k, -r), (k, r), (-r, k), (r, k)):
            bild.setze(x + px, y + py, rand)
    if r > 1:
        bild.setze(x - 1, y - 1, (255, 255, 255))


def bluete(bild, f, t, x, y, farbe, r=4):
    """Die Blase zerplatzt als Feuerwerk: ein Kranz aus acht Strahlen."""
    u = f - t
    if 0 <= u < 26:
        c = mischen((0, 0, 0), farbe, 1 if u < 15 else 0.5 if u < 21 else 0.25)
        rad = min(r, 1 + u * 0.6)
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), c)
            if u > 4:
                bild.setze(x + (rad - 2) * math.cos(w), y + (rad - 2) * math.sin(w), c)
        if u < 10:
            bild.setze(x, y, (255, 255, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (240, 245, 255))
        b.rechteck(0, 14, 64, 2, (200, 215, 240))


def extra(bild, f, leer):
    pustet = False
    for t, zx, zy, dauer, farbe in BLASEN + (LETZTE,):
        u = f - t
        if 0 <= u < PUSTET:                         # sie wächst am Ring
            pustet = True
            d = 2 if u < 5 else 3 if u < 10 else 5
            blase(bild, RING[0] + 2 + d // 2, RING[1] - (d == 2), d, farbe)
        elif PUSTET <= u < PUSTET + dauer:          # und steigt schaukelnd auf
            p = (u - PUSTET) / dauer
            x0, y0 = RING[0] + 4, RING[1]
            blase(bild, x0 + (zx - x0) * p, y0 + (zy - y0) * p + math.sin(u / 4) * 0.9 * (1 - p), 5, farbe)
        if t != LETZTE[0]:
            bluete(bild, f, t + PUSTET + dauer, zx, zy, farbe)
    # das Kind mit dem Pustering
    freut = f >= SCHNAPP + 4 or any(0 <= f - (t + PUSTET + d) < 12 for t, _, _, d, _ in BLASEN) and not pustet
    if freut:
        bild.figur(KX, 5 - (f // 4) % 2, JUBELT, KF)
    else:
        bild.figur(KX, 5, KIND[0], KF)
        bild.rechteck(RING[0], RING[1] + 2, 1, 1, GOLD)     # der Stab mit dem Ring vor dem Mund
        bild.setze(RING[0] - 1, RING[1] + 2, KF["g"])
        for dx, dy in ((0, -1), (0, 1), (1, 0), (-1, 0)):
            bild.setze(RING[0] + dx, RING[1] + dy, GOLD)
    # der Hund schaut zu, dann springt er
    if f < SCHNAPP - 5:
        kopf = 1 if any(0 <= f - (t + PUSTET + d) < 8 for t, _, _, d, _ in BLASEN) else 0
        bild.figur(50, 5 - kopf, SITZT, HF, spiegeln=True)
    elif f < SCHNAPP + 8:
        p = (f - SCHNAPP + 5) / 13
        hoch = round(5 * 4 * p * (1 - p))
        bild.figur(45, 7 - hoch, STEHT, HF, spiegeln=True)
        if f >= SCHNAPP:
            for k, (dx, dy) in enumerate(((-3, -2), (-4, 1), (-2, 3), (-1, -4))):
                bild.setze(44 + dx, 8 - hoch + dy, LILA)
    else:
        hickst = any(t <= f < t + 3 for t in HICKS)
        bild.figur(47, 5 - (2 if hickst else 0), SITZT, HF, spiegeln=True)
    for k, t in enumerate(HICKS):                   # hicks: eine kleine Blase, ein kleines Feuerwerk
        u = f - t
        farbe = (LILA, GELB)[k]
        if 0 <= u < 12:
            blase(bild, 44 - u * (1 - k * 0.6), 7 - u * 0.3, 3, farbe)
        bluete(bild, f, t + 12, round(44 - 12 * (1 - k * 0.6)), 3, farbe, 3)


bilder = szene("kammer", [], [eff("ausruf", SCHNAPP + 11, 12, 57, 0)], ende=240, hinten=hinten, extra=extra)
