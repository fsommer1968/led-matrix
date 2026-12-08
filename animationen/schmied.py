"""Schmied am Mittelaltermarkt: Links brennt die gemauerte Esse mit Rauchfang, in der Mitte steht
der Amboss, rechts der Löschtrog mit Wasser und die Kiste für die fertigen Eisen; unter dem
Vordach hängt eine Laterne. Der Schmied (grünes Wams, dunkle Lederschürze, nackte Arme) hält einen
Eisenstab mit der Zange in die Glut – dreimal lodern die Flammen auf, der Stab glüht dunkelrot,
rot, orange, gelb. Er schwenkt ihn zum Amboss, greift den Hammer und schlägt sechsmal zu: Bei jedem
Schlag sprühen Funken in Bögen, der Stab biegt sich erst zum flachen Bogen, dann zum Hufeisen und
kühlt dabei von Gelb nach Rot ab. Mit der Zange trägt er das Eisen zum Trog und taucht es ein – das
Wasser brodelt, Dampfwolken zischen auf. Stahlblau zieht er das Hufeisen heraus, hält es hoch (es
blinkt zweimal) und wirft es im Bogen in die Kiste. Dann geht er zurück zur Esse, greift den Stab,
der auf dem Herd bereitliegt, und schiebt ihn in die Glut. Die Runde geht ohne Sprung in sich
über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein dunkler Grund, Vordach und Boden als durchgehende
Zeilen, Esse, Amboss, Trog und Kiste aus gleichen Nachbarspalten, die Flammen in Spaltenpaaren und
wenigen deutlichen Stufen, je Schlag höchstens sieben Funken, wenige Dampfballen und nur eine
Laterne statt einer Wimpelkette (jeder Wimpel kostet in jedem Bild). Leder und Holz bleiben sehr
dunkel (Braun leuchtet auf den LEDs sonst orange); Glut, Eisen und Funken dürfen kräftig leuchten,
sie tragen die Handlung.
"""
import random

from basis import HAUT, NACHTBLAU, WEISS, Bild

NAME = "schmied"
TITEL = "Der Hufschmied"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
BODEN = (60, 66, 100)                          # festgetretener Schnee, eine Zeile
STEIN = (40, 42, 58)                           # Esse und Rauchfang (große Fläche, gedämpft)
STEIN_HELL = (86, 90, 112)
FLAMME = [(255, 200, 0), (255, 100, 0), (215, 30, 0)]                 # Kern, Mitte, Spitze
KOHLE = {1: ((120, 10, 0), (215, 30, 0)), 2: ((215, 30, 0), (255, 100, 0)),
         3: ((255, 100, 0), (255, 200, 0))}
KALT = (95, 100, 125)                          # Eisen, kalt
DUNKELGLUT = (150, 15, 0)
ROTGLUT = (240, 45, 0)
ORANGEGLUT = (255, 110, 0)
GELBGLUT = (255, 200, 0)
WEISSGLUT = (255, 240, 150)
STAHL = (150, 172, 220)                        # fertiges Hufeisen
FUNKE = [(255, 250, 190), (255, 200, 0), (255, 100, 0), (170, 20, 0)]
AMBOSS_HELL = (125, 130, 156)
AMBOSS = (84, 88, 110)
HOLZ = (62, 30, 4)
BAND = (84, 88, 110)                           # Eisenreif am Trog
WASSER = (0, 70, 200)
WASSER_HELL = (0, 190, 255)
DAMPF = [(225, 232, 255), (140, 150, 185), (70, 78, 110)]
ZANGE = (120, 124, 150)
HAMMER = (200, 206, 232)
STIEL = (80, 42, 8)
DACH = (96, 8, 14)                             # Vordach, eine Zeile (gedämpft)
LATERNE = (255, 170, 0)

# Schmied (Blick nach rechts), 5 breit, Kopf in Zeile 4, Stiefel in Zeile 14
FARBEN = {"k": (70, 28, 0), "h": HAUT, "a": (50, 25, 10), "b": (70, 28, 0), "t": (0, 150, 60),
          "l": (66, 30, 4), "p": (50, 70, 115), "s": (62, 30, 4)}
KOERPER = [".kkk.", ".hha.", ".hbb.", "ttttt", "ttlll", "ttlll", "ttlll", ".tlll"]
BEINE = [[".p.p.", ".p.p.", ".ssss"],          # steht
         [".ppp.", ".p.p.", "ss.ss"],          # Schritt
         ["..p..", "..p..", "..ss."]]          # Beine nebeneinander

X_ESSE, X_AMBOSS, X_TROG = 15, 20, 39          # linke Kante des Schmieds an den drei Plätzen
HIEBE = [60, 72, 84, 96, 108, 120]             # Bilder, in denen der Hammer trifft
DAMPFBALLEN = [(154, 50, -1), (156, 53, 1), (159, 51, 0), (163, 53, 1), (167, 50, -1),
               (172, 52, 0), (177, 51, 1)]     # Start, Spalte, Drift
WURF = [(51, 2), (53, 1), (55, 1), (57, 3), (58, 6), (58, 9), (58, 12)]   # ab Bild 206


def glut_stufe(f):
    """1 glimmt, 2 brennt, 3 lodert (drei Stöße aus dem Blasebalg, solange der Stab im Feuer liegt)."""
    if f >= 244 or f < 40:
        return 3 if 3 <= f < 40 and (f - 3) % 13 < 7 else 2
    return 1


def esse(bild, f):
    bild.rechteck(0, 0, 3, 15, STEIN)                                # Kaminwand
    bild.rechteck(3, 1, 7, 2, STEIN)                                 # Rauchfang
    bild.rechteck(3, 9, 11, 6, STEIN)                                # Herd
    bild.rechteck(10, 8, 4, 1, KALT)                                 # der nächste Stab liegt bereit
    stufe, takt = glut_stufe(f), f // 3
    hoehen = {1: [1, 0, 1, 0, 1], 2: [2, 3, 1, 3, 2], 3: [3, 4, 2, 4, 3]}[stufe]
    for i in range(3):                                               # je zwei gleiche Spalten
        h = hoehen[(i * 2 + takt) % 5]
        for x in (3 + 2 * i, 4 + 2 * i):
            bild.setze(x, 9, KOHLE[stufe][(i + takt) % 2])
            for k in range(h):
                bild.setze(x, 8 - k, FLAMME[2] if k == h - 1 else FLAMME[1] if k == h - 2 else FLAMME[0])


def amboss(bild):
    bild.rechteck(28, 10, 11, 1, AMBOSS_HELL)                        # Bahn mit Horn nach rechts
    bild.rechteck(28, 11, 9, 1, AMBOSS)
    bild.rechteck(31, 12, 4, 1, AMBOSS)
    bild.rechteck(30, 13, 6, 1, AMBOSS)
    bild.rechteck(30, 14, 6, 1, HOLZ)                                # Holzklotz


def hammer_steht(bild):
    bild.rechteck(26, 10, 1, 3, STIEL)                               # steht auf dem Kopf neben dem Amboss
    bild.rechteck(25, 13, 3, 2, HAMMER)


def trog_wasser(bild, f):
    for x in range(48, 56):
        brodelt = 154 <= f < 180 and (x + f // 2) % 3 == 0
        bild.setze(x, 10, WEISS if brodelt else WASSER_HELL if 154 <= f < 180 else WASSER)


def trog_und_kiste(bild):
    bild.setze(47, 10, HOLZ)
    bild.setze(56, 10, HOLZ)
    bild.rechteck(47, 11, 10, 4, HOLZ)
    bild.rechteck(47, 12, 10, 1, BAND)
    bild.rechteck(59, 10, 2, 1, KALT)                                # fertige Eisen schauen heraus
    bild.rechteck(62, 10, 2, 1, KALT)
    bild.rechteck(58, 11, 6, 4, HOLZ)
    bild.rechteck(58, 11, 6, 1, BAND)


def dach(bild):
    bild.rechteck(3, 0, 61, 1, DACH)                                 # Vordach des Marktstands
    bild.rechteck(44, 1, 2, 2, LATERNE)                              # Laterne hängt am Balken


def schmied(bild, x0, rechts, schritt):
    bild.figur(x0, 4, KOERPER + BEINE[schritt], FARBEN, spiegeln=not rechts)


def eisen(bild, x, y, form, farbe, richtung=1):
    """Werkstück ab Spalte x (in Blickrichtung), Oberkante y: 0 Stab, 1 flacher Bogen, 2 Hufeisen."""
    if form == 0:
        punkte = [(d, 0) for d in range(5)]
    else:
        punkte = [(1, 0), (2, 0), (3, 0)] + [(d, 1 + k) for d in (0, 4) for k in range(form)]
    for d, dy in punkte:
        bild.setze(x + d * richtung, y + dy, farbe)


def zange(bild, x0, rechts, y, form=None, farbe=None, schub=0):
    """Arm, Zange und Werkstück vor dem Schmied; y ist die Oberkante des Werkstücks."""
    r = 1 if rechts else -1
    vorn = (x0 + 4 if rechts else x0) + schub * r
    zy = y if not form else y + 1                                    # die Zange greift den Schenkel
    if y >= 9:                                                       # schräg hinunter in den Trog
        bild.setze(vorn + r, 8, HAUT)
        bild.setze(vorn + 2 * r, 9, HAUT)
        for d, dy in ((3, 9), (4, 9), (5, 10)):
            bild.setze(vorn + d * r, dy, ZANGE)
    else:
        bild.linie(vorn + r, 7 if zy < 8 else 8, vorn + 2 * r, zy, HAUT)
        for d in (3, 4, 5):
            bild.setze(vorn + d * r, zy, ZANGE)
    if form is not None:
        eisen(bild, vorn + 6 * r, y, form, farbe, r)


def stab_hoch(bild, x0, rechts, farbe):
    """Stab senkrecht an der Zange (beim Umdrehen und beim Aufnehmen vom Vorrat)."""
    r = 1 if rechts else -1
    vorn = x0 + 4 if rechts else x0
    bild.setze(vorn + r, 7, HAUT)
    bild.setze(vorn + 2 * r, 7, HAUT)
    bild.setze(vorn + 3 * r, 7, ZANGE)
    bild.rechteck(vorn + 3 * r, 2, 1, 5, farbe)


def hammer_arm(bild, pose, oben=9):
    """Hammerarm am Amboss: 'hoch', 'mitte' oder 'unten' (trifft das Werkstück mit Oberkante oben)."""
    v = X_AMBOSS + 4
    if pose == "hoch":
        bild.rechteck(v + 1, 3, 1, 4, HAUT)
        bild.setze(v + 1, 2, STIEL)
        bild.rechteck(v, 0, 3, 2, HAMMER)
    elif pose == "mitte":
        for d in (1, 2, 3):
            bild.setze(v + d, 7 - d, HAUT)
        bild.setze(v + 4, 3, STIEL)
        bild.rechteck(v + 5, 1, 3, 2, HAMMER)
    else:
        bild.linie(v + 1, 7, v + 3, oben - 1, HAUT)
        bild.rechteck(v + 4, oben - 1, 3, 1, STIEL)
        bild.rechteck(v + 7, oben - 2, 3, 2, HAMMER)


def funken(bild, f):
    for i, hieb in enumerate(HIEBE):
        t = f - hieb
        if 0 <= t <= 8:
            z = random.Random(100 + i)
            oben = 8 - (0 if i < 1 else 1 if i < 3 else 2)
            for _ in range(7 if i < 4 else 5):
                vx, vy = z.choice([-0.7, 0.5, 0.8, 1.1, 1.5, 1.9]), -z.uniform(0.8, 1.8)
                y = oben + vy * t + 0.13 * t * t
                if y < 14.5:
                    bild.setze(32 + vx * t, y, FUNKE[min(t // 2, 3)])


def dampf(bild, f):
    for start, cx, drift in DAMPFBALLEN:
        a = f - start
        if 0 <= a < 16:
            bild.kreis(cx + drift * (a // 5), 9 - a * 0.6, 0.5 + a * 0.09, DAMPF[min(a // 5, 2)])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 15, 64, 1, BODEN)
        dach(bild)
        esse(bild, f)
        trog_wasser(bild, f)
        dampf(bild, f)

        # wo der Schmied steht und wohin er schaut
        if f < 43 or f >= 237:
            x0, rechts, schritt = X_ESSE, False, 0
        elif f < 49:
            x0, rechts, schritt = X_ESSE + f - 43, True, 1 + f // 2 % 2
        elif f < 132:
            x0, rechts, schritt = X_AMBOSS, True, 0
        elif f <= 150:
            x0, rechts, schritt = X_AMBOSS + f - 131, True, 1 + f // 2 % 2
        elif f < 213:
            x0, rechts, schritt = X_TROG, True, 0
        else:
            x0, rechts, schritt = X_TROG - (f - 212), False, 1 + f // 2 % 2
        if x0 in (X_ESSE, X_AMBOSS, X_TROG):
            schritt = 0
        schmied(bild, x0, rechts, schritt)
        amboss(bild)
        if f < 52 or f >= 125:
            hammer_steht(bild)

        # Zange, Werkstück, Hammer
        if f >= 244 or f < 40:                                       # Stab liegt in der Glut
            if f >= 244 or f < 8:
                farbe = KALT
            else:
                farbe = [DUNKELGLUT, ROTGLUT, ORANGEGLUT, GELBGLUT, WEISSGLUT][min(4, (f - 8) // 7)]
            zange(bild, x0, rechts, 8, 0, farbe)
        elif f < 42:                                                 # herausziehen
            zange(bild, x0, rechts, 8, 0, WEISSGLUT, schub=39 - f)
        elif f < 44:                                                 # im Bogen hinüberschwenken
            stab_hoch(bild, x0, rechts, WEISSGLUT)
        elif f < 50:
            zange(bild, x0, rechts, 8, 0, WEISSGLUT)
        elif f < 128:                                                # auf dem Amboss
            hiebe = (f - 60) // 12 + 1 if f >= 60 else 0
            form = 0 if hiebe < 2 else 1 if hiebe < 4 else 2
            farbe = [WEISSGLUT, GELBGLUT, GELBGLUT, ORANGEGLUT, ORANGEGLUT, ROTGLUT, ROTGLUT][hiebe]
            if f in HIEBE:
                farbe = WEISS                                        # Aufblitzen beim Schlag
            zange(bild, x0, rechts, 9 - form, form, farbe)
            if 52 <= f < 125:
                t = (f - 60) % 12
                pose = "mitte" if f < 54 or t in (3, 4, 11) else "unten" if t < 3 else "hoch"
                hammer_arm(bild, pose, 9 - form)
        elif f < 206:                                                # zum Trog tragen, löschen, zeigen
            hoehe = {128: 6, 152: 6, 153: 7, 154: 8, 155: 9, 156: 10, 179: 10, 180: 9, 181: 8,
                     182: 6, 183: 4, 204: 4, 205: 5}
            y = hoehe.get(f, 5 if f < 152 else 11 if f < 179 else 3)
            zange(bild, x0, rechts, y, 2, ROTGLUT if f < 156 else DUNKELGLUT if f < 157 else STAHL)
            if f in (188, 189, 190, 196, 197, 198):                  # der blanke Stahl blinkt
                bild.setze(50, 3, WEISS)
                if f in (189, 197):
                    for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
                        bild.setze(50 + dx, 3 + dy, WEISS)
        elif f < 237:                                                # Wurf in die Kiste, zurück zur Esse
            if f < 213:
                eisen(bild, *WURF[f - 206], 2, STAHL)
            zange(bild, x0, rechts, 4 if f < 209 else 6 if f < 211 else 8)
        elif f < 240:                                                # greift den Stab, der bereitliegt
            zange(bild, x0, rechts, 8)
        else:                                                        # und schiebt ihn in die Glut
            zange(bild, x0, rechts, 8, 0, KALT, schub=max(f - 244, -3))

        trog_und_kiste(bild)
        funken(bild, f)
        if 154 <= f < 160:                                           # Wasser spritzt
            t = f - 154
            for vx in (-1, 1.2):
                bild.setze(51 + vx * (t + 1), 9 - 2 * t + 0.5 * t * t, WASSER_HELL)
        if f in (212, 213):                                          # das Eisen klirrt in die Kiste
            bild.setze(60, 9, WEISS)
        liste.append(bild)
    return liste
