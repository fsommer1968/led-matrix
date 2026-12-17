"""Zwei Kinder werfen sich in der Silvesternacht einen leuchtenden Ball zu, der in immer neuen Farben durch die Dunkelheit fliegt. Um Mitternacht gerät ein Wurf viel zu hoch, der Ball steigt und steigt und platzt am Himmel als großes Feuerwerk, mit dem das neue Jahr beginnt."""
import math

from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "leuchtball"
TITEL = "Der Leuchtball"
MODELL = "Opus 5.5"

LB, RB, HAND = 9, 51, 10                            # Ball in der linken und rechten Hand (linke Spalte) und Zeile
FARBEN = ((255, 220, 60), (60, 220, 255), (255, 60, 200), (120, 255, 80))
WUERFE = (16, 46, 76, 106)                          # abwechselnd links → rechts und zurück
FLUG = 24
HOCH, OBEN, PLATZT = 136, 154, 160                  # der zu hohe Wurf


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def farbe(f):
    return FARBEN[(f // 16) % len(FARBEN)]


def ball(bild, f, x, y):
    """Leuchtender Ball 2×2 mit schwachem Schein ringsum."""
    c = farbe(f)
    schein = tuple(v * 3 // 10 for v in c)
    for dx, dy in ((-1, 0), (-1, 1), (2, 0), (2, 1), (0, -1), (1, -1), (0, 2), (1, 2)):
        bild.setze(x + dx, y + dy, schein)
    bild.rechteck(x, y, 2, 2, c)


def platzen(bild, f, t, x, y, farbe):
    """Großes Feuerwerk aus dem Ball: sechzehn Strahlen mit weißem Schweif, die langsam absinken und verglühen."""
    u = f - t
    if 0 <= u < 36:
        rad, hell = min(8, 1 + u * 0.7), 1 if u < 18 else 0.55 if u < 27 else 0.25
        sinkt = (u / 14) ** 2
        for k in range(16):
            w = k * math.pi / 8
            for s, c in ((rad, farbe), (rad - 2, (255, 255, 230))):
                if s > 0:
                    bild.setze(x + s * math.cos(w), y + 0.6 * s * math.sin(w) + sinkt, tuple(round(v * hell) for v in c))


def ort(f):
    """Wo der Ball ist (linke obere Ecke) und wer gerade wirft: ('L'/'R', Bilder seit dem Wurf) oder None."""
    for i, t in enumerate(WUERFE):
        u = f - t
        if 0 <= u < FLUG:
            p = u / FLUG
            a, b = (LB, RB) if i % 2 == 0 else (RB, LB)
            return a + (b - a) * p, HAND - 5 * 4 * p * (1 - p), "LR"[i % 2], u
    if f < WUERFE[0]:
        return LB, HAND, None, None
    for i, t in enumerate(WUERFE):
        if t + FLUG <= f < (WUERFE + (HOCH,))[i + 1]:
            return (RB if i % 2 == 0 else LB), HAND, None, None
    if HOCH <= f < OBEN:                                # viel zu fest: hinauf über alle Köpfe
        p = (f - HOCH) / (OBEN - HOCH)
        return LB + (31 - LB) * p, HAND - (HAND - 2) * math.sin(math.pi / 2 * p), "L", f - HOCH
    if OBEN <= f < PLATZT:
        return 31, 2, None, None
    return None


def extra(bild, f, leer):
    o = ort(f)
    if o:
        x, y, werfer, u = o
        if OBEN <= f < PLATZT and f % 2:                # kurz vor dem Platzen glüht er weiß auf
            bild.rechteck(round(x), round(y), 2, 2, (255, 255, 255))
        else:
            ball(bild, f, round(x), round(y))
    platzen(bild, f, PLATZT, 32, 3, farbe(PLATZT - 1))  # der Ball platzt
    u = f - PLATZT - 10
    if 0 <= u < 44:                                     # Glitzerregen
        for k in range(9):
            v = u - k * 2
            if v >= 0 and 3 + v // 4 < 12:
                bild.setze(24 + k * 2, 3 + v // 4 + k % 2, FARBEN[k % 4] if (v // 2 + k) % 3 else (255, 255, 230))
    for k, (t, x, y) in enumerate(((182, 16, 3), (192, 48, 2), (204, 24, 4), (214, 42, 3), (224, 33, 2))):
        u = f - t + 10                                  # jetzt geht überall das Feuerwerk los
        if 0 <= u < 10:
            bild.setze(x, 12 - u, (255, 230, 150))
        blume(bild, f, t, x, y, FARBEN[(k + 1) % 4], 4)
    # die Kinder: werfen mit erhobenem Arm, schauen dem zu hohen Ball nach und jubeln am Ende
    links = rechts = "steht"
    if o and o[2] == "L" and o[3] < 4:
        links = "winkt"
    if o and o[2] == "R" and o[3] < 4:
        rechts = "winkt"
    if HOCH + 8 <= f < PLATZT:
        rechts = "jubelt"                               # will den Ball noch fangen
    if f >= PLATZT + 12:
        links = "jubelt" if (f // 8) % 2 else "steht"
        rechts = "jubelt" if (f // 8) % 2 == 0 else "steht"
    bild.figur(LB - 5, 6, *gestalt("kind_rot", links))
    bild.figur(RB, 6, *gestalt("kind_gelb", rechts), spiegeln=True)


bilder = szene("kammer", [],
    [eff("frage", HOCH + 10, 16, 56, 1), eff("herz", PLATZT + 40, 40, 32, 9)],
    ende=240, hinten=hinten, extra=extra)
