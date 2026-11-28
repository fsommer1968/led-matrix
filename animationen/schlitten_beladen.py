"""Schlitten beladen: Beim Weihnachtsmann steht der leere rote Schlitten im Schnee. Zwei Wichtel
schleppen abwechselnd von links und rechts Geschenke herbei und werfen sie in hohem Bogen hinauf –
der Stapel wächst zu einem kopflastigen Turm und schwankt bei jedem Treffer mehr. Beim letzten
Päckchen neigt er sich bedrohlich hin und her; der Wichtel daneben streckt erst die Arme aus und
duckt sich dann weg. Die Plane fliegt als Rolle hinauf, rollt sich über den Turm ab, zwei goldene
Gurte – fertig, beide jubeln. Der Schlitten saust los, dabei rutscht das oberste Päckchen unter
der Plane nach hinten (die Beule wandert), fliegt hinten heraus und landet dem winkenden Wichtel
auf dem Kopf; der sieht Sterne, schaut sich um und rennt mit dem Päckchen hinterher. Der andere
schiebt schon den nächsten leeren Schlitten herein. Die Runde geht ohne Sprung in sich über –
255 Bilder.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum schwarzer Himmel mit nur drei Sternen, eine Zeile Schnee, ein
Schlitten aus gleichen Spalten, Päckchen nur mit senkrechtem Band (gleiche Nachbarspalten), die
Plane einfarbig mit heller Oberkante, der Nordpol-Pfahl aus zwei gleichen Spalten (Sterne und
Pfahl kosten zusammen rund 10 KB). Kein Braun: Schlitten rot mit goldener Kufe, Gesichter blass.
"""
import math

from basis import B, GELB, GRUEN, HAUT, ROT, WEISS, Bild, dimmen

NAME = "schlitten_beladen"
TITEL = "Wichtel beladen den Schlitten"

HIMMEL = (0, 0, 0)
SCHNEE = (120, 130, 175)
KORB = (200, 0, 10)                            # Schlittenkasten
KORB_DUNKEL = (110, 0, 10)
KUFE = (255, 170, 0)
PLANE = (40, 60, 125)                          # große Fläche, gedämpft
PLANE_HELL = (95, 125, 215)
GURT = (255, 190, 0)
PFAHL_ROT = (190, 0, 10)
PFAHL_WEISS = (170, 175, 195)
AUGE = (50, 25, 10)
STIEFEL = (150, 0, 20)

STERN = (255, 240, 200)
STERNE = [(3, 1, 0, 51), (27, 0, 11, 85), (56, 2, 23, 51)]           # x, y, Phase, Periode (teilen 255)
PFAHL_X = 60                                   # Nordpol-Pfahl, rot-weiß geringelt mit goldener Kugel

RUNDE = 255
SX = 19                                        # linke Kante des Schlittens in Ruhe
# Schlitten (Blick nach rechts), 27 breit, Zeilen 8 bis 14: r Kasten, d dunkel, k Kufe und Knauf
SCHLITTEN = ["k..........................",
             "r..........................",
             "rr.....................r...",
             "rr....................rr..k",
             "rrrrrrrrrrrrrrrrrrrrrrrr..k",
             "dddddddddddddddddddddddd.k.",
             "kkkkkkkkkkkkkkkkkkkkkkkkk.."]
SCHLITTEN_FARBEN = {"r": KORB, "d": KORB_DUNKEL, "k": KUFE}
LADE_Y = 11                                    # unterste Zeile der Ladung

# Päckchen: Lage (0 unten), Spalte im Schlitten, Breite, Papier, Band – in der Reihenfolge der Würfe
PAECKCHEN = [(0, 13, 8, (0, 170, 30), ROT),
             (0, 4, 8, (0, 80, 255), WEISS),
             (1, 13, 5, (255, 90, 0), (0, 60, 255)),
             (1, 6, 6, (0, 200, 255), ROT),
             (2, 13, 6, (170, 0, 255), GELB),
             (2, 5, 7, GELB, ROT),
             (3, 10, 4, (255, 0, 160), WEISS)]
WURF = [6, 23, 40, 57, 74, 91, 108]            # Bild des Abwurfs; gerade Nummern wirft der rechte Wichtel
FLUG = 8                                       # so lange fliegt ein Päckchen
WEG = 15                                       # so lange läuft ein Wichtel herein oder hinaus
T_PLANE = 140                                  # die Plane fliegt
T_ROLLT = T_PLANE + FLUG                       # … und rollt sich ab, je Bild eine Zeile
T_GURT = (161, 166)                            # erst der linke, dann der rechte Gurt
T_JUBEL, T_JUBEL_ENDE = 171, 187
T_LOS = 188                                    # der Schlitten fährt ab
T_RUTSCHT = T_LOS + 10                         # das oberste Päckchen rutscht unter der Plane nach hinten
BEULE = [8, 7, 6, 5, 4, 2]                     # … linke Spalte der Beule, Bild für Bild
T_FAELLT = T_RUTSCHT + len(BEULE)              # … und fliegt hinten heraus
FALL = [(42, 1), (44, 1), (46, 2), (47, 3), (48, 4)]   # … im Bogen (x, y) auf den Kopf des rechten Wichtels
T_KOPF = T_FAELLT + len(FALL)                  # … da landet es
T_RENNT = T_KOPF + 9                           # er rennt dem Schlitten hinterher
T_NEU, T_DA = 207, 237                         # der neue Schlitten wird hereingeschoben

# Wichtel (Blick nach rechts), 5 breit: w Bommel/Bart, r Mütze, h Gesicht, a Auge, g Gewand, b Stiefel
STEHT = ["w....", ".rr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."]
GEHT = [".....", "wrr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", "..b.."]
TRAEGT = [".....", "grr.g", "grrrg", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."]
TRAEGT_GEHT = [".....", "grr.g", "grrrg", ".hah.", ".gww.", ".ggg.", ".ggg.", "..b.."]
ARME = ["w....", "grr.g", "grrrg", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."]
DUCKT = [".....", "w....", "grrg.", "grrrg", ".hah.", ".gww.", ".ggg.", ".b.b."]
SCHIEBT = ["w.....", ".rr...", ".rrr..", ".hah..", ".gwwgg", ".ggg..", ".ggg..", ".b.b.."]
SCHIEBT_GEHT = ["......", "wrr...", ".rrr..", ".hah..", ".gwwgg", ".ggg..", ".ggg..", "..b..."]
LINKS_X, RECHTS_X = 9, 49                      # hier stehen die beiden Wichtel beim Werfen
FARBEN_LINKS = {"w": WEISS, "r": ROT, "h": HAUT, "a": AUGE, "g": GRUEN, "b": STIEFEL}
FARBEN_RECHTS = {"w": WEISS, "r": GELB, "h": HAUT, "a": AUGE, "g": (0, 90, 255), "b": STIEFEL}
VERLOREN = PAECKCHEN[6][2:]                    # das oberste Päckchen geht bei der Abfahrt verloren
STERNCHEN = [(-3, 5), (7, 6), (-2, 8), (6, 4)]                       # er sieht Sterne (neben dem Kopf)

# Schwanken: Bild ab der Landung → Ausschlag der Turmspitze in Pixeln
SCHWANKEN = {2: [-1, -1, 0], 3: [1, 1, 0], 4: [-1, -1, -1, 0, 0, 1, 1, 0],
             5: [1, 1, 1, 0, 0, -1, -1, -1, 0, 0, 1, 0],
             6: [-1, -1, -2, -2, -3, -3, -3, -3, -2, -1, 0, 1, 2, 2, 3, 3, 3, 2, 1, 0, -1, -1, -2, -2,
                 -1, 0, 0, 1, 1, 0]}
GURT_SPALTEN = (8, 16)
PLANE_UNTEN = LADE_Y - 1                       # die unterste Zeile der Päckchen schaut unter der Plane heraus


def _oben(paeckchen):
    """Oberste Zeile der Plane je Spalte des Schlittens: sie liegt einen Pixel breiter über jeder Lage."""
    oben = {}
    for lage, spalte, breite, _, _ in paeckchen:
        for c in range(spalte - 1, spalte + breite + 1):
            oben[c] = min(oben.get(c, 99), LADE_Y - 2 - 3 * lage)
    return oben


OBEN_MIT, OBEN_OHNE = _oben(PAECKCHEN), _oben(PAECKCHEN[:6])


def ausschlag(f):
    for nr, folge in SCHWANKEN.items():
        k = f - (WURF[nr] + FLUG)
        if 0 <= k < len(folge):
            return folge[k]
    return 0


def paeckchen(bild, x, y, breite, papier, band):
    bild.rechteck(x, y, breite, 3, papier)
    bild.rechteck(x + (breite - 1) // 2, y, 2 - breite % 2, 3, band)


def kulisse(bild, f):
    """Schnee, drei Sterne und der geringelte Pfahl am Nordpol."""
    bild.rechteck(0, 15, B, 1, SCHNEE)
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(PFAHL_X, 4, 2, 2, KUFE)
    for y in range(6, 15):
        bild.rechteck(PFAHL_X, y, 2, 1, PFAHL_ROT if (y // 2) % 2 else PFAHL_WEISS)


def schlitten(bild, x0):
    bild.figur(x0, 8, SCHLITTEN, SCHLITTEN_FARBEN)


def ladung(bild, f, x0):
    """Die gelandeten Päckchen; die oberen Lagen schwanken mit."""
    liegt = [p for nr, p in enumerate(PAECKCHEN)
             if f >= WURF[nr] + FLUG and not (nr == 6 and f >= T_RUTSCHT)]   # das oberste rutscht später weg
    if not liegt:
        return
    hoch = max(1, max(p[0] for p in liegt))
    s = ausschlag(f)
    for lage, spalte, breite, papier, band in liegt:
        v = s * lage / hoch
        v = int(math.copysign(math.ceil(abs(v) - 0.5), v)) if v else 0     # halbe Pixel bleiben stehen
        paeckchen(bild, x0 + spalte + v, LADE_Y - 2 - 3 * lage, breite, papier, band)


def plane(bild, f, x0):
    """Die Plane rollt sich von der Spitze her ab; danach zwei Gurte. Bei der Abfahrt wandert die
    Beule des obersten Päckchens nach hinten hinunter."""
    tief = min(PLANE_UNTEN, f - T_ROLLT + 1)
    oben = OBEN_MIT
    if f >= T_RUTSCHT:
        oben = dict(OBEN_OHNE)
        if f < T_FAELLT:
            links_ab = BEULE[f - T_RUTSCHT]
            for c in range(links_ab, links_ab + 6):
                if c in oben:
                    oben[c] = 0
    for spalte, erste in oben.items():
        for y in range(erste, tief + 1):
            hell = y == erste or (y == tief and tief < PLANE_UNTEN)
            bild.setze(x0 + spalte, y, PLANE_HELL if hell else PLANE)
    for n, spalte in enumerate(GURT_SPALTEN):                        # Gurt fällt von oben über die Plane
        lang = min(PLANE_UNTEN + 1 - oben[spalte], (f - T_GURT[n] + 1) * 3)
        if lang > 0:
            bild.rechteck(x0 + spalte, oben[spalte], 1, lang, GURT)


def flug(f, start, x_von, x_nach, y_nach, hub=4):
    """Lage eines geworfenen Päckchens (oder None): Bogen vom Wichtel auf den Stapel."""
    k = f - start
    if not 0 <= k < FLUG:
        return None
    a = (k + 1) / (FLUG + 1)
    return (round(x_von + (x_nach - x_von) * a),
            round(5 + (y_nach - 5) * a - hub * 4 * a * (1 - a)))


def abfahrt(f):
    """So weit ist der beladene Schlitten schon gefahren."""
    t = f - T_LOS
    return 0 if t < 0 else round(0.09 * t * t)


def neuer_x(f):
    return min(SX, SX - math.ceil(1.5 * (T_DA - f)))


def wichtel(bild, x, zeilen, farben, nach_rechts, y=7):
    bild.figur(round(x), y, zeilen, farben, spiegeln=not nach_rechts)


def last_x(x, nr, rechts):
    """Linke Spalte der Last über dem Kopf eines Wichtels bei x (mittig, der Blickrichtung nach)."""
    breite = PAECKCHEN[nr][2] if nr < len(PAECKCHEN) else 6
    return x + (5 - breite) // 2 + (0 if rechts else 1)


def last(bild, x, nr, rechts):
    """Was der Wichtel bei x über dem Kopf trägt: Päckchen nr oder (nr 7) die zusammengerollte Plane."""
    if nr == len(PAECKCHEN):
        bild.rechteck(x - (1 if rechts else 0), 6, 6, 2, PLANE_HELL)
    else:
        _, _, breite, papier, band = PAECKCHEN[nr]
        paeckchen(bild, last_x(x, nr, rechts), 5, breite, papier, band)


def werfer(bild, f, rechts):
    """Ein Wichtel im Takt der Würfe: herein mit Päckchen, werfen, zusehen, hinaus. Der rechte
    wirft die geraden Nummern, der linke die ungeraden und zum Schluss die Plane (Nummer 7).
    Nach dem letzten Wurf bleibt er stehen."""
    farben = FARBEN_RECHTS if rechts else FARBEN_LINKS
    steht, aussen = (RECHTS_X, B) if rechts else (LINKS_X, -5)
    for nr, t in enumerate(WURF + [T_PLANE]):
        if (nr % 2 == 0) != rechts:
            continue
        k = (f - (t - WEG)) % RUNDE
        bleibt = nr >= len(WURF) - 1
        if k < WEG:                                                  # herein, Last über dem Kopf
            x = round(aussen + (steht - aussen) * (k + 1) / WEG)
            wichtel(bild, x, TRAEGT_GEHT if (k // 2) % 2 else TRAEGT, farben, not rechts)
            last(bild, x, nr, rechts)
        elif k < WEG + 2:                                            # Wurf: Arme oben
            wichtel(bild, steht, ARME, farben, not rechts)
        elif k < WEG + 4 or (bleibt and k < 100):                    # schaut zu
            zieht = 2 <= f - T_GURT[rechts] < 5                      # zurrt den Gurt fest
            if T_ROLLT + 2 <= f < T_ROLLT + 10:                      # zupft die Plane herunter, im Wechsel
                zieht = (f // 2) % 2 == rechts
            wichtel(bild, steht, ARME if zieht else STEHT, farben, not rechts)
        elif k < 2 * WEG + 4:                                        # hinaus
            j = k - WEG - 4
            x = round(steht + (aussen - steht) * (j + 1) / WEG)
            wichtel(bild, x, GEHT if (j // 2) % 2 else STEHT, farben, rechts)
        else:
            continue
        return


def links(bild, f):
    """Der linke Wichtel: wirft, bringt die Plane, jubelt, geht und schiebt den neuen Schlitten herein."""
    farben = FARBEN_LINKS
    if T_JUBEL <= f < T_JUBEL_ENDE:
        hopp = (0, 1, 2, 1)[(f - T_JUBEL) % 4] if (f - T_JUBEL) % 8 < 4 else 0
        wichtel(bild, LINKS_X, ARME, farben, True, 7 - hopp)
    elif T_JUBEL_ENDE <= f < T_LOS + 14:                             # geht nach links hinaus
        j = f - T_LOS
        wichtel(bild, LINKS_X - max(0, j + 1), GEHT if j >= 0 and (j // 2) % 2 else STEHT, farben, j < 0)
    elif T_LOS + 14 <= f < T_NEU:
        pass
    elif T_NEU <= f < T_DA + 3:                                      # schiebt den neuen Schlitten
        geht = (f // 2) % 2 and f < T_DA
        wichtel(bild, neuer_x(f) - 6, SCHIEBT_GEHT if geht else SCHIEBT, farben, True)
    elif f >= T_DA + 3 or f < 3:                                     # … und holt das nächste Päckchen
        j = (f - (T_DA + 3)) % RUNDE
        wichtel(bild, SX - 6 - j - 1, GEHT if (j // 2) % 2 else STEHT, farben, False)
    else:
        werfer(bild, f, False)


def rechts(bild, f):
    """Der rechte Wichtel: wirft, weicht dem schwankenden Turm aus, jubelt, winkt dem Schlitten nach,
    bekommt das verlorene Päckchen auf den Kopf und rennt damit hinterher."""
    farben = FARBEN_RECHTS
    s = ausschlag(f)
    if WURF[6] + FLUG <= f < T_PLANE + 8 and s:                      # der Turm schwankt
        if s > 0:                                                    # … auf ihn zu: weg und ducken
            wichtel(bild, RECHTS_X + s, DUCKT if s > 1 else ARME, farben, False)
        else:                                                        # … von ihm weg: Arme ausstrecken
            wichtel(bild, RECHTS_X - 1, ARME, farben, False)
    elif T_JUBEL <= f < T_JUBEL_ENDE:
        hopp = (0, 1, 2, 1)[(f - T_JUBEL + 2) % 4] if (f - T_JUBEL + 2) % 8 < 4 else 0
        wichtel(bild, RECHTS_X, ARME, farben, False, 7 - hopp)
    elif T_JUBEL_ENDE <= f < T_KOPF:                                 # sieht dem Schlitten nach und winkt
        winkt = f >= T_RUTSCHT and (f // 2) % 2
        wichtel(bild, RECHTS_X, ARME if winkt else STEHT, farben, f >= T_RUTSCHT)
        if f >= T_FAELLT:
            paeckchen(bild, *FALL[f - T_FAELLT], *VERLOREN)
    elif T_KOPF <= f < T_RENNT:                                      # plumps – auf den Kopf
        k = f - T_KOPF
        geduckt = k < 3
        wichtel(bild, RECHTS_X, DUCKT if geduckt else TRAEGT, farben, k < 5 or k >= 7)
        paeckchen(bild, RECHTS_X + 1, 6 if geduckt else 5, *VERLOREN)
        if k < 6:                                                    # Sternchen
            for n, (dx, y) in enumerate(STERNCHEN):
                if (k + n) % 2 == 0:
                    bild.setze(RECHTS_X + dx, y, GELB if n % 2 else WEISS)
    elif T_RENNT <= f < T_RENNT + 11:                                # rennt dem Schlitten hinterher
        j = f - T_RENNT
        x = RECHTS_X + round((j + 1) * 1.5)
        wichtel(bild, x, TRAEGT_GEHT if (j // 2) % 2 else TRAEGT, farben, True)
        paeckchen(bild, x + 1, 5, *VERLOREN)
    elif T_RENNT + 11 <= f < WURF[0] - WEG + RUNDE:
        pass
    else:
        werfer(bild, f, True)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        kulisse(bild, f)
        x0 = SX + abfahrt(f)                                         # der Schlitten, der beladen wird
        if x0 < B:
            schlitten(bild, x0)
            ladung(bild, f, x0)
            if f >= T_ROLLT:
                plane(bild, f, x0)
        if f >= T_NEU:                                               # der nächste, leere
            schlitten(bild, neuer_x(f))
        for nr, (lage, spalte, breite, papier, band) in enumerate(PAECKCHEN):   # fliegende Päckchen
            wirft_rechts = nr % 2 == 0
            p = flug(f, WURF[nr], last_x(RECHTS_X if wirft_rechts else LINKS_X, nr, wirft_rechts),
                     SX + spalte, LADE_Y - 2 - 3 * lage)
            if p:
                paeckchen(bild, p[0], p[1], breite, papier, band)
        p = flug(f, T_PLANE, LINKS_X, SX + 9, -1)                    # die Plane fliegt als Rolle
        if p:
            bild.rechteck(p[0], p[1] + 1, 6, 2, PLANE_HELL)
        links(bild, f)
        rechts(bild, f)
        liste.append(bild)
    return liste
