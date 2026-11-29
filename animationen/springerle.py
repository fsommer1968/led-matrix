"""Springerle, die badischen Bildplätzchen. Zuerst von oben auf den Backtisch gesehen: Ein
Nudelholz rollt den weißen Anisteig zu einer Platte aus, ein sehr dunkles Holzmodel senkt sich darauf,
zwei Hände drücken es fest und heben es ab – in drei Feldern stehen Stern, Herz und Reiter als helle
Linien im Teig. Das Teigrädchen fährt den Rand ab und trennt die drei viereckigen Plätzchen.
Dann die Küche von der Seite: Die Springerle liegen auf dem Blech, im Fenster zieht der Mond vorbei,
über Nacht trocknet ihre Oberfläche weiß. Am Morgen wird der Himmel hell, der Ofen heizt vor, der
Topflappen schiebt das Blech hinein; in der Hitze heben sich die Plätzchen und bekommen gelbliche
„Füßchen“, die Oberseite bleibt weiß. Die Runde blendet aus und wieder ein, ohne Sprung – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarzer Tisch und schwarze Wand, Teig, Model, Blech und
Ofen als glatte Flächen, Bildmotive aus wenigen Linien, kleiner Mond. Holz sehr dunkel (Braun
leuchtet auf den LEDs sonst orange), der Teig gedämpft elfenbein, das Relief hell. Kein Text.
"""
import math

from basis import HAUT, HELLBRAUN, Bild, dimmen, mischen

NAME = "springerle"
TITEL = "Springerle aus dem Model"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
TEIG = (150, 142, 112)                         # große Fläche: gedämpft elfenbein
RELIEF = (255, 250, 225)                       # helle Bildlinien
RILLE = (60, 56, 42)                           # Rand des Bildfelds (Schatten)
HOLZ = HELLBRAUN                               # Model und Nudelholz: sehr dunkel
HOLZKANTE = (62, 25, 0)                        # Kante, eine Spur heller
AERMEL = (170, 180, 215)
STAHL = (205, 205, 225)
# Seitenansicht
OBERSEITE = [(170, 165, 140), (230, 228, 210), (255, 255, 245)]   # nass → getrocknet weiß
SEITE = (130, 124, 98)
FUSS = (235, 190, 60)                          # gelbliche Füßchen
BLECH = (110, 115, 145)
ARBEIT = (100, 100, 120)                       # Arbeitsplatte, Kante
ARBEIT_UNTEN = (30, 30, 40)
OFEN = (70, 70, 88)
GRIFF = (170, 170, 190)
STAB_KALT = (50, 8, 0)
STAB = [(200, 45, 0), (255, 100, 0)]           # Heizstab glüht
GLUT = (45, 8, 0)                              # Ofeninneres in der Hitze
RAHMEN = (130, 140, 180)                       # Fensterrahmen
HIMMEL = [(0, 0, 34), (70, 30, 90), (40, 80, 160), (110, 160, 230)]   # Nacht, Morgenrot, Morgen
MOND = (240, 230, 170)
SONNE = (255, 200, 40)
STERN = (255, 240, 200)
LAPPEN = (220, 0, 30)                          # Topflappen

# ── Draufsicht: drei Bildfelder 9 × 9, Platte mit einem Pixel Rand ──
FELD_X = [18, 28, 38]
FELD_Y = 3
PLATTE = (17, 2, 47, 12)                       # x0, y0, x1, y1
MITTE_X = 32

STERNBILD = ["x..x..x",
             ".x.x.x.",
             "..xxx..",
             "xxx.xxx",
             "..xxx..",
             ".x.x.x.",
             "x..x..x"]
HERZ = [".xx.xx.",
        "x..x..x",
        "x.....x",
        "x.....x",
        ".x...x.",
        "..x.x..",
        "...x..."]
REITER = ["..x....",
          ".xxx..x",
          "..x..xx",
          "xxxxxx.",
          "x.xxxx.",
          "..x..x.",
          ".x....x"]
MOTIVE = [STERNBILD, HERZ, REITER]

# ── Seitenansicht ──
S_X = [2, 11, 20]                              # linke Kante der Plätzchen auf dem Blech (7 breit)
S_BREIT = 7
BLECH_BREIT = 29
OFEN_X0 = 33
X_NACHT, X_OFEN = 1, 34                        # Lage des Blechs (linke Kante)
BLECH_Y = 11
FENSTER = (3, 1, 18, 8)

# ── Ablauf ──
A_EIN, A_ROLL, A_MODEL, A_DRUCK, A_HEBEN, A_BILD, A_RAD, A_RUHE, A_AUS = 0, 4, 30, 38, 50, 58, 70, 96, 105
B_EIN, B_NACHT, B_MORGEN, B_HEIZ, B_REIN, B_BACK, B_FERTIG, B_AUS = 109, 113, 166, 182, 192, 206, 238, 251


def weich(a):
    a = max(0.0, min(1.0, a))
    return 0.5 - 0.5 * math.cos(math.pi * a)


def blende(bild, f):
    """Ganzes Bild abdunkeln (deutliche Stufen)."""
    if f >= 1:
        return
    for zeile in bild.px:
        for x, c in enumerate(zeile):
            zeile[x] = dimmen(c, f)


# ── Draufsicht ─────────────────────────────────────────────────────
def platte(bild, a):
    """Teig: a = 0 Klumpen, a = 1 fertig ausgerollte Platte."""
    x0, y0, x1, y1 = PLATTE
    hb = 4 + (x1 - x0) / 2 * a - 4 * a
    hh = 2 + (y1 - y0) / 2 * a - 2 * a
    hb, hh = round(max(4, hb)), round(max(2, hh))
    cy = (y0 + y1) / 2
    for y in range(round(cy - hh), round(cy + hh) + 1):
        ecke = 1 if abs(y - cy) >= hh - 0.5 and a < 0.95 else 0     # runde Ecken, solange es rollt
        bild.rechteck(MITTE_X - hb + ecke, y, 2 * hb + 1 - 2 * ecke, 1, TEIG)
    return MITTE_X - hb, MITTE_X + hb


def nudelholz(bild, x):
    x = round(x)
    bild.rechteck(x, 1, 3, 14, HOLZ)
    bild.rechteck(x + 1, 1, 1, 14, HOLZKANTE)
    bild.rechteck(x, 0, 3, 1, HAUT)                                  # Hände an den Griffen
    bild.rechteck(x, 15, 3, 1, HAUT)


def model(bild, dy, druck=0):
    """Holzmodel von oben (Rückseite), zwei Hände drücken darauf."""
    x0, y0, x1, y1 = PLATTE
    bild.rechteck(x0, y0 + dy, x1 - x0 + 1, y1 - y0 + 1, HOLZKANTE)
    bild.rechteck(x0 + 1, y0 + 1 + dy, x1 - x0 - 1, y1 - y0 - 1, HOLZ)
    for hx in (21, 40):
        hy = 5 + dy + druck
        bild.rechteck(hx, hy, 4, 3, HAUT)
        bild.rechteck(hx, 0, 4, max(0, hy), AERMEL)


def bildfelder(bild, glanz=-1):
    for k, (fx, motiv) in enumerate(zip(FELD_X, MOTIVE)):
        bild.rechteck(fx, FELD_Y, 9, 9, RILLE)
        bild.rechteck(fx + 1, FELD_Y + 1, 7, 7, TEIG)
        for y, zeile in enumerate(motiv):
            for x, c in enumerate(zeile):
                if c == "x":
                    farbe = RELIEF if k != glanz else (255, 255, 255)
                    bild.setze(fx + 1 + x, FELD_Y + 1 + y, farbe)


# Weg des Teigrädchens: um den Rand, dann durch die beiden Lücken
def _rad_weg():
    x0, y0, x1, y1 = PLATTE
    punkte = [(x, y0) for x in range(x0, x1 + 1)]
    punkte += [(x1, y) for y in range(y0 + 1, y1 + 1)]
    punkte += [(x, y1) for x in range(x1 - 1, x0 - 1, -1)]
    punkte += [(x0, y) for y in range(y1 - 1, y0, -1)]
    punkte += [(27, y) for y in range(y0, y1 + 1)]
    punkte += [(37, y) for y in range(y1, y0 - 1, -1)]
    return punkte


RAD_WEG = _rad_weg()
RAD_TEMPO = len(RAD_WEG) / (A_RUHE - A_RAD - 2)


def teigrad(bild, x, y):
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
        bild.setze(x + dx, y + dy, STAHL)
    bild.setze(x + 2, y - 2, STAHL)
    bild.rechteck(x + 3, y - 4, 3, 2, HAUT)                           # Hand am Griff
    bild.rechteck(x + 3, 0, 3, max(0, y - 4), AERMEL)


def draufsicht(bild, f):
    if f < A_ROLL:                                                    # Klumpen
        platte(bild, 0)
    elif f < A_MODEL:                                                 # ausrollen: hin, her, hin
        t = (f - A_ROLL) / (A_MODEL - A_ROLL - 2)
        a = weich(t)
        links, rechts = platte(bild, a)
        zug = (t * 3) % 2
        zug = zug if zug <= 1 else 2 - zug
        nudelholz(bild, links - 1 + (rechts - links) * weich(zug))
    elif f < A_BILD:
        platte(bild, 1)
        if f < A_DRUCK:                                               # Model senkt sich von oben
            model(bild, -round(14 * (1 - weich((f - A_MODEL + 1) / (A_DRUCK - A_MODEL)))))
        elif f < A_HEBEN:                                             # zweimal fest drücken
            t = f - A_DRUCK
            model(bild, 0, 1 if (t // 3) % 2 else 0)
        else:                                                         # abheben
            bildfelder(bild)
            model(bild, -round(15 * weich((f - A_HEBEN + 1) / (A_BILD - A_HEBEN))))
    else:
        if f < A_RAD + 2:
            platte(bild, 1)
            bildfelder(bild, (f - A_BILD) // 4 if f < A_BILD + 12 else -1)
        else:                                                         # Rädchen schneidet den Rand ab
            n = min(len(RAD_WEG), int((f - A_RAD - 1) * RAD_TEMPO))
            platte(bild, 1)
            for x, y in RAD_WEG[:n]:
                bild.setze(x, y, (0, 0, 0))
            bildfelder(bild, (f - A_RUHE) // 3 if f >= A_RUHE else -1)
            if n < len(RAD_WEG):
                teigrad(bild, *RAD_WEG[n])


# ── Seitenansicht ──────────────────────────────────────────────────
def himmel_stufe(f):
    if f < B_MORGEN:
        return 0
    return min(3, (f - B_MORGEN) // 5 + 1)


def kueche(bild, f, glut):
    x0, y0, x1, y1 = FENSTER
    stufe = himmel_stufe(f)
    bild.rechteck(x0, y0, x1 - x0 + 1, y1 - y0 + 1, RAHMEN)
    bild.rechteck(x0 + 1, y0 + 1, x1 - x0 - 1, y1 - y0 - 1, HIMMEL[stufe])
    if stufe == 0:                                                    # Nacht: Sterne, Mond zieht vorbei
        bild.setze(8, 3, dimmen(STERN, 1 if f % 24 < 16 else 0.5))
        bild.setze(6, 6, dimmen(STERN, 1 if (f + 9) % 32 < 20 else 0.5))
        mx = 4 + 14 * (f - B_EIN) / (B_MORGEN - B_EIN)
        for dy, zeile in enumerate([".xx.", "xxxx", "xxxx", ".xx."]):
            for dx, c in enumerate(zeile):
                x = round(mx) - 1 + dx
                if c == "x" and x0 < x < x1:                          # nur in der Scheibe
                    bild.setze(x, 2 + dy, MOND)
    elif stufe >= 2:                                                  # Sonne geht unten rechts auf
        bild.kreis(15, 8 - stufe, 1.2, SONNE)
    bild.rechteck(10, y0, 2, y1 - y0, RAHMEN)                         # Mittelpfosten
    bild.rechteck(x0 - 1, y1 + 1, x1 - x0 + 3, 1, RAHMEN)             # Fensterbank
    # Arbeitsplatte
    bild.rechteck(0, 12, OFEN_X0, 1, ARBEIT)
    bild.rechteck(0, 13, OFEN_X0, 3, ARBEIT_UNTEN)
    # Ofen: Rahmen, Griff, Heizstäbe, Inneres
    bild.rechteck(OFEN_X0, 0, 64 - OFEN_X0, 16, OFEN)
    bild.rechteck(OFEN_X0 + 1, 2, 64 - OFEN_X0 - 2, 12, GLUT if glut else (0, 0, 0))
    bild.rechteck(OFEN_X0 + 3, 0, 64 - OFEN_X0 - 6, 1, GRIFF)
    stab = STAB[(f // 6) % 2] if glut == 2 else (STAB[0] if glut == 1 else STAB_KALT)
    bild.rechteck(OFEN_X0 + 2, 3, 64 - OFEN_X0 - 4, 1, stab)
    bild.rechteck(OFEN_X0 + 2, 13, 64 - OFEN_X0 - 4, 1, stab)


def springerle_seite(bild, x, trocken, hub):
    """Ein Plätzchen von der Seite: Oberseite, darunter Teig; hub hebt es auf Füßchen."""
    boden = BLECH_Y - 1
    if hub:
        hinten = bild.hole(x, boden)                                  # Grund (schwarz oder Glut)
        bild.rechteck(x, boden - hub + 1, S_BREIT, hub, FUSS)
        if hub == 2:                                                  # Sockel: unten schmaler
            bild.setze(x, boden, hinten)
            bild.setze(x + S_BREIT - 1, boden, hinten)
    oben = boden - hub - 1
    bild.rechteck(x, oben, S_BREIT, 1, OBERSEITE[trocken])
    bild.rechteck(x, oben + 1, S_BREIT, 1, SEITE if not hub else OBERSEITE[trocken])


def seitenansicht(bild, f):
    if f < B_HEIZ:
        glut = 0
    elif f < B_BACK:
        glut = 1
    elif f < B_FERTIG + 4:
        glut = 2
    else:
        glut = 1 if f < B_FERTIG + 10 else 0
    kueche(bild, f, glut)
    if f < B_REIN:
        bx = X_NACHT
    else:
        bx = round(X_NACHT + (X_OFEN - X_NACHT) * weich((f - B_REIN) / (B_BACK - B_REIN - 2)))
    if f < B_NACHT + 15:
        trocken = 0
    elif f < B_NACHT + 35:
        trocken = 1
    else:
        trocken = 2
    hub = 0 if f < B_BACK + 8 else (1 if f < B_BACK + 20 else 2)
    bild.rechteck(bx, BLECH_Y, BLECH_BREIT, 1, BLECH)
    bild.setze(bx, BLECH_Y - 1, BLECH)
    bild.setze(bx + BLECH_BREIT - 1, BLECH_Y - 1, BLECH)
    for sx in S_X:
        springerle_seite(bild, bx + sx, trocken, hub)
    if B_REIN - 4 <= f < B_BACK + 4:                                  # Topflappen schiebt
        if f < B_REIN:
            lx = bx - 4 - (B_REIN - f)
        elif f < B_BACK:
            lx = bx - 4
        else:
            lx = bx - 4 - (f - B_BACK + 1) * 4
        bild.rechteck(lx, BLECH_Y - 2, 4, 3, LAPPEN)
        bild.rechteck(lx - 6, BLECH_Y - 1, 6, 2, AERMEL)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild()
        if f < B_EIN:
            draufsicht(bild, f)
            if f < A_ROLL:
                blende(bild, (f + 1) / 4)
            elif f >= A_AUS:
                blende(bild, (B_EIN - 1 - f) / 4)
        else:
            seitenansicht(bild, f)
            if f < B_NACHT:
                blende(bild, (f - B_EIN + 1) / 4)
            elif f >= B_AUS:
                blende(bild, (RUNDE - 1 - f) / 4)
        liste.append(bild)
    return liste
