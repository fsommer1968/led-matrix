"""Christbaumkugel: Nahaufnahme in der Weihnachtsstube. Rechts hängt eine große, rot glänzende
Christbaumkugel am grünen Zweig (Glanzlicht oben links), dahinter ein paar unscharfe Lichter der
Lichterkette. Von links schiebt sich ein Kindergesicht heran – in der Kugel wächst sein
Spiegelbild, verzerrt wie in einem Zerrspiegel: breit gezogen, mit riesiger Nase und winzigen
Augen. Das Kind blinzelt, streckt die Zunge heraus und bläst die Backen auf, das Spiegelbild macht
alles übertrieben mit; da muss das Kind lachen, die Kugel schaukelt, das Spiegelbild lacht mit
riesigem Mund. Dann zieht sich das Kind zurück, das Spiegelbild schrumpft, die Kugel kommt zur
Ruhe – die Runde geht ohne Sprung in sich über. 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, drei unscharfe Lichter als 2×2-Flecken,
der Zweig aus zwei waagerechten Streifen, die Kugel als runde Fläche in wenigen Stufen (Rot, Schatten
unten, Glanzlicht) und spiegelgleich wie das Spiegelbild aus wenigen festen Formen; das Kind ohne
Ohr und mit wenig Farben. Die Haut im Spiegel ist von der roten Kugel rötlich getönt; das Haar
des Kindes blond, damit es sich von der dunklen Wand abhebt.
"""
import math

from basis import HAUT, Bild, mischen

NAME = "christbaumkugel_spiegel"
TITEL = "Spiegelbild in der Kugel"
MODELL = "Opus 5.5 hoch"

WAND = (26, 10, 40)                            # dunkle Stube (große Fläche, gedämpft)
LICHT = [(120, 85, 30), (255, 190, 70)]        # unscharfe Lichterkette: schwach, hell
LICHTER = [(3, 2, 0, 51), (12, 7, 20, 85), (59, 11, 9, 51)]                   # x, y, Phase, Periode
ZWEIG = (0, 120, 35)
NADEL = (0, 70, 20)
KUGEL = (225, 0, 20)
SCHATTEN = (125, 0, 15)
GLANZ = (255, 235, 235)
GLANZ2 = (255, 120, 140)
KAPPE = (230, 170, 30)
OESE = (150, 150, 175)

# Kind
HAAR = (225, 185, 40)
AUGE = (30, 20, 40)
MUND = (150, 20, 40)
ZUNGE = (255, 70, 110)
BACKE = (245, 120, 120)
PULLI = (0, 70, 210)
KRAGEN = (90, 160, 255)

# Spiegelbild: von der roten Kugel getönt
ROT_TON = 0.35
SPIEGEL = {"h": mischen(HAAR, KUGEL, ROT_TON), "s": mischen(HAUT, KUGEL, ROT_TON),
           "n": (255, 165, 140), "a": (40, 0, 10), "m": (80, 0, 15), "z": (255, 60, 110),
           "c": (255, 105, 125), "l": (255, 70, 110)}
KIND = {"h": HAAR, "s": HAUT, "n": HAUT, "a": AUGE, "m": MUND, "z": ZUNGE, "c": BACKE,
        "l": ZUNGE}

KX, KY, KR = 47, 9, 6.5                        # Kugel: Mitte und Halbmesser
X_NAH = 23                                     # linke Spalte des Kopfes, ganz nah an der Kugel

# Kind im Profil (Blick nach rechts), 14 breit; h Haar, s Haut, n Nase, a Auge, c Backe, m Mund,
# z Zunge, l Lippen
KOPF = ["...hhhhhh.....",
        ".hhhhhhhhhh...",
        "hhhhhhhhhhhh..",
        "hhhhhhhhhhhh..",
        "hhhhhhhhssss..",
        "hhhhhsssssss..",
        "hhhhssssssas..",
        "hhhhssssssss..",
        "hhhhssssssssn.",
        "hhhsssscsssn..",
        "hhsssssssss...",
        ".hssssssssm...",
        "..sssssssss...",
        "...sssssss....",
        ".....sss......"]
KIND_MIENE = {
    "normal": {},
    "blinzeln": {6: "hhhhssssssaa.."},
    "zunge": {11: ".hssssssssmzz.", 12: "..sssssssssz.."},
    "zunge2": {11: ".hssssssssmzzz", 12: "..sssssssssz.."},
    "backen": {6: "hhhhssssssaa..", 9: "hhhssscccsssn.", 10: "hhssscccsssss.",
               11: ".hsssssssssssl", 12: "..ssssssssss.."},
    "lachen": {6: "hhhhssssssaa..", 9: "hhhssscccsn...", 10: "hhssssssssmm..",
               11: ".hsssssssmmm..", 12: "..ssssssssz...", 13: "...sssssss...."},
}

# Spiegelbild von vorn, groß (die Mitte liegt in Spalte 5); dazu kleinere Formen beim Heranschieben
SPIEGEL_MIENE = {
    "normal": ["...hhhhh...",
               "..hhhhhhh..",
               "..hsssssh..",
               "..ssasass..",
               "..sssnsss..",
               ".sssnnnsss.",
               ".scnnnnncs.",
               "..ssmmmss..",
               "...sssss..."],
    "blinzeln": ["...hhhhh...",
                 "..hhhhhhh..",
                 "..hsssssh..",
                 "..sssssss..",
                 "..sssnsss..",
                 ".sssnnnsss.",
                 ".scnnnnncs.",
                 "..ssmmmss..",
                 "...sssss..."],
    "zunge": ["...hhhhh...",
              "..hhhhhhh..",
              "..hsssssh..",
              "..ssasass..",
              "..sssnsss..",
              ".sssnnnsss.",
              ".scnnnnncs.",
              ".ssmmmmmss.",
              "..sszzzss..",
              "....zzz...."],
    "zunge2": ["...hhhhh...",
               "..hhhhhhh..",
               "..hsssssh..",
               "..ssasass..",
               "..sssnsss..",
               ".sssnnnsss.",
               ".scnnnnncs.",
               ".ssmmmmmss.",
               "..sszzzss..",
               "...zzzzz...",
               "....zzz...."],
    "backen": ["...hhhhh...",
               ".hhhhhhhhh.",
               "hhssssssshh",
               "sssasssasss",
               "ssssnnnssss",
               "cccnnnnnccc",
               "ccccnnncccc",
               "ccccslscccc",
               ".sssssssss.",
               "...sssss..."],
    "lachen": ["...hhhhh...",
               "..hhhhhhh..",
               ".hsssssssh.",
               ".saasssaas.",
               ".ssssnssss.",
               ".sssnnnsss.",
               ".scnnnnncs.",
               ".smmmmmmms.",
               ".smmzzzmms.",
               "..smmmmms..",
               "...sssss..."],
}
SPIEGEL_KLEIN = [[".h.", "sns", ".s."],
                 [".hhh.", "hsssh", "ssnss", ".sms."],
                 ["..hhh..", ".hhhhh.", "hsssssh", "sasssas", "ssnnnss", ".smmms.", "..sss.."]]


# Ablauf: (bis Bild, Miene); dazwischen schiebt sich das Kind heran und wieder fort
EIN, AUS = (18, 48), (210, 238)
MIENEN = [(56, "normal"), (58, "blinzeln"), (64, "normal"), (90, "zunge"), (100, "normal"),
          (128, "backen"), (136, "normal"), (196, "lachen"), (200, "normal"), (202, "blinzeln"),
          (255, "normal")]
LACHEN = (136, 196)


def miene(f):
    for bis, m in MIENEN:
        if f < bis:
            if m == "zunge" and (f // 4) % 2:
                return "zunge2"
            return m
    return "normal"


def kopf_x(f):
    """Linke Spalte des Kopfes: weich heran, still, weich zurück; außerhalb ganz links draußen."""
    fern = -15
    if f < EIN[0] or f >= AUS[1]:
        return None
    if f < EIN[1]:
        t = (f - EIN[0]) / (EIN[1] - EIN[0])
        return round(fern + (X_NAH - fern) * (1 - (1 - t) ** 2))
    if f < AUS[0]:
        return X_NAH - (1 if LACHEN[0] <= f < LACHEN[1] and (f // 3) % 2 else 0)
    t = (f - AUS[0]) / (AUS[1] - AUS[0])
    return round(X_NAH + (fern - X_NAH) * t * t)


def schaukeln(f):
    """Auslenkung der Kugel in Spalten: ruht, schaukelt beim Lachen auf und klingt langsam aus."""
    if f < LACHEN[0]:
        return 0
    t = f - LACHEN[0]
    weite = 2.4 * min(1, t / 6) * math.exp(-max(0, t - 6) / 50)
    return round(weite * math.sin(2 * math.pi * t / 17))


def kugel(bild, f, dx, spiegel):
    cx = KX + dx
    bild.setze(cx, 1, OESE)
    bild.rechteck(cx - 1, 2, 3, 1, KAPPE)
    for y in range(3, 16):
        for x in range(cx - 7, cx + 8):
            if (x - cx) ** 2 + (y - KY) ** 2 <= KR * KR:
                bild.setze(x, y, SCHATTEN if y >= 14 else KUGEL)
    if spiegel:
        zeilen, y0 = spiegel
        breite = len(zeilen[0])
        for dy, zeile in enumerate(zeilen):
            for i, c in enumerate(zeile):
                x, y = cx - breite // 2 + i, y0 + dy
                if c != "." and (x - cx) ** 2 + (y - KY) ** 2 <= 5.6 ** 2:
                    bild.setze(x, y, SPIEGEL[c])
    for x, y, farbe in [(cx - 3, 4, GLANZ), (cx - 4, 5, GLANZ), (cx - 4, 6, GLANZ2)]:
        bild.setze(x, y, farbe)


def zweig(bild):
    bild.rechteck(32, 0, 32, 1, ZWEIG)
    bild.rechteck(38, 1, 26, 1, NADEL)


def kind(bild, x0, m, oben):
    zeilen = list(KOPF)
    for k, z in KIND_MIENE[m].items():
        zeilen[k] = z
    bild.figur(x0, -oben, zeilen, KIND)
    bild.rechteck(x0 - 16, 14, 16 + 8, 2, PULLI)
    bild.rechteck(x0 + 3, 14, 5, 1, KRAGEN)


def spiegelbild(x0, m, oben):
    """Form und oberste Zeile des Spiegelbilds; je näher das Kind, desto größer."""
    if x0 is None or x0 < -6:
        return None
    if x0 < 4:
        return SPIEGEL_KLEIN[0], 8
    if x0 < 12:
        return SPIEGEL_KLEIN[1], 7
    if x0 < 19:
        return SPIEGEL_KLEIN[2], 6
    zeilen = SPIEGEL_MIENE[m]
    return zeilen, 5 - oben - (1 if len(zeilen) > 10 else 0)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        for x, y, phase, periode in LICHTER:
            bild.rechteck(x, y, 2, 2, LICHT[1 if (f + phase) % periode < periode * 0.6 else 0])
        zweig(bild)
        x0 = kopf_x(f)
        m = miene(f)
        oben = 1 if m == "lachen" and (f // 3) % 2 else 0
        kugel(bild, f, schaukeln(f), spiegelbild(x0, m, oben))
        if x0 is not None:
            kind(bild, x0, m, oben)
        liste.append(bild)
    return liste
