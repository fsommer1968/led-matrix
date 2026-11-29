"""Glöckchen zur Bescherung: Im Flur vor der geschlossenen Flügeltür zum Wohnzimmer (dunkles Holz vor
heller Wand, darunter ein Lichtspalt) schleichen zwei Kinder im Schlafanzug auf Zehenspitzen
heran. Das große zappelt von einem Fuß auf den anderen, das kleine lauscht mit dem Ohr am
Schlüsselloch. Da bimmelt das goldene Glöckchen am Türrahmen (Schallringe breiten sich aus), die
Kinder fahren herum, beide Flügel schwingen auf, warmes Licht flutet über Wand und Boden, und
drinnen leuchtet der Christbaum mit Kerzen über den Geschenken. Die Kinder reißen die Arme hoch,
die Münder rund vor Staunen, und stürmen hinein; drinnen hüpfen sie klein neben dem Baum, die Tür
fällt hinter ihnen zu, und im leeren Flur glimmt nur noch der Lichtspalt. Die Runde geht ohne
Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Türflügel, der Lichtschein auf der
Wand spaltenweise in zwei Stufen, der Baum aus Spaltenpaaren, einfarbige Schlafanzüge, die
Schallringe nur rechts neben der Tür.
"""
import math

from basis import B, GELB, GOLD, HAUT, WEISS, Bild, dimmen, mischen

NAME = "glocke_bescherung"
TITEL = "Das Glöckchen klingelt"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
WAND = (48, 54, 92)                            # Flurwand, gedämpftes Graublau (heller als die Tür)
BODEN = (26, 14, 30)                           # Flurboden, dunkel
TUER = (33, 11, 0)                             # Türflügel: Braun sehr dunkel (wie BRAUN)
FUELLUNG = (49, 19, 0)                         # Kassette im Flügel (wie HELLBRAUN)
RAHMEN = (120, 118, 135)                       # heller Türrahmen
SPALT = (255, 190, 40)                         # Lichtspalt unter der Tür, Schlüsselloch
SCHEIN = (90, 45, 5)                           # schwacher Schein vor dem Spalt
WARM = (210, 120, 30)                          # Licht, das aus der offenen Tür flutet
LICHTBODEN = (200, 110, 20)
ZIMMER = (110, 55, 8)                          # Wohnzimmerwand im Kerzenlicht
ZIMMERBODEN = (150, 80, 10)
TANNE = (0, 130, 35)
STAMM = (33, 11, 0)
FLAMME_A, FLAMME_B = (255, 255, 170), (255, 170, 0)
KERZE = (230, 0, 20)
GLOCKE_GOLD = (255, 195, 0)
SCHLEIFE = (220, 0, 30)
KLOEPPEL = (150, 70, 0)
RING = (255, 220, 90)
AUGE = (30, 15, 45)
MUND = (150, 0, 10)
HAAR_A = (60, 24, 0)                           # braunes Haar (dunkel, sonst leuchtet es orange)
HAAR_B = (255, 205, 40)                        # blonde Zöpfe
PYJAMA_A = (0, 175, 70)
PYJAMA_B = (255, 30, 110)
ROT_P, BLAU_P, LILA_P = (230, 0, 30), (0, 80, 255), (170, 0, 255)

# ── Ort ────────────────────────────────────────────────────────────
# Rahmen: Pfosten x = 22 und 41, Balken y = 2; Flügel x = 23…31 und 32…40, y = 3…12;
# Lichtspalt y = 13; Boden y = 14 und 15.
TL, TR, TY, TU = 23, 40, 3, 12
FB = 9                                         # Breite eines Flügels
GX, GY = 45, 3                                 # Glöckchen am rechten Rahmen (Mitte, oberste Zeile)

# Glöckchen in drei Neigungen (Mitte bei Spalte 2)
GLOCKE = {0: ["..r..", ".ggg.", ".ggg.", "ggggg", "..k.."],
          -1: ["..r..", ".ggg.", "ggg..", "gggg.", ".k..."],
          1: ["..r..", ".ggg.", "..ggg", ".gggg", "...k."]}
SCHWUNG = [0, 1, 1, 0, -1, -1, 0, 0]          # acht Bilder je Anschlag

# Baum im Wohnzimmer: Zeilen y = 4…11, Breite in Spalten (immer gerade, Mitte zwischen 31 und 32);
# die Geschenke liegen darunter und verdecken den Stamm
BAUM = [2, 4, 4, 6, 6, 8, 8, 10]
KERZEN = [(30, 5, 0), (33, 6, 1), (29, 7, 1), (34, 8, 0), (28, 9, 0), (35, 9, 1), (31, 8, 1), (32, 10, 0)]
KUGELN = [(30, 9, BLAU_P), (33, 10, LILA_P)]
GESCHENKE = [(27, 11, 3, 3, ROT_P, GELB, 12), (30, 12, 4, 2, LILA_P, GELB, 12), (34, 11, 3, 3, BLAU_P, WEISS, 12)]

# ── Kinder ─────────────────────────────────────────────────────────
# Zeilen von oben; die Füße stehen in Zeile 15. h Haar, s Haut, a Auge, m Mund (rund = dunkel),
# p Schlafanzug, f Fuß.
A_VORN = [".hhh.", ".asa.", ".sms.", "ppppp", "ppppp", "sppps", ".ppp.", ".p.p.", ".f.f."]
A_JUBEL = ["s...s", "phhhp", "pasap", ".sms.", ".ppp.", ".ppp.", ".ppp.", ".ppp.", ".p.p.", ".f.f."]
A_TRITT = [[".hhh.", ".asa.", ".sms.", "ppppp", "ppppp", "sppps", ".ppp.", ".p.p.", ".f..f"],
           [".hhh.", ".asa.", ".sms.", "ppppp", "ppppp", "sppps", ".ppp.", ".p.p.", "f..f."]]
A_GEHT = [[".hhh.", ".hhsa", ".hss.", ".ppp.", ".pps.", ".ppp.", ".ppp.", ".p.p.", ".f.f."],
          [".hhh.", ".hhsa", ".hss.", ".ppp.", "sppp.", ".ppp.", ".ppp.", "p...p", "f...f"]]
A_RENNT = [[".hhh.", ".hhsa", ".hss.", ".ppps", "spppp", ".ppp.", ".ppp.", "p...p", "f...f"],
           [".hhh.", ".hhsa", ".hss.", ".ppp.", ".pps.", ".ppp.", ".ppp.", "..pp.", "..ff."]]
B_VORN = [".hhh.", "hasah", ".sms.", ".ppp.", "sppps", ".p.p.", ".f.f."]
B_JUBEL = ["s...s", "phhhp", "hasah", ".sms.", ".ppp.", ".ppp.", ".p.p.", ".f.f."]
B_GEHT = [["hhhh.", "hhhsa", ".ppp.", ".pps.", ".ppp.", ".p.p.", ".f.f."],
          ["hhhh.", "hhhsa", ".ppp.", "sppp.", ".ppp.", "p...p", "f...f"]]
B_RENNT = [["hhhh.", "hhhsa", ".ppps", "spppp", ".ppp.", "p...p", "f...f"],
           ["hhhh.", "hhhsa", ".ppp.", ".pps.", ".ppp.", "..pp.", "..ff."]]
B_LAUSCHT = [["hhhh.", "hhhs.", "shppp", ".ppp.", ".ppp.", ".p.p.", ".f.f."],
             ["hhhh.", "hhhs.", "shppp", ".ppp.", ".ppp.", ".p.p.", ".ff.."]]
# drinnen, klein (hinter der Schwelle)
KLEIN_HOCH = ["s.s", "hhh", "sms", "ppp", "p.p"]
KLEIN_STEHT = ["hhh", "asa", "sms", "ppp", "p.p"]

FARBEN_A = {"h": HAAR_A, "s": HAUT, "a": AUGE, "m": HAUT, "p": PYJAMA_A, "f": HAUT}
FARBEN_B = {"h": HAAR_B, "s": HAUT, "a": AUGE, "m": HAUT, "p": PYJAMA_B, "f": HAUT}

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
A_KOMMT, A_DA = 0, 30                          # auf Zehenspitzen herein
B_KOMMT, B_DA = 14, 50
A_X, B_X = 7, 26                               # hier warten sie (B am Schlüsselloch)
BIMMEL_AB, BIMMEL_BIS = 96, 128                # vier Anschläge
B_WEG_AB, B_WEG_BIS, B_X2 = 98, 108, 16        # B springt vom Schlüsselloch zurück
AUF_AB, AUF_BIS = 128, 144                     # Flügel schwingen auf
STAUNEN_AB = 136
STURM_AB = 168                                 # hinein!
A_STURM_BIS, B_STURM_BIS = 186, 182
ZU_AB, ZU_BIS = 214, 238                       # Tür fällt zu
DRIN_A_X, DRIN_B_X = 24, 37                    # klein neben dem Baum


def oeffnung(f):
    """Sichtbare Breite eines Flügels (9 = zu, 1 = ganz offen)."""
    if AUF_AB <= f < AUF_BIS:
        return max(1, FB - (f - AUF_AB) // 2)
    if AUF_BIS <= f < ZU_AB:
        return 1
    if ZU_AB <= f < ZU_BIS:
        return min(FB, 1 + (f - ZU_AB) // 3)
    return FB


def schein(f):
    """Wie weit das Licht aus der Tür über Wand und Boden reicht (Spalten jenseits des Rahmens)."""
    if f < AUF_AB + 2 or f >= ZU_BIS:
        return 0
    if f < ZU_AB:
        return min(18, (f - AUF_AB - 2) * 1.5)
    return max(0, 18 * (1 - (f - ZU_AB) / (ZU_BIS - ZU_AB - 4)))


def zimmer(bild, f, kinder):
    """Das Wohnzimmer hinter der Tür: Wand, Boden, Baum mit Kerzen, Geschenke, Kinder (klein)."""
    bild.rechteck(TL, TY, TR - TL + 1, 9, ZIMMER)
    bild.rechteck(TL, TU, TR - TL + 1, 2, ZIMMERBODEN)
    for k, breite in enumerate(BAUM):
        bild.rechteck(32 - breite // 2, 4 + k, breite, 1, TANNE)
    bild.rechteck(31, 3, 2, 1, WEISS if (f // 6) % 2 else GELB)     # Stern auf der Spitze
    for x, y, gruppe in KERZEN:                                     # Flammen in zwei Gruppen
        bild.setze(x, y, FLAMME_A if (f // 4 + gruppe) % 2 else FLAMME_B)
        bild.setze(x, y + 1, KERZE)
    for x, y, farbe in KUGELN:
        bild.setze(x, y, farbe)
    for x, y, b, h, papier, band, by in GESCHENKE:
        bild.rechteck(x, y, b, h, papier)
        bild.rechteck(x, by, b, 1, band)
    for x, zeilen, farben, hoch in kinder:
        bild.figur(x, 14 - len(zeilen) - hoch, zeilen, farben)


def tuer(bild, f):
    w = oeffnung(f)
    bild.rechteck(TL - 1, TY - 1, TR - TL + 3, 1, RAHMEN)
    bild.rechteck(TL - 1, TY, 1, 12, RAHMEN)
    bild.rechteck(TR + 1, TY, 1, 12, RAHMEN)
    if w < FB:                                                      # Flügel schwingen nach innen
        bild.rechteck(TL, TY, w, 10, TUER)
        bild.rechteck(TR - w + 1, TY, w, 10, TUER)
        bild.rechteck(TL + w - 1, TY, 1, 10, FUELLUNG)              # Kante, die ins Licht ragt
        bild.rechteck(TR - w + 1, TY, 1, 10, FUELLUNG)
        return
    bild.rechteck(TL, TY, 2 * FB, 10, TUER)
    for x in (TL + 2, TL + FB + 2):                                 # je eine Kassette
        bild.rechteck(x, TY + 2, 5, 1, FUELLUNG)
        bild.rechteck(x, TY + 7, 5, 1, FUELLUNG)
    bild.setze(TL + FB - 1, 8, GOLD)                                # Klinke
    bild.setze(TL + FB, 8, GOLD)
    bild.setze(TL + FB - 1, 9, SPALT)                               # Schlüsselloch
    bild.rechteck(TL, 13, 2 * FB, 1, SPALT)                         # Lichtspalt
    bild.rechteck(TL - 1, 14, 2 * FB + 2, 1, SCHEIN)


def glocke(bild, f):
    t = f - BIMMEL_AB
    s = SCHWUNG[t % 8] if 0 <= t < BIMMEL_BIS - BIMMEL_AB else 0
    bild.setze(TR + 2, TY - 1, SCHLEIFE)                            # Schleife am Rahmen
    bild.setze(TR + 3, TY - 1, SCHLEIFE)
    bild.figur(GX - 2, GY - 1, GLOCKE[s], {"r": SCHLEIFE, "g": GLOCKE_GOLD, "k": KLOEPPEL})
    for start in range(BIMMEL_AB + 1, BIMMEL_BIS, 8):              # Schallringe, je Anschlag einer
        a = f - start
        if 0 <= a < 14:
            r = 3 + a * 0.75
            farbe = dimmen(RING, 1.0 if a < 5 else (0.6 if a < 10 else 0.35))
            for y in range(14):
                for x in range(TR + 2, B):
                    d = math.hypot(x - GX, (y - GY - 1.5) * 1.15)
                    if abs(d - r) < 0.5 and bild.hole(x, y) not in (GLOCKE_GOLD, KLOEPPEL, SCHLEIFE):
                        bild.setze(x, y, farbe)


def kind_a(f):
    """Liefert (x, Zeilen, hüpfen, drinnen)."""
    if f < A_DA:                                                    # auf Zehenspitzen herein
        t = f - A_KOMMT
        return round(-6 + (A_X + 6) * t / (A_DA - A_KOMMT)), A_GEHT[(t // 4) % 2], (t // 4) % 2, False
    if f < BIMMEL_AB + 2:                                           # zappelt
        t = f - A_DA
        if t <= 6:
            return A_X, A_VORN, 0, False
        schritt = (t // 4) % 2
        return A_X, A_TRITT[schritt], 1 if (t // 4) % 6 == 5 else 0, False
    if f < STAUNEN_AB:                                              # horcht auf
        return A_X, A_VORN, 0, False
    if f < STURM_AB:                                                # Arme hoch, Mund rund
        t = f - STAUNEN_AB
        return A_X, A_JUBEL, [0, 1, 1, 0][(t // 2) % 4] if t > 4 else 0, False
    if f < A_STURM_BIS:
        t = f - STURM_AB
        return round(A_X + (28 - A_X) * t / (A_STURM_BIS - STURM_AB)), A_RENNT[(t // 2) % 2], 0, False
    return DRIN_A_X, None, 0, True


def kind_b(f):
    if f < B_DA:
        t = f - B_KOMMT
        if t < 0:
            return -9, B_GEHT[0], 0, False
        return round(-6 + (B_X + 6) * t / (B_DA - B_KOMMT)), B_GEHT[(t // 4) % 2], (t // 4) % 2, False
    if f < B_WEG_AB:                                                # lauscht am Schlüsselloch
        return B_X, B_LAUSCHT[1 if (f // 10) % 4 == 3 else 0], 0, False
    if f < B_WEG_BIS:                                               # springt zurück
        t = f - B_WEG_AB
        return round(B_X + (B_X2 - B_X) * t / (B_WEG_BIS - B_WEG_AB)), B_VORN, [0, 1, 2, 2, 2, 2, 1, 1, 0, 0][t], False
    if f < STAUNEN_AB:
        return B_X2, B_VORN, 0, False
    if f < STURM_AB:
        t = f - STAUNEN_AB
        return B_X2, B_JUBEL, [0, 1, 1, 0][(t // 2 + 1) % 4] if t > 4 else 0, False
    if f < B_STURM_BIS:
        t = f - STURM_AB
        return round(B_X2 + (30 - B_X2) * t / (B_STURM_BIS - STURM_AB)), B_RENNT[(t // 2) % 2], 0, False
    return DRIN_B_X, None, 0, True


def staunend(farben):
    return {**farben, "m": MUND}


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        s = schein(f)
        if s:                                                       # Licht auf der Wand, zwei Stufen
            for x in range(B):
                d = TL - 1 - x if x < TL else x - TR - 1
                if 0 < d <= s:
                    farbe = mischen(WAND, WARM, 0.45 if d <= s / 2 else 0.2)
                    bild.rechteck(x, 0, 1, 14, farbe)
        bild.rechteck(0, 14, B, 2, BODEN)
        if s:                                                       # Lichtkegel auf dem Boden
            k = round(s / 3)
            bild.rechteck(TL - 1 - k, 14, 2 * FB + 2 + 2 * k, 1, LICHTBODEN)
            bild.rechteck(TL - 1 - 2 * k, 15, 2 * FB + 2 + 4 * k, 1, dimmen(LICHTBODEN, 0.7))
        kinder_drin = []
        draussen = []
        for kind, farben, drin_x in ((kind_a, FARBEN_A, DRIN_A_X), (kind_b, FARBEN_B, DRIN_B_X)):
            x, zeilen, hoch, drin = kind(f)
            mund = STAUNEN_AB <= f < STURM_AB + 6
            fb = staunend(farben) if mund else farben
            if drin:
                t = f - (A_STURM_BIS if kind is kind_a else B_STURM_BIS)
                hops = [0, 1, 1, 0][(t // 2 + (2 if kind is kind_b else 0)) % 4]
                kinder_drin.append((x, KLEIN_HOCH if hops else KLEIN_STEHT, staunend(farben), hops))
            else:
                draussen.append((x, zeilen, fb, hoch))
        if oeffnung(f) < FB:
            zimmer(bild, f, kinder_drin)
        tuer(bild, f)
        glocke(bild, f)
        for x, zeilen, fb, hoch in draussen:
            bild.figur(x, 16 - len(zeilen) - hoch, zeilen, fb)
        liste.append(bild)
    return liste
