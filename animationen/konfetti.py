"""Konfettikanone: Links hebt einer das dicke gelbe Rohr und zählt damit an (drei Nicker), die Frau
hält sich die Ohren zu, das Kind hüpft vor Aufregung. Knall mit Blitz an der Mündung: ein Fächer
bunter Schnipsel und zwei Luftschlangen schießen im Bogen über alle hinweg, eine dritte rutscht nur
aus dem Rohr und baumelt dort. Das Konfetti trudelt herunter und bleibt auf Hüten, Schultern und
Kleidern liegen, der Boden wird bunt, alle drei hüpfen mit erhobenen Armen, Frau und Kind halten
ihre Luftschlange in der Hand. Am Ende schütteln sich alle, die Schnipsel fallen ab und verlöschen,
das Rohr sinkt, und das Kind hüpft schon wieder: nochmal! – 255 Bilder, die Runde schließt in der
Ruhe davor.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert, und schon drei Figuren mit Rohr kosten mehr als die Hälfte. Darum kein
Boden und keine Sterne (die Unterkante ist der Boden), Arme nur, wenn sie etwas tun, das Rohr in
Stufen von zwei gleichen Spalten, die Luftschlangen als senkrechte Wellen in zwei Spalten, und das
Konfetti am Boden wiederholt sich alle 16 Spalten (kostet fertig kaum mehr als ein Viertel). Jeder
Schnipsel hat ein festes Ziel (Figur oder Boden), damit am Ende wirklich alle voll sind.
"""
import math
import random

from basis import B, GELB, HAUT, HELLBLAU, HELLGRUEN, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, dimmen

NAME = "konfetti"
TITEL = "Konfettikanone"
MODELL = "Fable xhigh"

RUNDE = 255
HEBEN, OHREN, KNALL, JUBEL = 8, 22, 50, 54     # Rohr heben, Ohren zuhalten, Schuss, Arme hoch
SCHUETTELN, SENKEN, LEER = 166, 184, 226       # abschütteln, Rohr senken, alles verloschen
NOCHMAL = 232                                  # das Kind hüpft schon wieder

AUGE = (50, 25, 10)
HOSE = (50, 50, 85)
RAUCH = (90, 90, 100)

# Figuren: 5 Spalten (0 und 4 nur für Rock und Arme), die Füße stehen auf der Unterkante.
# t Hutspitze, u Hut, k Haar, a Auge, f Haut, j Jacke/Kleid, b Hose
SCHUETZE = ["..t..", ".uuu.", ".kkk.", ".ffa.", ".fff.", ".jjj.", ".jjj.", ".jjj.", ".jjj.",
            ".bbb.", ".b.b.", ".b.b."]
FRAU = ["..t..", ".uuu.", ".kkk.", ".afa.", ".fff.", ".jjj.", ".jjj.", ".jjj.", ".jjj.",
        "jjjjj", "jjjjj", ".f.f."]
KIND = ["..t..", ".uuu.", ".afa.", ".fff.", ".jjj.", ".jjj.", ".jjj.", ".bbb.", ".b.b."]

# haften: Schnipsel, die auf der Figur liegen bleiben (Spalte, Zeile im Sprite, Farbe)
LEUTE = [
    dict(x=3, zeilen=SCHUETZE, schulter=5,
         farben={"t": GELB, "u": ROT, "k": (200, 70, 0), "a": AUGE, "f": HAUT, "j": (0, 50, 200), "b": HOSE},
         haften=[(3, 1, HELLGRUEN), (1, 2, GELB), (1, 6, PINK), (3, 8, GELB), (2, 9, ORANGE)]),
    dict(x=33, zeilen=FRAU, schulter=5,
         farben={"t": WEISS, "u": HELLBLAU, "k": (230, 170, 30), "a": AUGE, "f": HAUT, "j": (110, 0, 170)},
         haften=[(1, 2, ROT), (0, 5, GELB), (4, 5, HELLGRUEN), (2, 7, ORANGE), (3, 6, HELLBLAU),
                 (1, 9, GELB)]),
    dict(x=50, zeilen=KIND, schulter=4,
         farben={"t": GELB, "u": PINK, "a": AUGE, "f": HAUT, "j": (220, 70, 0), "b": (0, 40, 150)},
         haften=[(1, 1, HELLGRUEN), (0, 4, HELLBLAU), (4, 4, GELB), (2, 5, WEISS), (1, 6, HELLGRUEN),
                 (3, 7, ROT)]),
]
# Boden: Muster, das sich alle 16 Spalten wiederholt (Spalte im Muster, Farbe, Breite)
MUSTER = [(1, ROT, 1), (4, GELB, 2), (8, HELLBLAU, 1), (11, PINK, 1), (13, HELLGRUEN, 2)]

ROHR_X, ROHR_Y, ROHR_LANG = 7, 9, 8            # hinteres Ende (Schütze bei x = 3), Oberkante dort
MX, MY = 16, 4                                 # vor der Mündung, wenn das Rohr oben ist

# Luftschlangen im Flug: Farbe, Start, Flugdauer, Ziel der Flugbahn, Figur, Lage am Ende (Spalte,
# Zeile im Sprite) vom vorderen Ende (unten) zum hinteren (oben, in der erhobenen Hand)
SCHLANGEN = [
    (HELLGRUEN, KNALL + 1, 10, (43, 4), 1,
     [(7, 10), (7, 9), (8, 8), (7, 7), (7, 6), (8, 5), (7, 4), (7, 3), (6, 2)]),
    (PINK, KNALL + 1, 14, (55, 5), 2,
     [(-3, 8), (-3, 7), (-4, 6), (-3, 5), (-3, 4), (-4, 3), (-3, 2), (-2, 1)]),
]
# die dritte rutscht nur aus der Mündung und baumelt dort (von oben nach unten)
BAUMELN = [(15, 7), (15, 8), (16, 9), (15, 10), (15, 11), (16, 12), (15, 13), (15, 14)]


def oben(p):
    return 16 - len(p["zeilen"])


def lage(k, f):
    """Versatz (ox, oy) und Arme der Figur k im Bild f."""
    ox = oy = 0
    arme = None
    if k == 0:                                                       # Schütze: Rückstoß, dann hüpfen
        if KNALL <= f < KNALL + 4:
            ox = -1
        elif JUBEL + 6 <= f < SCHUETTELN:
            arme = "hinten"                                          # reckt die freie Hand hoch
            if (f // 5) % 2:
                oy = -1
    elif f < KNALL:
        if k == 1 and f >= OHREN:                                    # hält sich die Ohren zu
            arme = "ohr"
        if k == 2 and 14 <= f and (f // 4) % 2:                      # das Kind hüpft vor Aufregung
            oy = -1
    elif f < JUBEL:                                                  # beide zucken zusammen
        oy = -1
        arme = "ohr" if k == 1 else None
    elif f < SCHUETTELN:                                             # Jubel: Arme hoch, hüpfen
        arme = "auf"
        if ((f + 3 * k) // 5) % 2:
            oy = -1
    if SCHUETTELN <= f < SCHUETTELN + 16:                            # alle schütteln sich
        ox = (1, 0, -1, 0)[((f - SCHUETTELN + k) // 2) % 4]
    if k == 2 and f >= NOCHMAL and (f // 4) % 2:                     # „nochmal!“
        oy = -1
    return ox, oy, arme


def person(bild, p, ox, oy, arme):
    x0, y0 = p["x"] + ox, oben(p) + oy
    bild.figur(x0, y0, p["zeilen"], p["farben"])
    s = y0 + p["schulter"]
    aermel = p["farben"]["j"]
    if arme in ("auf", "hinten"):                                    # schräg nach oben außen
        for x, aus in ((x0, -1), (x0 + 4, 1))[:1 if arme == "hinten" else 2]:
            bild.setze(x, s, aermel)
            bild.setze(x + aus, s - 1, aermel)
            bild.setze(x + 2 * aus, s - 2, HAUT)
    elif arme == "ohr":
        for x in (x0, x0 + 4):
            bild.rechteck(x, s - 1, 1, 2, aermel)
            bild.setze(x, s - 2, HAUT)


def rohr_stufe(f):
    """0 waagerecht, 1 halb, 2 oben (zum Schuss)."""
    if f < HEBEN or f >= SENKEN + 4:
        return 0
    if f < HEBEN + 4 or f >= SENKEN:
        return 1
    if 4 < KNALL - f <= 22 and (KNALL - f) % 7 < 3:                  # zählt mit dem Rohr an: drei, zwei, eins
        return 1
    return 2


def rohr(bild, f, ox, oy):
    """Gelbes Rohr mit rotem Griff und weißer Mündung, zwei Pixel dick."""
    teiler = (99, 4, 2)[rohr_stufe(f)]
    for i in range(ROHR_LANG):
        farbe = ROT if i < 2 else (WEISS if i >= ROHR_LANG - 2 else GELB)
        bild.rechteck(ROHR_X + ox + i, ROHR_Y + oy - i // teiler, 1, 2, farbe)


def schnipsel_liste():
    """Jeder Schnipsel: Start, Scheitel, Ziel, Zeiten; fest gewürfelt."""
    z = random.Random(2027)
    liste = []

    def neu(xe, ye, farbe, figur=None, breit=1):
        xa = max(MX - 4.0, xe + z.uniform(-3, 3))
        ya = min(z.uniform(0.0, 4.5), ye - 3.0)
        liste.append(dict(t0=KNALL + z.choice((0, 0, 1, 1, 2, 3)), xa=xa, ya=ya, xe=xe, ye=ye,
                          tb=round(6 + abs(xe - MX) / 5 + z.uniform(0, 2)),
                          tf=round((ye - ya) / z.uniform(0.26, 0.42)),
                          amp=z.uniform(0.8, 1.5), per=z.uniform(14, 22), ph=z.uniform(0, 6.28),
                          farbe=farbe, figur=figur, breit=breit,
                          ab=SCHUETTELN + 2 + z.randrange(12), seite=z.choice((-1, 1)),
                          weg=z.randrange(SENKEN, LEER - 2)))

    for k, p in enumerate(LEUTE):
        for dx, dy, farbe in p["haften"]:
            neu(p["x"] + dx, oben(p) + dy, farbe, k)
    for x0 in range(0, B, 16):
        for dx, farbe, breit in MUSTER:
            if not 4 <= x0 + dx <= 5:                                # unter den Füßen des Schützen
                neu(x0 + dx, 15, farbe, breit=breit)
    return liste


def schnipsel_ort(s, f):
    """(x, y, Zustand) – 'flug', 'haftet' oder 'boden'; None vor dem Knall und nach dem Verlöschen."""
    t = f - s["t0"]
    if t < 0 or f >= s["weg"]:
        return None
    if t < s["tb"]:                                                  # Schuss: schnell hinaus, dann langsamer
        u = 1 - (1 - t / s["tb"]) ** 2
        return MX + (s["xa"] - MX) * u, MY + (s["ya"] - MY) * u, "flug"
    t -= s["tb"]
    if t < s["tf"]:                                                  # trudelt herunter
        v = t / s["tf"]
        wackeln = s["amp"] * math.sin(t / s["per"] * 2 * math.pi + s["ph"]) * min(1, 4 * v, 5 * (1 - v))
        return s["xa"] + (s["xe"] - s["xa"]) * v + wackeln, s["ya"] + (s["ye"] - s["ya"]) * v, "flug"
    if s["figur"] is None:
        return s["xe"], 15, "boden"
    if f < s["ab"]:
        return s["xe"], s["ye"], "haftet"
    y = s["ye"] + 0.6 * (f - s["ab"])                                # abgeschüttelt: fällt neben die Figur
    ziel_x = LEUTE[s["figur"]]["x"] + (-1 if s["seite"] < 0 else 5)
    if y >= 15:
        return ziel_x, 15, "boden"
    a = (y - s["ye"]) / (15 - s["ye"])
    return s["xe"] + (ziel_x - s["xe"]) * a, y, "flug"


def bahn(ziel):
    """Flugbogen von der Mündung zum Ziel als Punkte im Abstand von etwa 1 Pixel, leicht geschlängelt."""
    x0, y0, (x2, y2) = MX, MY, ziel
    x1, y1 = (x0 + x2) / 2, -3.5
    roh = []
    for n in range(401):
        s = n / 400
        roh.append(((1 - s) ** 2 * x0 + 2 * s * (1 - s) * x1 + s * s * x2,
                    (1 - s) ** 2 * y0 + 2 * s * (1 - s) * y1 + s * s * y2))
    punkte, weg = [roh[0]], 0.0
    for a, b in zip(roh, roh[1:]):
        weg += math.hypot(b[0] - a[0], b[1] - a[1])
        if weg >= len(punkte):
            punkte.append((b[0], b[1] + 1.0 * math.sin(len(punkte) * 1.2)))
    return punkte


def schlange(bild, f, farbe, start, dauer, ziel, k, liegt, lagen):
    t = f - start
    if t < 0 or f >= LEER - 10:
        return
    punkte = bahn(ziel)
    kopf = (len(punkte) - 1) * (1 - (1 - min(1.0, t / dauer)) ** 2)
    flug = [punkte[int(kopf - j)] if kopf - j >= 0 else None for j in range(len(liegt))]
    p = LEUTE[k]
    fest = [(p["x"] + dx, oben(p) + dy + lagen[k][1]) for dx, dy in liegt]
    sinkt = dauer < t < dauer + 12
    if t <= dauer:
        orte = flug
    elif sinkt:                                                      # sinkt in die erhobene Hand
        e = ((t - dauer) / 12) ** 1.6
        orte = [(a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e) for a, b in zip(flug, fest)]
    elif f < SCHUETTELN:
        orte = fest
    else:                                                            # fällt beim Schütteln zu Boden
        orte = [(x, min(15, y + 0.7 * (f - SCHUETTELN))) for x, y in fest]
    if f >= LEER - 14:
        farbe = dimmen(farbe, 0.4)
    letzter = None
    for ort in orte:
        if ort is None:
            continue
        x, y = round(ort[0]), round(ort[1])
        if letzter and sinkt:
            bild.linie(letzter[0], letzter[1], x, y, farbe)
        bild.setze(x, y, farbe)
        letzter = (x, y)


def baumeln(bild, f):
    """Die dritte Luftschlange rutscht aus der Mündung und pendelt dort."""
    t = f - (KNALL + 5)
    if t < 0 or f >= LEER - 8:
        return
    farbe = dimmen(HELLBLAU, 0.4) if f >= LEER - 12 else HELLBLAU
    for x, y in BAUMELN[:t]:
        if f >= SENKEN:                                              # Rohr senkt sich: sie fällt zu Boden
            y = min(15, y + 0.7 * (f - SENKEN))
        elif (f // 12) % 2:
            x = 31 - x                                               # pendelt: Wellen gespiegelt
        bild.setze(x, y, farbe)


def blitz(bild, f):
    t = f - KNALL
    if t == 0:
        bild.rechteck(MX - 1, MY - 1, 3, 3, WEISS)
        for dx, dy in ((2, 0), (0, -2), (0, 2), (2, -2)):
            bild.setze(MX + dx, MY + dy, GELB)
    elif t == 1:
        bild.rechteck(MX - 1, MY - 1, 3, 3, GELB)
        for dx, dy in ((2, -2), (3, 0), (2, 2), (0, -2)):
            bild.setze(MX + dx, MY + dy, WEISS)
    elif t == 2:
        for dx, dy in ((3, -3), (4, 0), (3, 3), (0, -3), (1, 0)):
            bild.setze(MX + dx, MY + dy, ORANGE)
    elif 4 <= t < 16:                                                # Rauchwölkchen steigt auf
        bild.setze(MX - 1 + t // 6, MY - 1 - (t - 4) // 4, RAUCH)


def bilder():
    schnipsel = schnipsel_liste()
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        lagen = [lage(k, f) for k in range(len(LEUTE))]
        orte = [schnipsel_ort(s, f) for s in schnipsel]
        for s, ort in zip(schnipsel, orte):                          # am Boden: hinter den Füßen
            if ort and ort[2] == "boden":
                farbe = dimmen(s["farbe"], 0.4) if f >= s["weg"] - 4 else s["farbe"]
                bild.rechteck(round(ort[0]), 15, s["breit"], 1, farbe)
        baumeln(bild, f)
        for k, p in enumerate(LEUTE):
            ox, oy, arme = lagen[k]
            person(bild, p, ox, oy, arme)
        rohr(bild, f, lagen[0][0], lagen[0][1])
        for s, ort in zip(schnipsel, orte):                          # auf den Figuren
            if ort and ort[2] == "haftet":
                ox, oy, _ = lagen[s["figur"]]
                bild.setze(ort[0] + ox, ort[1] + oy, s["farbe"])
        for farbe, start, dauer, ziel, k, liegt in SCHLANGEN:
            schlange(bild, f, farbe, start, dauer, ziel, k, liegt, lagen)
        for s, ort in zip(schnipsel, orte):                          # in der Luft: vor allem
            if ort and ort[2] == "flug":
                bild.setze(ort[0], ort[1], s["farbe"])
        blitz(bild, f)
        liste.append(bild)
    return liste
