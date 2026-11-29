"""Konfettikanone: In der Silvesternacht stehen drei Partygäste mit spitzen Partyhütchen
nebeneinander. Der linke hält eine gestreifte Konfettikanone hoch, die beiden anderen halten sich
schon die Ohren zu. Er zieht unten an der Schnur – PENG, es blitzt, und eine bunte Wolke aus
Konfetti spritzt hoch, drei Luftschlangen ringeln sich durchs Bild. Dann rieselt das Konfetti
langsam herab und bleibt auf Hütchen, Köpfen und Schultern liegen, die Luftschlangen hängen sich
über Hut und Schultern. Alle sind bunt gesprenkelt und lachen, der rechte holt Luft und niest eine
Ladung Konfetti aus; zum Schluss schütteln sich alle, das Konfetti fällt herunter, und die Kanone
ist wieder bereit – 255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Nachthimmel mit drei ruhigen Sternen,
Gäste nur bis zur Hüfte (der Körper ist ein Block mit gleichen Spalten), Kanone quer gestreift
(beide Spalten gleich) und nur 30 große Schnipsel (2×1 oder 1×2, dazu vier zum Niesen), die
langsam rieseln.
"""
import math
import random

from basis import (BLAU, GELB, GOLD, H, HAUT, HELLBLAU, LILA, ORANGE, PINK, ROT, TUERKIS, WEISS,
                   Bild)

NAME = "konfetti"
TITEL = "Konfettikanone"
MODELL = "Opus 5.5 hoch"

HIMMEL = (2, 0, 26)
BLITZHIMMEL = (40, 30, 70)                     # PENG: der Himmel leuchtet kurz auf
STERN = (200, 190, 150)
STERNE = [(19, 1), (41, 2), (60, 0)]
AUGE = (0, 0, 0)                               # Augen: LED aus
MUND = (120, 0, 10)
BOMMEL = GOLD
SCHNUR = (200, 200, 200)
KANONE = (ROT, GOLD)                           # Streifen der Röhre

RUNDE = 255
OHREN = (28, 58)                               # Mitte und rechts halten sich die Ohren zu
ZIEHEN = (22, 46)                              # links zieht an der Schnur
PENG = 46
LACHEN = (150, 214)
NIESEN = 186                                   # rechts: Luft holen …, dann HATSCHI
SCHUETTELN = (214, 228)
ZURUECK = (240, 252)                           # die Hand an der Schnur geht wieder hoch

# Gäste: linke Spalte (5 breit), Hut, Hemd, Lachtakt
GAESTE = [(5, PINK, BLAU, 0), (30, GELB, LILA, 1), (50, TUERKIS, ROT, 0)]
OBEN = 3                                       # Hutspitze in Ruhe
MUENDUNG = (12.5, 6.0)                         # oben aus der Kanone

FARBEN = [ROT, GELB, BLAU, PINK, (0, 220, 60), ORANGE, HELLBLAU, LILA, WEISS]


def gast_lage(i, f):
    """Spalte und Hutspitze des Gasts i im Bild f (wippt beim Lachen, schüttelt sich)."""
    x, _, _, takt = GAESTE[i]
    t = OBEN
    if LACHEN[0] <= f < LACHEN[1]:
        t -= ((f - LACHEN[0]) // 3 + takt) % 2
    if i == 2 and NIESEN <= f < NIESEN + 16:
        u = f - NIESEN
        t = OBEN - (1 if u < 9 else 0) + (1 if 9 <= u < 13 else 0)
    if SCHUETTELN[0] <= f < SCHUETTELN[1]:
        x += (1, 0, -1, 0)[((f - SCHUETTELN[0]) // 2 + i) % 4]
    return x, t


def gast(bild, maske, i, f):
    x, t = gast_lage(i, f)
    _, hut, hemd, _ = GAESTE[i]
    teile = []
    teile.append((x + 2, t, BOMMEL))
    teile.append((x + 2, t + 1, hut))
    teile += [(x + k, t + 2, hut) for k in (1, 2, 3)]
    teile += [(x + k, t + 3 + r, HAUT) for k in (1, 2, 3) for r in range(3)]
    for y in range(t + 6, H):
        teile += [(x + k, y, hemd) for k in range(5)]
    lacht = LACHEN[0] <= f < LACHEN[1] or (i == 2 and NIESEN + 9 <= f < NIESEN + 13)
    for xx, yy, farbe in teile:
        bild.setze(xx, yy, farbe)
        maske.add((xx, yy))
    bild.setze(x + 1, t + 4, AUGE)
    bild.setze(x + 3, t + 4, AUGE)
    if lacht:
        bild.setze(x + 2, t + 5, MUND)
    if i > 0 and OHREN[0] <= f < OHREN[1]:                           # Hände an den Ohren
        for s in (x, x + 4):                                         # Arm hoch, Hand am Ohr
            bild.setze(s, t + 3, HAUT)
            bild.rechteck(s, t + 4, 1, 2, hemd)
            maske.update({(s, t + 3), (s, t + 4), (s, t + 5)})
    if i == 0:                                                       # die Kanone vor der rechten Schulter
        ruck = 1 if PENG <= f < PENG + 3 else 0
        for k in range(4):
            for s in (12, 13):
                bild.setze(s, t + 4 + k + ruck, KANONE[k % 2])
                maske.add((s, t + 4 + k + ruck))
        bild.setze(x + 5, t + 6, hemd)                               # Arm zur Kanone
        bild.setze(x + 6, t + 6, HAUT)
        if ZIEHEN[0] <= f < ZIEHEN[1]:
            zug = min(3, (f - ZIEHEN[0]) // 6)
        elif ZIEHEN[1] <= f < ZURUECK[0]:
            zug = 3
        elif ZURUECK[0] <= f < ZURUECK[1]:
            zug = 3 - (f - ZURUECK[0]) // 4
        else:
            zug = 0
        unten = t + 8 + ruck
        for y in range(unten, unten + 1 + zug):                      # Schnur und ziehende Hand
            bild.setze(13 if zug < 3 else 12, y, SCHNUR)
        bild.setze(12, unten + 1 + zug, HAUT)


# Luftschlangen: Farbe, Gast, Landung (Bild), Ringel, Bogenhöhe, Ausflug zur Seite, Hängeform relativ zu Gast-Spalte
# und Hutspitze (in Reihenfolge des Abrollens)
LUFTSCHLANGEN = [
    (PINK, 1, 104, 2, 4, 0, [(3, 0), (4, 1), (4, 2), (5, 3), (5, 4), (4, 5), (5, 6)]),       # über den Hut
    (GELB, 2, 128, 3, 3, 0, [(-1, 6), (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 7), (5, 8), (4, 9)]),      # wie ein Schal
    (HELLBLAU, 0, 146, 4, 3, 34, [(1, 0), (0, 1), (-1, 2), (0, 3), (-1, 4), (0, 5), (-1, 6)]),  # zurück auf den Schützen
]
SPUR = 7                                       # so viele Punkte hat die fliegende Luftschlange


def schlangen_punkt(start, ziel, s, ringel, bogen, ausflug):
    """Kopf der Luftschlange beim Anteil s des Flugs: Bogen nach oben (und zur Seite hinaus und
    zurück), die Ringel werden zum Ende kleiner."""
    x = start[0] + (ziel[0] - start[0]) * s + ausflug * math.sin(math.pi * s)
    y = start[1] + (ziel[1] - start[1]) * s - bogen * math.sin(math.pi * s)
    r = 2.2 * (1 - s)
    w = 2 * math.pi * ringel * s
    return round(x + r * math.sin(w)), round(y - r + r * math.cos(w))


def luftschlangen(bild, f, lagen):
    for farbe, i, landung, ringel, bogen, ausflug, form in LUFTSCHLANGEN:
        gx, gt = lagen[i]
        if f < PENG:
            continue
        if f < landung:                                              # fliegt und ringelt sich
            ruhe = GAESTE[i][0]
            ziel = (ruhe + form[0][0], OBEN + form[0][1])
            punkte = []
            for k in range(SPUR):
                s = (f - k - PENG) / (landung - PENG)
                if s >= 0:
                    punkte.append(schlangen_punkt(MUENDUNG, ziel, s, ringel, bogen, ausflug))
            for a, b in zip(punkte, punkte[1:]):
                bild.linie(a[0], a[1], b[0], b[1], farbe)
            if len(punkte) == 1:
                bild.setze(punkte[0][0], punkte[0][1], farbe)
            continue
        n = min(len(form), (f - landung) // 2 + 1)                   # rollt sich ab
        weg = f - SCHUETTELN[0] - i * 2
        dy = 0 if weg < 0 else round(0.04 * weg * weg + 0.3 * weg)   # abgeschüttelt: fällt herunter
        dx = 0 if weg < 0 else (1 if i == 2 else -1) * min(3, weg // 4)
        for rx, ry in form[:n]:
            bild.setze(gx + rx + dx, gt + ry + dy, farbe)


class Schnipsel:
    def __init__(self, z, k):
        self.farbe = FARBEN[k % len(FARBEN)]
        self.start = PENG + z.randrange(4)
        self.x0, self.y = MUENDUNG
        self.ziel = ZIELE[k % len(ZIELE)] + z.choice([-0.4, 0, 0.4])
        weit = abs(self.ziel - self.x0)
        self.vy = -(0.95 + weit * 0.008 + z.uniform(0, 0.15))     # weite Schnipsel fliegen höher
        self.dauer = 50 + weit * 0.6
        self.fall = z.uniform(0.13, 0.19)
        self.phase = z.uniform(0, 6.3)
        self.zustand = "warten"
        self.halt = None
        self.fan = z.uniform(-2.5, 2.5)                              # die Wolke quillt erst auf
        self.alt = None                                              # zuletzt gezeichnete Spalte


ANZAHL = 30
NIES_ANZAHL = 4
# Zielspalten: vor allem Hüte und Schultern, ein paar fallen dazwischen durch
ZIELE = [5, 7, 9, 30, 32, 34, 50, 52, 54, 4, 8, 29, 33, 49, 53, 20, 41, 60, 6, 31, 51, 24, 45, 1,
         10, 35, 55, 15, 38, 58]


def schnipsel_zellen(x, y, quer):
    x, y = int(round(x)), int(round(y))
    return [(x, y), (x + 1, y)] if quer else [(x, y), (x, y + 1)]


def bilder():
    z = random.Random(2027)
    schnipsel = [Schnipsel(z, k) for k in range(ANZAHL)]
    for k in range(NIES_ANZAHL):                                     # HATSCHI: aus der Nase
        s = Schnipsel(z, k + 3)
        s.zustand, s.start = "nies", NIESEN + 9
        s.vx, s.vy = (-0.5, 0.45, 0.8, -0.25)[k], (-0.6, -0.8, -0.45, -0.9)[k]
        schnipsel.append(s)
    liste = []
    for f in range(RUNDE):
        bild = Bild(BLITZHIMMEL if f == PENG else HIMMEL)
        for sx, sy in STERNE:
            bild.setze(sx, sy, STERN)
        maske = set()
        for i in range(3):
            gast(bild, maske, i, f)
        lagen = [gast_lage(i, f) for i in range(3)]
        if PENG <= f < PENG + 3:                                     # Mündungsblitz
            mx, my = 12, lagen[0][1] + 3
            for dx, dy in ((0, 0), (1, 0), (0, -1), (1, -1), (-1, 0), (2, 0), (0, -2), (1, -2)):
                bild.setze(mx + dx, my + dy, WEISS if f - PENG < 2 else GELB)
        luftschlangen(bild, f, lagen)
        for s in schnipsel:
            if s.zustand == "warten" and f >= s.start:
                s.zustand = "flug"
            if s.zustand == "nies" and f >= s.start:
                s.zustand = "faellt"
                s.x, s.y = lagen[2][0] + (5 if s.vx > 0 else -2), lagen[2][1] + 5   # neben dem Gesicht
            if s.zustand == "flug":
                u = min(1.0, (f - s.start) / s.dauer)               # erst hoch, dann zur Seite
                glatt = u * u * (3 - 2 * u)
                auf = 1 - math.exp(-(f - s.start) / 4)
                s.x = s.x0 + s.fan * auf * (1 - glatt) + (s.ziel - s.x0) * glatt
                if s.vy < s.fall:
                    s.vy = min(s.fall, s.vy + 0.07)
                s.y += s.vy
                quer = int((f + s.phase * 3) // 7) % 2 == 0
                zx = s.x + 0.7 * math.sin(f / 9 + s.phase)
                zellen = schnipsel_zellen(zx, s.y, quer)
                if s.alt is not None and any(c in maske for c in zellen):
                    zx = s.alt                                       # nicht seitlich in einen Gast hinein
                    zellen = schnipsel_zellen(zx, s.y, quer)
                s.alt = zx
                if s.vy > 0 and any((cx, cy + 1) in maske for cx, cy in zellen):
                    # gelandet: welcher Gast trägt es? Es legt sich flach hin.
                    cx = zellen[0][0]
                    i = min(range(3), key=lambda j: abs(lagen[j][0] + 2 - cx))
                    unten = max(cy for _, cy in zellen)
                    s.zustand = "liegt"
                    s.halt = (i, cx - lagen[i][0], unten - lagen[i][1], True)
                elif s.y > H + 1:
                    s.zustand = "weg"
                else:
                    for cx, cy in zellen:
                        bild.setze(cx, cy, s.farbe)
            if s.zustand == "liegt":
                i, dx, dy, quer = s.halt
                gx, gt = lagen[i]
                niest = i == 2 and NIESEN + 9 <= f < SCHUETTELN[0] and dy < 4
                if niest or f >= SCHUETTELN[0] + s.phase * 1.2:
                    s.zustand = "faellt"
                    s.x, s.y = gx + dx, gt + dy
                    if niest:                                        # HATSCHI: fliegt hoch und zur Seite
                        s.vy, s.vx = -0.7, (dx - 2) * 0.35 + 0.3 * math.cos(s.phase * 5)
                    else:
                        s.vy, s.vx = 0.1, 0.4 * math.cos(s.phase * 5)
                else:
                    for cx, cy in schnipsel_zellen(gx + dx, gt + dy, quer):
                        bild.setze(cx, cy, s.farbe)
            if s.zustand == "faellt":
                s.x += s.vx
                s.vx *= 0.92
                s.vy = min(0.6, s.vy + 0.06)
                s.y += s.vy
                if s.y > H + 1:
                    s.zustand = "weg"
                else:
                    for cx, cy in schnipsel_zellen(s.x, s.y, True):
                        bild.setze(cx, cy, s.farbe)
        liste.append(bild)
    return liste
