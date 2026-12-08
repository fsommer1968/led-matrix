"""Linzer Augen, von oben auf das dunkle Backblech gesehen: Drei große, goldgelbe Plätzchenböden
liegen nebeneinander. Ein Löffel kommt von oben, setzt auf jeden Boden rote Marmelade und verstreicht
sie mit einer kleinen Runde. Dann gleitet auf jeden Boden ein Deckel mit drei Löchern, durch die die
Marmelade schaut. Ein Sieb wandert rüttelnd über die Reihe, Puderzucker rieselt, die Deckel werden
Korn für Korn weiß. Das Licht geht aus – und die roten Augen leuchten im Dunkeln auf, eines nach dem
anderen, mit rotem Schein; die Plätzchen blinzeln und zwinkern. Das Licht kommt zurück, die fertige
Reihe rutscht nach rechts hinaus und drei neue Böden rücken nach. Die Runde geht ohne Sprung in sich
über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein einfarbiges Blech, drei gleiche Plätzchen im festen
Raster, Löffelstiel und Siebrand als gerade Striche, Licht und Glut in wenigen deutlichen Stufen.
Kein Braun (leuchtet auf den LEDs orange): der Teig ist hell goldgelb, der Rand dunkler Honig.
Kein Text.
"""
import random

from basis import Bild, dimmen, mischen

NAME = "linzer_augen"
TITEL = "Linzer Augen leuchten"
MODELL = "Fable xhigh"

BLECH = (6, 8, 30)                             # dunkles Backblech, bläulich (Gold und Rot heben sich ab)
TEIG = (250, 180, 45)
RAND = (185, 100, 0)                           # gebackener Rand
MARMELADE = (200, 0, 25)
GLANZ = (255, 120, 120)                        # Glanzpunkt auf frischer Marmelade
ZUCKER = (235, 235, 250)
STAHL = (170, 180, 210)                        # Löffel und Siebrand
MULDE = (80, 86, 110)                          # leerer Löffel innen, Siebgeflecht
GRIFF = (0, 160, 110)                         # grüner Griff am Sieb
GLUT = [(110, 0, 12), (190, 0, 10), (255, 0, 0), (255, 0, 0)]       # Augen glimmen auf
ROT = (255, 0, 0)
LICHT = [1.0, 0.7, 0.45, 0.28]                 # Küchenlicht in vier Stufen

# ── Ablauf ─────────────────────────────────────────────────────────
T_LOEFFEL, JE_LOEFFEL = 6, 17                  # je Boden: absenken, verstreichen, abheben
T_DECKEL, JE_DECKEL = 57, 18                   # je Boden: Deckel gleitet herunter
T_SIEB, T_DUNKEL = 111, 163                    # Sieb wandert über die Reihe
T_GLUT, T_HELL, T_SCHUB = 171, 223, 231        # Augen leuchten, Licht an, Reihe rutscht hinaus
RASTER, X_ERSTES, Y_OBEN = 21, 4, 1            # drei Plätzchen, 14 breit, 7 Abstand
SCHUB = 3 * RASTER                             # genau drei Plätze weiter → nahtlos

# geschlossen: (Plätzchen, von, bis, welche Augen)
ZU = [(1, 189, 192, "lr"), (0, 197, 200, "lr"), (2, 204, 207, "lr"), (1, 212, 217, "r")]

KREIS = ["....xxxxxx....",
         "..xxxxxxxxxx..",
         ".xxxxxxxxxxxx.",
         ".xxxxxxxxxxxx.",
         "xxxxxxxxxxxxxx",
         "xxxxxxxxxxxxxx",
         "xxxxxxxxxxxxxx",
         "xxxxxxxxxxxxxx",
         "xxxxxxxxxxxxxx",
         "xxxxxxxxxxxxxx",
         ".xxxxxxxxxxxx.",
         ".xxxxxxxxxxxx.",
         "..xxxxxxxxxx..",
         "....xxxxxx...."]
FLAECHE = {(x, y) for y, z in enumerate(KREIS) for x, c in enumerate(z) if c == "x"}
KANTE = {(x, y) for x, y in FLAECHE
         if not {(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)} <= FLAECHE}
AUGE_L = [(3, 4), (4, 4), (3, 5), (4, 5)]
AUGE_R = [(9, 4), (10, 4), (9, 5), (10, 5)]
MUND = [(6, 8), (7, 8), (6, 9), (7, 9)]
LOECHER = set(AUGE_L + AUGE_R + MUND)
HOF = {(x + dx, y + dy) for x, y in LOECHER for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - LOECHER
KLECKS = [set()] + [{(x, y) for x, y in FLAECHE if (x - 6.5) ** 2 + (y - 6.5) ** 2 <= r}
                    for r in (1, 5, 11, 19, 25)]                     # Marmelade in fünf Größen

_Z = random.Random(8)                          # je Plätzchen: wann welches Pixel Zucker abbekommt
KORN = [{p: _Z.random() for p in sorted(FLAECHE)} for _ in range(3)]

LOEFFEL = ["..ss..", ".sRRs.", "sRRRRs", "sRRRRs", "sRRRRs", ".ssss."]
SENKEN = [-11, -7, -4, -2, -1]
RUEHREN = [(0, 0), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
HEBEN = [-1, -3, -6, -9, -12, -15]
SIEB = ["kkkksssssssssssssssss",                # Griff, Stiel, Rand; darunter der Korb von der Seite
        ".......sgzgzgzgzgzgzs",
        "........gzgzgzgzgzgz.",
        ".........zgzgzgzgzg..",
        "...........gzgzgz...."]
KRUEMEL = [(20, 3), (23, 12), (19, 14), (41, 6), (44, 13), (40, 10), (62, 4), (61, 12), (1, 8)]


def licht_stufe(f):
    if T_DUNKEL <= f < T_HELL:
        return min(3, (f - T_DUNKEL) // 2)
    if T_HELL <= f < T_HELL + 4:
        return 2 - (f - T_HELL) // 2
    return 0


def sieb_mitte(f):
    """Mitte des Siebs (ohne Rütteln); vor und nach dem Lauf weit außerhalb."""
    if f < T_SIEB:
        return -100
    if f >= T_DUNKEL:
        return 200
    return -8 + (f - T_SIEB) * 86 // (T_DUNKEL - T_SIEB - 1)


def boden(bild, x0, hell):
    for x, y in FLAECHE:
        bild.setze(x0 + x, Y_OBEN + y, dimmen(RAND if (x, y) in KANTE else TEIG, hell))


def marmelade(bild, x0, stufe, hell, glanz=False):
    for x, y in KLECKS[stufe]:
        bild.setze(x0 + x, Y_OBEN + y, dimmen(MARMELADE, hell))
    if glanz and stufe >= 2:
        bild.setze(x0 + 5, Y_OBEN + 5, GLANZ)


def deckel(bild, k, x0, y0, f, hell):
    """Deckel mit drei Löchern (durchsichtig); Puderzucker je Pixel, sobald das Sieb darüber war."""
    mitte = sieb_mitte(f)
    hoch = min(2, Y_OBEN - y0)                                       # schwebt noch: Schatten am unteren Rand
    blech = dimmen(BLECH, hell)
    for x, y in {(x, y + d) for x, y in FLAECHE for d in range(1, hoch + 1)} - FLAECHE:
        unten = bild.hole(x0 + x, y0 + y)
        if unten is not None and unten != blech:
            bild.setze(x0 + x, y0 + y, dimmen(unten, 0.4))
    for x, y in FLAECHE - LOECHER:
        farbe = RAND if (x, y) in KANTE else TEIG
        if farbe is TEIG and (mitte - (x0 + x)) / 7 > KORN[k][(x, y)]:
            farbe = ZUCKER
        bild.setze(x0 + x, y0 + y, dimmen(farbe, hell))


def augen(bild, k, x0, f, hell):
    """Im Dunkeln: Löcher glimmen auf, roter Schein auf dem Zucker ringsum, Blinzeln."""
    start = T_GLUT + 5 * k
    if f < start or f >= T_HELL + 4:
        return
    stufe = min(3, (f - start) // 2) if f < T_HELL else 2 - (f - T_HELL) // 2
    zu = "".join(w for kk, a, b, w in ZU if kk == k and a <= f < b)
    puls = 0.5 if (f // 6) % 2 else 0.3
    lid = dimmen(ZUCKER, hell)
    if stufe >= 2:
        for x, y in HOF:
            bild.setze(x0 + x, Y_OBEN + y, mischen(lid, ROT, puls))
    for name, loch in (("l", AUGE_L), ("r", AUGE_R), ("m", MUND)):
        for i, (x, y) in enumerate(loch):
            if name in zu:                                           # zu: oben Lid, unten ein Glimmen
                bild.setze(x0 + x, Y_OBEN + y, lid if i < 2 else GLUT[0])
            else:
                bild.setze(x0 + x, Y_OBEN + y, GLUT[stufe])
        if name in zu:                                               # kein Schein um das geschlossene Auge
            for x, y in loch:
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        if (x + dx, y + dy) in HOF and (name != "l" or x + dx < 6) and (name != "r" or x + dx > 7) \
                                and y + dy < 7:
                            bild.setze(x0 + x + dx, Y_OBEN + y + dy, lid)


def loeffel(bild, x0, t):
    """Löffel über dem Boden bei x0, t = 0…16: senken, eine Runde verstreichen, heben."""
    if t < 5:
        dx, dy, voll = 0, SENKEN[t], 2
    elif t < 11:
        (dx, dy), voll = RUEHREN[t - 5], (2 if t < 7 else 1 if t < 9 else 0)
    else:
        dx, dy, voll = 0, HEBEN[t - 11], 0
    x, y = x0 + 4 + dx, Y_OBEN + 4 + dy
    bild.rechteck(x + 2, 0, 2, max(0, y), STAHL)                     # Stiel bis zum oberen Rand
    for j, zeile in enumerate(LOEFFEL):
        for i, c in enumerate(zeile):
            if c == "s":
                bild.setze(x + i, y + j, STAHL)
            elif c == "R":
                bild.setze(x + i, y + j, MARMELADE if j > 4 - 2 * voll else MULDE)


def sieb(bild, f):
    mitte = sieb_mitte(f)
    x0 = mitte - 13 + (1 if f % 4 < 2 else -1)                       # rüttelt
    farben = {"k": GRIFF, "s": STAHL, "g": MULDE, "z": ZUCKER}
    for j, zeile in enumerate(SIEB):
        for i, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + i, j, farben[c])
    for x in range(x0 + 8, x0 + 20):                                 # Puderzucker rieselt
        if (x + f) % 2 == 0:
            bild.setze(x, 5 + (f * 2 + x * 7) % 10, ZUCKER)


def bilder():
    liste = []
    for f in range(255):
        hell = LICHT[licht_stufe(f)]
        bild = Bild(dimmen(BLECH, hell))
        schub = 0
        if f >= T_SCHUB:
            a = (f - T_SCHUB + 1) / (255 - T_SCHUB)
            schub = round(SCHUB * a * a * (3 - 2 * a))
        mitte = sieb_mitte(f)
        for x, y in KRUEMEL:                                         # Zucker neben den Plätzchen
            if mitte > x + 3:
                bild.setze(x + schub, y, dimmen(ZUCKER, hell * 0.7))
        for k in range(-3, 3):
            x0 = X_ERSTES + RASTER * k + schub
            boden(bild, x0, hell)
            if k < 0:
                continue                                             # neue Böden rücken nach
            t = f - T_LOEFFEL - JE_LOEFFEL * k
            stufe = 0 if t < 5 else min(5, 1 + (t - 5) // 2)
            marmelade(bild, x0, stufe, hell, glanz=True)
            t = f - T_DECKEL - JE_DECKEL * k
            if t >= 0:
                a = min(1.0, (t + 1) / 12)
                deckel(bild, k, x0, Y_OBEN - round(14 * (1 - a) ** 2), f, hell)
                augen(bild, k, x0, f, hell)
        t = f - T_LOEFFEL
        if 0 <= t < 3 * JE_LOEFFEL:
            loeffel(bild, X_ERSTES + RASTER * (t // JE_LOEFFEL), t % JE_LOEFFEL)
        if T_SIEB <= f < T_DUNKEL:
            sieb(bild, f)
        liste.append(bild)
    return liste
