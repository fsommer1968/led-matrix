"""Turmblasen: Weihnachtsmarkt bei Nacht, in der Mitte der schlanke Kirchturm mit Spitzdach, goldenem
Knauf und Uhr (es ist fünf). Auf dem verschneiten Balkon stehen zwei Bläser: rechts der Trompeter,
links der Posaunist. Erst spielt die Trompete (warme Noten schweben nach rechts über Christbaum
und Bude), dann antwortet die Posaune (kühle Noten nach links über die Buden, der Zug fährt aus
und ein), dann spielen beide im Wechsel bis zum gemeinsamen Schlussakkord. Zu jedem Ton wippen
die Bläser kurz hoch, der Schallbecher blitzt. Unten wechseln die Lichterketten der Buden und die
Lichter am Christbaum die Farbe. Zum Schluss setzen beide ab und verbeugen sich, die letzten
Noten ziehen aus dem Bild, und die Runde beginnt von vorn – 255 Bilder, ohne Sprung.

Sparsam gezeichnet (26.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Turm spiegelgleich, der Balkon ragt genau unter den
Bläsern über den Schaft (so entsteht keine neue Spaltenform; zwei Spalten weiter außen kostete er
3 KB mehr), beide Bläser in gleicher Jacke, Buden als Rechtecke mit derselben Lichterkette (zwei
Farben im Wechsel, also nur zwei Spaltenformen für alle drei Buden), Instrumente als waagerechte
Linien ohne Arme, Christbaum nur fünf Spalten breit mit Lichtern an den Astspitzen, kein Boden,
kein Schneefall, kein Stern (einer kostete 1,4 bis 3,4 KB). Eine Note kostet je Bild etwa
21 Bytes, darum nur zwei Spalten breit (mit Fähnchen drei), im Mittel 2,6 und höchstens fünf
zugleich. Wippen, Verbeugung, Blitzen und Farbwechsel kosten nichts. Kein Text.
"""
import math

from basis import (B, BLAU, GELB, GOLD, GRUEN, HAUT, HELLBLAU, HELLGRUEN, LILA, NACHTBLAU, ORANGE, PINK,
                   ROT, TUERKIS, Bild)

NAME = "turmblasen"
TITEL = "Turmblasen über dem Weihnachtsmarkt"

RUNDE = 255
MITTE = 32                                     # Mittelspalte des Turms

# ── Turm ───────────────────────────────────────────────────────────
STEIN = (70, 64, 104)
DACH = (0, 100, 80)                            # Kupferhaube
ZIFFERBLATT = (255, 225, 140)
ZEIGER = (0, 0, 0)
SIMS = (215, 225, 250)                         # Schnee auf der Brüstung
BALKON_X0, BALKON_X1 = 26, 38                  # Balkon (Zeilen 10 bis 12), oben verschneit
SCHAFT_X0, SCHAFT_X1 = 29, 35                  # Turmschaft darunter

# ── Markt ──────────────────────────────────────────────────────────
BUDENSCHNEE = (140, 150, 190)
LICHT = (200, 120, 20)
BUDE_Y = 12                                    # Schneedach; darunter Lichterkette und offene Front
BUDEN = [(0, 9), (11, 9), (55, 9)]             # linke Spalte, Breite
KETTE = [ROT, GRUEN, BLAU]                     # Lichterkette: zwei davon im Wechsel, alle 17 Bilder weiter
BAUM_X = 49                                    # Mittelspalte des Christbaums
BAUM_Y = 10                                    # Spitze; darüber der Stern
TANNE = (0, 115, 45)
BAUMLICHTER = [ROT, GELB, HELLBLAU]            # an den Astspitzen, alle 5 Bilder eine Farbe weiter

# ── Bläser ─────────────────────────────────────────────────────────
AUGE = (50, 25, 10)
JACKE = (0, 110, 255)
BLECH = GELB
GLANZ = (255, 245, 190)
TROMPETER = (36, 1, ROT)                       # x der drei Körperspalten, Blickrichtung, Mütze
POSAUNIST = (26, -1, (0, 190, 70))
ZUG_RUHE = 8                                   # Länge des Posaunenzugs in Ruhe

# ── Noten ──────────────────────────────────────────────────────────
VIERTEL = [".x", ".x", ".x", "xx", "xx"]
ACHTEL = [".xx", ".x.", ".x.", "xx.", "xx."]
WARM = [ORANGE, GELB, PINK, ROT]               # Trompete
KUEHL = [HELLBLAU, HELLGRUEN, LILA, TUERKIS]   # Posaune
WELLE = 24                                     # Bilder je Auf und Ab beim Schweben

# ── Das Stück ──────────────────────────────────────────────────────
HEBEN = 6                                      # Bilder zum Ansetzen und Absetzen
SPIELT_T = [(4, 66), (128, 216)]               # Trompete: (ansetzen, absetzen)
SPIELT_P = [(62, 216)]                         # Posaune
SCHLUSS = 204
# Töne: Beginn, Seite (1 Trompete, -1 Posaune), Form der Note, oberste Zeile, auf der sie schwebt
# (1 bis 6: mit dem Auf und Ab bleibt sie im Bild und über den Budendächern), Länge des Posaunenzugs
TOENE = ([(12 + 11 * k, 1, (VIERTEL, ACHTEL)[k % 2], (2, 5, 1, 4, 6)[k], 0) for k in range(5)]
         + [(72 + 12 * k, -1, (ACHTEL, VIERTEL)[k % 2], (3, 1, 6, 2, 5)[k], (10, 8, 11, 9, 12)[k])
            for k in range(5)]
         + [(138 + 20 * k, 1, (VIERTEL, ACHTEL)[k % 2], (3, 1, 5)[k], 0) for k in range(3)]
         + [(148 + 20 * k, -1, (VIERTEL, ACHTEL)[k % 2], (5, 1, 4)[k], (8, 11, 9)[k]) for k in range(3)]
         + [(SCHLUSS, 1, ACHTEL, 2, 0), (SCHLUSS, -1, ACHTEL, 2, 12)])
WIPPEN, WIPPEN_SCHLUSS = 4, 8                  # so viele Bilder steht der Bläser zu einem Ton höher
VERBEUGUNG = (228, 238)                        # nach dem Absetzen neigen sich beide (eine Zeile tiefer)


def turm(bild):
    bild.setze(MITTE, 0, GOLD)                                       # Knauf
    for k in range(4):                                               # steiles Spitzdach
        halb = (k + 1) // 2
        bild.rechteck(MITTE - halb, 1 + k, 2 * halb + 1, 1, DACH)
    bild.rechteck(MITTE - 2, 5, 5, 5, STEIN)                         # Laterne, darin die Uhr
    bild.rechteck(MITTE - 2, 6, 5, 3, ZIFFERBLATT)
    bild.rechteck(MITTE - 1, 5, 3, 5, ZIFFERBLATT)
    for x, y in ((0, 6), (0, 7), (1, 8)):                            # fünf Uhr
        bild.setze(MITTE + x, y, ZEIGER)
    bild.rechteck(SCHAFT_X0, 13, SCHAFT_X1 - SCHAFT_X0 + 1, 3, STEIN)


def balkon(bild):
    """Brüstung vor den Bläsern, oben verschneit."""
    bild.rechteck(BALKON_X0, 10, BALKON_X1 - BALKON_X0 + 1, 1, SIMS)
    bild.rechteck(BALKON_X0, 11, BALKON_X1 - BALKON_X0 + 1, 2, STEIN)


def markt(bild, f):
    for x0, breit in BUDEN:
        bild.rechteck(x0, BUDE_Y, breit, 1, BUDENSCHNEE)
        for x in range(x0, x0 + breit):                              # Lichterkette
            bild.setze(x, BUDE_Y + 1, KETTE[(f // 17 + x % 2) % 3])
        bild.rechteck(x0, BUDE_Y + 2, breit, 16 - BUDE_Y - 2, LICHT)
    for k in range(16 - BAUM_Y):                                     # Christbaum
        halb = k // 2
        bild.rechteck(BAUM_X - halb, BAUM_Y + k, 2 * halb + 1, 1, TANNE)
    bild.setze(BAUM_X, BAUM_Y - 1, GELB)
    for n, (dx, dy) in enumerate(((0, 1), (1, 2), (2, 4))):          # Lichter, links wie rechts
        for x in {BAUM_X - dx, BAUM_X + dx}:
            bild.setze(x, BAUM_Y + dy, BAUMLICHTER[(n + f // 5) % 3])


def lage(f, spielt):
    """0 = Instrument am Mund, 2 = abgesetzt, 1 = dazwischen."""
    for an, ab in spielt:
        if an + HEBEN <= f < ab:
            return 0
        if an <= f < an + HEBEN or ab <= f < ab + HEBEN:
            return 1
    return 2


def haltung(f, seite):
    """1 = die ersten Bilder eines Tons (der Bläser wippt hoch, der Schallbecher blitzt),
    -1 = er verbeugt sich, sonst 0."""
    if VERBEUGUNG[0] <= f < VERBEUGUNG[1]:
        return -1
    return int(any(s == seite and 0 <= f - start < (WIPPEN_SCHLUSS if start == SCHLUSS else WIPPEN)
                   for start, s, _, _, _ in TOENE))


def blaeser(bild, wer, hoch):
    """Figur ohne Instrument: Mütze, Gesicht, Jacke (die Beine verdeckt die Brüstung);
    hoch = 1 eine Zeile höher, -1 eine tiefer."""
    x, r, muetze = wer
    bild.rechteck(x, 3 - hoch, 3, 2, muetze)
    bild.rechteck(x, 5 - hoch, 3, 2, HAUT)
    bild.setze(x + 1 + r, 5 - hoch, AUGE)
    bild.rechteck(x, 7 - hoch, 3, 3 + hoch, JACKE)


def trompete(bild, y, glanz):
    x = TROMPETER[0] + 3
    bild.rechteck(x, y, 5, 1, BLECH)
    bild.rechteck(x + 5, y - 1, 1, 3, GLANZ if glanz else BLECH)     # Schallbecher


def posaune(bild, y, zug, glanz):
    x = POSAUNIST[0] - 1                                             # Mundstück
    bild.rechteck(x - zug + 1, y, zug, 1, BLECH)                     # Zug
    bild.rechteck(x - 4, y - 1, 4, 1, BLECH)                         # Schallstück darüber
    bild.rechteck(x - 5, y - 2, 1, 3, GLANZ if glanz else BLECH)     # Schallbecher


def zug_ziel(f):
    """Posaunenzug: fährt kurz vor jedem Ton auf dessen Länge."""
    ziel = ZUG_RUHE
    for start, seite, _, _, zug in TOENE:
        if seite < 0 and f >= start - 4:
            ziel = zug
    return ziel


def noten(bild, f):
    for n, (start, seite, form, zeile, _) in enumerate(TOENE):
        t = (f - start) % RUNDE
        breit = len(form[0])
        if seite > 0:                                                # vor dem Schallbecher der Trompete nach rechts
            x, y0, warten = 46 + t // 2, 1, 6
            if x >= B:
                continue
            farbe = WARM[n % 4]
        else:                                                        # über dem Zug der Posaune nach links
            x, y0, warten = 19 - breit - t // 2, 0, 8
            if x + breit <= 0:
                continue
            farbe = KUEHL[n % 4]
        a = min(1.0, max(0.0, (t - warten) / 14))                    # erst geradeaus, dann sanft auf ihre Zeile
        a = a * a * (3 - 2 * a)
        y = y0 + (zeile - y0) * a + (math.sin((t - warten - 6) / WELLE * 2 * math.pi) if t > warten + 6 else 0)
        bild.figur(x, math.floor(y + 0.5), form, {"x": farbe})


def bilder():
    liste = []
    zug = ZUG_RUHE
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        markt(bild, f)
        turm(bild)
        lage_t, lage_p = lage(f, SPIELT_T), lage(f, SPIELT_P)
        hoch_t, hoch_p = haltung(f, 1), haltung(f, -1)
        blaeser(bild, TROMPETER, hoch_t)
        blaeser(bild, POSAUNIST, hoch_p)
        trompete(bild, 6 + lage_t - hoch_t, hoch_t > 0)              # das Instrument geht mit dem Kopf mit
        ziel = zug_ziel(f) if lage_p == 0 else ZUG_RUHE
        if f % 2 == 0:                                               # der Zug gleitet eine Spalte je zwei Bilder
            zug += (ziel > zug) - (ziel < zug)
        posaune(bild, 6 + lage_p - hoch_p, zug, hoch_p > 0)
        balkon(bild)
        noten(bild, f)
        liste.append(bild)
    assert zug == ZUG_RUHE                                           # die Runde schließt
    return liste
