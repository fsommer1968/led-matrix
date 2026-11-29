"""Lichterduell im verschneiten Dorf: Zwei gleiche Häuser stehen sich gegenüber, dazwischen ein
Strommast mit Sicherungskasten, an dem beide Hausleitungen hängen. Vor jedem Haus steht sein
Nachbar (links rote Mütze, rechts grüne). Abwechselnd schmücken sie auf und reißen jedes Mal
„Tadaa!“ die Arme hoch: links die Dachkette in Gold, rechts eine bunte Dachkette mit
Eiszapfen-Lichtern, links Fenster- und Türrahmen, rechts ein Leucht-Schneemann im Garten, links ein
großes Leucht-Rentier, rechts ein Lichtervorhang über die ganze Fassade, links ein Stern auf dem
Schornstein, und alles links funkelt, rechts eine Kette an der Stromleitung bis zum Mast. Dann blinkt alles
um die Wette, immer schneller, das Licht flackert, der Kasten glüht rot – Funke, Knall: alles
schlagartig aus, auch die Fenster. Nur Mond und Sterne bleiben, von den Nachbarn sieht man bloß
noch die Augen. Klick, eine Taschenlampe: Der linke leuchtet suchend herum, erwischt den rechten,
findet den Kasten und legt die Sicherung wieder ein – die Fenster gehen an, sonst nichts. Anfang
und Ende zeigen dasselbe Bild – 255 Bilder.

0–10     Ruhe: Fensterlicht, beide Nachbarn
10–106   acht Schritte im Wechsel (alle 12 Bilder), das Neue blitzt kurz weiß auf
106–132  Duell: die Häuser blinken im Wechsel, immer schneller; ab 122 Flackern, Kasten rot
132      Funke am Kasten, ab 135 alles dunkel (Augen blinzeln)
166–220  Taschenlampe sucht: Himmel, rechtes Haus, rechter Nachbar, Kasten
212      Sicherung rein, Fenster an; 220 Lampe aus; bis 254 Ruhe wie am Anfang

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist das rechte Haus eine verschobene Kopie des linken mit
Treppengiebel aus Spaltenpaaren, die
Leitungen laufen waagerecht, die Dachketten sitzen auf der Schneekante, die Lichter schalten in Gruppen statt
einzeln zu flimmern, wenige Sterne, kein Schneefall. Leuchtfiguren sind nur zu sehen, solange sie
leuchten. Die Haustür ist sehr dunkles Holz (Braun leuchtet auf den LEDs sonst orange).
"""
import math

from basis import (B, BLAU, BRAUN, GELB, GOLD, HAUT, NACHTBLAU, ROT, WEISS, Bild, dimmen)

NAME = "lichterduell"
TITEL = "Lichterduell der Nachbarn"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (215, 225, 250)                        # Schnee: Oberkante
BODEN = (105, 118, 165)                        # Schnee darunter, gedämpft
WAND = (44, 38, 52)
DACH = (34, 28, 46)
KAMIN = (58, 40, 50)
FENSTER = (120, 75, 20)                        # warmes Fensterlicht
FENSTER_AUS = (14, 14, 30)
TUER = BRAUN
MAST = (80, 80, 95)
KABEL = (50, 50, 64)
KASTEN = (100, 100, 115)
MOND = (240, 230, 175)
STERN = (255, 240, 200)
GRUEN = (0, 220, 60)
EIS = (150, 210, 255)
WARM = (255, 215, 140)
LICHTWEISS = (210, 220, 255)
KEGEL = (70, 66, 30)                           # Lichtkegel der Taschenlampe
LAMPE = (255, 240, 170)

STERNE = [(20, 1, 85, 0.1), (46, 3, 51, 0.6), (37, 0, 85, 0.55)]

# ── Gelände ────────────────────────────────────────────────────────
MAST_X = 31                                    # Mast 31…32
KABEL_Y = 6
KASTEN_X, KASTEN_Y = 30, 10                    # Sicherungskasten 4×4 am Mastfuß
LINKS_X, RECHTS_X = 26, 35                     # Nachbarn (3 breit)
RENTIER_X = 15
SCHNEEMANN_X = 42


def dach_oben(x):
    """Oberste Dachzeile des linken Hauses (Spalten 0…13): Treppengiebel aus Spaltenpaaren,
    First 6/7 in Zeile 2 (gleiche Nachbarspalten sparen Speicher)."""
    return 2 + 2 * abs(x // 2 - 3)


VERSATZ = 50                                   # das rechte Haus ist eine verschobene Kopie


def haus(bild, links, licht):
    """Ein Haus; das rechte ist eine Kopie des linken (kostet so fast nichts)."""
    v = 0 if links else VERSATZ
    for x in range(14):
        oben = dach_oben(x)
        bild.setze(x + v, oben, KANTE)
        for y in range(oben + 1, 9):
            bild.setze(x + v, y, DACH)
    for x in (4, 5):                                               # Schornstein
        bild.rechteck(x + v, 2, 1, 2, KAMIN)
        bild.setze(x + v, 1, KANTE)
    bild.rechteck(1 + v, 9, 12, 5, WAND)
    fenster = FENSTER if licht else FENSTER_AUS
    for fx in (2, 10):
        bild.rechteck(fx + v, 10, 2, 2, fenster)
    bild.rechteck(6 + v, 5, 2, 1, fenster)                         # Giebelfenster
    bild.rechteck(6 + v, 10, 2, 4, TUER)


# ── Lichter: (x, y, Farbe) je Gruppe ──────────────────────────────
def _gruppen():
    g = {}
    v = VERSATZ
    bunt = [ROT, GRUEN, BLAU, GELB]
    g["l_dach"] = [(x, dach_oben(x), GOLD) for x in range(14)]               # auf der Schneekante
    g["r_dach"] = [(x + v, dach_oben(x), bunt[x // 2 % 4]) for x in range(14)]
    g["r_traufe"] = [(x + v, 9, EIS) for x in range(1, 13)]
    g["l_fenster"] = ([(x, y, ROT) for x in (2, 3, 10, 11) for y in (9, 12)]
                      + [(6, 9, GRUEN), (7, 9, GRUEN)])
    schneemann = [".rrr.", "rrrrr", ".www.", ".wan.", ".sss.", ".www.", "wwwww", "wwwww", ".www."]
    farben = {"r": ROT, "w": LICHTWEISS, "a": BLAU, "n": GOLD, "s": ROT}
    g["r_schneemann"] = [(SCHNEEMANN_X + dx, 5 + dy, farben[c]) for dy, z in enumerate(schneemann)
                         for dx, c in enumerate(z) if c != "."]
    rentier = ["......a.a",                                        # blickt zum Nachbarn, n = rote Nase
               ".......a.",
               "......hhn",
               "bbbbbbh..",
               "bbbbbb...",
               "bb..bb...",
               "bb..bb..."]
    g["l_rentier"] = [(RENTIER_X + dx, 7 + dy, ROT if c == "n" else WARM) for dy, z in enumerate(rentier)
                      for dx, c in enumerate(z) if c != "."]
    g["r_vorhang"] = [(x + v, y, EIS if (x // 2 + y) % 2 else LICHTWEISS) for x in range(1, 13) for y in (12, 13)]
    g["l_stern"] = [(4, 0, GELB), (5, 0, GELB), (4, 1, WEISS), (5, 1, WEISS)]
    g["r_kabel"] = [(x, KABEL_Y + 1, bunt[(x // 2) % 4]) for x in (34, 36, 38, 40, 48)]
    return g


GRUPPEN = _gruppen()
# Reihenfolge des Schmückens: (Bild, Gruppen, wer)
SCHRITTE = [(10, ["l_dach"], "l"), (22, ["r_dach", "r_traufe"], "r"), (34, ["l_fenster"], "l"),
            (46, ["r_schneemann"], "r"), (58, ["l_rentier"], "l"), (70, ["r_vorhang"], "r"),
            (82, ["l_stern"], "l"), (94, ["r_kabel"], "r")]
REIHE = [name for _, namen, _ in SCHRITTE for name in namen]
DUELL, FLACKERN, KNALL, DUNKEL = 106, 122, 132, 135
LAMPE_AN, SICHERUNG, LAMPE_AUS = 166, 212, 220


# ── Nachbarn ───────────────────────────────────────────────────────
NACHBAR = ["mmm", "hha", "jjj", "jjj", "bbb", "bbb"]              # Blick nach rechts, Zeilen 8…13
HOSE = (40, 40, 70)
NACHBARN = {"l": (LINKS_X, False, {"m": ROT, "h": HAUT, "a": (40, 20, 10), "j": BLAU, "b": HOSE}),
            "r": (RECHTS_X, True, {"m": GRUEN, "h": HAUT, "a": (40, 20, 10), "j": (170, 0, 220), "b": HOSE})}


def nachbar(bild, wer, arme=False, nur_augen=False, augen_zu=False):
    x, spiegeln, farben = NACHBARN[wer]
    if nur_augen:                                                  # im Dunkeln: nur zwei Augen
        if not augen_zu:
            bild.setze(x, 9, dimmen(WEISS, 0.7))
            bild.setze(x + 2, 9, dimmen(WEISS, 0.7))
        return
    bild.figur(x, 8, NACHBAR, farben, spiegeln=spiegeln)
    if arme:                                                       # „Tadaa!“
        for ax in (x - 1, x + 3):
            bild.setze(ax, 9, farben["j"])
            bild.setze(ax, 8, HAUT)


# ── Taschenlampe ───────────────────────────────────────────────────
HAND = (LINKS_X + 3, 10)
# (Bild, Zielpunkt) – dazwischen wird der Winkel gleitend verschoben
ZIELE = [(LAMPE_AN, (40, 1)), (177, (54, 3)), (186, (60, 10)), (194, (37, 9)), (201, (37, 9)),
         (207, (32, 12)), (LAMPE_AUS, (32, 12))]


def lampen_winkel(f):
    for (f0, z0), (f1, z1) in zip(ZIELE, ZIELE[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / max(1, f1 - f0)
            t = t * t * (3 - 2 * t)
            a0 = math.atan2(z0[1] - HAND[1], z0[0] - HAND[0])
            a1 = math.atan2(z1[1] - HAND[1], z1[0] - HAND[0])
            return a0 + (a1 - a0) * t
    return 0.0


def kegel(bild, f):
    """Lichtkegel: nur auf Himmel und Schnee, Objekte bleiben, wie sie sind."""
    w = lampen_winkel(f)
    hx, hy = HAND
    for y in range(16):
        for x in range(hx + 1, B):
            d = math.hypot(x - hx, y - hy)
            if d > 12:
                continue
            a = math.atan2(y - hy, x - hx)
            if abs(a - w) < 0.16 + 0.5 / max(d, 1):
                c = bild.hole(x, y)
                if c == NACHTBLAU:
                    bild.setze(x, y, KEGEL)
                elif c in (KANTE, BODEN):
                    bild.setze(x, y, WEISS)
    bild.setze(hx, hy, LAMPE)


def im_kegel(f, x, y):
    if not LAMPE_AN <= f < LAMPE_AUS:
        return False
    hx, hy = HAND
    return abs(math.atan2(y - hy, x - hx) - lampen_winkel(f)) < 0.3


# ── Bilder ─────────────────────────────────────────────────────────
def lampenfarbe(f, name, nr, x, y, eigen, seit):
    """Farbe einer Lampe in Bild f (None = aus)."""
    if f - seit < 2:
        return WEISS                                               # geht an: kurz weiß aufblitzen
    links = name.startswith("l_")
    gruppe = REIHE.index(name)
    if f < DUELL:
        if name == "r_schneemann" and nr < 8 and (f // 8) % 2:     # Hut blinkt sacht
            return None
        if f >= 82 and links and (gruppe + f // 4) % 2:            # links funkeln die Ketten im Wechsel
            return WEISS if name != "l_rentier" else eigen
        if f >= 94 and not links and (gruppe + f // 5) % 2:       # rechts blinken die Gruppen im Wechsel
            return None
        return eigen
    if f < FLACKERN:                                               # im Wechsel, immer schneller
        takt = 6 if f < DUELL + 8 else 3
        an = ((f - DUELL) // takt) % 2 == (0 if links else 1)
        return eigen if an else None
    if f - FLACKERN in (3, 6, 8):                                  # Flackern: Gruppen springen
        return None
    return (WEISS if (gruppe + f) % 3 == 0 else eigen) if (gruppe + f // 2) % 2 else dimmen(eigen, 0.5)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, periode, phase in STERNE:
            t = abs((f / periode + phase) % 1 - 0.5)
            if t < 0.13:
                bild.setze(x, y, STERN if t < 0.07 else dimmen(STERN, 0.5))
        bild.kreis(41, 2, 1.6, MOND)
        strom = not (DUNKEL <= f < SICHERUNG)
        haus(bild, True, strom)
        haus(bild, False, strom)
        bild.rechteck(14, KABEL_Y, 17, 1, KABEL)                   # Leitungen zum Mast
        bild.rechteck(33, KABEL_Y, 17, 1, KABEL)
        bild.rechteck(MAST_X, 4, 2, 6, MAST)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)
        # Sicherungskasten mit Kontrolllicht
        dunkel = DUNKEL <= f < SICHERUNG and not im_kegel(f, KASTEN_X + 2, KASTEN_Y + 2)
        bild.rechteck(KASTEN_X, KASTEN_Y, 4, 4, dimmen(KASTEN, 0.4) if dunkel else KASTEN)
        if FLACKERN <= f < KNALL:
            kontroll = ROT if f % 2 else (120, 0, 0)
        elif KNALL <= f < SICHERUNG:
            kontroll = None
        else:
            kontroll = GRUEN
        bild.setze(KASTEN_X + 1, KASTEN_Y + 1, kontroll)
        bild.setze(KASTEN_X + 2, KASTEN_Y + 1, kontroll)
        # Lichter
        if f < DUNKEL:
            for f0, namen, _ in SCHRITTE:
                if f < f0:
                    break
                for name in namen:
                    for nr, (x, y, eigen) in enumerate(GRUPPEN[name]):
                        bild.setze(x, y, lampenfarbe(f, name, nr, x, y, eigen, f0))
        # Knall: Funke am Kasten
        if KNALL <= f < DUNKEL + 1:
            r = f - KNALL + 1
            cx, cy = KASTEN_X + 1.5, KASTEN_Y - 1
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                bild.setze(cx + dx * r, cy + dy * r, GELB if r < 3 else dimmen(GELB, 0.5))
            bild.setze(cx, cy, WEISS)
        # Nachbarn
        jubelt = {w: any(f0 <= f < f0 + 8 for f0, _, wer in SCHRITTE if wer == w) for w in "lr"}
        if DUELL <= f < KNALL:                                     # im Duell abwechselnd
            jubelt = {"l": (f // 4) % 2 == 0, "r": (f // 4) % 2 == 1}
        if strom or f >= SICHERUNG:
            nachbar(bild, "l", jubelt["l"])
            nachbar(bild, "r", jubelt["r"] or SICHERUNG <= f < SICHERUNG + 6)
        else:
            erwischt = im_kegel(f, RECHTS_X + 1, 9)
            nachbar(bild, "l", nur_augen=f < LAMPE_AN, augen_zu=f % 40 < 3)
            if f >= LAMPE_AN:
                nachbar(bild, "l")
            if erwischt:
                nachbar(bild, "r", arme=True)
            else:
                nachbar(bild, "r", nur_augen=True, augen_zu=(f + 17) % 40 < 3)
        if LAMPE_AN <= f < LAMPE_AUS:
            kegel(bild, f)
        liste.append(bild)
    return liste
