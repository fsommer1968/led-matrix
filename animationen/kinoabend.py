"""Kinoabend zwischen den Jahren: Blick vom Fernseher aus ins dunkle Wohnzimmer auf das Sofa. Papa,
zwei Kinder und Mama sitzen nebeneinander, zwischen den Kindern steht die große Popcornschüssel, aus
der sie abwechselnd naschen. Das Licht des Fernsehers taucht Gesichter, Sofa und Wand abwechselnd in
Blau, Grün und Rot. Dann wird es dunkel und spannend, die Kinder halten den Atem an, das Kind links
greift schon nach dem Kissen – ein greller Blitz: Alle zucken zusammen, das Popcorn fliegt hoch, das
Kind versteckt sich hinter dem Kissen und linst erst nach einer Weile darüber. Danach lachen alle
und schauen weiter. 255 Bilder, die Runde schließt ohne Sprung (beginnt und endet mit ruhigem
Zuschauen im blauen Licht).

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Das Fernsehlicht färbt nur die Farben um, nicht die Formen –
ein Farbwechsel des ganzen Bildes kostet darum nichts. Wand, Lehne, Armlehnen und Couchtisch sind
einfarbige Flächen bis an den Rand, die Oberkörper Rechtecke mit gleichen Spalten, Köpfe drei bis
fünf Spalten breit, nur sechs Popcornflocken fliegen.
"""
from basis import HAUT, HELLBRAUN, Bild

NAME = "kinoabend"
TITEL = "Kinoabend auf dem Sofa"
MODELL = "Opus 5.5 hoch"

# ── Grundfarben (wie im weißen Fernsehlicht; das Licht tönt sie) ──
WAND = (34, 34, 46)                            # dunkles Wohnzimmer
LEHNE = (96, 86, 110)                          # Sofa: gedämpft, nimmt die Farbe des Lichts an
KANTE = (140, 128, 156)                        # Oberkanten von Lehne, Armlehnen und Sitz
SITZ = (70, 62, 82)
TISCH = HELLBRAUN                              # Couchtisch vorn: Holz sehr dunkel (leuchtet sonst orange)
TISCH_KANTE = (66, 28, 4)
AUGE = (40, 20, 10)
ZU = (150, 110, 90)                            # zusammengekniffenes Auge beim Lachen
MUND = (130, 0, 25)
SCHUESSEL = (230, 0, 20)
RAND = (235, 235, 245)
POPCORN = (255, 245, 200)
KISSEN = (0, 205, 170)                        # türkis: hebt sich von Haar und Pulli ab
KISSEN_NAHT = (0, 120, 100)

# Personen: Mitte, Kopfzeile, Haar, Pullover, Kopf, Breite des Oberkörpers
PAPA = (12, 1, (150, 150, 160), (0, 140, 60), "papa", 7)
KIND_A = (23, 4, (230, 70, 0), (0, 80, 255), "kind", 5)           # links neben der Schüssel, rotblond
KIND_B = (36, 4, (82, 46, 10), (180, 0, 255), "kind2", 5)         # rechts, dunkles Haar
MAMA = (49, 1, (240, 200, 70), (230, 0, 120), "mama", 7)

# Köpfe: h Haar, s Haut, a Auge, m Mund (zu: Haut, offen: dunkel)
KOEPFE = {
    "papa": [".hhh.", "hhhhh", "sasas", "sssss", ".sms."],
    "mama": [".hhh.", "hhhhh", "hasah", "hsssh", "hsmsh"],
    "kind": ["hhh", "hhh", "asa", "sms"],
    "kind2": ["hhh", "asa", "sss", "sms"],
}

# ── Fernsehlicht: Faktor je Farbkanal (1 = weißes Licht) ──
BLAU_L = (0.25, 0.5, 1.0)
GRUEN_L = (0.3, 1.0, 0.45)
ROT_L = (1.0, 0.35, 0.45)
WEISS_L = (1.0, 1.0, 1.0)
# (ab Bild, Licht, Helligkeit); die Runde beginnt und endet blau
LICHT = [(0, BLAU_L, 1.0), (24, GRUEN_L, 1.0), (40, BLAU_L, 1.0), (50, ROT_L, 1.0), (66, BLAU_L, 1.0),
         (84, GRUEN_L, 1.0), (106, ROT_L, 1.0), (118, BLAU_L, 1.0),
         (136, BLAU_L, 0.75), (146, BLAU_L, 0.55),                   # es wird dunkel und spannend
         (158, WEISS_L, 1.15), (161, ROT_L, 1.0), (164, WEISS_L, 1.0), (166, ROT_L, 1.0),   # Blitz
         (176, GRUEN_L, 1.0), (196, ROT_L, 1.0), (210, GRUEN_L, 1.0), (226, BLAU_L, 1.0)]
FLACKERN = (5, 31, 77, 97, 129, 186, 217, 238)                      # hier flackert das Bild kurz dunkler

# ── Ablauf ──
SPANNUNG, KNALL = 146, 158
SPRUNG = 5                                     # so lange sind alle hochgezuckt
STAUNEN_BIS = 176                              # Münder offen
KISSEN_GREIFT, VERSTECKT, LINST, KISSEN_WEG = 148, 159, 184, 198
LACHEN, LACHEN_BIS = 198, 232
# Naschen: (Person, Bild) – die Hand wandert von der Schüssel zum Mund und zurück
NASCHEN = [("a", 10), ("b", 34), ("a", 62), ("b", 92), ("a", 116), ("b", 240), ("a", 214)]
NASCH_DAUER = 12
BLINZELN = {"papa": (20, 120, 236), "mama": (44, 100, 190), "a": (74,), "b": (8, 130)}

SCHUESSEL_X, SCHUESSEL_Y = 27, 8               # linke Spalte, Zeile des Popcornhaufens
# Popcornflocken: Startspalte, Weite nach links/rechts, Höhe, Dauer
FLOCKEN = [(28, -4, 7, 18), (29, 2, 8, 20), (30, -1, 9, 22), (31, 5, 7, 19), (29, -6, 6, 17), (32, 1, 8, 21)]


def licht(f):
    l, h = BLAU_L, 1.0
    for ab, ll, hh in LICHT:
        if f >= ab:
            l, h = ll, hh
    if any(0 <= f - k < 2 for k in FLACKERN):
        h *= 0.75
    return l, h


def toenen(farbe, l, h):
    return tuple(min(255, round(c * (0.4 + 0.6 * k) * h)) for c, k in zip(farbe, l))


class Getoent(Bild):
    """Bild, dessen Farben beim Setzen vom Fernsehlicht getönt werden."""
    def __init__(self, l, h):
        self.l, self.h = l, h
        super().__init__(toenen(WAND, l, h))

    def setze(self, x, y, farbe):
        if farbe is not None:
            farbe = toenen(farbe, self.l, self.h)
        super().setze(x, y, farbe)


def sofa(bild):
    bild.rechteck(5, 6, 54, 1, KANTE)                                # Rückenlehne mit heller Oberkante
    bild.rechteck(5, 7, 54, 5, LEHNE)
    for x in (0, 59):                                                # Armlehnen bis an den Rand
        bild.rechteck(x, 9, 5, 1, KANTE)
        bild.rechteck(x, 10, 5, 3, LEHNE)
    bild.rechteck(5, 12, 54, 1, KANTE)                               # Sitzkante
    bild.rechteck(0, 13, 64, 2, SITZ)                                # Front des Sofas
    bild.rechteck(0, 15, 64, 1, WAND)


def tisch(bild):
    bild.rechteck(16, 14, 32, 1, TISCH_KANTE)                        # Couchtisch ganz vorn
    bild.rechteck(16, 15, 32, 1, TISCH)


def person(bild, f, plan, wer):
    mitte, y0, haar, pulli, kopf, breite = plan
    zeilen = KOEPFE[kopf]
    hoch = 0
    if KNALL <= f < KNALL + SPRUNG:                                  # zucken zusammen
        hoch = 1
    elif LACHEN <= f < LACHEN_BIS:                                   # lachen: wippen reihum
        versatz = {"papa": 0, "a": 2, "b": 4, "mama": 1}[wer]
        hoch = 1 if (f + versatz) // 3 % 2 else 0
    y = y0 - hoch
    offen = KNALL <= f < STAUNEN_BIS or (LACHEN <= f < LACHEN_BIS and (f + len(wer)) // 4 % 2 == 0)
    farben = {"h": haar, "s": HAUT, "a": AUGE, "m": MUND if offen else HAUT}
    if LACHEN <= f < LACHEN_BIS:
        farben["a"] = ZU
    elif any(0 <= f - k < 2 for k in BLINZELN[wer]):
        farben["a"] = ZU
    if SPANNUNG <= f < KNALL and wer in ("a", "b"):                  # Kinder halten den Atem an
        farben["m"] = MUND
    breit = len(zeilen[0])
    # Oberkörper vom Kinn bis zum Sitz, damit beim Zucken keine Lücke entsteht
    oben = y + len(zeilen)
    bild.rechteck(mitte - breite // 2, oben, breite, 12 - oben, pulli)
    if kopf == "mama":                                               # lange Haare über den Schultern
        bild.rechteck(mitte - 2, oben, 1, 2, haar)
        bild.rechteck(mitte + 2, oben, 1, 2, haar)
    bild.figur(mitte - breit // 2, y, zeilen, farben)
    return y


def hand_naschen(bild, f, wer, plan, kopf_y):
    """Hand von der Schüssel zum Mund (drei Stellungen hin, eine am Mund, zurück)."""
    for w, ab in NASCHEN:
        u = f - ab
        if w != wer or not 0 <= u < NASCH_DAUER:
            continue
        mitte = plan[0]
        seite = 1 if wer == "a" else -1                              # zur Schüssel hin
        mund_y = kopf_y + 3
        wege = [(seite * 3, 8), (seite * 2, mund_y + 2), (seite * 1, mund_y + 1), (0, mund_y + 1)]
        stufe = min(u, NASCH_DAUER - 1 - u, 3 * 3) // 3
        dx, y = wege[min(stufe, 3)]
        bild.setze(mitte + dx, y, HAUT)
        if stufe == 3:                                               # am Mund: kaut
            bild.setze(mitte, mund_y, MUND if u % 2 else HAUT)


def schuessel(bild, f):
    x, y = SCHUESSEL_X, SCHUESSEL_Y
    leer = KNALL <= f < KNALL + 22                                   # kurz weniger drin
    if not leer:
        bild.rechteck(x + 1, y, 5, 1, POPCORN)                       # Haufen
    bild.rechteck(x, y + 1, 7, 1, RAND)
    bild.rechteck(x, y + 2, 7, 2, SCHUESSEL)
    bild.rechteck(x + 1, y + 4, 5, 1, SCHUESSEL)
    if leer:
        bild.rechteck(x + 2, y, 3, 1, POPCORN)


def flocken(bild, f):
    u = f - KNALL
    for x0, weite, hoehe, dauer in FLOCKEN:
        if 0 <= u < dauer:
            t = u / dauer
            x = x0 + weite * t
            y = SCHUESSEL_Y - 4 * hoehe * t * (1 - t)
            bild.setze(x, y, POPCORN)


def kissen(bild, f, kind_y):
    mitte = KIND_A[0]
    if f < KISSEN_GREIFT or f >= KISSEN_WEG + 8:                     # liegt neben dem Kind
        bild.rechteck(16, 8, 4, 4, KISSEN)
        return
    if f < VERSTECKT:                                                # vor der Brust umklammert
        y = 8
    elif f < LINST:                                                  # versteckt: nur der Schopf schaut heraus
        y = kind_y + 1
    elif f < KISSEN_WEG:                                             # linst darüber
        y = kind_y + 3
    else:                                                            # sinkt zurück auf den Schoß
        y = min(8, kind_y + 3 + (f - KISSEN_WEG) // 2)
    bild.rechteck(mitte - 2, y, 5, 4, KISSEN)
    bild.setze(mitte - 2, y + 3, KISSEN_NAHT)
    bild.setze(mitte - 3, y + 1, HAUT)                               # Hände halten es
    bild.setze(mitte + 3, y + 1, HAUT)


def bilder():
    liste = []
    for f in range(255):
        bild = Getoent(*licht(f))
        sofa(bild)
        papa_y = person(bild, f, PAPA, "papa")
        mama_y = person(bild, f, MAMA, "mama")
        a_y = person(bild, f, KIND_A, "a")
        b_y = person(bild, f, KIND_B, "b")
        schuessel(bild, f)
        hand_naschen(bild, f, "a", KIND_A, a_y)
        hand_naschen(bild, f, "b", KIND_B, b_y)
        kissen(bild, f, a_y)
        flocken(bild, f)
        tisch(bild)
        liste.append(bild)
    return liste
