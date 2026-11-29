"""Schlittschuh lernen: Abends auf der kleinen Eisbahn. Ein Kind (rote Mütze mit Bommel, gelbe
Jacke) schiebt einen großen Plastikpinguin mit Griff als Lauflernhilfe übers Eis. Es wackelt bei
jedem Schritt, vorn in der Mitte rutschen ihm die Füße weg: Die Arme fliegen hoch, der Pinguin
rollt allein ein Stück weiter, das Kind sitzt fast im Spagat, rudert, rappelt sich auf und packt
den Griff wieder. Mama hinter der Bande schlägt erschrocken die Hände an die Wangen und klatscht
dann. Nach einer ganzen Runde lässt das Kind am Start los, breitet die Arme aus, zieht frei und
schnell eine große Runde außen herum (am Pinguin vorbei) und jubelt mit hochgerissenen Armen,
als es an Mama vorbeikommt; Mama hüpft und jubelt mit. Zum Schluss gleitet es wieder hinter
den Pinguin und fasst den Griff.

0–40     schieben, ängstlich und wacklig (kleine Schritte)
40–62    Beinahe-Sturz vorn in der Mitte, der Pinguin rollt zwei Pixel weiter
62–136   schieben, mutiger, eine ganze Runde (hinten klein vor der Bande)
136–150  am Start: loslassen, balancieren
150–244  frei: große Runde außen, Arme ausgebreitet, Storchenschritt, Jubel bei Mama und vorn
244–255  zurück hinter den Pinguin, Griff fassen – Bild 0 schiebt weiter

Die Runde schließt ohne Sprung: Am Ende steht das Kind genau dort, wo es in Bild 0 losschiebt,
der Pinguin hat sich seit Bild 136 nicht bewegt; Sterne funkeln im Takt von 51 und 85 Bildern.

Bahn: zwei Spuren in Stadionform (gerade vorn und hinten, halbe Ellipsen an den Enden). Die
innere (vorn Zeile 14, hinten 11) fährt das Kind mit dem Pinguin, die äußere (15 und 10) allein.
Gemessen wird in Pixeln entlang der Spur ab der Mitte vorn; auf der Geraden vorn sind beide Spuren
gleich gezählt, darum kann das Kind dort ohne Ruck die Spur wechseln.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Bande und Eis als waagerechte Bänder, drei
Sterne, kein Schneefall, keine Kufenspuren; Bande aus sehr dunklem Holz unter einer Schneekante
(Braun leuchtet sonst orange), Eis gedämpft, Figuren kräftig.
"""
import math

from basis import B, GELB, HAUT, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, dimmen

NAME = "schlittschuh_lernen"
TITEL = "Schlittschuh lernen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (190, 200, 235)                        # Schnee auf der Bande
BANDE = (49, 19, 0)                            # dunkles Holz (wie HELLBRAUN)
EIS_OBEN = (85, 105, 160)                      # Eis: gedämpft, oben ein wenig heller
EIS = (58, 78, 130)
STERN = (255, 240, 200)
STERNE = [(9, 1, 0, 51), (27, 0, 30, 85), (44, 2, 17, 51)]          # x, y, Phase, Periode (teilen 255)
MOND = (240, 230, 175)

KIND = {"p": WEISS, "m": ROT, "h": HAUT, "a": (50, 25, 10), "j": GELB, "g": (0, 230, 140),
        "b": PINK, "k": WEISS}
PINGUIN = {"f": (8, 10, 30), "w": WEISS, "e": WEISS, "o": ORANGE, "r": ROT}
MAMA = {"m": (0, 190, 60), "h": HAUT, "a": (50, 25, 10), "j": (0, 90, 255), "g": GELB}

# ── Bahn ───────────────────────────────────────────────────────────
MITTE = 30


def spur(w):
    """Spur zwischen innen (w=0) und außen (w=1): halbe Gerade, Kurvenradien, Zeilen vorn/hinten."""
    hs = 14 + 4 * w
    rx = 3 + 0.5 * w
    vorn, hinten = 14 + w, 11 - w
    ry = (vorn - hinten) / 2
    kurve = math.pi * math.sqrt((rx * rx + ry * ry) / 2)
    return hs, rx, ry, vorn, hinten, kurve, 4 * hs + 2 * kurve


def punkt(d, w=0.0):
    """Ort (x, y) auf der Spur, d Pixel ab der Mitte vorn (nach rechts gezählt)."""
    hs, rx, ry, vorn, hinten, kurve, laenge = spur(w)
    d = (d + laenge / 2) % laenge - laenge / 2              # -L/2 … L/2
    if d < 0:
        d += laenge
    ym = (vorn + hinten) / 2
    if d <= hs:                                             # vorn rechts
        return MITTE + d, vorn
    d -= hs
    if d <= kurve:                                          # rechte Kurve nach hinten
        a = -math.pi / 2 + math.pi * d / kurve
        return MITTE + hs + rx * math.cos(a), ym - ry * math.sin(a)
    d -= kurve
    if d <= 2 * hs:                                         # hinten nach links
        return MITTE + hs - d, hinten
    d -= 2 * hs
    if d <= kurve:                                          # linke Kurve nach vorn
        a = math.pi / 2 + math.pi * d / kurve
        return MITTE - hs + rx * math.cos(a), ym - ry * math.sin(a)
    d -= kurve
    return MITTE - hs + d, vorn                             # vorn links zurück zur Mitte


def richtung(d, w=0.0):
    """Fahrtrichtung (tx, ty), Länge 1; die Tiefe (y) zählt dreifach, weil die Bahn flach gezeichnet ist."""
    (x0, y0), (x1, y1) = punkt(d - 0.3, w), punkt(d + 0.3, w)
    tx, ty = x1 - x0, 3 * (y1 - y0)
    n = math.hypot(tx, ty) or 1
    return tx / n, ty / n


def nach_rechts(d, w=0.0):
    return richtung(d, w)[0] >= 0


L_INNEN = spur(0)[6]
L_AUSSEN = spur(1)[6]
START = -12                                    # hier steht das Kind in Bild 0 (x = 18)
ABSTAND = 5                                    # Pinguin-Mitte vor der Kind-Mitte
FAST, AUF, GRIFF = 40, 62, 136                 # Beinahe-Sturz, wieder auf den Beinen, Runde geschafft
FREI, ZURUECK = 150, 244                       # frei fahren, wieder am Pinguin


def schritte(tau, k, a=0.8):
    """0 → 1 in k Schritten (jeder Schritt erst langsam, dann Schwung)."""
    return tau - a * math.sin(2 * math.pi * k * tau) / (2 * math.pi * k)


# ── Kind (Punkte relativ zur linken Körperspalte und zur Kufenzeile, Blick nach rechts) ──
BEINE = {
    "steh": [(0, -1, "b"), (2, -1, "b"), (0, 0, "k"), (1, 0, "k"), (2, 0, "k")],
    "x": [(1, -1, "b"), (0, 0, "k"), (2, 0, "k")],                             # Knie zusammen
    "schritt": [(0, -1, "b"), (2, -1, "b"), (-1, 0, "k"), (1, 0, "k"), (2, 0, "k"), (3, 0, "k")],
    "storch": [(1, -1, "b"), (0, 0, "k"), (1, 0, "k"), (2, 0, "k"), (-1, -2, "b"), (-2, -2, "k")],
    "spagat": [(-1, 0, "b"), (3, 0, "b"), (-2, 0, "k"), (4, 0, "k")],         # mit abgesacktem Körper
}
ARME = {
    "schieben": [(3, -4, "g")],
    "breit": [(-1, -4, "j"), (-2, -5, "g"), (3, -4, "j"), (4, -5, "g")],
    "tief": [(-1, -3, "g"), (3, -3, "g")],
    "hoch": [(-1, -5, "j"), (-2, -6, "g"), (3, -5, "j"), (4, -6, "g")],
    "ruder_a": [(-1, -5, "j"), (-2, -6, "g"), (3, -3, "j"), (4, -2, "g")],
    "ruder_b": [(-1, -3, "j"), (-2, -2, "g"), (3, -5, "j"), (4, -6, "g")],
}
KOERPER = [(1, -7, "p"), (0, -6, "m"), (1, -6, "m"), (2, -6, "m"), (0, -5, "h"), (1, -5, "h"),
           (2, -5, "a"), (0, -4, "j"), (1, -4, "j"), (2, -4, "j"), (0, -3, "j"), (1, -3, "j"),
           (2, -3, "j"), (0, -2, "b"), (1, -2, "b"), (2, -2, "b")]


def kind(bild, mx, fuss, rechts, beine="steh", arme="schieben", lehne=0):
    """lehne verschiebt Kopf und Schultern um eine Spalte (Wackeln); spagat lässt den Körper sacken."""
    sack = 1 if beine == "spagat" else 0
    punkte = []
    for dx, dy, c in KOERPER + ARME[arme]:
        punkte.append((dx + (lehne if dy <= -4 else 0), dy + sack, c))
    punkte += BEINE[beine]
    for dx, dy, c in punkte:
        bild.setze(mx - 1 + (dx if rechts else 2 - dx), fuss + dy, KIND[c])


PINGUIN_FIGUR = ["r.ff.", "rffeo", ".ffww", ".ffww", ".ffww", ".oo.."]


def pinguin(bild, mx, fuss, rechts):
    bild.figur(mx - 2, fuss - 5, PINGUIN_FIGUR, PINGUIN, spiegeln=not rechts)


# ── Mama hinter der Bande (von vorn) ───────────────────────────────
MAMA_X = 60
MAMA_ARME = {
    "ruhig": [(-1, 4, "j"), (3, 4, "j"), (-1, 5, "g"), (3, 5, "g")],
    "auf": [(-1, 4, "j"), (3, 4, "j"), (-1, 3, "g"), (3, 3, "g")],
    "zu": [(1, 4, "g")],
    "sorge": [(-1, 3, "j"), (3, 3, "j"), (-1, 2, "g"), (3, 2, "g")],
    "jubel": [(-1, 2, "j"), (3, 2, "j"), (-1, 1, "g"), (3, 1, "g")],
}


def mama(bild, arme, hopp=0):
    zeilen = ["mmm", "hah", "jjj", "jjj", "jjj", "jjj", "jjj", "jjj"]       # ab Zeile 1, unten verdeckt
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            bild.setze(MAMA_X + dx, 1 + dy - hopp, MAMA[c])
    for dx, dy, c in MAMA_ARME[arme]:
        bild.setze(MAMA_X + dx, dy - hopp, MAMA[c])


# ── Ablauf ─────────────────────────────────────────────────────────
def zustand(f):
    """Kind: (d, w, beine, arme, lehne); Pinguin: d; Mama: (arme, hopp); Eissplitter."""
    wackel = math.sin(2 * math.pi * f / 13)
    mama_arme, hopp = "ruhig", 0
    splitter = []
    if f < FAST:                                            # ängstlich, kleine Schritte
        tau = f / FAST
        d = START + (0 - START) * schritte(tau, 4)
        phase = (4 * tau) % 1
        beine = "schritt" if phase < 0.35 else ("x" if phase > 0.7 else "steh")
        k = (d, 0, beine, "schieben", round(0.9 * wackel))
        p = d + ABSTAND
    elif f < AUF:                                           # Beinahe-Sturz
        t = f - FAST
        p = 0 + ABSTAND + 2 * min(1, t / 4)                 # Pinguin rollt allein weiter
        if t < 3:
            k = (0, 0, "x", "hoch", -1)
        elif t < 15:
            k = (0, 0, "spagat", "ruder_a" if (t // 3) % 2 else "ruder_b", 0)
            if t < 7:                                       # Eis stäubt unter den Kufen
                splitter = [(32 + t // 2, 13 - t % 2), (27 - t // 2, 14 - (t + 1) % 2)]
        elif t < 18:
            k = (0, 0, "steh", "tief", 1)
        else:
            k = (2 * (t - 18) / 4, 0, "steh", "schieben", 1)
        mama_arme = "sorge" if 1 <= t < 19 else "ruhig"
    elif f < GRIFF:                                         # mutiger, eine ganze Runde
        tau = (f - AUF) / (GRIFF - AUF)
        d = 2 + (START + L_INNEN - 2) * schritte(tau, 7)
        phase = (7 * tau) % 1
        beine = "schritt" if phase < 0.3 else "steh"
        k = (d, 0, beine, "schieben", round(0.6 * wackel))
        p = d + ABSTAND
        if f < AUF + 30:
            mama_arme = "zu" if (f // 2) % 2 else "auf"
    elif f < FREI:                                          # loslassen und balancieren
        t = f - GRIFF
        arme = "schieben" if t < 4 else ("tief" if t < 9 else "breit")
        k = (START, 0, "steh", arme, round(0.9 * wackel) if t >= 4 else 0)
        p = START + ABSTAND
        mama_arme = "zu" if (f // 2) % 2 else "auf"
    elif f < ZURUECK:                                       # frei: große Runde außen
        tau = (f - FREI) / (ZURUECK - FREI)
        anlauf = 0.16
        if tau < anlauf:                                    # anschieben
            s = 0.5 * anlauf * (tau / anlauf) ** 2
        elif tau > 1 - anlauf:                              # ausrollen
            s = 1 - anlauf - 0.5 * anlauf * ((1 - tau) / anlauf) ** 2
        else:
            s = 0.5 * anlauf + (tau - anlauf)
        s /= 1 - anlauf                                     # 0 … 1
        d = START + L_AUSSEN * s
        t = f - FREI
        w = min(1, t / 5, (ZURUECK - f) / 6)
        beine = "storch" if (t // 9) % 3 else "schritt"
        x = punkt((d + L_AUSSEN / 2) % L_AUSSEN - L_AUSSEN / 2, w)[0]
        arme = "hoch" if x >= 44 or 76 <= t < 86 else "breit"       # Jubel bei Mama und vorn
        if t < 3 or ZURUECK - f <= 4:
            beine = "steh"
        k = (d, w, beine, arme, 0)
        p = START + ABSTAND
        if 4 <= t < 90:
            mama_arme, hopp = "jubel", (t // 4) % 2
    else:                                                   # zurück am Pinguin: Griff fassen
        t = f - ZURUECK
        k = (START, 0, "steh", "tief" if t < 5 else "schieben", 0)
        p = START + ABSTAND
    return k, p, mama_arme, hopp, splitter


def kulisse(bild, f):
    for x, y, phase, periode in STERNE:                     # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.45))
    bild.kreis(4, 2, 1.6, MOND)


def bande(bild):
    bild.rechteck(0, 7, B, 1, KANTE)
    bild.rechteck(0, 8, B, 1, BANDE)
    bild.rechteck(0, 9, B, 1, EIS_OBEN)
    bild.rechteck(0, 10, B, 6, EIS)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        kulisse(bild, f)
        (d, w, beine, arme, lehne), p, mama_arme, hopp, splitter = zustand(f)
        mama(bild, mama_arme, hopp)
        bande(bild)
        if w == 0:
            dd = d
        else:
            dd = (d + L_AUSSEN / 2) % L_AUSSEN - L_AUSSEN / 2   # auf der Geraden vorn gleich gezählt
        kx, ky = punkt(dd, w)
        if f < GRIFF:                                       # geschoben: fest vor dem Kind, dreht mit
            tx, ty = richtung(dd)
            px, py = kx + (p - d) * tx, ky + (p - d) * 0.5 * ty
            p_rechts = tx >= 0
        else:                                               # steht allein am Start
            (px, py), p_rechts = punkt(p), True
        figuren = [(round(py), 0, lambda: pinguin(bild, round(px), round(py), p_rechts)),
                   (round(ky), 1, lambda: kind(bild, round(kx), round(ky), nach_rechts(dd, w),
                                               beine, arme, lehne))]
        for _, _, zeichnen in sorted(figuren, key=lambda z: (z[0], z[1])):
            zeichnen()
        for x, y in splitter:
            bild.setze(x, y, WEISS)
        liste.append(bild)
    return liste
