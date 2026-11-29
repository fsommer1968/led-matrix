"""Kerzenziehen am Weihnachtsmarkt: Hinter der Theke eines Marktstands dampfen drei Töpfe mit
flüssigem Wachs (rot, grün, gelb), unter dem Dach leuchtet eine Lichterkette. Zwei Kinder (gelbe
und pinke Mütze) halten je einen Docht, tauchen ihn ein, ziehen ihn heraus, lassen ihn abtropfen
und gehen zum nächsten Topf; Schicht für Schicht wird die Kerze länger und dicker und bekommt
bunte Streifen (die Kinder tauchen verschieden tief, darum sind ihre Kerzen anders gestreift).
Nach sechs Bädern stellen sie sich in die Mitte, die Kerzen werden angezündet, und beide halten
sie stolz hoch und hüpfen. Dann pusten sie aus, bücken sich, legen die Kerze unter die Theke und
kommen mit einem neuen Docht wieder hoch. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Nachthimmel, eine Theke und ein Dach aus
gleichen Spalten, drei gleich gebaute Töpfe, Kinder drei Spalten breit, wenig Dampf, und Holz in
sehr dunklen Brauntönen (Braun leuchtet auf den LEDs sonst orange).
"""
from basis import B, GELB, HAUT, PINK, WEISS, Bild, dimmen

NAME = "kerzenziehen"
TITEL = "Kerzenziehen am Markt"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (0, 0, 26)
DACH_SCHNEE = (160, 170, 210)
BALKEN = (49, 19, 0)                           # Dachbalken und Pfosten (wie HELLBRAUN)
THEKE_KANTE = (58, 26, 4)
THEKE = (33, 11, 0)                            # wie BRAUN
TOPF = (75, 75, 95)
TOPF_RAND = (140, 140, 165)
DOCHT = (210, 210, 190)
DAMPF = (95, 95, 120)
DAMPF_OBEN = (55, 55, 75)
RAUCH = (110, 110, 130)
AUGE = (50, 25, 10)
FLAMME_KERN = (255, 235, 150)
FLAMME = (255, 160, 0)
FUNKE = (255, 240, 180)

WACHS = {"A": (230, 0, 20), "B": (0, 190, 40), "C": (255, 185, 0)}       # rot, grün, gelb
HELLER = {k: tuple(min(255, c + 110) for c in v) for k, v in WACHS.items()}   # Welle beim Eintauchen
TOEPFE = {"A": 17, "B": 32, "C": 47}           # Mitte der Töpfe (neun Spalten breit)
LICHTER = [GELB, (255, 0, 0), (0, 160, 255), PINK]

# Kinder: Mütze, Jacke, Richtung (+1 links vom Topf, Blick nach rechts; -1 rechts, Blick nach links),
# Versatz beim Tauchen, Kerze nach jedem Bad (Länge, Breite, Tiefe der neuen Schicht)
KINDER = [
    (GELB, (170, 0, 255), 1, 0, [(2, 1, 2), (3, 1, 2), (3, 1, 1), (4, 2, 2), (4, 2, 1), (4, 3, 1)]),
    (PINK, (0, 150, 255), -1, 6, [(2, 1, 2), (3, 1, 1), (3, 2, 2), (4, 2, 1), (4, 2, 2), (4, 3, 1)]),
]

# ── Zeitplan ───────────────────────────────────────────────────────
TAUCHEN, GEHEN = 22, 15
PLAN = ([("warten", 4, "B")] + [("tauchen", TAUCHEN, "B"), ("gehen", GEHEN, "BC"),
        ("tauchen", TAUCHEN, "C"), ("tauchen", TAUCHEN, "C"), ("gehen", GEHEN, "CB"),
        ("tauchen", TAUCHEN, "B"), ("gehen", GEHEN, "BA"), ("tauchen", TAUCHEN, "A"),
        ("tauchen", TAUCHEN, "A"), ("gehen", GEHEN, "AB")]
        + [("zuenden", 10, "B"), ("halten", 30, "B"), ("auspusten", 6, "B"), ("weglegen", 13, "B")])
assert sum(p[1] for p in PLAN) == RUNDE
BAEDER = [p[2] for p in PLAN if p[0] == "tauchen"]

SCHWEBE, TIEF = 4, 8                           # Hand über dem Topf und beim Eintauchen
HOCH = 6                                       # Hand, die die Kerze aufrecht hochhält


def kerzen(baeder):
    """Kerze nach jedem Bad: (Breite, Farben der Zeilen von oben)."""
    zeilen, liste = [], []
    for (laenge, breite, tiefe), topf in zip(baeder, BAEDER):
        farbe = WACHS[topf]
        zeilen = zeilen + [farbe] * (laenge - len(zeilen))
        zeilen = zeilen[:laenge - tiefe] + [farbe] * tiefe
        liste.append((breite, zeilen))
    return liste


def zustand(t, versatz, stufen):
    """Was ein Kind im Bild t der Runde tut."""
    z = {"topf": TOEPFE["B"], "hand": SCHWEBE, "kerze": None, "aufrecht": False, "flamme": 0,
         "bueckt": 0, "tropfen": None, "welle": None, "funke": False, "rauch": None}
    anfang, bad = 0, 0
    for art, dauer, wo in PLAN:
        if t < anfang + dauer:
            u = t - anfang
            break
        anfang += dauer
        bad += art == "tauchen"
    z["kerze"] = stufen[bad - 1] if bad else None
    if art in ("warten", "tauchen"):
        z["topf"] = TOEPFE[wo]
    if art == "tauchen":
        a = u - versatz
        if 0 <= a < 4:
            z["hand"] = SCHWEBE + a
        elif 4 <= a < 8:
            z["hand"] = TIEF
            z["welle"] = HELLER[wo]
        elif 8 <= a < 12:
            z["hand"] = TIEF - (a - 7)
        if a >= 6:
            z["kerze"] = stufen[bad]
        if 12 <= a < 15:
            z["tropfen"] = (wo, a - 12)
    elif art == "gehen":
        x0, x1 = TOEPFE[wo[0]], TOEPFE[wo[1]]
        z["topf"] = x0 + (x1 - x0) * (u + 1) / dauer
        z["bueckt"] = (u // 2) % 2
    elif art == "zuenden":
        z["aufrecht"] = True
        z["hand"] = HOCH + (1 if u < 2 else 0)
        z["funke"] = 2 <= u < 6
        z["flamme"] = 2 if u >= 5 else 0
    elif art == "halten":
        z["aufrecht"] = True
        z["hand"] = HOCH
        z["flamme"] = 2
        z["huepft"] = True
        z["u"] = u
    elif art == "auspusten":
        z["aufrecht"] = True
        z["hand"] = HOCH
        z["flamme"] = 1 if u < 2 else 0
        z["rauch"] = u - 2 if u >= 2 else None
    elif art == "weglegen":
        z["aufrecht"] = u < 8
        if u < 5:
            z["hand"], z["bueckt"] = HOCH + 2 * u, min(3, u)
        elif u < 8:
            z["hand"], z["bueckt"] = 15, 3
        else:
            z["hand"], z["bueckt"] = 13 - 2 * (u - 8), max(0, 3 - (u - 8))
            z["kerze"] = None
    return z


def kind(bild, f, muetze, jacke, d, z, huepf_phase):
    """Zeichnet Kind, Arm, Docht und Kerze; d = +1 steht links vom Topf, -1 rechts."""
    p = round(z["topf"])
    dy = z["bueckt"]
    if z.get("huepft") and ((z["u"] + huepf_phase) // 5) % 2:
        dy -= 1
    koerper = p - 6 * d                        # mittlere Spalte des Körpers
    for x in (koerper - 1, koerper, koerper + 1):
        bild.setze(x, 5 + dy, muetze)
        bild.setze(x, 6 + dy, HAUT)
        for y in range(7 + dy, 13):
            bild.setze(x, y, jacke)
    bild.setze(koerper + d, 6 + dy, AUGE)
    bild.setze(koerper, 4 + dy, WEISS)         # Bommel
    hand_y = z["hand"] + (z["bueckt"] if z["aufrecht"] else 0)      # beim Hüpfen bleibt die Kerze ruhig
    hand_x = p - 2 * d
    schulter = (koerper + 2 * d, 8 + dy)
    bild.linie(schulter[0], schulter[1], hand_x - d, hand_y, jacke)
    bild.setze(hand_x, hand_y, HAUT)
    if z["kerze"] is None:
        if not z["aufrecht"]:
            bild.linie(hand_x, hand_y + 1, hand_x, hand_y + 3, DOCHT)
        return
    breite, zeilen = z["kerze"]
    spalten = [hand_x, hand_x + d, hand_x - d][:breite]
    if z["aufrecht"]:
        oben = hand_y - len(zeilen)
        bild.setze(hand_x, oben - 1, DOCHT)
        for i, farbe in enumerate(zeilen):
            for x in spalten:
                bild.setze(x, oben + i, farbe)
        if z["flamme"] == 2:
            bild.setze(hand_x, oben - 1, FLAMME_KERN)
            bild.setze(hand_x + (d if (f // 3) % 2 else 0), oben - 2, FLAMME)
        elif z["flamme"] == 1:
            bild.setze(hand_x, oben - 1, FLAMME)
        if z["funke"]:
            for k, (fx, fy) in enumerate([(0, -2), (1, -1), (-1, -1), (0, -3)]):
                if (f + k) % 2:
                    bild.setze(hand_x + fx, oben - 1 + fy, FUNKE)
        if z["rauch"] is not None:
            bild.setze(hand_x + (z["rauch"] // 2) % 2 * d, oben - 2 - z["rauch"], RAUCH)
    else:
        bild.setze(hand_x, hand_y + 1, DOCHT)
        for i, farbe in enumerate(zeilen):
            for x in spalten:
                bild.setze(x, hand_y + 2 + i, farbe)


def topf(bild, wo):
    """Topf auf der Theke: oben das Wachs zwischen zwei hellen Randpixeln, davor Blech."""
    p = TOEPFE[wo]
    bild.rechteck(p - 4, 10, 9, 3, TOPF)
    bild.rechteck(p - 3, 10, 7, 1, WACHS[wo])
    bild.setze(p - 4, 10, TOPF_RAND)
    bild.setze(p + 4, 10, TOPF_RAND)


def dampf(bild, p, f, phase):
    """Zwei Wölkchen steigen auf (Takt 15, geht in 255 auf)."""
    for k in range(2):
        u = (f + phase + k * 7) % 15
        if u < 10:
            y = 9 - u // 2
            x = p + (k * 2 - 1) + ((u // 3) % 2) * (1 - 2 * k)
            bild.setze(x, y, DAMPF if u < 6 else DAMPF_OBEN)


def bilder():
    liste = []
    stufen = [kerzen(k[4]) for k in KINDER]
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        bild.rechteck(0, 0, B, 1, DACH_SCHNEE)                  # Dach mit Schnee
        bild.rechteck(0, 1, B, 1, BALKEN)
        for i, x in enumerate(range(4, B - 2, 8)):               # Lichterkette, ganz ruhig
            bild.setze(x, 2, LICHTER[i % 4])
        bild.rechteck(0, 2, 2, 11, BALKEN)                       # Pfosten
        bild.rechteck(B - 2, 2, 2, 11, BALKEN)
        for i, p in enumerate(TOEPFE.values()):
            dampf(bild, p, f, i * 5)
        zustaende = []
        for i, (muetze, jacke, d, versatz, _) in enumerate(KINDER):
            z = zustand(f, versatz, stufen[i])
            zustaende.append((z, d))
            kind(bild, f, muetze, jacke, d, z, i * 5)
        for wo in TOEPFE:
            topf(bild, wo)
        for z, d in zustaende:                                   # Welle und Tropfen vor dem Topf
            p = round(z["topf"])
            if z["welle"]:
                bild.setze(p - 2 * d + ((f // 2) % 2) * 2 - 1, 10, z["welle"])
            if z["tropfen"] and z["kerze"]:
                wo, k = z["tropfen"]
                unten = z["hand"] + 2 + len(z["kerze"][1])             # unter der Kerze
                if unten + k < 10:
                    bild.setze(p - 2 * d, unten + k, WACHS[wo])
                elif k == 2:                                     # fällt ins Bad: kurzer heller Punkt
                    bild.setze(p - 2 * d, 10, HELLER[wo])
        bild.rechteck(0, 13, B, 1, THEKE_KANTE)                  # Theke
        bild.rechteck(0, 14, B, 2, THEKE)
        liste.append(bild)
    return liste
