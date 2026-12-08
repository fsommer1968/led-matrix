"""Schinken im Rauch: Räucherkammer im Schwarzwaldhaus. Drei große Schinken hängen am Balken über
der Glut, Rauchfäden steigen zwischen ihnen auf. Die Tür geht auf, der Bauer (grüner Hut, blauer
Schurz) kommt mit der Laterne herein, hebt sie zum vordersten Schinken (der leuchtet auf), beugt
sich vor und schnuppert, stupst ihn an – der Schinken pendelt aus –, nickt zufrieden und geht
wieder hinaus; die Tür fällt zu, die Kammer liegt wieder im Glutschein – 255 Bilder, die Runde
schließt ohne Sprung (Glut im 85er-, Rauch im 15er- und 51er-Takt, alles Teiler von 255).

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum schwarzer Grund, Balken, Boden und Tür als einfarbige Flächen und
drei gleiche Schinken im gleichen Abstand: Unter den Schinken liegt die Glut gleichmäßig, sie
glimmt nur in den Lücken auf, und nur dort steigt der Rauch (jeder Strich bleibt in einer Spalte).
So sind die Spalten eines Schinkens bei allen dreien gleich und kosten nur einmal. Holz sehr
dunkel (leuchtet auf den LEDs sonst orange).
"""
import math

from basis import B, BRAUN, GRAU, HAUT, HELLBRAUN, ROT, Bild

NAME = "schinken_raeuchern"
TITEL = "Schinken im Rauch"
MODELL = "Fable xhigh"

# ── Kammer ─────────────────────────────────────────────────────────
BODEN = (36, 34, 46)                           # Steinboden, Zeile 15
BODEN_LICHT = (95, 62, 12)                     # … im Schein der offenen Tür
TUER_X, TUER_B = 55, 9                         # Tür rechts bis zum Rand, Zeilen 3 bis 14
LICHT = (130, 86, 18)                          # Licht aus dem Flur
GRIFF = (160, 100, 0)
GLUT_VON, GLUT_BIS = 1, 33                     # Glut unter den Schinken, Zeilen 13 und 14
GLUT_DUNKEL, GLUT, GLUT_HELL = (110, 8, 0), (215, 45, 0), (255, 130, 0)
GLUT_UNTEN = (165, 24, 0)
LUECKEN = [(10, 4), (21, 4), (32, 2)]          # zwischen und neben den Schinken: erste Spalte, Breite
RAUCH = [(150, 150, 168), (98, 98, 114), (58, 58, 72)]               # unten hell, oben verliert er sich
STRICHE = ((0, 4), (6, 3), (11, 4))            # Rauchstriche im 17er-Muster: Beginn, Länge
STRICHE_RECHTS = ((0, 4), (8, 4))              # rechts neben dem Bauern etwas dünner
# Rauchfäden: unten schmal (Abstand zu den Schinken), neben den schlanken Haxen oben breiter;
# erste Spalte und Breite unten, erste Spalte und Breite oben, Muster
FAEDEN = [(11, 2, 10, 4, STRICHE), (22, 2, 21, 4, STRICHE), (33, 1, 32, 3, STRICHE_RECHTS)]
WUERSTE = (41, 47)                             # zwei Wurstpaare am Balken über dem Weg des Bauern
WURST = (135, 14, 8)

# ── Schinken (Zeilen 1 bis 10): s Haken, k Knochen, f Fettrand, r Fleisch, d Schwarte, u Glutschein
SCHINKEN = ["...s...", "...k...", "..frd..", "..frd..", ".frrrd.", "frrrrrd", "frrrrrd", "frrrrrd",
            "frrrrrd", ".uuuud."]
SCHINKEN_X = (3, 14, 25)
FARBEN_SCHINKEN = {"s": GRAU, "k": (215, 200, 165), "f": (225, 175, 130), "r": (180, 14, 28),
                   "d": (92, 0, 14), "u": (205, 52, 10)}
FARBEN_BELEUCHTET = {"s": GRAU, "k": (255, 240, 200), "f": (255, 225, 170), "r": (255, 40, 40),
                     "d": (150, 8, 20), "u": (255, 90, 20)}

# ── Bauer (Blick nach links, Zeilen 5 bis 14): g Hut, a Auge, h Haut, w Bart, r Halstuch,
#    s Hemd, b Schurz, t Hose, k Stiefel
KOPF = [".ggg.", "ggggg", ".ahh.", ".whh."]
RUMPF = [".rss.", ".bbb.", ".bbb.", ".bbb."]
BEINE = [[".t.t.", ".k.k."], ["..tt.", "..kk."]]
HEMD = (225, 225, 240)
FARBEN_BAUER = {"g": (0, 125, 50), "a": (50, 25, 10), "h": HAUT, "w": (150, 150, 165), "r": ROT,
                "s": HEMD, "b": (0, 70, 225), "t": (70, 70, 92), "k": HELLBRAUN}
LATERNE = (255, 215, 70)
BAUER_OBEN = 5
X_TUER, X_SCHINKEN = 64, 34                    # von der Tür bis vor den dritten Schinken

# ── Ablauf ─────────────────────────────────────────────────────────
TUER_AUF = 14                                  # Tür öffnet sich (acht Bilder)
KOMMT, DA = 22, 82                             # geht herein, steht vor dem Schinken
HEBT, OBEN, SENKT, UNTEN = 88, 92, 126, 130    # Laterne hoch … und wieder herunter
SCHNUPPERT = (100, 118)                        # beugt den Kopf vor
STUPST = 132                                   # streckt den Arm aus
PENDELT, PENDEL_DAUER = 135, 54                # Schinken pendelt aus
NICKT = ((152, 156), (161, 165))
DREHT, GEHT, WEG = 174, 176, 236               # dreht sich um, geht hinaus
TUER_ZU = 238                                  # Tür schließt sich (acht Bilder)


def tuer_offen(f):
    """Breite der Öffnung in Spalten (0 = zu, 8 = ganz offen)."""
    if f < TUER_AUF or f >= TUER_ZU + 8:
        return 0
    if f < TUER_AUF + 8:
        return f - TUER_AUF + 1
    if f < TUER_ZU:
        return 8
    return TUER_ZU + 7 - f


def kammer(bild, f):
    bild.rechteck(0, 0, B, 1, HELLBRAUN)                             # Balken
    bild.rechteck(0, 15, B, 1, BODEN)
    offen = tuer_offen(f)
    bild.rechteck(TUER_X - 1, 2, TUER_B + 1, 1, HELLBRAUN)           # Türrahmen
    bild.rechteck(TUER_X - 1, 3, 1, 12, HELLBRAUN)
    bild.rechteck(TUER_X, 3, TUER_B, 12, BRAUN)                      # Türblatt
    if offen:
        bild.rechteck(TUER_X, 3, offen, 12, LICHT)
        bild.rechteck(TUER_X + offen, 3, TUER_B - offen, 12, HELLBRAUN)     # Tür steht offen (Kante)
        bild.rechteck(TUER_X - offen, 15, TUER_B + offen, 1, BODEN_LICHT)   # Lichtschein am Boden
    else:
        bild.setze(TUER_X + 1, 9, GRIFF)
    for x in WUERSTE:                                                # Wurstpaare hängen über der Stange
        bild.rechteck(x, 1, 3, 1, WURST)
        bild.rechteck(x, 2, 1, 3, WURST)
        bild.rechteck(x + 2, 2, 1, 3, WURST)


def glut(bild, f):
    """Glimmendes Sägemehl: ein flaches Bett, das in den Lücken zwischen den Schinken aufglimmt."""
    bild.rechteck(GLUT_VON, 13, GLUT_BIS - GLUT_VON + 1, 1, GLUT_DUNKEL)
    bild.rechteck(GLUT_VON, 14, GLUT_BIS - GLUT_VON + 1, 1, GLUT_UNTEN)
    for i, (x0, breite) in enumerate(LUECKEN):
        for k in range(0, breite, 2):                                # Blöcke von zwei Spalten
            v = (f // 5 + i * 5 + k * 4) % 17
            if v < 9:
                bild.rechteck(x0 + k, 13, 2, 1, GLUT_HELL if v < 3 else GLUT)
            if v < 3:
                bild.rechteck(x0 + k, 14, 2, 1, GLUT)


def rauch(bild, f):
    """Rauch steigt in den Lücken auf: Striche von drei bis vier Pixeln, alle drei Bilder eine Zeile
    höher, wandern dabei langsam zwischen den Spalten, werden oben breiter und verblassen."""
    for i, (x_unten, b_unten, x_oben, b_oben, striche) in enumerate(FAEDEN):
        g = f + i * 20
        for beginn, laenge in striche:
            oben = (beginn - g // 3) % 17                            # oberste Zeile des Strichs
            x0, breite = (x_oben, b_oben) if oben + laenge <= 5 else (x_unten, b_unten)
            welle = math.sin(2 * math.pi * (oben / 11 + beginn / 17 + g * 5 / 255))
            x = x0 + min(breite - 1, int((0.5 + 0.5 * welle) * breite))
            farbe = RAUCH[0 if oben >= 8 else 1 if oben >= 4 else 2]
            for y in range(max(1, oben), min(13, oben + laenge)):
                bild.setze(x, y, farbe)


def pendel(f):
    """Ausschlag des dritten Schinkens in Spalten (zuerst vom Bauern weg, dann abklingend)."""
    t = f - PENDELT
    if not 0 <= t < PENDEL_DAUER:
        return 0
    return -round(2.3 * math.exp(-t / 28) * math.sin(2 * math.pi * t / 18))


def schinken(bild, x0, farben, ausschlag=0):
    for dy, zeile in enumerate(SCHINKEN):
        schub = round(ausschlag * dy / 9)                            # hängt am Haken, unten schwingt er aus
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx + schub, 1 + dy, farben[c])


def bauer(bild, f):
    if not KOMMT <= f < WEG:
        return
    links = f < DREHT
    if f < DA:
        x0 = round(X_TUER - (f - KOMMT) * 0.5)
    elif f < GEHT:
        x0 = X_SCHINKEN
    else:
        x0 = round(X_SCHINKEN + (f - GEHT) * 0.5)
    geht = f < DA or f >= GEHT
    kopf_dx = -1 if SCHNUPPERT[0] <= f < SCHNUPPERT[1] else 0
    kopf_dy = 1 if any(a <= f < b for a, b in NICKT) else 0
    y = BAUER_OBEN
    bild.figur(x0, y + 4, RUMPF, FARBEN_BAUER, spiegeln=not links)
    bild.figur(x0, y + 8, BEINE[(f // 4) % 2 if geht else 0], FARBEN_BAUER, spiegeln=not links)
    bild.figur(x0 + kopf_dx, y + kopf_dy, KOPF, FARBEN_BAUER, spiegeln=not links)

    def vor(d):                                                      # Spalte d Schritte vor dem Bauch
        return x0 + 1 - d if links else x0 + 3 + d

    # Arm mit der Laterne: unten getragen, halb gehoben oder hoch vor dem Schinken
    if OBEN <= f < SENKT:
        arm, hand, kappe = [(0, 9), (1, 8)], (2, 7), 8
    elif HEBT <= f < OBEN or SENKT <= f < UNTEN:
        arm, hand, kappe = [(0, 10), (1, 9)], (2, 9), 10
    else:
        arm, hand, kappe = [(0, 10)], (1, 10), 11
    for d, zeile in arm:
        bild.setze(vor(d), zeile, HEMD)
    bild.setze(vor(hand[0]), hand[1], HAUT)
    for d in (hand[0], hand[0] + 1):
        bild.setze(vor(d), kappe, GRAU)
        bild.setze(vor(d), kappe + 1, LATERNE)
        bild.setze(vor(d), kappe + 2, LATERNE)
    # der andere Arm stupst den Schinken an
    t = f - STUPST
    if 0 <= t < 8:
        weit = (1, 2, 3, 3, 3, 3, 2, 1)[t]
        for d in range(weit):
            bild.setze(vor(d), 9, HEMD)
        bild.setze(vor(weit), 9, HAUT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        kammer(bild, f)
        glut(bild, f)
        rauch(bild, f)
        for i, x in enumerate(SCHINKEN_X):
            vorn = i == 2
            schinken(bild, x, FARBEN_BELEUCHTET if vorn and OBEN <= f < SENKT else FARBEN_SCHINKEN,
                     pendel(f) if vorn else 0)
        bauer(bild, f)
        liste.append(bild)
    return liste
