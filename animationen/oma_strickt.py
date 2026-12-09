"""Oma strickt: In der Weihnachtsstube sitzt die Oma im Sessel und strickt, die Nadeln klappern. Der
rot-grün geringelte Schal hängt von den Nadeln über ihre Knie auf den Boden und wächst dort Reihe um
Reihe nach rechts durch die Stube. Die weiße Katze kommt herein, setzt sich zu ihr, sieht das rote
Wollknäuel zucken, duckt sich und springt: Das Knäuel rollt nach rechts davon, die Katze rennt
hinterher und lauert – da zieht der Faden es wieder zurück, sie läuft ihm nach, setzt sich davor und
tappt es mit der Pfote an. Inzwischen ist das Schal-Ende bei ihr angekommen: Sie packt es und läuft
damit hinaus, der ganze Schal rutscht von den Nadeln und hinterher, die Oma reißt die Arme hoch –
und schlägt den nächsten an. An der Wand brennt eine rote Kerze. 255 Bilder, die Runde schließt
ohne Sprung: Sie beginnt und endet mit der Oma allein und den ersten Reihen des neuen Schals.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbige Wand mit nur einer schmalen Kerze (6 KB; eine
Lichtergirlande hätte 10 bis 15 KB gekostet), der Sessel aus Rechtecken bis an den Bildrand und bis
auf den Boden, der Schal am Boden als gleichmäßiges Ringelband (wiederholt sich alle vier Spalten),
der Faden waagerecht, und außer Nadeln und Schal bewegen sich nur Katze und Knäuel. Die Wandfarbe
bleibt als 16-Bit-Wert gleich, wenn basis.py bei einem Standbild Blau um 1 hochzählt.
"""
from basis import GELB, GRUEN, HAUT, HELLBRAUN, LILA, PINK, ROT, B, Bild

NAME = "oma_strickt"
TITEL = "Omas langer Schal"
MODELL = "Fable xhigh"

WAND = (10, 6, 26)                             # dunkle Stube
BODEN = HELLBRAUN                              # Dielen, sehr dunkel (Holz leuchtet sonst orange)
SESSEL = (0, 70, 100)                          # Polster: gedämpftes Blaugrün
LEHNE = (0, 115, 155)                          # Armlehne, heller
HAAR = (205, 205, 225)
BRILLE = (120, 175, 255)
MUND = (150, 0, 20)
KLEID = LILA
SCHUH = PINK
NADEL = GELB
STREIFEN = (ROT, GRUEN)                        # der Ringelschal
KNAEUEL = ROT
GLANZ = (255, 130, 130)                        # ein heller Faden auf dem Knäuel, wandert beim Rollen
FADEN = (110, 0, 0)                            # gedämpft, sonst wirkt er wie eine Stange
FELL = (215, 215, 230)                         # weiße Katze
FELL_HINTEN = (130, 130, 155)                  # Schwanz und die hinteren Beine
AUGE = (0, 0, 0)
NASE = PINK
KERZE_X = 46                                   # Kerze auf einem kleinen Wandbord (mittlere Spalte)
BORD = (90, 50, 0)
WACHS = (190, 0, 10)
FLAMME, FLAMME_SPITZE = (255, 150, 0), (255, 225, 90)

# ── Oma im Sessel (Blick nach rechts), Zeilen 1 bis 13 ──────────────
# S Polster, A Armlehne, w Haar, h Haut, b Brille, k Kleid, p Hausschuh, m Mund
OMA = ["SSSS..........",
       "SSSSwwww......",
       "SSSwwwwww.....",
       "SSSwwwhbh.....",
       "SSSSwwhhh.....",
       "SSSSkkhh......",
       "SSSSkkkkk.....",
       "SSSSkkkkkkkhhh",
       "AAAAAAAAAA....",
       "SSSSSSSSSSkkk.",
       "SSSSSSSSSS.kk.",
       "SSSSSSSSSS.kk.",
       "SSSSSSSSSS.ppp"]
# erschrocken: Hände mit den Nadeln hoch, Mund offen (ersetzt die Zeilen 4 bis 8)
OMA_SCHRECK = ["SSSwwwhbh.....",
               "SSSSwwhhh.....",
               "SSSSkkhm..khhh",
               "SSSSkkkkkkk...",
               "SSSSkkkkk....."]
OMA_FARBEN = {"S": SESSEL, "A": LEHNE, "w": HAAR, "h": HAUT, "b": BRILLE, "k": KLEID,
              "p": SCHUH, "m": MUND}
# Nadeln über den Händen, gekreuzt: die rechte liegt still, die linke sticht hinein und heraus
NADEL_STILL = [(11, 7), (12, 6), (13, 5), (14, 4)]
NADEL_STICHT = [[(13, 7), (12, 6), (11, 5), (10, 4)], [(12, 6), (11, 5), (10, 4), (10, 3)]]
NADELN_HOCH = [(10, 2), (10, 3), (11, 4), (11, 5), (14, 2), (14, 3), (13, 4), (13, 5)]

# ── Schal: Weg von den Nadeln (Stelle 0) über die Knie auf den Boden und dort nach rechts ──
SCHAL_X, SCHAL_Y = 11, 9                       # hängt drei Spalten breit ab Zeile 9
BAND_X, BAND_Y = 14, 14                        # liegt ab Spalte 14 zwei Zeilen hoch am Boden
ECKE = 7                                       # so viele Stellen hängen (Zeilen 9 bis 15)

# ── Katze (Blick nach rechts, die Nase steht immer in der letzten Spalte) ──
# c Fell, t Schwanz, d hintere Beine, a Auge, k Nase
GEHT_A = [".t......c..c",
          "t.......cccc",
          "t.......ccac",
          "tcccccccccck",
          ".ccccccccc..",
          ".cccccccc...",
          ".c.d..c.d...",
          ".c.d..c.d..."]
GEHT_B = [".t......c..c",
          "t.......cccc",
          "t.......ccac",
          "tcccccccccck",
          ".ccccccccc..",
          ".cccccccc...",
          "..c....c....",
          "..c....c...."]
SITZT = ["....c..c",
         "....cccc",
         "....ccac",
         "....ccck",
         "...cccc.",
         "..ccccc.",
         ".cccccc.",
         "tccccccc"]
DUCKT_A = ["tt......c..c",
           "..ccc...cccc",
           ".cccccccccac",
           ".cccccccccck",
           ".cc.....ccc."]
DUCKT_B = [".tt.....c..c",
           "...ccc..cccc",
           ".cccccccccac",
           ".cccccccccck",
           ".cc.....ccc."]
SPRUNG = ["t.......c..c",
          ".t......cccc",
          ".cccccccccac",
          "ccccccccccck",
          "c.......ccc."]
BEISST = ["t...........",
          "t...........",
          "tccccccc....",
          ".ccccccccc.c",
          ".ccccccccccc",
          ".c.d..c.ccac",
          ".c.d..c.ccck"]
KATZE_FARBEN = {"c": FELL, "t": FELL_HINTEN, "d": FELL_HINTEN, "a": AUGE, "k": NASE}

# ── Ablauf ──────────────────────────────────────────────────────────
RUNDE = 255
NEU = 236                                      # hier schlägt die Oma den neuen Schal an
TEMPO = 0.21                                   # Reihen je Bild
PACKT = 190                                    # die Katze packt das Schal-Ende und läuft los (1 Pixel je Bild)
SCHRECK = (193, 216)                           # so lange hält die Oma die Arme hoch
KOMMT, BEI_OMA = 4, 44                         # Katze kommt von rechts herein bis vor Omas Füße
ZUPFT, DREHT, DUCKT, SPRINGT, TRIFFT = 50, 52, 56, 66, 72
LAUERT, ZURUECK, STUTZT, WENDET, RUHT = 98, 104, 108, 114, 138
STEHT_AUF, WENDET_2 = 176, 180
TAPPT = (148, 162)                             # Pfote ans Knäuel
KNAEUEL_X, KNAEUEL_R = 31, 59                  # Ruheplatz und weitester Punkt rechts (linke Spalte)
SITZ_OMA, SITZ_KNAEUEL = 17, 36                # Nase der sitzenden Katze (Blick nach links)
LAUER_X, PACK_X = 56, 48                       # Nase beim Lauern rechts und beim Zupacken


def knaeuel_x(f):
    """Linke Spalte des Knäuels (vier breit)."""
    if ZUPFT <= f < TRIFFT:                                          # die Oma zupft am Faden
        return KNAEUEL_X - 1
    if TRIFFT <= f < ZURUECK:                                        # von der Katze getroffen: rollt nach rechts aus
        u = min(1, (f - TRIFFT) / (LAUERT - 2 - TRIFFT))
        return round(KNAEUEL_X - 1 + (KNAEUEL_R - KNAEUEL_X + 1) * (1 - (1 - u) ** 1.6))
    if ZURUECK <= f < RUHT:                                          # der Faden zieht es zurück
        u = (f - ZURUECK) / (RUHT - ZURUECK)
        return round(KNAEUEL_R - (KNAEUEL_R - KNAEUEL_X) * u * u * (3 - 2 * u))
    if any(t <= f < t + 3 for t in TAPPT):                           # angetappt
        return KNAEUEL_X - 1
    return KNAEUEL_X


def knaeuel(bild, x):
    bild.rechteck(x + 1, 10, 2, 4, KNAEUEL)
    bild.rechteck(x, 11, 4, 2, KNAEUEL)
    dx, dy = [(1, 1), (2, 1), (2, 2), (1, 2)][x % 4]                 # rollt: der helle Faden läuft um
    bild.setze(x + dx, 10 + dy, GLANZ)


def schal(bild, hinten, vorn, maul=None):
    """Schal zwischen den Wegstellen hinten und vorn (0 = an den Nadeln); geringelt vom freien Ende
    her. maul: Zeile, bis zu der das Ende in der Spalte von »vorn« hochgehoben ist (Katze)."""
    hoch = 14 - maul if maul is not None else 0
    for s in range(max(0, hinten), vorn + 1):
        farbe = STREIFEN[(vorn - s + hoch) // 2 % 2]
        if s < ECKE:
            bild.rechteck(SCHAL_X, SCHAL_Y + s, 3, 1, farbe)
        else:
            bild.rechteck(BAND_X + s - ECKE, BAND_Y, 1, 2, farbe)
    for k in range(hoch):
        bild.setze(BAND_X + vorn - ECKE, maul + k, STREIFEN[k // 2 % 2])


def katze(bild, nase, zeilen, links, hoch=0):
    """Katze mit der Nase in Spalte »nase«, Pfoten auf Zeile 13 (hoch = Pixel darüber)."""
    breite = max(len(z) for z in zeilen)
    x0 = nase if links else nase - breite + 1
    bild.figur(x0, 14 - len(zeilen) - hoch, zeilen, KATZE_FARBEN, spiegeln=links)


def katze_zeichnen(bild, f):
    schritt = GEHT_A if (f // 3) % 2 else GEHT_B
    lauf = GEHT_A if (f // 2) % 2 else GEHT_B
    wackelt = DUCKT_A if (f // 2) % 2 else DUCKT_B
    if KOMMT <= f < BEI_OMA:                                         # kommt herein, geht zur Oma
        katze(bild, round(B - (f - KOMMT) * (B - SITZ_OMA) / (BEI_OMA - KOMMT)), schritt, True)
    elif BEI_OMA <= f < DREHT:                                       # sitzt vor ihren Füßen
        katze(bild, SITZ_OMA, SITZT, True)
    elif DREHT <= f < DUCKT:                                         # das Knäuel hat gezuckt: dreht sich um
        katze(bild, SITZ_OMA + 7, SITZT, False)
    elif DUCKT <= f < SPRINGT:                                       # duckt sich, wackelt mit dem Hintern
        katze(bild, SITZ_OMA + 11, wackelt, False)
    elif SPRINGT <= f < TRIFFT:                                      # Sprung aufs Knäuel
        u = (f - SPRINGT) / (TRIFFT - SPRINGT)
        katze(bild, SITZ_OMA + 11 + round(3 * u), SPRUNG, False, round(8 * u * (1 - u)) + 1)
    elif TRIFFT <= f < LAUERT:                                       # rennt hinterher
        katze(bild, round(31 + (f - TRIFFT) * (LAUER_X - 31) / (LAUERT - TRIFFT)), lauf, False)
    elif LAUERT <= f < STUTZT:                                       # lauert – da rollt es zurück
        katze(bild, LAUER_X, wackelt, False)
    elif STUTZT <= f < WENDET:                                       # stutzt
        katze(bild, LAUER_X, GEHT_B, False)
    elif WENDET <= f < RUHT:                                         # dreht um und läuft ihm nach
        nase = max(SITZ_KNAEUEL, min(LAUER_X - 11, knaeuel_x(f) + 5))
        katze(bild, nase, schritt if nase < LAUER_X - 11 else GEHT_B, True)
    elif RUHT <= f < STEHT_AUF:                                      # sitzt davor und tappt es an
        katze(bild, SITZ_KNAEUEL, SITZT, True)
        if any(t - 2 <= f < t + 2 for t in TAPPT):
            bild.setze(SITZ_KNAEUEL - 1, 12, FELL)
        if (f // 6) % 4 == 0:                                        # Schwanzspitze zuckt
            bild.setze(SITZ_KNAEUEL + 7, 13, WAND)
            bild.setze(SITZ_KNAEUEL + 7, 12, FELL_HINTEN)
    elif STEHT_AUF <= f < WENDET_2:                                  # steht auf
        katze(bild, SITZ_KNAEUEL, GEHT_B, True)
    elif WENDET_2 <= f < PACKT:                                      # dreht sich zum Schal-Ende, beugt sich
        nase = PACK_X - 1 + min(1, (f - WENDET_2) // 3)
        katze(bild, nase, BEISST if f >= PACKT - 4 else GEHT_B, False)
    elif f >= PACKT:                                                 # läuft mit dem Ende im Maul hinaus
        katze(bild, PACK_X + f - PACKT, lauf, False)


def bilder():
    liste = []
    stricken = (PACKT - NEU) % RUNDE                                 # so viele Bilder wächst ein Schal
    for f in range(RUNDE):
        bild = Bild(WAND)
        bild.rechteck(0, 14, B, 2, BODEN)
        bild.rechteck(KERZE_X - 1, 4, 3, 1, BORD)                    # Kerze an der Wand, die Flamme züngelt
        bild.rechteck(KERZE_X, 2, 1, 2, WACHS)
        bild.setze(KERZE_X, 1, FLAMME)
        if f % 17 > 3:
            bild.setze(KERZE_X, 0, FLAMME_SPITZE)
        bild.figur(0, 1, OMA, OMA_FARBEN)
        schreck = SCHRECK[0] <= f < SCHRECK[1]
        if schreck:
            bild.rechteck(4, 4, 10, 5, WAND)
            bild.figur(0, 4, OMA_SCHRECK, OMA_FARBEN)
        for x, y in NADELN_HOCH if schreck else NADEL_STILL + NADEL_STICHT[(f // 3) % 2]:
            bild.setze(x, y, NADEL)
        kx = knaeuel_x(f)
        bild.rechteck(BAND_X, 12, kx - BAND_X, 1, FADEN)             # Faden vom Knäuel zum Strickzeug
        t = (f - NEU) % RUNDE                                        # der neue Schal wächst
        if t < stricken:
            schal(bild, 0, int(t * TEMPO) - 1)
        if f >= PACKT:                                               # der alte wird weggezogen
            weg = f - PACKT
            schal(bild, weg, int(stricken * TEMPO) - 1 + weg, maul=10)
        katze_zeichnen(bild, f)
        knaeuel(bild, kx)
        liste.append(bild)
    return liste
