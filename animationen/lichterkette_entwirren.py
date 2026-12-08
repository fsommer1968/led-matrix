"""Lichterkette entwirren: In der Weihnachtsstube steht Papa mit dem Knäuel der Lichterkette da
(die halbe Kette hängt schon am Baum), kratzt sich am Kopf, zerrt dreimal an beiden Enden – der
Knoten platzt, Papa dreht sich und wickelt sich selbst ein. Er zappelt, die Kette flackert
(Wackelkontakt) und dann leuchtet alles: Baum, Kabel am Boden und der eingewickelte Papa. Zum
Schluss geht das Licht aus, die Schlingen rutschen zu Boden, Papa hebt das Knäuel wieder auf –
die Runde geht ohne Sprung in sich über, 255 Bilder.

Sparsam gezeichnet: schwarze Wand und zwei Bodenzeilen (viele gleiche Spalten), Fenster und Truhe
stehen still und sind gleich breit, nur eine Flocke fällt im rechten Fensterflügel (links kostet sie
das Dreifache). Der Baum ist links und rechts gleich, die Lämpchen am Boden wechseln zwischen zwei
Farben – so wiederholen sich Spalten. Die Lämpchen funkeln in drei Gruppen, Wechsel alle sechs Bilder.
"""
from basis import GELB, HAUT, PINK, ROT, SCHWARZ, Bild, dimmen

NAME = "lichterkette_entwirren"
TITEL = "Papa entwirrt die Lichterkette"
MODELL = "Fable xhigh"

WAND_HELL = (28, 8, 34)                        # Schein an der Wand, wenn die Kette leuchtet
BODEN, BODEN_UNTEN = (49, 19, 0), (33, 11, 0)
RAHMEN = (66, 38, 9)                           # Fensterrahmen, Stamm
SCHEIBE = (0, 6, 40)
FLOCKE = (140, 150, 190)
KISTE, KISTE_RAND = (105, 0, 20), (170, 0, 30)
TANNE = (0, 85, 25)
STERN_AUS = (60, 50, 0)
KABEL = (0, 120, 30)
HAAR = (58, 28, 6)
AUGE = (50, 25, 10)
MUND = (150, 30, 30)
PULLI, AERMEL = (0, 70, 230), (0, 45, 160)
HOSE, SCHUH = (70, 70, 95), (130, 130, 150)
LICHTER = [ROT, GELB, (0, 200, 255), PINK, (255, 220, 150)]

PX = 32                                        # Papas Mitte
BX = 55                                        # Mitte des Baums
# Lämpchen am Baum (Abstand von der Mitte, y) – links und rechts gleich: Die rechte Hälfte des Baums
# wiederholt die Spalten der linken, das spart beim Speichern.
BAUM_LICHTER = [(0, 4), (1, 6), (2, 8), (0, 9), (3, 10), (1, 11), (4, 12)]

ZIEHEN, DREHEN, GEFANGEN, AN, AUS = 30, 80, 128, 170, 235      # Beginn der Abschnitte

KNAEUEL = [[".KK.K", "K.aK.", "KK.KK", ".Kb.K", "K.KKc"],
           ["K.KK.", ".Ka.K", "KK.KK", "K.bK.", ".KK.c"]]
KNOTEN = ["K.K", ".a.", "K.K"]


def licht(i, an, f):
    """Farbe des Lämpchens i: aus (matt), halb oder an (funkelt in drei Gruppen)."""
    farbe = LICHTER[i % len(LICHTER)]
    if an == 0:
        return dimmen(farbe, 0.3)
    if an < 1:
        return dimmen(farbe, 0.5)
    return farbe if (f // 6 + i) % 3 else dimmen(farbe, 0.45)


def muster(bild, x0, y0, zeilen, an, f):
    """Knäuel oder Knoten aus Kabel (K) und Lämpchen (a, b, c)."""
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c == "K":
                bild.setze(x0 + dx, y0 + dy, KABEL)
            elif c != ".":
                bild.setze(x0 + dx, y0 + dy, licht(ord(c) - 97, an, f))


def strang(bild, x0, y0, x1, y1, an, f, versatz=0):
    """Stück Kette als Linie, jedes dritte Pixel ein Lämpchen."""
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        farbe = licht(i // 3 + versatz, an, f) if i % 3 == 1 else KABEL
        bild.setze(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, farbe)


def boden_kabel(bild, x_von, an, f):
    """Die Kette liegt vom Baum bis zu Papa auf dem Boden."""
    for x in range(x_von, BX - 5):
        bild.setze(x, 13, licht(x // 4 % 2, an, f) if x % 4 == 1 else KABEL)     # zwei Farben im Wechsel: Spalten wiederholen sich


def ring(bild, cx, y, lage, k, drehung, an, f):
    """Eine Schlinge um Papa: sieben Pixel breit, schräg (lage ±1) oder flach (0)."""
    for i in range(7):
        v = (-1, -1, 0, 0, 0, 1, 1)[i] * lage
        j = i + 2 * k + drehung
        bild.setze(cx - 3 + i, y + v, licht(k + j // 4, an, f) if j % 4 == 0 else KABEL)


def papa(bild, cx, dy, blick, arme, lacht=False):
    """Papa, elf Pixel hoch. blick: 0 vorn, 1 rechts, 2 Rücken, 3 links. arme: Linien Schulter → Hand."""
    y = 3 + dy
    bild.rechteck(cx - 1, y, 3, 1, HAAR)
    gesicht = [(AUGE, HAUT, AUGE), (HAAR, HAUT, AUGE), (HAAR, HAAR, HAAR), (AUGE, HAUT, HAAR)][blick]
    for i, farbe in enumerate(gesicht):
        bild.setze(cx - 1 + i, y + 1, farbe)
    bild.rechteck(cx - 1, y + 2, 3, 1, HAUT)
    if lacht:
        bild.setze(cx, y + 2, MUND)
    bild.rechteck(cx - 2, y + 3, 5, 4, PULLI)
    bild.rechteck(cx - 2, y + 7, 5, 1, HOSE)
    for x in (cx - 2, cx - 1, cx + 1, cx + 2):
        bild.rechteck(x, y + 8, 1, 2, HOSE)
        bild.setze(x, y + 10, SCHUH)
    for x0, y0, x1, y1 in arme:
        bild.linie(x0, y0 + dy, x1, y1 + dy, AERMEL)
        bild.setze(x1, y1 + dy, HAUT)


def stube(bild, f, an):
    """Boden, Fenster mit einer Flocke, Truhe, Baum mit der halben Kette."""
    bild.rechteck(0, 14, 64, 1, BODEN)
    bild.rechteck(0, 15, 64, 1, BODEN_UNTEN)
    bild.rechteck(3, 1, 11, 8, RAHMEN)
    bild.rechteck(4, 2, 4, 6, SCHEIBE)
    bild.rechteck(9, 2, 4, 6, SCHEIBE)
    bild.setze(11, 2 + f % 51 * 5 // 51, FLOCKE)                     # eine Flocke fällt draußen
    bild.rechteck(3, 4, 11, 1, RAHMEN)
    bild.rechteck(4, 7, 4, 1, FLOCKE)                                # Schnee auf dem Sims
    bild.rechteck(9, 7, 4, 1, FLOCKE)
    bild.rechteck(3, 11, 11, 3, KISTE)                               # Truhe, so breit wie das Fenster
    bild.rechteck(3, 11, 11, 1, KISTE_RAND)
    for y in range(2, 13):
        halb = (y - 1) // 2
        bild.rechteck(BX - halb, y, 2 * halb + 1, 1, TANNE)
    bild.setze(BX, 13, RAHMEN)
    stern = GELB if an == 1 else (dimmen(GELB, 0.5) if an else STERN_AUS)
    bild.setze(BX, 0, stern)
    bild.rechteck(BX - 1, 1, 3, 1, stern)
    for i, (dx, y) in enumerate(BAUM_LICHTER):
        bild.setze(BX - dx, y, licht(i + 2, an, f))
        bild.setze(BX + dx, y, licht(i + 2, an, f))


def bilder():
    liste = []
    haengen = [(PX - 3, 6, PX - 3, 9), (PX + 3, 6, PX + 3, 9)]
    for f in range(255):
        an = 0
        if f >= AN and f < AUS or f - GEFANGEN in (34, 35, 38, 39):
            an = 1
        elif AUS <= f < AUS + 2:
            an = 0.5
        bild = Bild(WAND_HELL if an == 1 else SCHWARZ)
        stube(bild, f, an)

        if f < ZIEHEN - 3:                                           # ratlos mit dem Knäuel
            wippen = (f // 7) % 2
            kx, ky = PX + 4, 6 + wippen
            boden_kabel(bild, kx + 5, an, f)
            links = (PX - 3, 6, PX - 2, 3 - (f // 3) % 2) if 9 <= f < 24 else haengen[0]
            papa(bild, PX, 0, 1, [links, (PX + 2, 7, kx, ky + 2)])
            muster(bild, kx, ky, KNAEUEL[wippen], an, f)
            bild.linie(kx + 4, ky + 5, kx + 4, 13, KABEL)
        elif f < ZIEHEN:                                             # nimmt es in beide Hände
            kx = PX + 2 - (f - ZIEHEN + 3) * 2
            boden_kabel(bild, PX + 6, an, f)
            papa(bild, PX, 0, 0, [(PX - 3, 6, PX - 4, 8), (PX + 3, 6, PX + 4, 8)])
            muster(bild, kx, 6, KNAEUEL[0], an, f)
            bild.linie(PX + 5, 9, PX + 5, 13, KABEL)
        elif f < DREHEN:                                             # zerrt an beiden Enden
            c = min(f - ZIEHEN, 47) % 16
            w = 5 if c < 6 else (6 if c < 8 else 7)
            hy = 8 if w == 5 else 7
            ruck = (0, -1, 0, 1)[(c // 2) % 4] if w == 7 else 0
            boden_kabel(bild, PX + w + 2, an, f)
            papa(bild, PX, 0, 0, [(PX - 3, 6, PX - w + ruck, hy), (PX + 3, 6, PX + w + ruck, hy)])
            if w == 5:                                               # locker: großes Knäuel vor dem Bauch
                muster(bild, PX - 2, 7, KNAEUEL[(f // 3) % 2], an, f)
                bild.setze(PX - 4, 8, KABEL)
                bild.setze(PX - 3, 8, KABEL)
                bild.setze(PX + 3, 8, KABEL)
                bild.setze(PX + 4, 8, KABEL)
            else:                                                    # straff: Strang mit kleinem Knoten
                strang(bild, PX - w + 1 + ruck, 7, PX + w - 1 + ruck, 7, an, f)
                muster(bild, PX - 1 + ruck, 6, KNOTEN, an, f)
            bild.linie(PX + w + ruck, hy + 1, PX + w + 1, 13, KABEL)
        elif f < GEFANGEN:                                           # der Knoten platzt, Papa dreht sich ein
            s = f - DREHEN
            blick = (s // 4) % 4
            ringe = 0 if s < 6 else (1 if s < 20 else (2 if s < 34 else 3))
            if s < 20:                                               # Arme fliegen hoch
                hoch = 4 - (s // 2) % 2
                arme = [(PX - 3, 6, PX - 5, hoch), (PX + 3, 6, PX + 5, hoch)]
            else:
                arme = haengen
            papa(bild, PX, 0, blick, arme)
            if s < 6:                                                # Strang fliegt über den Kopf
                strang(bild, PX - 5, 3, PX - 2, 1, an, f)
                strang(bild, PX - 1, 0, PX + 1, 0, an, f, 1)
                strang(bild, PX + 2, 1, PX + 5, 3, an, f, 2)
                bild.linie(PX + 6, 5, PX + 8, 13, KABEL)
                boden_kabel(bild, PX + 9, an, f)
            else:
                boden_kabel(bild, PX + 4, an, f)
            lage = (1, 0, -1, 0)[blick]
            for k in range(ringe):
                ring(bild, PX, 7 + 2 * k, lage, k, s // 2, an, f)
            if s >= 42:
                kopfschlinge(bild, PX, 0, an, f)
        elif f < AUS + 2:                                            # gefangen, zappelt – dann leuchtet alles
            d = f - GEFANGEN
            dx = dy = 0
            arme = haengen
            blick = 0
            if d < 24:                                               # zappelt und hüpft
                dx = (0, 1, 0, -1)[(d // 3) % 4]
                dy = -1 if d % 12 in (3, 4, 5) else 0
            elif AN + 6 <= f < AUS:                                  # freut sich: Hände hoch, hüpft
                e = f - AN
                dy = -1 if e % 16 in (0, 1, 2) else 0
                arme = [(PX - 3, 7, PX - 4, 5), (PX + 3, 7, PX + 4, 5)]
                blick = 1 if 36 <= e < 48 else 0
            boden_kabel(bild, PX + 4, an, f)
            papa(bild, PX + dx, dy, blick, arme, lacht=f >= AN)
            for k in range(3):
                ring(bild, PX + dx, 7 + 2 * k + dy, 1, k, 0, an, f)
            kopfschlinge(bild, PX + dx, dy, an, f)
        else:                                                        # Licht aus, Schlingen rutschen, Knäuel aufheben
            g = f - AUS
            if g < 8:                                                # Schlingen rutschen zu Boden
                boden_kabel(bild, PX + 4, an, f)
                papa(bild, PX, 0, 0, haengen)
                for k in range(3):
                    y = min(12, 7 + 2 * k + g - 1)
                    ring(bild, PX, y, 1 if y < 12 else 0, k, 0, an, f)
            else:                                                    # hebt das Knäuel auf
                a = max(0, g - 9) / 11
                kx, ky = PX - 2 + round(6 * a), 9 - round(3 * a)
                boden_kabel(bild, kx + 5, an, f)
                papa(bild, PX, 0, 1, [haengen[0], (PX + 2, 7, max(kx, PX + 3), ky + 2)])
                muster(bild, kx, ky, KNAEUEL[0], an, f)
                if ky + 5 <= 13:
                    bild.linie(kx + 4, ky + 5, kx + 4, 13, KABEL)
        liste.append(bild)
    return liste


def kopfschlinge(bild, cx, dy, an, f):
    """Eine Schlinge liegt über Papas Kopf, obenauf ein Lämpchen."""
    for dx, y in ((-2, 3), (-1, 2), (1, 2), (2, 3)):
        bild.setze(cx + dx, y + dy, KABEL)
    bild.setze(cx, 2 + dy, licht(1, an, f))
