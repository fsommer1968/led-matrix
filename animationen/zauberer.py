"""Der Zauberer und das Kaninchen: Auf der kleinen Bühne am Weihnachtsmarkt lüftet der Zauberer
seinen großen Zylinder, dreht ihn um und stellt ihn aufs Tischchen. Er rührt mit dem Zauberstab
darüber (Funken steigen aus dem Hut), tippt zweimal auf die Krempe, greift hinein und zieht an der
Bommel eine rote Weihnachtsmütze heraus – darunter sitzt das weiße Kaninchen. Losgelassen schnellen
die langen Ohren hoch, Sterne blitzen, der Zauberer breitet die Arme aus. Dann drückt er das
Kaninchen zurück in den Hut und setzt ihn wieder auf – 255 Bilder, die Runde schließt ohne Sprung.

Neubau (09.12.2026): eine große Figur von vorn (14 Zeilen hoch, Frack und Hut kräftig violett statt
schwarz, das auf den LEDs nicht leuchtet), das Kaninchen sieben Spalten breit mit roter Mütze und
langen Ohren, dunkler Grund ohne Muster. Sparsam gezeichnet: Zauberer, Hut und Kaninchen sind
spiegelgleich (jede Spalte kommt zweimal vor), Vorhang und Grund bestehen aus einfarbigen Spalten,
Funken und Sterne sind wenige. Gemessen: ohne den Christbaum 56 KB, mit ihm und fünf Lichtern 72 KB.
"""
import math

from basis import GELB, GOLD, GRAU, HAUT, HELLBLAU, HELLBRAUN, PINK, ROT, SCHWARZ, WEISS, Bild, dimmen

NAME = "zauberer"
TITEL = "Der Zauberer und das Kaninchen"
MODELL = "Fable xhigh"

GRUND = (0, 0, 34)                             # Bühnenhintergrund, auf den LEDs fast schwarz
VORHANG = (110, 0, 12)
FALTE = (55, 0, 6)
BODEN = HELLBRAUN
FRACK = (110, 0, 200)                          # auch der Zylinder
AERMEL = (150, 40, 255)
HOSE = (55, 0, 105)
UMHANG = (190, 0, 20)
FELL = (185, 190, 215)                         # etwas matter als Mützenrand und Bommel (WEISS)
TISCH = (0, 130, 35)
TISCHBEIN = (0, 70, 18)
STAB = (120, 120, 145)
TANNE = (0, 100, 30)

XC = 26                                        # Mitte des Zauberers
TX, TY = 36, 8                                 # Zylinder auf dem Tisch: Mitte und Zeile der Krempe
SCHULTER_R, SCHULTER_L = (XC + 3, 8), (XC - 3, 8)

# Zauberer von vorn ab Zeile 4 (Haar; mit Hut liegt die Krempe darüber), die Arme kommen als Linien
# dazu: g Haar/Schnurrbart, h Haut, a Auge, Z Frack, f Fliege, w Hemd, c Umhang, k Hose
ZAUBERER = ["..ggggg..", "..hhhhh..", "..hahah..", "..hgggh..", "ccZZfZZcc", "ccZZwZZcc", "ccZZwZZcc",
            "ccZZZZZcc", "cckk.kkcc", "..kk.kk..", "..kk.kk.."]
Z_FARBEN = {"g": GRAU, "h": HAUT, "a": SCHWARZ, "Z": FRACK, "f": ROT, "w": WEISS, "c": UMHANG, "k": HOSE}
# Kaninchen von vorn (ohne Ohren): W Bommel und Mützenrand, r Mütze, f Fell, a Auge, p Nase, w Pfoten
KANINCHEN = ["...W...", "...r...", "..rrr..", ".rrrrr.", ".WWWWW.", ".fafaf.", ".ffpff.", "wfffffw"]

# Ablauf (Bild): Hut abnehmen, wenden, abstellen – Stab – hineingreifen – ziehen – zeigen – zurück
ZIEHT_AB, ZIEHT_BIS = 105, 129                 # das Kaninchen kommt heraus
ZEIGT_AB, ZEIGT_BIS = 134, 205                 # Ohren oben, Arme ausgebreitet
DRUECKT_AB, DRUECKT_BIS = 211, 229             # zurück in den Hut
RUEHRT_AB, RUEHRT_BIS = 42, 77                 # zwei Kreise mit dem Stab, je 18 Bilder

# rechte Hand (vom Betrachter aus rechts, zum Tisch hin): Stützpunkte (Bild, x, y), dazwischen gerade
HAND_R = [(0, 29, 12), (7, 29, 12), (12, 30, 4),                      # greift an die Krempe
          (13, 30, 3), (15, 32, 3), (18, 33, 3),                      # hebt den Hut ab (aufrecht)
          (19, 34, 5), (22, 34, 7), (24, 34, 7),                      # wendet ihn (Krone zur Seite)
          (25, 33, 6), (27, 33, 7), (29, 32, 8), (30, 32, 8),         # stellt ihn kopfüber ab
          (36, 27, 9), (42, 33, 6),                                   # holt den Stab aus dem Frack
          (77, 33, 6), (78, 32, 4), (79, 31, 3), (80, 31, 4), (81, 31, 4), (82, 31, 3), (83, 31, 4),
          (84, 31, 4), (85, 31, 3), (91, 27, 9),                      # tippt zweimal, steckt den Stab weg
          (97, 35, 7), (99, 36, 7), (101, 35, 7), (103, 36, 7), (105, 35, 7),     # greift hinein, sucht
          (129, 35, 0), (133, 31, 6), (205, 31, 6), (211, 35, 0),     # zieht, lässt los, zeigt, fasst die Bommel
          (229, 35, 7), (233, 32, 8), (234, 32, 8),                   # drückt hinunter, fasst die Krempe
          (236, 33, 7), (238, 33, 6), (239, 33, 6),                   # hebt den Hut an
          (240, 34, 7), (242, 34, 7), (245, 34, 5),                   # wendet ihn
          (246, 33, 3), (248, 32, 3), (250, 30, 3), (251, 30, 4),     # setzt ihn auf
          (255, 29, 12)]
HAND_L = [(0, 23, 12), (130, 23, 12), (135, 20, 4), (205, 20, 4), (211, 23, 12), (255, 23, 12)]

# Sterne beim Zeigen: x, y, Versatz im Umlauf von 42 Bildern
STERNE = [(44, 3, 0), (16, 3, 7), (45, 9, 14), (13, 9, 21), (43, 6, 28), (17, 6, 35)]
# Christbaum rechts auf der Bühne: Mitte, Lichter (x, y, Farbe, Versatz)
BX = 51
LICHTER = [(52, 6, ROT, 0), (50, 8, GELB, 20), (53, 10, HELLBLAU, 40), (49, 11, ROT, 10), (51, 12, GELB, 30)]


def weg(f, punkte):
    """Lage zum Bild f zwischen den Stützpunkten (gerundet)."""
    for (f0, x0, y0), (f1, x1, y1) in zip(punkte, punkte[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / (f1 - f0)
            return round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
    return punkte[-1][1:]


def hoehe(f):
    """Zeile der Bommel: 8 = ganz im Hut, 0 = ganz heraus; beim Zeigen hüpft es ab und zu."""
    if ZIEHT_AB <= f <= ZIEHT_BIS:
        return 8 - round(8 * (f - ZIEHT_AB) / (ZIEHT_BIS - ZIEHT_AB))
    if ZIEHT_BIS < f <= DRUECKT_AB:
        return 1 if ZEIGT_AB + 6 <= f <= ZEIGT_BIS - 6 and (f - ZEIGT_AB) % 20 < 2 else 0
    if DRUECKT_AB < f <= DRUECKT_BIS:
        return round(8 * (f - DRUECKT_AB) / (DRUECKT_BIS - DRUECKT_AB))
    return 8


def ohren(f):
    """Länge der Ohren: beim Ziehen angelegt (0), danach schnellen sie hoch (5)."""
    return max(0, min(5, 1 + 2 * (f - 132), 5 - 2 * (f - 205)))


def ruehren(f):
    """Hand beim Rühren über dem Hut: zwei Kreise."""
    w = 2 * math.pi * (f - RUEHRT_AB) / 18
    return round(31 + 2 * math.cos(w)), round(5.5 - 1.5 * math.sin(w))


def hand_rechts(f):
    if RUEHRT_AB <= f <= RUEHRT_BIS:
        return ruehren(f)
    if ZIEHT_AB < f < ZIEHT_BIS or DRUECKT_AB < f < DRUECKT_BIS:      # Hand an der Bommel
        return 35, min(7, hoehe(f))
    return weg(f, HAND_R)


def stab_richtung(f):
    """Vom Griff zur Spitze; None = der Stab steckt im Frack."""
    if 38 <= f <= 39 or 86 <= f <= 89:
        return 3, -3
    if 40 <= f <= 78:
        return 5, -1
    if f in (79, 82, 85):
        return 4, 2
    if f in (80, 81, 83, 84):                                        # tippt auf die Krempe
        return 4, 3
    return None


def hut_lage(f, hand):
    """Mitte der Krempe und Lage: auf = Krone oben, quer = Krone nach rechts, ab = Krone unten."""
    x, y = hand
    if f <= 12 or f >= 251:
        return XC, 4, "auf"
    if f <= 18 or f >= 246:
        return x - 4, y, "auf"
    if f <= 24 or f >= 240:
        return x, y - 4, "quer"
    if f <= 29 or f >= 234:
        return x + 4, y, "ab"
    return TX, TY, "ab"


def hut(bild, x, y, lage, krempe=FRACK):
    if lage == "quer":
        bild.rechteck(x, y - 4, 1, 9, krempe)
        bild.rechteck(x + 1, y - 3, 1, 7, GELB)
        bild.rechteck(x + 2, y - 3, 2, 7, FRACK)
        return
    r = -1 if lage == "auf" else 1
    bild.rechteck(x - 4, y, 9, 1, krempe)
    bild.rechteck(x - 3, y + r, 7, 1, GELB)                          # Hutband
    bild.rechteck(x - 3, min(y + 2 * r, y + 3 * r), 7, 2, FRACK)


def buehne(bild):
    for x in range(7):                                               # Vorhang links und rechts, Falten
        farbe = FALTE if x % 3 == 2 else VORHANG
        bild.rechteck(x, 0, 1, 15, farbe)
        bild.rechteck(63 - x, 0, 1, 15, farbe)
    bild.rechteck(0, 15, 64, 1, BODEN)
    bild.rechteck(TX - 4, 12, 9, 1, TISCH)                           # Tischchen
    bild.rechteck(TX - 1, 13, 3, 2, TISCHBEIN)


def christbaum(bild, f):
    """Kleiner Baum rechts: alle zwei Zeilen eine Stufe breiter, Stern, Lichter glimmen reihum."""
    for k in range(9):
        halb = min(3, k // 2)
        bild.rechteck(BX - halb, 4 + k, 2 * halb + 1, 1, TANNE)
    bild.rechteck(BX, 13, 1, 2, HELLBRAUN)
    bild.setze(BX, 3, GELB)
    for x, y, farbe, versatz in LICHTER:
        bild.setze(x, y, farbe if (f + versatz) % 51 < 36 else dimmen(farbe, 0.4))     # 255 = 5 × 51


def kaninchen(bild, f):
    y0 = hoehe(f)
    if y0 >= TY:
        return
    zu = f in (158, 159, 186, 187)                                   # blinzelt
    farben = {"W": WEISS, "r": ROT, "f": FELL, "a": FELL if zu else SCHWARZ, "p": PINK, "w": WEISS}
    for dy, zeile in enumerate(KANINCHEN):
        if y0 + dy < TY:                                             # nur über der Krempe
            bild.figur(TX - 3, y0 + dy, [zeile], farben)
    knick = ZEIGT_AB + 6 <= f <= ZEIGT_BIS and (f - ZEIGT_AB) % 24 >= 20       # rechtes Ohr zuckt
    for k in range(ohren(f)):
        if y0 + 4 - k < TY:
            bild.setze(TX - 3, y0 + 4 - k, FELL)
            bild.setze(TX + 3 + (1 if knick and k >= 3 else 0), y0 + 4 - k, FELL)


def arm(bild, schulter, hand, hand_zeigen=True):
    bild.linie(*schulter, *hand, AERMEL)
    if hand_zeigen:
        bild.setze(*hand, HAUT)


def stab(bild, f, hand):
    richtung = stab_richtung(f)
    if richtung:
        spitze = (hand[0] + richtung[0], hand[1] + richtung[1])
        bild.linie(*hand, *spitze, STAB)
        bild.setze(*spitze, WEISS)
    if RUEHRT_AB + 4 <= f <= RUEHRT_BIS:                             # Schweif hinter der Stabspitze
        for zurueck, farbe in ((2, GELB), (4, dimmen(GOLD, 0.5))):
            x, y = ruehren(f - zurueck)
            bild.setze(x + 5, y - 1, farbe)


def funken(bild, f):
    """Funken steigen aus dem Hut, solange gezaubert wird."""
    for k in range(8):
        alter = f - (46 + 6 * k)
        if 0 <= alter < 10:
            bild.setze(TX - 2 + k * 3 % 5, 7 - alter // 2, GELB if alter < 6 else dimmen(GOLD, 0.5))


def sterne(bild, f):
    for x, y, versatz in STERNE:
        t = (f - ZEIGT_AB - versatz) % 42
        if t < 10 and ZEIGT_AB <= f - t and f - t + 10 <= ZEIGT_BIS + 4:
            if 2 <= t < 8:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, GELB)
            bild.setze(x, y, WEISS if 2 <= t < 8 else GELB)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(GRUND)
        buehne(bild)
        christbaum(bild, f)
        rechts, links = hand_rechts(f), weg(f, HAND_L)
        hx, hy, lage = hut_lage(f, rechts)
        am_tisch = (hx, hy, lage) == (TX, TY, "ab")
        krempe = GELB if f in (80, 81, 83, 84) else FRACK            # blitzt beim Tippen auf
        kaninchen(bild, f)
        if am_tisch:
            hut(bild, hx, hy, lage, krempe)
        bild.figur(XC - 4, 4, ZAUBERER, Z_FARBEN)
        if not am_tisch:
            hut(bild, hx, hy, lage)
        arm(bild, SCHULTER_L, links)
        im_hut = 97 <= f <= DRUECKT_BIS and hoehe(f) >= TY           # Hand steckt im Hut
        arm(bild, SCHULTER_R, rechts, not im_hut)
        stab(bild, f, rechts)
        funken(bild, f)
        sterne(bild, f)
        liste.append(bild)
    return liste
