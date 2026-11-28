"""Geschenk testen (zwischen den Jahren): Das Kind probiert draußen im Schnee sein neues
ferngesteuertes Auto aus. Der rote Flitzer saust los, hüpft über die kleine Schneeschanze und
verschwindet rechts; der schwarz-weiße Hund springt auf und jagt hinterher. Zurück kommt das Auto
mit dem Hund im Nacken, nimmt die Schanze zu schnell, überschlägt sich und bleibt auf dem Dach
liegen, die Räder drehen leer. Der Hund verbellt es und schnuppert, das Kind kommt gelaufen und
stellt das Auto wieder auf die Räder. Dann dreht es den Spieß um: Das Auto macht einen Satz auf den
Hund zu, der trollt sich auf seinen Platz, das Auto rollt rückwärts heim. Die Runde geht ohne
Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Hintergrund aus waagerechten Streifen (Himmel,
Schneefeld, Schneekante – in jeder Spalte gleich, das kostet fast nichts), nur die Schanze steht
darin; am Horizont nur zwei kleine Schwarzwaldtannen (sie kosten schon rund 10000 Bytes). Das
Schneefeld ist gedämpft blaugrau: Davor liest man Weiß und Schwarz des Hundes und die
schwarzen Räder gleichermaßen.
"""
from basis import GELB, HAUT, HELLBLAU, PINK, ROT, SCHWARZ, WEISS, Bild

NAME = "geschenk_testen"
TITEL = "Der Hund jagt das neue Rennauto"

# ── Farben (deutliche Stufen, große Flächen gedämpft) ──
HIMMEL = (6, 18, 70)                           # Winternachmittag, schon dämmrig
GRAT = (150, 165, 215)                         # Oberkante des Schneefelds
FELD = (62, 76, 130)                           # Schneefeld hinter den Figuren, gedämpft
KANTE = (215, 225, 250)                        # Schneekante vorn und Schanze
BODEN = (105, 118, 165)
FELL = (225, 225, 235)                         # Hund: weiß mit schwarzen Flecken (kein Braun)
JACKE = (0, 200, 60)
HOSE = (10, 10, 50)
SPEICHE = (130, 130, 150)
FUNK = (255, 130, 0)                           # Fernsteuerung
TANNE = (0, 95, 35)                            # Schwarzwaldtannen am Horizont

GRUND = 12                                     # unterste Zeile der Figuren; darunter die Schneekante
SCHANZE_X = 42                                 # kleine Schneeschanze, acht Spalten breit
SCHANZE = (1, 1, 2, 2, 2, 2, 1, 1)
KIND_X = 3                                     # linke Spalte des Kindes (drei breit)
AUTO_HEIM = 13                                 # hier steht das Auto vor dem Kind
AUTO_DACH = 17                                 # hier bleibt es auf dem Dach liegen
HUND_HEIM = 54                                 # hier sitzt der Hund
HUND_HALT = 28                                 # hier bremst er vor dem umgekippten Auto
TANNEN = ((24, 4), (28, 3))   # (Mitte, Höhe) über dem Schneefeld

# ── Ablauf (Bildnummern) ──
START, RAUS = 12, 56                           # Auto saust nach rechts hinaus
H_WACH, H_SCHRECK, H_JAGT, H_WEG = 34, 46, 52, 64        # Hund: merkt auf, hüpft, jagt hinterher
REIN, ABSPRUNG, LANDUNG, RUHT = 68, 77, 91, 99           # Auto kommt zurück, Schanze, Überschlag, liegt
TEMPO = 1.7                                    # Spalten je Bild auf dem Rückweg
H_REIN, H_BREMST, H_STEHT = 74, 90, 100
SCHRECK_AB, SCHRECK_BIS = 80, 110              # Kind reißt die Arme hoch
BELLT_AB, BELLT_BIS, BELL_TAKT = 112, 142, 10
SCHNUPPERT_BIS = 160
K_HIN, K_DA, K_HEBT, K_FLACH, K_STEHT, K_ZURUECK, K_HEIM = 134, 150, 158, 162, 166, 172, 190
K_WEIT = 10                                    # so weit geht das Kind zum Auto
GAS, SATZ, SATZ_ENDE, RUECK, DAHEIM = 190, 200, 214, 220, 242
SATZ_WEIT = 14
H_FLIEHT, H_DA, H_SITZT = 202, 226, 234
# Überschlag: Höhe und Lage je Bild ab ABSPRUNG (a aufrecht, s senkrecht, d auf dem Dach)
FLUG = [(1, "a"), (2, "a"), (3, "a"), (2, "s"), (3, "s"), (3, "s"), (3, "s"),
        (4, "d"), (4, "d"), (4, "d"), (3, "d"), (2, "d"), (1, "d"), (0, "d")]

# ── Auto (Blick nach rechts): r rot, c Scheibe, g Scheinwerfer, 1–4 Rad (reihum, eine Speiche) ──
AUTO = ["r..ccc..",
        "rrrrrrrg",
        "12rrrr12",
        "43....43"]
AUTO_FLACH = ["12rrrr12",                      # beim Umdrehen von unten gesehen
              "43rrrr43"]
AUTO_FARBEN = {"r": ROT, "c": HELLBLAU, "g": GELB}

# ── Hund (Blick nach rechts): w weiß, k schwarzer Fleck, e Ohr, a Auge, n Nase, l Zunge ──
H_STEHT_A = [".......ee..",
             "w......waww",
             ".k.....wwwn",
             ".kkkkwwww..",
             ".wkkkwwww..",
             ".w.w..w.w.."]
H_STEHT_B = [".......ee..",
             ".w.....waww",
             ".k.....wwwn",
             ".kkkkwwww..",
             ".wkkkwwww..",
             ".w.w..w.w.."]
H_RENNT_A = ["...........",                   # gestreckt
             "...........",
             "wk.....ee..",
             ".kkkkwwwaww",
             ".wkkkwwwwwn",
             "w........w."]
H_RENNT_B = [".......ee..",                   # Läufe unter dem Bauch
             "w......waww",
             ".k.....wwwn",
             ".kkkkwwww..",
             ".wkkkwwww..",
             "...ww.w...."]
H_BELLT = ["w.......ee.",
           ".k......waw",
           ".k.....wwwl",
           ".kkkkwwww..",
           ".wkkkwwww..",
           ".w.w..w.w.."]
H_SCHNUPPERT_A = [".............",
                  "w............",
                  ".k......ee...",
                  ".kkkkwwwwaww.",
                  ".wkkkwwwwwwwn",
                  ".w.w..w.w...."]
H_SCHNUPPERT_B = [".............",
                  ".w...........",
                  ".k......ee...",
                  ".kkkkwwwwaww.",
                  ".wkkkwwwwwwwn",
                  ".w.w..w.w...."]
H_DUCKT_A = ["w...........",                  # Spielaufforderung: vorn tief, hinten hoch
             ".k..........",
             ".kkkk.......",
             ".wkkkww.ee..",
             ".w.w.wwwwaww",
             ".w.w..wwwwwn"]
H_DUCKT_B = [".w..........",
             ".k..........",
             ".kkkk.......",
             ".wkkkww.ee..",
             ".w.w.wwwwaww",
             ".w.w..wwwwwn"]
H_SITZT_A = ["....ee..",                       # sitzt: Kopf hoch, weiße Brust, Schwanz am Boden
             "....wwaw",
             "....wwwn",
             "...kwww.",
             "..kkkww.",
             ".kkkkww.",
             "wkkk.w.."]
H_SITZT_B = ["....ee..",
             "....wwaw",
             "....wwwn",
             "...kwww.",
             "..kkkww.",
             "wkkkkww.",
             ".kkk.w.."]
HUND_FARBEN = {"w": FELL, "k": SCHWARZ, "e": SCHWARZ, "a": SCHWARZ, "n": SCHWARZ, "l": PINK}

# ── Kind (Blick nach rechts, Rumpf in Spalte 1–3): o Bommel, m Mütze, h Gesicht, a Auge, s Schal,
#    j Jacke, b Beine, f Fernsteuerung, i Antenne, y Lämpchen ──
K_STEUERT = ["..o....",
             ".mmm...",
             ".hha...",
             ".sss..y",
             ".jjj..i",
             ".jjjjff",
             ".b.b...",
             ".b.b..."]
K_SCHRECK = ["..o....",
             "jmmm.ff",
             "jhhaj..",
             ".sss...",
             ".jjj...",
             ".jjj...",
             ".b.b...",
             ".b.b..."]
K_GEHT = [["..o....", ".mmm...", ".hha...", ".sss...", ".jjj...", ".jjjf..", ".b.b...", ".b....."],
          ["..o....", ".mmm...", ".hha...", ".sss...", ".jjj...", ".jjjf..", ".b.b...", "...b..."]]
K_BUECKT = [".......",
            "...o...",
            "..mmm..",
            "..hha..",
            ".jsssj.",
            ".jjj.j.",
            ".b.b...",
            ".b.b..."]
KIND_FARBEN = {"o": WEISS, "m": GELB, "h": HAUT, "a": SCHWARZ, "s": PINK, "j": JACKE, "b": HOSE,
               "f": FUNK, "i": SPEICHE, "y": ROT}


def anteil(f, von, bis):
    return min(1.0, max(0.0, (f - von) / (bis - von)))


def schanze(x):
    d = int(round(x)) - SCHANZE_X
    return SCHANZE[d] if 0 <= d < len(SCHANZE) else 0


def gespiegelt(zeilen):
    return [z[::-1] for z in zeilen]


def gedreht(zeilen):
    """Um 90° im Uhrzeigersinn gedreht (die linke Seite kommt nach oben)."""
    return ["".join(zeilen[len(zeilen) - 1 - c][r] for c in range(len(zeilen)))
            for r in range(len(zeilen[0]))]


def unten(bild, x, zeilen, farben, hoch=0, spiegeln=False):
    """Zeichnet die Figur so, dass ihre unterste Zeile `hoch` Pixel über dem Grund steht."""
    bild.figur(int(round(x)), GRUND - hoch - len(zeilen) + 1, zeilen, farben, spiegeln)


def auto(f):
    """→ (x, hoch, zeilen, rad_takt, staub) oder None, solange es draußen ist.
    rad_takt: 0 = Räder stehen, sonst wechselt die Speiche alle rad_takt Bilder.
    staub: 1 = Schnee stäubt hinter dem Auto (links), -1 = rechts davon, 0 = keiner."""
    links = gespiegelt(AUTO)
    dach = AUTO[::-1]
    if f < START or f >= DAHEIM:
        return AUTO_HEIM, 0, AUTO, 0, 0
    if f < RAUS:                                                     # saust nach rechts, immer schneller
        x = AUTO_HEIM + 53 * anteil(f, START, RAUS) ** 1.6
        d = int(round(x)) + 4 - SCHANZE_X
        hoch = (1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 2, 2, 1)[d] if 0 <= d < 13 else 0      # Hüpfer hinter der Schanze
        return x, hoch, AUTO, 1, 1
    if f < REIN:
        return None
    if f < ABSPRUNG:                                                 # kommt von rechts zurück
        return 64 - (f - REIN) * TEMPO, 0, links, 1, -1
    x_ab = 64 - (ABSPRUNG - REIN) * TEMPO
    x_auf = AUTO_DACH + TEMPO * (RUHT - LANDUNG) / 2                 # von hier rutscht es noch aus
    if f < LANDUNG:                                                  # Überschlag über die Schanze
        x = x_ab + (x_auf - x_ab) * anteil(f, ABSPRUNG, LANDUNG)
        hoch, lage = FLUG[f - ABSPRUNG]
        if lage == "s":
            return x + 2, hoch, gedreht(links), 1, 0
        return x, hoch, links if lage == "a" else dach, 1, 0
    if f < RUHT:                                                     # rutscht auf dem Dach aus
        v = anteil(f, LANDUNG, RUHT)
        return x_auf - (x_auf - AUTO_DACH) * v * (2 - v), 0, dach, 1, -2
    if f < K_HEBT:                                                   # liegt, die Räder drehen aus
        takt = 1 if f < BELLT_AB else (2 if f < BELLT_AB + 12 else (4 if f < BELLT_AB + 24 else 0))
        return AUTO_DACH, 0, dach, takt, 0
    if f < K_FLACH:                                                  # das Kind hebt es an
        return AUTO_DACH - 1, 1 + (f - K_HEBT) // 2, dach, 0, 0
    if f < K_STEHT:                                                  # dreht es um
        return AUTO_DACH - 1, 2, AUTO_FLACH, 0, 0
    if f < GAS:                                                      # steht wieder auf den Rädern
        return AUTO_DACH, 0, AUTO, 0, 0
    if f < SATZ:                                                     # gibt Gas: Räder drehen durch
        return AUTO_DACH, 0, AUTO, 1, 1
    if f < SATZ_ENDE:                                                # jagt jetzt den Hund
        return AUTO_DACH + SATZ_WEIT * anteil(f, SATZ, SATZ_ENDE) ** 1.3, 0, AUTO, 1, 1
    if f < RUECK:
        return AUTO_DACH + SATZ_WEIT, 0, AUTO, 0, 0
    x = AUTO_DACH + SATZ_WEIT - (AUTO_DACH + SATZ_WEIT - AUTO_HEIM) * anteil(f, RUECK, DAHEIM)
    return x, 0, AUTO, 2, 0                                          # rollt rückwärts heim


def hund(f):
    """→ (x, hoch, zeilen, spiegeln, bellt) oder None, solange er draußen ist.
    x ist die linke Spalte der Figur (beim Blick nach links die Nase)."""
    wedelt = (f // 4) % 2
    steht = H_STEHT_B if wedelt else H_STEHT_A
    lauf = H_RENNT_A if (f // 2) % 2 else H_RENNT_B
    if f < H_WACH or f >= H_SITZT:                                   # sitzt und wedelt
        return HUND_HEIM, 0, H_SITZT_B if wedelt else H_SITZT_A, True, False
    if f < H_SCHRECK:                                                # merkt auf
        return HUND_HEIM - 2, 0, H_STEHT_A, True, False
    if f < H_JAGT:                                                   # das Auto landet vor ihm: Satz in die Luft
        return HUND_HEIM - 2, (1, 2, 3, 3, 2, 1)[f - H_SCHRECK], H_STEHT_A, True, False
    if f < H_WEG:                                                    # jagt hinterher
        return HUND_HEIM - 2 + 13 * anteil(f, H_JAGT, H_WEG) ** 1.5, 0, lauf, False, False
    if f < H_REIN:
        return None
    if f < H_STEHT:                                                  # kommt hinter dem Auto her
        x0 = 64 - (H_BREMST - H_REIN) * TEMPO
        if f < H_BREMST:
            x = 64 - (f - H_REIN) * TEMPO
        else:
            v = anteil(f, H_BREMST, H_STEHT)
            x = x0 - (x0 - HUND_HALT) * v * (2 - v)
        return x, schanze(x + 5), lauf, True, False
    if f < BELLT_AB:
        return HUND_HALT, 0, steht, True, False
    if f < BELLT_BIS:                                                # verbellt das Auto
        if (f - BELLT_AB) % BELL_TAKT < 4:
            return HUND_HALT - 1, 0, H_BELLT, True, True
        return HUND_HALT, 0, H_STEHT_A, True, False
    if f < SCHNUPPERT_BIS:                                           # schnuppert
        return HUND_HALT - 2, 0, H_SCHNUPPERT_B if wedelt else H_SCHNUPPERT_A, True, False
    if f < GAS:                                                      # das Kind greift zu: Satz zurück
        t = f - SCHNUPPERT_BIS
        return HUND_HALT + 2, (1, 2, 2, 1)[t] if t < 4 else 0, steht, True, False
    if f < H_FLIEHT:                                                 # das Auto heult auf: Spielaufforderung
        return HUND_HALT + 1, 0, H_DUCKT_B if wedelt else H_DUCKT_A, True, False
    if f < H_DA:                                                     # reißt aus, über die Schanze heim
        x = HUND_HALT + 2 + (HUND_HEIM - 4 - HUND_HALT) * anteil(f, H_FLIEHT, H_DA)
        return x, schanze(x + 5), lauf, False, False
    return HUND_HEIM - 2, 0, steht, True, False                      # dreht sich um


def kind(f):
    """→ (x, zeilen, spiegeln)"""
    if SCHRECK_AB <= f < SCHRECK_BIS:
        return KIND_X, K_SCHRECK, False
    if K_HIN <= f < K_DA:                                            # läuft zum Auto
        return KIND_X + (K_WEIT - KIND_X) * anteil(f, K_HIN, K_DA), K_GEHT[(f // 3) % 2], False
    if K_DA <= f < K_STEHT:
        return K_WEIT, K_BUECKT, False
    if K_STEHT <= f < K_ZURUECK:
        return K_WEIT, K_GEHT[0], False
    if K_ZURUECK <= f < K_HEIM:                                      # und zurück
        return K_WEIT - (K_WEIT - KIND_X) * anteil(f, K_ZURUECK, K_HEIM), K_GEHT[(f // 3) % 2], True
    if DAHEIM + 2 <= f < DAHEIM + 6 or DAHEIM + 8 <= f < DAHEIM + 11:        # geschafft: jubelt
        return KIND_X, K_SCHRECK, False
    return KIND_X, K_STEUERT, False


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        for mitte, hoehe in TANNEN:
            for k in range(hoehe):
                halb = (k + 1) // 2
                bild.rechteck(mitte - halb, 4 - hoehe + k, 2 * halb + 1, 1, TANNE)
        bild.rechteck(0, 4, 64, 1, GRAT)
        bild.rechteck(0, 5, 64, 8, FELD)
        bild.rechteck(0, 13, 64, 1, KANTE)
        bild.rechteck(0, 14, 64, 2, BODEN)
        for d, h in enumerate(SCHANZE):
            bild.rechteck(SCHANZE_X + d, GRUND + 1 - h, 1, h, KANTE)
        # Kind
        x, zeilen, spiegeln = kind(f)
        farben = dict(KIND_FARBEN)
        if (f // 3) % 2:
            farben["y"] = None                                       # Lämpchen blinkt
        bild.figur(int(round(x)) - (3 if spiegeln else 1), GRUND - 7, zeilen, farben, spiegeln)
        # Hund
        h = hund(f)
        if h:
            x, hoch, zeilen, spiegeln, bellt = h
            unten(bild, x, zeilen, HUND_FARBEN, hoch, spiegeln)
            if bellt:
                bild.setze(x - 2, GRUND - 5, GELB)
                bild.setze(x - 2, GRUND - 3, GELB)
        # Auto
        a = auto(f)
        if a:
            x, hoch, zeilen, takt, staub = a
            x = int(round(x))
            farben = dict(AUTO_FARBEN)
            speiche = (f // takt) % 4 if takt else 0
            for n in "1234":
                farben[n] = SPEICHE if takt and int(n) - 1 == speiche else SCHWARZ
            unten(bild, x, zeilen, farben, hoch)
            if staub and hoch == 0:                                  # Schnee stäubt hinter den Rädern
                hinten = x - 1 if staub > 0 else x + len(zeilen[0])
                r = -1 if staub > 0 else 1
                bild.setze(hinten, GRUND - f % 2, KANTE)
                bild.setze(hinten + r * (1 + f % 2), GRUND - 1 - f % 2, KANTE)
        liste.append(bild)
    return liste
