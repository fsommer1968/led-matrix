"""Kuhstall: warmer Stall eines Schwarzwaldhofs. Zwei Hinterwälder Kühe (weiß mit dunklen Flecken)
stehen im Stroh und kauen am Heu, die Bäuerin sitzt auf dem Melkschemel und melkt in den Eimer. Die
Katze kommt herein und wartet am Napf, die Bäuerin steht auf, trägt den Eimer hinüber und gießt ihr
Milch ein; die Katze schleckt den Napf leer, putzt sich und trollt sich. Die rechte Kuh muht
zweimal (gelbe Klangbögen). Am Pfosten zwischen den Ständen hängt die Stalllaterne, draußen vor dem
Fenster schneit es – 255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum eine einfarbige Wand, beide Kühe mit demselben Rumpf (die zweite ist
fast eine Kopie der ersten), Flecken nur in zwei Zeilen und auf Spalten ohne Bein, die sitzende
Bäuerin neben statt vor der Kuh und aus fast gleichen Spalten, vier Flocken im Fenster, kleine
Bewegungen (Maul, Arm, Schweif). Was nur kurz zu sehen ist (stehende Bäuerin), darf mehr Einzelheiten haben.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange. Darum ist das Stallholz sehr
dunkel (Helligkeitsstufe 4 und 7 von 31), die Kühe sind weiß mit dunkelbraunen Flecken (Stufe 9),
das Stroh ist gedämpftes Gelb, das Laternenlicht klein und gedämpft.
"""
from basis import GELB, HAUT, WEISS, Bild, dimmen

NAME = "kuhstall"
TITEL = "Melkzeit im Kuhstall"

WAND = (33, 11, 0)                             # Stallwand: sehr dunkles Holz (große Fläche)
BALKEN = (58, 23, 0)                           # Deckenbalken, Pfosten, Fensterrahmen, Schemel: etwas heller
STROH = (104, 89, 16)                          # Einstreu: gedämpftes Gelb (zwei Zeilen)
STROH_HELL = (150, 128, 26)
GLAS = (0, 10, 52)                             # Winternacht hinter der Scheibe
SIMS = (170, 180, 215)                         # Schnee auf dem Fenstersims
FLOCKE = (200, 210, 240)
FLAMME = (215, 145, 35)                        # Laterne: klein und gedämpft
FLAMME_KLEIN = (165, 105, 22)
FELL = (235, 232, 220)                         # warmes Weiß, eine Spur gedämpft (große Fläche)
SCHWEIF = (130, 130, 145)
FLECK = (74, 28, 4)                            # Hinterwälder Flecken: dunkles Rotbraun
HORN = (150, 140, 110)
MAUL = (255, 90, 120)
RACHEN = (140, 0, 20)
KLAUE = (70, 70, 80)
AUGE = (0, 0, 0)
HEU = (200, 160, 20)
TUCH = (230, 0, 20)                            # Kopftuch
KLEID = (0, 80, 255)
SCHUH = (70, 70, 80)
EIMER = (105, 110, 130)
MILCH = WEISS
NAPF = (0, 150, 170)
KATZE = (120, 120, 140)
KATZENAUGE = (0, 255, 60)
ZUNGE = (255, 60, 110)

# Kuh (Blick nach rechts), Rumpf 11 breit ab Zeile 5 (Spalte 0 ist der Schweif): w Fell, f Fleck,
# t Schweif, q Quaste, d Klaue, u Euter. Alle Flecken liegen in denselben zwei Zeilen und nur auf
# Spalten ohne Bein – so wiederholen sich die Spalten und kosten kaum Speicher.
KUH_A = [".wwwwwwwwwww",
         ".wwwwwffwwww",
         ".wwwwwffwwww",
         ".wwwwwwwwwww",
         ".wwwwwwwwwww",
         ".w.wu...w.w.",
         ".w.w....w.w.",
         ".w.w....w.w.",
         ".d.d....d.d."]
KUH_B = [".wwwwwwwwwww",
         "twfwwwffwwww",
         "twfwwwffwwww",
         "twwwwwwwwwww",
         "twwwwwwwwwww",
         "qw.wu...w.w.",
         ".w.w....w.w.",
         ".w.w....w.w.",
         ".d.d....d.d."]
# Kopf, 5 breit: h Horn, e Ohr, a Auge, p Maul, y Halm, m Rachen
KOPF_ZU = [".h...", "eww..", "wwaw.", "wwwwp", ".wwpp", "...y."]                 # ab Zeile 4
KOPF_KAUT = [".h...", "eww..", "wwaw.", "wwwwp", ".wwpy", "....."]
KOPF_HALB = [".h...", "eww..", "wwaw.", "wwwwp", "wwwpp", "....."]               # ab Zeile 3
KOPF_MUH = ["..h..", ".eww.", ".wawp", "wwwmm", "wwwwp", "ww..."]                 # ab Zeile 2
KUH_FARBEN = {"w": FELL, "f": FLECK, "t": SCHWEIF, "q": FLECK, "d": KLAUE, "u": MAUL,
              "h": HORN, "e": FLECK, "a": AUGE, "p": MAUL, "y": HEU, "m": RACHEN}

# Bäuerin: k Kopftuch, h Haut, b Kleid, d Schuh. Sitzend (Blick nach rechts, ab Zeile 7) aus fast
# gleichen Spalten; stehend (Blick nach links, ab Zeile 4) nur kurz zu sehen, darum mit Profil, Arm, Schuhen
SITZT = [".kk", ".hh", "bbb", "bbb", "bbb", "bbb", "bbb"]
STEHT = [".kk.", "hhk.", ".bbb", "hbbb", ".bbb", ".bbb", ".bbb", ".bbb", ".bbb", ".d.d"]
GEHT = [".kk.", "hhk.", ".bbb", "hbbb", ".bbb", ".bbb", ".bbb", ".bbb", ".bbb", "d.d."]
FRAU_FARBEN = {"k": TUCH, "h": HAUT, "b": KLEID, "d": SCHUH}

# Katze (Blick nach rechts): g Fell, a Auge, t Schwanz
KATZE_GEHT = [["t...g.g", "t...gag", ".ggggg.", ".ggggg.", ".g...g."],
              ["t...g.g", "t...gag", ".ggggg.", ".ggggg.", "..g.g.."]]
KATZE_SITZT = [["..g.g.", "..gag.", ".ggg..", ".ggg..", "tggg.."],
               ["..g.g.", "..gag.", ".ggg..", "tggg..", ".ggg.."]]
KATZE_PUTZT = ["......", "..g.g.", ".ggagg", ".ggg..", "tggg.."]
KATZE_TRINKT = [[".g.....", ".g.....", ".ggg.g.", ".ggggag", ".gg.g.."],        # Schwanz steil nach oben
                ["g......", ".g.....", ".ggg.g.", ".ggggag", ".gg.g.."]]
KATZE_FARBEN = {"g": KATZE, "a": KATZENAUGE, "t": KATZE}

KUH_A_X, KUH_B_X = 19, 38                      # Schweifspalte der Kühe
PFOSTEN_X = 36                                 # Pfosten zwischen den Ständen, daran die Laterne
FRAU_X = KUH_A_X - 2                           # hier sitzt die Bäuerin (drei Spalten, direkt hinter der Kuh)
NAPF_X = 7
GIESS_X = NAPF_X + 4                           # hier steht sie beim Eingießen
KATZE_X = 1

# Ablauf (Bildnummern): Bäuerin, Katze, Kuh
AUFSTEHEN, DREHT, LOS, GIESST, FERTIG, ZURUECK, SITZT_WIEDER = 70, 73, 76, 96, 112, 114, 135
KATZE_KOMMT, KATZE_DA, KATZE_TRINKT_AB, NAPF_LEER, KATZE_SATT, KATZE_GEHT_AB = 44, 68, 102, 204, 212, 236
MUH = (20, 150)                                # hier beginnt die rechte Kuh zu muhen (je 30 Bilder)
# Flocken im Fenster: Spalte, Durchläufe je Runde, Versatz – jede Bahn geht in 255 Bildern auf;
# so gewählt, dass das Fenster nie leer ist und nie drei Flocken in einer Zeile stehen
FLOCKEN = [(2, 7, 0), (4, 11, 6), (6, 9, 5), (8, 13, 3)]
# Klangbögen vor dem Maul der rechten Kuh: klein, mittel, groß (Mitte Zeile 5)
BOEGEN = [[(0, -1), (1, 0), (0, 1)],
          [(0, -2), (1, -1), (1, 0), (1, 1), (0, 2)],
          [(0, -3), (1, -2), (1, -1), (1, 0), (1, 1), (1, 2), (0, 3)]]


def kaut(f, versatz=0):
    """Maul im Takt von 15 Bildern zweimal auf und zu (17 Takte = 255 Bilder)."""
    t = (f + versatz) % 15
    return 4 <= t < 8 or t >= 12


def fenster(bild, f):
    """Stallfenster am linken Rand: Rahmen, Winternacht, Schnee auf dem Sims, ein paar Flocken."""
    bild.rechteck(0, 0, 11, 9, BALKEN)
    bild.rechteck(1, 1, 9, 7, GLAS)
    for x, runden, versatz in FLOCKEN:
        y = (f * runden * 8 // 255 + versatz) % 8                    # 8 Zeilen Umlauf, 6 davon sichtbar
        if y < 6:
            bild.setze(x + (1 if y in (2, 3) else 0), 1 + y, FLOCKE)
    bild.rechteck(1, 7, 9, 1, SIMS)                                  # Schnee auf dem Sims


def kuh(bild, x0, rumpf, kopf, kopf_y, schweif_aus=False):
    """Rumpf ab Zeile 5, Kopf rechts daran (kopf_y: 4 normal, 3 halb gehoben, 2 beim Muhen)."""
    bild.figur(x0, 5, rumpf, KUH_FARBEN)
    if schweif_aus:                                                  # Schweif schlägt nach hinten aus
        bild.setze(x0, 9, WAND)
        bild.setze(x0, 10, WAND)
        bild.setze(x0 - 1, 9, SCHWEIF)
        bild.setze(x0 - 1, 10, FLECK)
    bild.figur(x0 + 12, kopf_y, kopf, KUH_FARBEN)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 14, 64, 1, STROH_HELL)
        bild.rechteck(0, 15, 64, 1, STROH)
        fenster(bild, f)
        bild.rechteck(0, 0, 64, 1, BALKEN)                           # Deckenbalken
        bild.rechteck(PFOSTEN_X, 0, 2, 14, BALKEN)
        bild.rechteck(PFOSTEN_X, 2, 2, 2, FLAMME_KLEIN if f % 51 in (20, 21, 22, 36, 37) else FLAMME)   # Laterne flackert

        # rechte Kuh: kaut, muht zweimal
        muh = next((f - s for s in MUH if 0 <= f - s < 30), None)
        if muh is None:
            kuh(bild, KUH_B_X, KUH_B, KOPF_KAUT if kaut(f, 6) else KOPF_ZU, 4, schweif_aus=f % 85 in range(60, 66))
        elif muh < 3 or muh >= 27:
            kuh(bild, KUH_B_X, KUH_B, KOPF_HALB, 3)
        else:
            kuh(bild, KUH_B_X, KUH_B, KOPF_MUH, 2)
            u = (muh - 3) % 12
            for k, bogen in enumerate(BOEGEN):
                if k * 2 <= u < k * 2 + 6:
                    farbe = GELB if u < k * 2 + 4 else dimmen(GELB, 0.5)
                    for dx, dy in bogen:
                        bild.setze(KUH_B_X + 18 + k * 2 + dx, 5 + dy, farbe)
        # linke Kuh: kaut; ihr Schweif ist nur zu sehen, solange die Bäuerin nicht davor sitzt
        kuh(bild, KUH_A_X, KUH_A, KOPF_KAUT if kaut(f) else KOPF_ZU, 4)
        if AUFSTEHEN <= f < SITZT_WIEDER:
            bild.rechteck(KUH_A_X, 6, 1, 4, SCHWEIF)
            bild.setze(KUH_A_X, 10, FLECK)

        # Napf, mit Milch von GIESST+4 bis NAPF_LEER
        bild.rechteck(NAPF_X, 13, 3, 1, NAPF)
        if GIESST + 4 <= f < NAPF_LEER:
            bild.setze(NAPF_X + 1, 13, MILCH)

        # Bäuerin
        if f < AUFSTEHEN or f >= SITZT_WIEDER:                       # melkt: der Arm geht auf und ab
            t = (f - SITZT_WIEDER) % 255
            unten = (t // 4) % 2
            bild.figur(FRAU_X, 7, SITZT, FRAU_FARBEN)
            bild.rechteck(KUH_A_X + 1, 10 + unten, 3, 1, KLEID)
            bild.setze(KUH_A_X + 4, 10 + unten, HAUT)
            bild.rechteck(KUH_A_X + 4, 12, 2, 2, EIMER)
            if unten:
                bild.setze(KUH_A_X + 4, 12, MILCH)                   # Strahl in den Eimer
        else:
            bild.rechteck(FRAU_X, 12, 2, 1, BALKEN)                  # leerer Schemel
            bild.setze(FRAU_X, 13, BALKEN)
            if f < DREHT:                                            # steht auf, den Eimer in der Hand
                bild.figur(FRAU_X, 4, STEHT, FRAU_FARBEN, spiegeln=True)
                bild.rechteck(FRAU_X + 4, 8, 2, 2, EIMER)
            elif f < ZURUECK:                                        # mit dem Eimer nach links zum Napf
                x = FRAU_X - min(FRAU_X - GIESS_X, max(0, (f - LOS) // 3))
                geht = GIESS_X < x < FRAU_X and (f // 2) % 2
                bild.figur(x - 1, 4, GEHT if geht else STEHT, FRAU_FARBEN)
                if GIESST <= f < FERTIG:                             # gießt: Eimer hoch, Milch fällt in den Napf
                    bild.rechteck(x - 3, 6, 2, 2, EIMER)
                    bild.rechteck(NAPF_X + 1, 7, 1, 6, MILCH)
                else:
                    bild.rechteck(x - 3, 8, 2, 2, EIMER)
            else:                                                    # zurück zum Schemel
                x = GIESS_X + min(FRAU_X - GIESS_X, max(0, (f - ZURUECK) // 3))
                geht = x < FRAU_X and (f // 2) % 2
                bild.figur(x, 4, GEHT if geht else STEHT, FRAU_FARBEN, spiegeln=True)
                bild.rechteck(x + 4, 8, 2, 2, EIMER)

        # Katze
        if KATZE_KOMMT <= f < KATZE_DA:                              # kommt von links herein
            x = KATZE_X - 2 - (KATZE_DA - f) // 3
            bild.figur(x, 9, KATZE_GEHT[(f // 3) % 2], KATZE_FARBEN)
        elif KATZE_DA <= f < KATZE_TRINKT_AB:                        # wartet, Schwanz zuckt
            bild.figur(KATZE_X, 9, KATZE_SITZT[1 if f % 12 < 3 else 0], KATZE_FARBEN)
        elif KATZE_TRINKT_AB <= f < KATZE_SATT:                      # schleckt
            bild.figur(KATZE_X, 9, KATZE_TRINKT[1 if f % 24 < 6 else 0], KATZE_FARBEN)
            if (f // 3) % 2 and f < NAPF_LEER:
                bild.setze(NAPF_X + 1, 12, ZUNGE)
        elif KATZE_SATT <= f < KATZE_GEHT_AB:                        # putzt sich
            putzt = KATZE_SATT + 6 <= f < KATZE_GEHT_AB - 4 and (f // 4) % 2
            bild.figur(KATZE_X, 9, KATZE_PUTZT if putzt else KATZE_SITZT[0], KATZE_FARBEN)
        elif f >= KATZE_GEHT_AB:                                     # trollt sich nach links
            x = KATZE_X - 2 - (f - KATZE_GEHT_AB) // 2
            bild.figur(x, 9, KATZE_GEHT[(f // 3) % 2], KATZE_FARBEN, spiegeln=True)
        liste.append(bild)
    return liste
