"""Modellbahn: In der Weihnachtsstube fährt eine kleine Spielzeug-Eisenbahn im Oval um den großen
Christbaum. Das Warnlicht blinkt, die Schranke senkt sich, dann kommt die rote Lok mit drei bunten
Wagen vorn von links, rollt an der Katze und am Baum vorbei und verschwindet rechts im kleinen
Tunnel; die Schranke geht wieder auf. Hinten kommt der Zug klein und langsam wieder aus dem Berg,
fährt hinter dem Baum und hinter der Katze entlang und links hinaus. Die rote Katze mit dem weißen
Latz sitzt zwischen den Gleisen, schaut dem Zug mit Kopf und Augen nach und langt einmal mit der
Pfote nach dem letzten Wagen. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Anders als zug.py (Weihnachtszug groß von nah, Schrift) und schwarzwaldbahn.py (Dampfzug auf dem
Viadukt in den Bergen) ist das hier Spielzeug im Wohnzimmer: der Zug ist winzig und dampft nicht,
Baum und Katze sind groß.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, der Baum in einer Farbe und aus
Spaltenpaaren, die rechte Baumhälfte samt Schmuck als Spiegelbild der linken (kostet fast nichts),
Kerzen nur an den Astspitzen (dort ersetzen sie bloß das Grün), schmaler Topf, Wagen als
einfarbige Kästchen mit zwei Rädern (hinten ganz ohne Fahrwerk), Gleise als durchgehende Linien
ohne Schwellen, die Schranke ohne Pfosten direkt am Tunnelportal und in Dreierstücken gestreift,
das Warnlicht nur, solange es blinkt, der Berg steigt nur dort, wo die Spalte ohnehin wechselt.
Geschenke unter dem Baum und ein Buckel auf dem Berg waren zu teuer (je 2000 bis 5000 Bytes).
"""
from basis import B, GELB, GOLD, PINK, ROT, SCHWARZ, WEISS, Bild, dimmen

NAME = "modellbahn"
TITEL = "Spielzeug-Eisenbahn fährt um den Christbaum"

WAND = (10, 6, 26)
BODEN = (33, 11, 0)
GLEIS_VORN = (120, 120, 135)
GLEIS_HINTEN = (60, 60, 75)
TANNE = (0, 105, 28)
TOPF = (150, 0, 20)
LICHT = (255, 200, 80)
BLAU = (0, 90, 255)
RAD = (150, 150, 170)
FAHRWERK = (60, 60, 75)
LAMPE = (255, 245, 170)
SCHLOT = (130, 130, 150)
BERG = (60, 62, 80)
KANTE = (215, 225, 250)                        # Schnee auf dem Berg
PORTAL = (130, 128, 135)
FELL = (255, 105, 0)
FELL_DUNKEL = (160, 60, 0)
AUGE = (0, 255, 60)

RUNDE = 255
M = 30                                         # linke der beiden mittleren Spalten des Baums
# Baum in Zeile 1…12 von M − 2n bis M + 1 + 2n: drei Etagen, immer zwei gleiche Spalten nebeneinander
STUFEN = [0, 0, 1, 2, 1, 2, 3, 4, 2, 3, 4, 5]
# Schmuck sitzt immer auf einem Spaltenpaar; Paar 0 ist die Mitte, Paar n steht links UND rechts
KUGELN = [(0, 3, GOLD), (0, 9, ROT), (1, 6, BLAU), (3, 10, PINK)]     # 2×2: Paar, y, Farbe
LICHTER = [(2, 4, 0), (4, 8, 1), (5, 12, 2)]   # Kerzen 2×1 an den Astspitzen: Paar, y, Gruppe
TAKT = 17                                      # so viele Bilder ruht eine Kerzengruppe (3 × 17 teilt 255)

# Zug vorn (fährt nach rechts), Zeilen 10 bis 14; das Gleis liegt in Zeile 15
LOK_VORN = ["....kk..",
            "rrr.kk..",
            "rgrrrrr.",
            "rrrrrrrl",
            "uuuuuuu."]
WAGEN_VORN = ["ccccc", "ccccc", "ouuuo"]
# Zug hinten (fährt nach links), kleiner und dunkler, Zeilen 9 bis 11; das Gleis liegt in Zeile 12
LOK_HINTEN = ["..k.rr",
              ".rrrrr",
              "lrrrrr"]
WAGEN_HINTEN = ["ccc", "ccc"]
FERN = 0.6                                     # Helligkeit des Zugs hinten
WAGENFARBEN = [GELB, BLAU, PINK]               # von der Lok aus
LAENGE_VORN = 8 + 3 * 6
LAENGE_HINTEN = 6 + 3 * 4
TUNNEL_VORN = 55                               # bis zu dieser Spalte ist der Zug vorn zu sehen
TUNNEL_HINTEN = 51                             # … und hinten
HINTEN_AB = 92                                 # ab diesem Bild kommt der Zug hinten aus dem Berg (alle 2 Bilder 1 Spalte)

BERG_X = 52
BERG_OBEN = (7, 6, 6, 6, 5, 4, 4, 4, 4, 4, 4, 4)                     # oberste Zeile je Spalte ab BERG_X

# Schranke: Drehpunkt am Portal, Ende des Schlagbaums in den Stellungen von offen bis zu
DREH = (51, 13)
SCHRANKE = [(51, 7), (49, 8), (47, 9), (46, 11), (45, 13)]
SCHLAGBAUM = "rrrwwwr"                         # vom Drehpunkt aus; Dreierstücke sind billiger als Zweier
BLINKT_AB, ZU_AB, AUF_AB = 222, 232, 80        # Warnlicht an / Schranke senkt sich / hebt sich

# Katze (sitzt zwischen den Gleisen, der Zug vorn fährt vor ihr durch): k Fell, w Latz, a Auge
KATZE_X = 3
KOPF = {"M": ["k...k", "kkkkk", "kakak", "kkkkk"],                   # schaut uns an
        "U": ["k...k", "kkkkk", "kkkkk", "kakak"],                   # schaut hinunter auf den Zug vor ihr
        "L": ["k...k", "kkkkk", "akakk", "kkkkk"],
        "R": ["k...k", "kkkkk", "kkaka", "kkkkk"]}
RUMPF = ["..kkwkk",
         ".kkkwkk",
         ".kkkwkk",
         ".kkkwkk",
         ".kkk.kk"]
# Blick der Katze: ab Bild …, Kopf (Muster), Versatz des Kopfs in Spalten
BLICK = [(0, "L", -1), (5, "L", 0), (11, "U", 0), (40, "R", 0), (46, "R", 1), (146, "R", 0),
         (152, "M", 0), (166, "R", 0), (178, "M", 0), (196, "L", 0), (206, "L", -1), (233, "R", 1),
         (245, "L", -1)]
BLINZELT = (70, 71, 120, 121, 158, 159, 218, 219)
TATZE_AB = 30                                  # die Katze langt nach dem letzten Wagen


def baum(bild, f):
    for r, n in enumerate(STUFEN):
        bild.rechteck(M - 2 * n, 1 + r, 2 + 4 * n, 1, TANNE)
    bild.rechteck(M, 13, 2, 2, TOPF)                                 # schmaler Topf: lässt die Spaltenpaare ganz
    bild.rechteck(M, 0, 2, 1, WEISS if (f // TAKT) % 3 == 0 else GELB)    # Stern
    for paar, y, farbe in KUGELN:
        for seite in (-1, 1):
            bild.rechteck(M + seite * 2 * paar, y, 2, 2, farbe)
    for paar, y, gruppe in LICHTER:                                  # Kerzen: eine Gruppe ruht
        for seite in (-1, 1):
            bild.rechteck(M + seite * 2 * paar, y, 2, 1,
                          dimmen(LICHT, 0.4) if (f // TAKT) % 3 == gruppe else LICHT)


def berg(bild):
    """Kleiner Tunnelberg am rechten Rand: Schnee obenauf, links die Stirnwand mit dem Portal."""
    for i, oben in enumerate(BERG_OBEN):
        bild.rechteck(BERG_X + i, oben, 1, 16 - oben, BERG)
        bild.setze(BERG_X + i, oben, KANTE)
    bild.rechteck(BERG_X, 7, 1, 9, PORTAL)                           # Stirnwand
    bild.rechteck(BERG_X, 9, 5, 7, PORTAL)                           # Portal vorn …
    bild.rechteck(BERG_X + 1, 10, 3, 5, SCHWARZ)                     # … mit dunkler Öffnung
    bild.rechteck(BERG_X, 15, 4, 1, GLEIS_VORN)


def schranke(bild, f):
    zu = (f - ZU_AB) % RUNDE                                         # Bilder seit Beginn des Senkens
    auf = (f - AUF_AB) % RUNDE                                       # … des Hebens
    stufe = max(0, 3 - auf // 4) if auf < zu else min(4, 1 + zu // 4)
    licht = (f - BLINKT_AB) % RUNDE
    if licht < (AUF_AB + 12 - BLINKT_AB) % RUNDE and (licht // 4) % 2 == 0:
        bild.setze(BERG_X, 6, ROT)                                   # Warnlicht auf dem Portal
    x1, y1 = SCHRANKE[stufe]
    n = max(abs(x1 - DREH[0]), abs(y1 - DREH[1]))
    for i in range(n + 1):                                           # rot-weißer Schlagbaum
        bild.setze(DREH[0] + (x1 - DREH[0]) * i / n, DREH[1] + (y1 - DREH[1]) * i / n,
                   ROT if SCHLAGBAUM[i] == "r" else WEISS)


def katze(bild, f):
    kopf, dx = [b for b in BLICK if b[0] <= f][-1][1:]
    farben = {"k": FELL, "w": WEISS, "a": FELL_DUNKEL if f in BLINZELT else AUGE}
    bild.figur(KATZE_X + 1, 10, RUMPF, farben)
    bild.figur(KATZE_X + 3 + dx, 6, KOPF[kopf], farben)
    liegt = f % TAKT < 4                                             # Schwanzspitze zuckt
    bild.setze(KATZE_X + 1, 14, FELL)
    bild.setze(KATZE_X, 14 if liegt else 13, FELL)
    bild.setze(KATZE_X - 1 if liegt else KATZE_X, 14 if liegt else 12, FELL)
    if TATZE_AB <= f < TATZE_AB + 4 or TATZE_AB + 7 <= f < TATZE_AB + 10:   # hebt die Pfote …
        bild.setze(KATZE_X + 8, 10, FELL)
        bild.setze(KATZE_X + 9, 9, FELL)
    elif TATZE_AB + 4 <= f < TATZE_AB + 7:                           # … und tippt auf den letzten Wagen
        bild.rechteck(KATZE_X + 8, 11, 2, 1, FELL)


def figur_bis(bild, x0, y0, zeilen, farben, x_max):
    """Wie Bild.figur, aber nur bis Spalte x_max (dahinter ist der Tunnel)."""
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != "." and x0 + dx <= x_max:
                bild.setze(x0 + dx, y0 + dy, farben[c])


def zug_vorn(bild, x0):
    """x0: linke Spalte des letzten Wagens; die Lok fährt rechts voraus."""
    for nr in range(3):
        figur_bis(bild, x0 + nr * 6, 12, WAGEN_VORN, {"c": WAGENFARBEN[2 - nr], "u": FAHRWERK, "o": RAD},
                  TUNNEL_VORN)
    lok = x0 + 18
    figur_bis(bild, lok, 10, LOK_VORN, {"r": ROT, "g": GELB, "k": SCHLOT, "l": LAMPE, "u": FAHRWERK},
              TUNNEL_VORN)
    for nr in range(3):                                              # drei Räder, das Licht läuft um
        figur_bis(bild, lok + 3 * nr, 14, ["o"], {"o": WEISS if (x0 // 2 + nr) % 3 == 0 else RAD},
                  TUNNEL_VORN)


def zug_hinten(bild, x0):
    """x0: Spalte der Lampe vorn an der Lok; die Wagen folgen rechts."""
    figur_bis(bild, x0, 9, LOK_HINTEN, {"r": dimmen(ROT, FERN), "k": dimmen(SCHLOT, FERN), "l": LAMPE},
              TUNNEL_HINTEN)
    for nr in range(3):
        figur_bis(bild, x0 + 7 + nr * 4, 10, WAGEN_HINTEN, {"c": dimmen(WAGENFARBEN[nr], FERN)},
                  TUNNEL_HINTEN)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        bild.rechteck(0, 12, B, 1, GLEIS_HINTEN)
        bild.rechteck(0, 13, B, 2, BODEN)
        bild.rechteck(0, 15, B, 1, GLEIS_VORN)
        if HINTEN_AB <= f < HINTEN_AB + 2 * (TUNNEL_HINTEN + LAENGE_HINTEN):     # hinten: klein und langsam
            zug_hinten(bild, TUNNEL_HINTEN - (f - HINTEN_AB) // 2)
        baum(bild, f)
        katze(bild, f)
        berg(bild)
        schranke(bild, f)
        if 0 < f <= TUNNEL_VORN + LAENGE_VORN:                       # vorn: eine Spalte je Bild
            zug_vorn(bild, f - LAENGE_VORN)
        liste.append(bild)
    return liste
