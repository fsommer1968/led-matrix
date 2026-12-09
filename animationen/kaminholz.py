"""Kaminholz: Weihnachtsstube bei Nacht, im Kamin glimmt nur noch die Glut, die Katze schläft auf
dem roten Teppich. Die Tür geht auf, draußen liegt blau der Schnee, Opa trägt zwei Scheite herein,
bückt sich vor dem Kamin und legt sie nach. Das Feuer lodert auf, die Stube wird warm und hell, Opa
wärmt sich die Hände – und die Katze steht auf und streckt sich lang (Pfoten vor, Hinterteil hoch).
Dann geht Opa neues Holz holen, das Feuer brennt herunter, die Katze rollt sich wieder ein.
255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbige Wand in zwei Zonen (am Kamin heller), Kamin aus wenigen
gleichen Spalten (Pfeiler drei breit, Esse so breit wie der Kamin, Girlande so breit wie der
Sims), Flammen als sechs Zungen aus je zwei gleichen Spalten, Glut und Scheite im selben Raster,
der Widerschein am Boden genau so breit wie der Kamin. Das Flackern kostet nichts (jedes Bild wird
für sich gespeichert), teuer wären nur viele verschiedene Spalten in einem Bild.
"""
import random

from basis import B, DUNKELROT, HAUT, SCHNEE, Bild

NAME = "kaminholz"
TITEL = "Opa legt Holz nach"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
WAND = [(12, 0, 30), (34, 4, 14), (56, 13, 0)]      # dunkel, Schein, heller Feuerschein (klare Stufen)
BODEN = [(45, 16, 0), (66, 25, 0), (98, 38, 0)]      # Dielen, im Schein je eine Stufe heller als die Wand
TEPPICH = DUNKELROT
STEIN = (62, 62, 76)
ESSE = (40, 40, 52)
SIMS = (125, 125, 140)
GIRLANDE = (0, 110, 30)
SCHLEIFE = (230, 0, 20)
HERD = [(46, 46, 58), (105, 36, 0), (165, 58, 0), (125, 42, 0)]   # Boden vor dem Feuer: kalt, Schein, hell, hell flackernd
TUER = (58, 22, 0)
KNAUF = (230, 160, 0)
DRAUSSEN = (0, 22, 85)
SPROSSE = (58, 22, 0)
FENSTERBANK = (120, 130, 170)                       # Schnee auf dem Sims
FLAMME_GELB = (255, 200, 0)
FLAMME_ORANGE = (255, 90, 0)
FLAMME_ROT = (200, 0, 0)
GLUT = [(255, 70, 0), (170, 20, 0)]
HOLZ = (66, 30, 5)                                   # frisches Scheit (auf den LEDs Holzbraun)
HOLZ_ENDE = (150, 105, 55)                           # helle Schnittfläche
KOHLE = (95, 6, 0)                                   # brennendes Scheit: dunkel vor den Flammen
FUNKE = (255, 230, 120)
HAAR = (205, 205, 220)
AUGE = (50, 25, 10)
JACKE = (0, 140, 40)
HOSE = (0, 50, 170)
SCHUH = (80, 80, 92)
FELL = (215, 215, 230)
KATZENAUGE = (0, 220, 60)
LID = (110, 110, 130)

OPA_FARBEN = {"w": HAAR, "b": HAAR, "h": HAUT, "a": AUGE, "j": JACKE, "p": HOSE, "s": SCHUH}
KATZEN_FARBEN = {"c": FELL, "e": FELL, "t": FELL, "a": KATZENAUGE, "l": LID}

# ── Raum ───────────────────────────────────────────────────────────
FENSTER_X, FENSTER_B = 12, 7                         # Fenster mit Kreuz: Zeilen 5–9, Schnee auf dem Sims in Zeile 10
ZONE = FENSTER_X + FENSTER_B                         # ab hier (Fensterkante) reicht der Feuerschein eine Stufe weiter
TUER_X, TUER_B, TUER_Y = 1, 7, 3                     # Tür: Spalten 1–7, Zeilen 3–14
KAMIN_X0, KAMIN_X1 = 30, 49                          # Kamin außen
OEFFNUNG_X0, OEFFNUNG_X1 = 33, 46                    # Öffnung, Zeilen 6–14
ZUNGEN = [34, 36, 38, 40, 42, 44]                    # linke Spalte je Flammenzunge (zwei Spalten breit)
TEPPICH_X = 51
PROFIL = [0.45, 0.8, 1.0, 0.85, 0.95, 0.5]           # Höhe je Zunge: in der Mitte am höchsten
_z = random.Random(11)
FLACKERN = [[_z.choice((-1, 0, 0, 1)) for _ in range(85)] for _ in ZUNGEN]   # 85 × 3 Bilder = eine Runde

# ── Ablauf ─────────────────────────────────────────────────────────
TUER_AUF, TUER_ZU = 4, 32                            # Tür für den Hinweg
OPA_KOMMT, TEMPO = 8, 0.5
OPA_X0, OPA_X1 = -4, 24                              # linke Spalte der Figur: hinter der Tür, vor dem Kamin
OPA_DA = OPA_KOMMT + int((OPA_X1 - OPA_X0) / TEMPO)  # 64
BUECKEN, AUFRICHTEN = 72, 106
REICHT = [78, 94]                                    # Arm mit Scheit ausgestreckt (4 Bilder), dann fliegt es (2)
LANDET = [84, 100]
WAERMEN_BIS, OPA_GEHT = 142, 148
OPA_WEG = OPA_GEHT + int((OPA_X1 - OPA_X0 + 1) / TEMPO)   # 206
TUER_AUF2, TUER_ZU2 = 172, 204                       # Tür für den Rückweg
# Scheite im Feuer: liegt ab, zerfällt bei, linke Spalte, Zeile (sechs Spalten lang, im Zungenraster)
SCHEITE = [(LANDET[0], 234, 36, 13), (LANDET[1], 222, 38, 12)]
KATZE_WACH, KATZE_AUF, KATZE_STRECKT, KATZE_FERTIG, KATZE_LIEGT, KATZE_SCHLAEFT = 60, 114, 124, 154, 164, 214

# ── Figuren ────────────────────────────────────────────────────────
# Opa (Blick nach rechts), zehn Zeilen: w Haar, h Haut, a Auge, b Bart, j Jacke, p Hose, s Schuh
OPA_KOPF = [".www", "wwhh", "wwah", ".bbb"]
OPA_GEHT_A = OPA_KOPF + [".jjj", ".jjj", ".jjj", ".ppp", ".p.p", ".s.s"]
OPA_GEHT_B = OPA_KOPF + [".jjj", ".jjj", ".jjj", ".ppp", ".pp.", ".ss."]
OPA_ARM_A = OPA_KOPF + [".jjj", ".jjj", ".jjh", ".ppp", ".p.p", ".s.s"]      # Hand schwingt vor …
OPA_ARM_B = OPA_KOPF + [".jjj", ".jjj", ".hjj", ".ppp", ".pp.", ".ss."]      # … und zurück
OPA_WAERMT_A = OPA_KOPF + [".jjjjh", ".jjj..", ".jjj..", ".ppp..", ".p.p..", ".s.s.."]
OPA_WAERMT_B = OPA_KOPF + [".jjj..", ".jjjjh", ".jjj..", ".ppp..", ".p.p..", ".s.s.."]
OPA_BUECKT = ["", "", "...www", "..wwhh", "..wwah", ".jjbbb", ".jjjj.", ".ppp..", ".p.p..", ".s.s.."]
OPA_Y = 5                                            # Kopf in Zeile 5, Schuhe in Zeile 14

# Katze (Blick nach links zum Feuer), unterste Zeile ist Zeile 14: c Fell, e Ohr, t Schwanz, a Auge, l Lid
KATZE_SCHLAF = ["e.e.ccccc.", "clcccccccc", "cccccccccc"]
KATZE_ATMET = ["....cccc.."] + KATZE_SCHLAF
KATZE_LIEGEND = ["e.e.......", "ccc.......", "cac.cccc..", "ccccccccc.", "cccccccccc"]
KATZE_STEHT = ["e.e......t", "ccc......t", "cac......t", "ccccccccct", ".cccccccc.", ".c.c..c.c."]
# gestreckt: Pfoten weit vor, Kopf tief, Rücken steigt zum Hinterteil an, Schwanz hoch
KATZE_STRECKEN = ["............t", ".........cccc", ".......cccccc", ".e.e.cccc..cc", ".cccccc....cc", ".cac.......cc",
                  "cccccc....ccc"]
KATZE_STRECKEN_2 = ["...........t."] + KATZE_STRECKEN[1:]
KATZE_X = 53                                         # gestreckt reicht sie zwei Spalten weiter vor


def staerke(f):
    """Feuer: 0,25 = Glut mit Flämmchen, 1,0 = lodert."""
    if f < LANDET[0]:
        return 0.25
    if f < LANDET[1]:
        return 0.4
    if f < 124:
        return 0.4 + 0.6 * (f - LANDET[1]) / (124 - LANDET[1])
    if f < 186:
        return 1.0
    if f < 246:
        return 1.0 - 0.75 * (f - 186) / 60
    return 0.25


def stufe(s):
    return 0 if s < 0.45 else 1 if s < 0.75 else 2


def tuer_offen(f):
    """0 = zu, 1 = halb, 2 = offen."""
    for auf, zu in ((TUER_AUF, TUER_ZU), (TUER_AUF2, TUER_ZU2)):
        if auf <= f < zu + 6:
            return 1 if f < auf + 3 or f >= zu + 3 else 2 if f < zu else 1
    return 0


def raum(bild, f, s):
    st = stufe(s)
    bild.rechteck(0, 0, ZONE, 15, WAND[max(0, st - 1)])              # bei der Tür bleibt es dunkler
    bild.rechteck(ZONE, 0, B - ZONE, 15, WAND[st])
    bild.rechteck(0, 15, ZONE, 1, BODEN[max(0, st - 1)])
    bild.rechteck(ZONE, 15, B - ZONE, 1, BODEN[st])
    bild.rechteck(TEPPICH_X, 15, B - TEPPICH_X, 1, TEPPICH)
    bild.rechteck(FENSTER_X, 5, FENSTER_B, 5, DRAUSSEN)             # Fenster in die Schneenacht
    bild.rechteck(FENSTER_X, 7, FENSTER_B, 1, SPROSSE)
    bild.rechteck(FENSTER_X + FENSTER_B // 2, 5, 1, 5, SPROSSE)
    bild.rechteck(FENSTER_X, 10, FENSTER_B, 1, FENSTERBANK)
    # Tür: zu = Holz mit Knauf, offen = Blick in die Schneenacht, das Türblatt schmal am Rand
    offen = tuer_offen(f)
    blatt = (TUER_B, 3, 1)[offen]
    bild.rechteck(TUER_X, TUER_Y, TUER_B, 12, DRAUSSEN)
    bild.rechteck(TUER_X, 13, TUER_B, 2, SCHNEE)
    bild.rechteck(TUER_X, TUER_Y, blatt, 12, TUER)
    if not offen:
        bild.setze(TUER_X + TUER_B - 2, 9, KNAUF)


def kamin(bild, f, s):
    st = stufe(s)
    bild.rechteck(KAMIN_X0, 0, KAMIN_X1 - KAMIN_X0 + 1, 4, ESSE)    # Esse so breit wie der Kamin: keine eigenen Spalten
    bild.rechteck(KAMIN_X0, 5, KAMIN_X1 - KAMIN_X0 + 1, 10, STEIN)
    bild.rechteck(KAMIN_X0 - 1, 4, KAMIN_X1 - KAMIN_X0 + 3, 1, SIMS)
    bild.rechteck(KAMIN_X0 - 1, 3, KAMIN_X1 - KAMIN_X0 + 3, 1, GIRLANDE)
    for x in (KAMIN_X0 - 1, KAMIN_X1 + 1):                           # rote Schleifen an den Enden der Girlande
        bild.setze(x, 3, SCHLEIFE)
        bild.setze(x, 5, SCHLEIFE)
    bild.rechteck(OEFFNUNG_X0, 6, OEFFNUNG_X1 - OEFFNUNG_X0 + 1, 9, (0, 0, 0))
    hell = st if st < 2 else 2 + (FLACKERN[0][(f // 3) % 85] > 0)    # Widerschein am Boden, flackert nur ganz hell
    bild.rechteck(KAMIN_X0, 15, KAMIN_X1 - KAMIN_X0 + 1, 1, HERD[hell])
    for i, x in enumerate(ZUNGEN):
        h = round(PROFIL[i] * s * 7 + FLACKERN[i][((f + 2 * i) // 3) % 85])
        h = max(0, min(7, h))
        for k in range(h):
            if k == h - 1 and h >= 2:
                farbe = FLAMME_ROT
            elif k >= h * 0.4 or s < 0.45:
                farbe = FLAMME_ORANGE
            else:
                farbe = FLAMME_GELB
            bild.rechteck(x, 13 - k, 2, 1, farbe)
        bild.rechteck(x, 14, 2, 1, GLUT[(f // 8 + i) % 2])
    for liegt, zerfaellt, x, y in SCHEITE:
        if liegt <= f < zerfaellt:
            bild.rechteck(x, y, 6, 1, HOLZ if f < liegt + 14 else KOHLE)
    for landet in LANDET:                                            # Funken stieben, wenn ein Scheit landet
        t = f - landet
        if 0 <= t < 5:
            bild.setze(37 + t // 2, 11 - t, FUNKE)
            bild.setze(42 - t // 2, 12 - t, FUNKE)


def scheit(bild, x, y):
    bild.rechteck(x, y, 4, 1, HOLZ)
    bild.setze(x + 4, y, HOLZ_ENDE)


def figur_ab(bild, x0, y0, zeilen, farben, spiegeln=False, ab=0):
    """Wie Bild.figur, zeichnet aber nur Spalten ab `ab` (Opa kommt hinter dem Türrahmen hervor)."""
    breite = max(len(z) for z in zeilen)
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            x = x0 + (breite - 1 - dx if spiegeln else dx)
            if c != "." and x >= ab:
                bild.setze(x, y0 + dy, farben[c])


def opa(bild, f):
    if f < OPA_KOMMT:                                                # noch draußen beim Holz
        return
    if f < OPA_DA:                                      # trägt zwei Scheite herein
        x = OPA_X0 + int((f - OPA_KOMMT) * TEMPO)
        figur_ab(bild, x, OPA_Y, (OPA_GEHT_A, OPA_GEHT_B)[(f // 4) % 2], OPA_FARBEN, ab=TUER_X)
        for y in (10, 11):
            for dx in range(5):
                if x + 2 + dx >= TUER_X:
                    bild.setze(x + 2 + dx, y, HOLZ_ENDE if dx == 4 else HOLZ)
    elif f < BUECKEN:                                                # steht vor dem Kamin
        x = OPA_X1
        bild.figur(x, OPA_Y, OPA_GEHT_A, OPA_FARBEN)
        scheit(bild, x + 2, 10)
        scheit(bild, x + 2, 11)
    elif f < AUFRICHTEN:                                             # bückt sich und legt nach
        x = OPA_X1
        bild.figur(x, OPA_Y, OPA_BUECKT, OPA_FARBEN)
        im_arm = 2 - sum(f >= r for r in REICHT)                     # Scheite, die er noch hält
        reicht = any(r <= f < r + 9 for r in REICHT)                 # Arm vorgestreckt (auch kurz danach)
        if reicht:
            bild.setze(x + 5, 11, JACKE)
            bild.setze(x + 6, 11, HAUT)
        for n, r in enumerate(REICHT):
            if r <= f < r + 4:                                       # Scheit in der Hand über der Glut
                scheit(bild, x + 7, 11)
            elif r + 4 <= f < LANDET[n]:                             # es fällt ins Feuer
                scheit(bild, SCHEITE[n][2] - 2, SCHEITE[n][3] - 1)
        if im_arm == 2:
            scheit(bild, x + 4, 11)
            scheit(bild, x + 4, 12)
        elif im_arm == 1:
            scheit(bild, x + 4, 12 if reicht else 11)
    elif f < WAERMEN_BIS:                                            # wärmt sich die Hände
        bild.figur(OPA_X1, OPA_Y, (OPA_WAERMT_A, OPA_WAERMT_B)[((f - AUFRICHTEN) // 7) % 2], OPA_FARBEN)
    elif f < OPA_GEHT:                                               # dreht sich um
        bild.figur(OPA_X1, OPA_Y, OPA_GEHT_A, OPA_FARBEN, spiegeln=f >= WAERMEN_BIS + 3)
    elif f < OPA_WEG:                                                # geht neues Holz holen
        x = OPA_X1 - int((f - OPA_GEHT) * TEMPO)
        figur_ab(bild, x, OPA_Y, (OPA_ARM_A, OPA_ARM_B)[(f // 4) % 2], OPA_FARBEN, spiegeln=True, ab=TUER_X)


def katze(bild, f):
    if KATZE_WACH <= f < KATZE_AUF or KATZE_LIEGT <= f < KATZE_SCHLAEFT:
        zeilen, x = KATZE_LIEGEND, KATZE_X
    elif KATZE_AUF <= f < KATZE_STRECKT or KATZE_FERTIG <= f < KATZE_LIEGT:
        zeilen, x = KATZE_STEHT, KATZE_X
    elif KATZE_STRECKT <= f < KATZE_FERTIG:
        zeilen, x = (KATZE_STRECKEN, KATZE_STRECKEN_2)[((f - KATZE_STRECKT) // 8) % 2], KATZE_X - 2
    else:                                                            # schläft und atmet ruhig
        zeilen, x = (KATZE_SCHLAF, KATZE_ATMET)[((f + 42) // 14) % 2], KATZE_X
    bild.figur(x, 15 - len(zeilen), zeilen, KATZEN_FARBEN)


def bilder():
    liste = []
    for f in range(255):
        s = staerke(f)
        bild = Bild()
        raum(bild, f, s)
        kamin(bild, f, s)
        katze(bild, f)
        opa(bild, f)
        liste.append(bild)
    return liste
