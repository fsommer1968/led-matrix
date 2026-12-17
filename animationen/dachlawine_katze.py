"""Die Katze döst zusammengerollt auf dem verschneiten Hausdach, bis sich plötzlich der ganze Schnee löst und als Dachlawine mit ihr hinunterrutscht. Sie plumpst weich in den Schneehaufen vor dem Haus, hebt kurz den Kopf, rollt sich wieder ein und schläft einfach weiter."""
from szene import gestalt, schnarchen, szene
from _winterbild import winterhimmel

NAME = "dachlawine_katze"
TITEL = "Die Dachlawine"
MODELL = "Opus 5.5"

DACH, WAND, FENSTER, KAMIN = (110, 22, 18), (52, 44, 66), (255, 190, 60), (90, 40, 40)
SCHNEE, KANTE = (200, 215, 240), (245, 248, 255)
FARBEN = {"a": (255, 105, 0), "b": (0, 0, 0), "c": (235, 225, 205), "e": (120, 40, 0)}
SCHLAEFT = ([".........", "......a.a", ".aaaaaaea", "caaaaaaaa"], FARBEN)
WACH = (["......a.a", "......aaa", ".aaaa.aba", "caaaaaaaa"], FARBEN)
BLINZELT = ["......a.a", "......aaa", ".aaaa.aea", "caaaaaaaa"]
RISS, RUTSCH, KIPPT, PLUMPS, AUF, WIEDER = 76, 90, 112, 122, 150, 174
KX = 14                                             # linke Kante der Katze auf dem Dach
HX = 42                                             # Mitte des Schneehaufens


def dach(x):
    """Oberkante der Dachziegel: First bei Spalte 8, rechts lange flache Seite bis zur Traufe bei 34."""
    return round(5 + (8 - x) * 4 / 6) if x < 8 else round(5 + (x - 8) * 4 / 26)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(4, 9, 29, 4, WAND)
        b.rechteck(9, 10, 3, 2, FENSTER)
        b.rechteck(22, 10, 3, 2, FENSTER)
        b.rechteck(15, 10, 3, 3, (30, 22, 40))      # Tür
        for x in range(2, 35):
            y = dach(x)
            b.rechteck(x, y, 1, 2, DACH)
            if x < 9:                               # linke Dachseite bleibt verschneit
                b.setze(x, y - 2, KANTE)
                b.setze(x, y - 1, SCHNEE)
        b.rechteck(5, 2, 2, 4, KAMIN)
        b.rechteck(5, 2, 2, 1, KANTE)
        b.figur(56, 4, *gestalt("tanne"))
        for dx in range(-6, 7):                     # kleiner Haufen am Boden
            b.setze(HX + dx, 12, SCHNEE if abs(dx) > 3 else KANTE)


def schicht(x):
    """Schneeschicht auf der rechten Dachseite: zwei Zeilen über den Ziegeln."""
    return dach(x) - 2


def lawine(bild, d, f):
    """Die Schneeschicht ist um d Spalten nach rechts gerutscht; was über die Traufe hinaus ist, fällt."""
    for s in range(9, 35):
        x = s + d
        if x <= 34:
            y = schicht(x)
            bild.setze(x, y, KANTE)
            bild.setze(x, y + 1, SCHNEE)
        else:                                       # über die Traufe: fällt im Bogen in den Haufen
            o = x - 34
            fx, fy = 34 + o * 0.9, schicht(34) + o * o / 5
            if fy < 12:
                bild.setze(fx, fy, KANTE if s % 2 else SCHNEE)
                bild.setze(fx, fy + 1, SCHNEE)


def verschoben(f):
    if f < RISS:
        return 0
    if f < RUTSCH:                                  # knackt und ruckelt
        return (f // 3) % 2 if f >= RISS + 4 else 0
    p = min(1, (f - RUTSCH) / (PLUMPS - RUTSCH))
    return round(30 * p * p)


def haufen(bild, menge):
    """Haufen vor dem Haus wächst mit dem gefallenen Schnee (menge 0…1)."""
    h = round(4 * menge)
    for dx in range(-7, 8):
        hoch = max(0, h - abs(dx) // 2)
        if hoch:
            bild.rechteck(HX + dx, 13 - hoch, 1, hoch, SCHNEE)
            bild.setze(HX + dx, 13 - hoch, KANTE)


def katze(bild, x, unten, zeilen, farben):
    """Die Katze liegt der Dachneigung nach: jede Spalte steht auf der Schneeschicht darunter."""
    for dx in range(9):
        for dy, z in enumerate(zeilen):
            c = z[dx]
            if c != ".":
                bild.setze(x + dx, unten(x + dx) - 3 + dy, farben[c])


def extra(bild, f, leer):
    d = verschoben(f)
    if f < PLUMPS + 4:
        lawine(bild, d, f)
        if RISS <= f < RUTSCH:                      # Riss oben am First
            bild.setze(9 + d, schicht(9), (40, 50, 90))
    menge = min(1, max(0, (f - RUTSCH - 14) / (PLUMPS - RUTSCH - 10)))
    haufen(bild, menge)
    zeilen, farben = SCHLAEFT
    if f < KIPPT:                                   # schläft auf der rutschenden Schneeschicht
        katze(bild, KX + d, lambda x: schicht(min(x, 34)), zeilen, farben)
        if f < RISS or f >= RUTSCH:
            schnarchen(bild, f, KX + d + 9, 2)
    elif f < PLUMPS:                                # kippt über die Traufe und fällt in den Haufen
        p = (f - KIPPT) / (PLUMPS - KIPPT)
        bild.figur(round(28 + 10 * p), round(4 + 2 * p * p), zeilen, farben)
    else:
        if AUF <= f < WIEDER:                       # hebt kurz den Kopf und schaut sich um
            zeilen = BLINZELT if (f - AUF) % 12 in (6, 7) else WACH[0]
        bild.rechteck(HX - 4, 10, 9, 1, SCHNEE)    # weich gebettet
        bild.figur(HX - 4, 6, zeilen, farben)
        if f >= WIEDER + 8:
            schnarchen(bild, f - WIEDER, HX + 5, 3)
    if PLUMPS <= f < PLUMPS + 14:                   # Schnee stiebt auf
        u = f - PLUMPS
        for k in range(7):
            bild.setze(HX - 6 + 2 * k, 8 - u // 2 - k % 2 + (u * u) // 36, KANTE)


bilder = szene("kammer", [], [], ende=240, hinten=hinten, extra=extra)
