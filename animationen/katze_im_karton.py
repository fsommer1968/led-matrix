"""Katze im Karton: In der Weihnachtsstube steht ein großes rotes Paket mit goldener Schleife, das
Licht geht an. Ein Kind kommt herein, hüpft vor Freude, zieht die Schleife ab und reißt das Papier
in fünf Zügen herunter (Fetzen fliegen und bleiben auf dem Teppich liegen). Darunter ein graublauer
Karton; die Klappen gehen auf, das Kind hebt einen Kratzbaum mit Bommel heraus und stellt ihn stolz
auf. Die grau getigerte Katze steht auf, geht am Karton vorbei zum Kratzbaum, schnuppert kurz –
und wendet sich ab. Sie springt in den leeren Karton, nur Ohren und Augen schauen heraus, sie
schnurrt (kleine Herzchen). Das Kind zuckt mit den Schultern und setzt sich lachend daneben, die
Katze schließt die Augen, das Licht geht aus, nur die Lichter am Christbaum leuchten. Die Runde
geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Teppich, Karton und Papier als
einfarbige Flächen, wenige Goldtupfen, je Riss nur vier Fetzen, der Baum in einer Farbe; das
Ausblenden geschieht in deutlichen Stufen.
"""
import math
import random

from basis import B, GELB, HAUT, Bild, dimmen

NAME = "katze_im_karton"
TITEL = "Die Katze will lieber den Karton"
MODELL = "Opus 5.5 hoch"

WAND = (12, 8, 30)
TEPPICH = (45, 40, 80)                         # Zeilen 14–15, gedämpft
TANNE = (0, 105, 30)
STAENDER = (95, 95, 110)
LICHT = (255, 200, 80)
KUGEL_FARBEN = [(0, 150, 255), (255, 0, 140)]
PAPIER = (210, 0, 30)                          # Geschenkpapier rot mit Goldtupfen
PAPIER_HELL = (255, 70, 110)
BAND = (255, 170, 0)
KARTON = (70, 85, 120)                         # graublau gedämpft (Braun leuchtete orange)
KANTE = (125, 140, 175)
INNEN = (22, 25, 45)
KLAPPE = (100, 115, 150)
PLUESCH = (120, 40, 190)                       # Kratzbaum: lila Plüsch, graue Sisalsäule
SISAL = (150, 145, 130)
SCHNUR = (110, 110, 125)
BOMMEL = (255, 0, 40)
FELL = (170, 170, 185)                         # grau getigerte Katze
STREIFEN = (80, 80, 100)
AUGE = (170, 255, 60)
HERZ = (255, 30, 120)
HAAR = (240, 190, 30)                          # Kind: blond, grüner Pulli, blaue Hose
PULLI = (0, 170, 60)
HOSE = (0, 70, 220)
SCHUH = (200, 0, 40)
KIND_AUGE = (40, 20, 10)
MUND = (150, 0, 30)

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
KOMMT, STEHT, SCHLEIFE = 8, 30, 42             # Kind kommt herein, hüpft, zieht die Schleife ab
RISSE = [54, 62, 70, 78, 86]                   # fünf Risse ins Papier
FRONT = [-3, 1, 4, 7, 10, 14]                  # Risskante (Spalte im Paket) vor/nach jedem Riss
KLAPPEN = (96, 100)                            # Klappen halb, ganz offen
HEBT, TRAEGT, STELLT = 106, 113, 127           # Kratzbaum heraus, nach links, steht
STOLZ = 128
STEHT_AUF, SCHNUPPERT, WENDET, SPRINGT = 140, 164, 178, 182
OHREN, AUGEN_AUF = 196, 200
ZUCKT, GEHT_HIN, SITZT = 194, 206, 222
AUGEN_ZU = 238
AUS = [(240, 0.75), (243, 0.5), (246, 0.3), (249, 0.15), (251, 0.0)]
AN = [(0, 0.0), (2, 0.15), (4, 0.3), (6, 0.5), (8, 0.75), (10, 1.0)]

PX, PB, PY = 24, 14, 7                         # Paket/Karton: linke Kante, Breite, Oberkante
MX = PX + PB // 2 - 1                          # Band auf MX, MX + 1
KIND_X = 19                                    # hier steht das Kind beim Auspacken
KB_X = 8                                       # hier steht der Kratzbaum
M = 62                                         # Christbaum in der Ecke rechts (mittlere Spalten 62, 63)
# halbe Breite in Zeile 1…11, immer gerade: je zwei Nachbarspalten sind gleich (Kugeln genau auf einem Paar)
STUFEN = [0, 0, 2, 2, 4, 2, 4, 4, 6, 4, 6]
LICHTER = [(0, 2, 0), (-3, 6, 1), (0, 8, 2), (-5, 11, 1), (-1, 11, 0)]
KUGELN = [(-2, 4, 0), (-4, 9, 1)]
TUPFEN = [(27, 8), (35, 9), (25, 12), (34, 12)]
ZACKEN = [0, 1, 0, 2, 1, 0, 2]                 # Risskante, Zeile 7…13

# ── Figuren ────────────────────────────────────────────────────────
# Kind (Blick nach rechts): h Haar, s Haut, a Auge, m Mund, j Pulli, b Hose, f Schuhe
KOPF = [".hh.", "hhs.", "hsa.", ".ss."]
KOPF_LACHT = [".hh.", "hhs.", "hsa.", ".sm."]
RUMPF = ["jjj.", "jjj.", "jjj.", "bbb."]
BEINE = [["b.b.", "f.f."], [".b..", ".f.."]]
SITZEND = ["jjj...", "jjj...", "jjj...", "bbbbbf"]
KIND_FARBEN = {"h": HAAR, "s": HAUT, "a": KIND_AUGE, "m": MUND, "j": PULLI, "b": HOSE, "f": SCHUH,
               "g": HAUT}
# Hände je Haltung: (dx, dy, Zeichen) vom Kopf links oben
ARME = {"unten": [],
        "vor": [(3, 5, "j"), (4, 5, "g")],
        "zieht": [(3, 6, "g")],
        "hoch": [(-1, 4, "j"), (-2, 3, "j"), (-2, 2, "g"), (3, 4, "j"), (4, 3, "j"), (4, 2, "g")],
        "haelt": [(3, 4, "j"), (4, 3, "g")],
        "zuckt": [(-1, 5, "j"), (-2, 4, "g"), (3, 5, "j"), (4, 4, "g")],
        "bauch": [(3, 6, "g")]}

# Katze (Blick nach rechts): k Fell, d Streifen, a Auge, t Schwanz
SITZT_FIG = [["....k.k", "....kkk", "....kak", "...kkk.", "..kdkdk", "tkkdkkk"],
             ["....k.k", "....kkk", "....kak", "t..kkk.", ".tkdkdk", ".kkdkkk"]]
BLINZELT = ["....k.k", "....kkk", "....kdk", "...kkk.", "..kdkdk", "tkkdkkk"]
GEHT_FIG = [["t......k.k", "t......kak", ".kkdkdkkk.", ".kkkkkkk..", ".k.k..k.k."],
            ["t......k.k", ".t.....kak", ".kkdkdkkk.", ".kkkkkkk..", "..kk..kk.."]]
SCHNUPPERT_FIG = ["t.........", ".t........", ".kkdkdkk.k", ".kkkkkkkkk", ".k.k..kkak"]
SPRUNG_FIG = ["......k.k", "tt....kak", "..kdkdkk.", ".k.....k."]
KOPF_KATZE = ["k...k", "kkkkk", "kakak"]
KOPF_ZU = ["k...k", "kkkkk", "kdkdk"]
KATZE = {"k": FELL, "d": STREIFEN, "a": AUGE, "t": FELL}
SITZ_X = 43                                    # Platz der Katze vor dem Christbaum
# Sprung in den Karton: (x, y) der Figur; ab dem Scheitel hinter der Vorderwand
SPRUNG = [(19, 10), (20, 8), (22, 6), (23, 4), (25, 3), (26, 3), (27, 4), (28, 6), (28, 8)]

# Kratzbaum 8 breit, 9 hoch: P Plüsch, S Sisal (Bommel extra, er pendelt)
KRATZBAUM = ["PPPPPP..", "PPPPPP..", "..SS....", "..SS....", "..SS....", "..PPPPPP", "..SS....",
             "..SS....", "PPPPPPPP"]
# Weg des Kratzbaums: (Bild, linke Kante, Unterkante)
KB_WEG = [(HEBT, 26, 15), (TRAEGT, 26, 7), (117, 21, 6), (122, 13, 9), (STELLT, KB_X, 13)]

HERZ_FIG = ["k.k", "kkk", ".k."]
HERZEN = [204, 214, 224, 234]


def lichtstufe(f):
    stufe = 1.0
    for start, wert in (AN if f < 128 else AUS):
        if f >= start:
            stufe = wert
    return stufe


def zeichne(bild, x0, y0, zeilen, farben, spiegeln=False):
    bild.figur(round(x0), round(y0), zeilen, farben, spiegeln)


# ── Kulisse ────────────────────────────────────────────────────────
def christbaum(bild):
    for r, k in enumerate(STUFEN):
        bild.rechteck(M - k, 1 + r, 2 + 2 * k, 1, TANNE)
    for x, y, i in KUGELN:
        bild.rechteck(M + x, y, 2, 2, KUGEL_FARBEN[i])
    bild.rechteck(M - 1, 12, 4, 2, STAENDER)


def lichter(bild, f):
    bild.rechteck(M, 0, 2, 1, GELB)                                  # Stern auf der Spitze
    for x, y, gruppe in LICHTER:                                     # eine Gruppe ruht, alle 1,7 s
        if (f // 17) % 3 != gruppe:
            bild.setze(M + x, y, LICHT)


# ── Papier und Fetzen ──────────────────────────────────────────────
def front(f):
    """Risskante (Spalte im Paket): bis hierhin ist das Papier ab."""
    wert = FRONT[0]
    for i, t in enumerate(RISSE):
        if f >= t:
            wert = FRONT[i] + (FRONT[i + 1] - FRONT[i]) * min(1, (f - t + 1) / 3)
    return wert


# Fetzen und Schleife landen alle auf einem Häufchen links neben dem Kind (spart Speicher)
# zwei Sorten Spalten (eine oder zwei Zeilen hoch), liegend alle in Papierrot
HAEUFCHEN = [(14, 15), (13, 15), (15, 15), (14, 14), (12, 15), (16, 15), (13, 14), (15, 14),
             (11, 15), (17, 15), (12, 14), (16, 14), (10, 15), (18, 15), (9, 15)]
LANDET = 9                                     # so viele Bilder fliegt ein Fetzen


def _fetzen():
    z = random.Random(154)
    liste = []
    platz = iter(HAEUFCHEN)
    for i, t in enumerate(RISSE):
        kante = PX + FRONT[i + 1]
        for k in range(3):
            liste.append((t + k, min(kante, PX + PB - 1) - z.randrange(3), PY + z.randrange(7),
                          next(platz), z.choice([4, 5, 6])))
    return liste


FETZEN = _fetzen()


def fetzen_ort(fz, f):
    """Ort eines Fetzens in Bild f und ob er schon liegt (None vor dem Riss): fliegt im Bogen
    über das Kind auf das Häufchen."""
    t0, x0, y0, (x1, y1), hoch = fz
    t = f - t0
    if t < 0:
        return None
    if t >= LANDET:
        return x1, y1, True
    a = t / LANDET
    return round(x0 + (x1 - x0) * a), round(y0 + (y1 - y0) * a - hoch * 4 * a * (1 - a)), False


def schleife_ort(f):
    """Die abgezogene Schleife fliegt über das Kind hinweg links aus dem Bild (None: weg)."""
    t = f - SCHLEIFE
    if t < 0:
        return MX - 2, PY - 3
    if t >= 12:
        return None
    a = t / 12
    return round(MX - 2 - 34 * a), round(PY - 3 + 4 * a - 16 * a * (1 - a))


def schleife(bild, x, y):
    bild.figur(x, y, ["bb..bb", "bbbbbb", "..bb.."], {"b": BAND})


def paket(bild, f):
    """Paket (Papier, Band, Schleife) bzw. geschlossener Karton, solange er zu ist."""
    bild.rechteck(PX, PY, PB, PB // 2, KARTON)
    bild.rechteck(PX, PY, PB, 1, KANTE)
    kante = front(f)
    for y in range(PY, PY + 7):
        for x in range(PX, PX + PB):
            if x - PX >= kante + ZACKEN[y - PY]:
                bild.setze(x, y, PAPIER)
    for x, y in TUPFEN:
        if x - PX >= kante + ZACKEN[y - PY]:
            bild.setze(x, y, BAND)
    if f < SCHLEIFE + 2:                                             # Band, bis die Schleife fliegt
        bild.rechteck(MX, PY, 2, 7, BAND)
        bild.rechteck(PX, PY + 3, PB, 1, BAND)
    if f < SCHLEIFE:
        schleife(bild, MX - 2, PY - 3)


def karton_offen(bild, f, innen):
    """Offener Karton: Innenseite, was darin steckt (innen), Vorderwand, Klappen."""
    halb = f < KLAPPEN[1]
    bild.rechteck(PX, PY, PB, 1, INNEN)
    bild.setze(PX, PY, KANTE)
    bild.setze(PX + PB - 1, PY, KANTE)
    innen()
    bild.rechteck(PX, PY + 1, PB, 6, KARTON)
    bild.rechteck(PX, PY + 1, PB, 1, KANTE)
    if halb:                                                         # Klappen stehen senkrecht
        bild.rechteck(PX, PY - 2, 1, 2, KLAPPE)
        bild.rechteck(PX + PB - 1, PY - 2, 1, 2, KLAPPE)
    else:                                                            # Klappen fallen nach außen
        for k in range(2):
            bild.setze(PX - 1 - k, PY - 1 - k, KLAPPE)
            bild.setze(PX + PB + k, PY - 1 - k, KLAPPE)


# ── Kratzbaum ──────────────────────────────────────────────────────
def kb_ort(f):
    if f >= STELLT:
        return KB_X, 13
    for (t0, x0, y0), (t1, x1, y1) in zip(KB_WEG, KB_WEG[1:]):
        if t0 <= f < t1:
            a = (f - t0) / (t1 - t0)
            return round(x0 + (x1 - x0) * a), round(y0 + (y1 - y0) * a)
    return None


def bommel_pendel(f):
    if HEBT <= f < STELLT:
        return 1 if f >= TRAEGT else 0                               # schleift beim Tragen nach
    for start, weite, dauer in ((STELLT, 1.4, 24), (SCHNUPPERT + 2, 1.0, 14)):
        t = f - start
        if 0 <= t < dauer:
            return round(weite * (1 - t / dauer) * math.sin(2 * math.pi * t / 8))
    return 0


def kratzbaum(bild, f):
    ort = kb_ort(f)
    if ort is None:
        return
    x, unten = ort
    oben = unten - len(KRATZBAUM) + 1
    zeichne(bild, x, oben, KRATZBAUM, {"P": PLUESCH, "S": SISAL})
    dx = bommel_pendel(f)                                            # Bommel an der Schnur
    bild.setze(x + 5 + (dx > 0), oben + 2, SCHNUR)
    bild.rechteck(x + 5 + dx, oben + 3, 2, 2, BOMMEL)


# ── Kind ───────────────────────────────────────────────────────────
def kind(bild, x, y, arme="unten", schritt=0, lacht=False):
    """Stehendes Kind, Kopf links oben bei (x, y), 10 Zeilen hoch."""
    zeichne(bild, x, y, (KOPF_LACHT if lacht else KOPF) + RUMPF + BEINE[schritt], KIND_FARBEN)
    for dx, dy, c in ARME[arme]:
        bild.setze(x + dx, y + dy, KIND_FARBEN[c])


def kind_sitzt(bild, x, f):
    wackeln = 1 if (f // 3) % 2 else 0                               # lacht: Schultern beben
    zeichne(bild, x, 6 + wackeln, KOPF_LACHT if wackeln else KOPF, KIND_FARBEN)
    zeichne(bild, x, 10, SITZEND, KIND_FARBEN)
    bild.setze(x + 3, 11, HAUT)                                      # Hand auf dem Bauch


def kind_zeichnen(bild, f):
    if f < STEHT:                                                    # kommt von links herein
        x = min(KIND_X, -4 + (f - KOMMT))
        kind(bild, x, 4, schritt=(f // 3) % 2 if x < KIND_X else 0)
    elif f < SCHLEIFE:                                               # hüpft vor Freude
        t = f - STEHT
        kind(bild, KIND_X, 4 - (t % 6 < 3 and t < 9), arme="hoch" if t < 9 else "vor")
    elif f < RISSE[0]:                                               # Schleife ab
        kind(bild, KIND_X, 4, arme="hoch" if f < SCHLEIFE + 3 else "unten", lacht=f < SCHLEIFE + 8)
    elif f < KLAPPEN[0]:                                             # reißt das Papier ab
        t = min((f - r for r in RISSE if f >= r), default=9)
        kind(bild, KIND_X, 4, arme="vor" if t < 2 else "zieht" if t < 4 else "unten",
             lacht=f >= RISSE[-1] + 4)
    elif f < HEBT:                                                   # öffnet die Klappen
        kind(bild, KIND_X, 4, arme="vor" if f < KLAPPEN[1] + 2 else "hoch")
    elif f < TRAEGT:                                                 # hebt den Kratzbaum heraus
        kind(bild, KIND_X, 4, arme="hoch")
    elif f < STELLT:                                                 # trägt ihn rückwärts nach links
        a = (f - TRAEGT) / (STELLT - TRAEGT)
        kind(bild, round(KIND_X - 17 * a), 4, arme="haelt", schritt=(f // 3) % 2)
    elif f < WENDET:                                                 # stolz: Arme hoch, hüpft
        t = f - STOLZ
        hopp = 1 if 0 <= t < 12 and t % 6 < 3 else 0
        kind(bild, 2, 4 - hopp, arme="hoch" if t < 16 or f >= SCHNUPPERT else "vor", lacht=True)
    elif f < ZUCKT:                                                  # staunt
        kind(bild, 2, 4, arme="unten")
    elif f < GEHT_HIN:                                               # zuckt zweimal mit den Schultern
        kind(bild, 2, 4 - ((f - ZUCKT) % 6 < 3), arme="zuckt" if (f - ZUCKT) % 6 < 3 else "unten",
             lacht=f >= ZUCKT + 6)
    elif f < SITZT:                                                  # geht hin zum Karton
        kind(bild, min(16, 2 + (f - GEHT_HIN)), 4, schritt=(f // 3) % 2, lacht=True)
    else:
        kind_sitzt(bild, 17, f)


# ── Katze ──────────────────────────────────────────────────────────
def katze_draussen(bild, f):
    """Katze außerhalb des Kartons (vor ihm gezeichnet)."""
    if f < STEHT_AUF:                                                # sitzt vor dem Christbaum
        fig = SITZT_FIG[1] if 60 <= f % 80 < 66 else SITZT_FIG[0]     # der Schwanz zuckt
        if f % 50 in (20, 21):
            fig = BLINZELT
        zeichne(bild, SITZ_X, 8, fig, KATZE, spiegeln=True)
    elif f < SCHNUPPERT:                                             # geht nach links zum Kratzbaum
        a = (f - STEHT_AUF) / (SCHNUPPERT - STEHT_AUF)
        zeichne(bild, round(SITZ_X - 3 - 24 * a), 9, GEHT_FIG[(f // 3) % 2], KATZE, spiegeln=True)
    elif f < WENDET:                                                 # schnuppert
        zeichne(bild, 16, 9, SCHNUPPERT_FIG if (f - SCHNUPPERT) % 8 < 5 else GEHT_FIG[0], KATZE,
                spiegeln=True)
    elif f < SPRINGT:                                                # wendet sich ab, Schwanz hoch
        zeichne(bild, 16 + (f - WENDET), 9, GEHT_FIG[(f // 2) % 2], KATZE)
    elif f < SPRINGT + 5:                                            # Sprung bis zum Scheitel
        x, y = SPRUNG[f - SPRINGT]
        zeichne(bild, x, y, SPRUNG_FIG, KATZE)


def katze_drinnen(bild, f):
    """Was im Karton steckt: die springende Katze ab dem Scheitel, dann Ohren und Augen."""
    if SPRINGT + 5 <= f < SPRINGT + len(SPRUNG):
        x, y = SPRUNG[f - SPRINGT]
        zeichne(bild, x, y, SPRUNG_FIG, KATZE)
    elif f >= OHREN:
        y = PY - 2 + max(0, AUGEN_AUF - f) // 2                      # taucht langsam auf
        zu = f >= AUGEN_ZU or f in (216, 217, 230)
        zeichne(bild, MX - 2, y, KOPF_ZU if zu else KOPF_KATZE, KATZE)


def herzen(bild, f):
    for t0 in HERZEN:
        t = f - t0
        if 0 <= t < 10:
            farbe = HERZ if t < 7 else dimmen(HERZ, 0.5)
            zeichne(bild, MX + 3 + t // 4, PY - 3 - t // 2, HERZ_FIG, {"k": farbe})


# ── Bilder ─────────────────────────────────────────────────────────
def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 14, B, 2, TEPPICH)
        christbaum(bild)
        for fz in FETZEN:                                            # liegende Fetzen
            ort = fetzen_ort(fz, f)
            if ort and ort[2]:
                bild.setze(ort[0], ort[1], PAPIER_HELL if ort[1] == 14 else PAPIER)
        if f >= STELLT:
            kratzbaum(bild, f)
        if f < KLAPPEN[0]:
            paket(bild, f)
        else:
            def innen():
                if f < STELLT:
                    kratzbaum(bild, f)
                katze_drinnen(bild, f)
            karton_offen(bild, f, innen)
        katze_draussen(bild, f)
        kind_zeichnen(bild, f)
        if SCHLEIFE <= f and schleife_ort(f):                        # fliegende Schleife
            schleife(bild, *schleife_ort(f))
        for fz in FETZEN:                                            # fliegende Fetzen
            ort = fetzen_ort(fz, f)
            if ort and not ort[2]:
                bild.setze(ort[0], ort[1], PAPIER_HELL if (f + fz[0]) % 2 else PAPIER)    # flattert
        herzen(bild, f)
        stufe = lichtstufe(f)                                        # Licht an/aus, Baumlichter bleiben
        if stufe < 1:
            bild.px = [[dimmen(p, stufe) for p in zeile] for zeile in bild.px]
        lichter(bild, f)
        liste.append(bild)
    return liste
