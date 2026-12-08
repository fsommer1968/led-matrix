"""Bergwacht: Nacht am Skihang. Unten im Tal setzt der Rettungswagen rückwärts an den Auslauf,
sein Blaulicht blitzt und färbt den Schnee am Hang blau. Von oben bringen zwei Bergwachtleute auf
Skiern (rote Jacken, weiße Helme) den Akja herunter: einer vorn an den Holmen, einer hinten am
Bremsseil, im orangen Akja liegt der Skifahrer unter der gelben Rettungsdecke. Unten geht die Tür
auf, warmes Licht fällt heraus, Retter und Akja verschwinden im Wagen, die Tür schließt sich und der
Wagen fährt mit Blaulicht davon. Dann liegt der Hang still unter den Sternen – 255 Bilder, die
Runde geht ohne Sprung in sich über (erstes und letztes Bild zeigen den leeren Hang).

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbiger Nachthimmel mit drei Sternen, ein Hang in sechs breiten
Stufen, zwei schlanke Tannen, der Wagen als ruhige Fläche; das Blaulicht färbt nur ganze Abschnitte
der Schneekante um (kein Verlauf). Braun kommt nicht vor (leuchtet auf den LEDs orange).
"""
from basis import B, GELB, HAUT, NACHTBLAU, ROT, Bild, dimmen

NAME = "bergwacht"
TITEL = "Bergwacht bringt Skifahrer ins Tal"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Oberkante des Hangs
HANG = (78, 90, 140)                           # darunter gedämpft (große Fläche)
KANTE_NAH, KANTE_FERN = (60, 120, 255), (130, 165, 255)              # Schneekante im Blaulicht
HANG_NAH = (30, 55, 190)
TANNE = (0, 95, 35)
STERN = (255, 240, 200)
STERNE = [(11, 2, 0, 51), (29, 1, 20, 85), (45, 3, 40, 51)]          # x, y, Phase, Periode (teilt 255)
TANNEN = [(20, 7), (35, 6)]                    # Fuß x, Höhe
STUFEN = [5, 10, 16, 23, 31, 40]               # ab diesen Spalten liegt der Hang je eine Zeile tiefer

HELM = (255, 255, 255)
AUGE = (50, 25, 10)
HOSE = (0, 60, 255)
SKI = (150, 150, 175)
AKJA = (255, 80, 0)
MUETZE = (0, 230, 110)
HOLM = (150, 150, 175)
SEIL = (150, 130, 90)
STAUB = (170, 180, 215)

# Retter auf Skiern (Blick nach rechts, talwärts), 5 breit: Helm, Gesicht, rote Jacke, blaue Hose, Ski.
# Der vordere greift nach hinten an die Holme, der hintere nach vorn ans Bremsseil; in der zweiten
# Haltung federn die Knie (nach jeder Stufe im Hang), die dritte ist der Gleitschritt im Tal.
VORN = [[".www.", ".hha.", ".rrr.", ".rrr.", "rrrr.", ".bbb.", ".b.b.", "sssss"],
        [".....", ".www.", ".hha.", ".rrr.", "rrrr.", ".bbb.", ".bbb.", "sssss"],
        [".www.", ".hha.", ".rrr.", ".rrr.", "rrrr.", ".bbb.", ".bb..", "sssss"]]
HINTEN = [[".www.", ".hha.", ".rrr.", ".rrr.", ".rrrr", ".bbb.", ".b.b.", "sssss"],
          [".....", ".www.", ".hha.", ".rrr.", ".rrrr", ".bbb.", ".bbb.", "sssss"],
          [".www.", ".hha.", ".rrr.", ".rrr.", ".rrrr", ".bbb.", ".bb..", "sssss"]]
# Akja von der Seite, 12 breit: Wanne (o) mit hochgezogenem Bug, darin der Skifahrer – Mütze (m),
# Gesicht (h), Rettungsdecke (g)
AKJA_BILD = [".mhgggggg...", "omhggggggg.o", "oooooooooooo", ".oooooooooo."]
FARBEN = {"w": HELM, "h": HAUT, "a": AUGE, "r": ROT, "b": HOSE, "s": SKI,
          "o": AKJA, "m": MUETZE, "g": GELB}

# Rettungswagen von der Seite, Heck links, Fahrerhaus rechts außerhalb des Bildes; Zeilen 2 bis 13.
# L Blaulicht, D verschneites Dach, t Hecktür, W Aufbau, K rotes Kreuz, S Leuchtstreifen, R Rad
WAGEN_X = 52
WAGEN = ["....LL......",
         "....LL......",
         "DDDDDDDDDDDD",
         "ttWWWWWWWWWW",
         "ttWWWWWKWWWW",
         "ttWWWWKKKWWW",
         "ttWWWWWKWWWW",
         "ttWWWWWWWWWW",
         "ttSSSSSSSSSS",
         "ttWWWWWWWWWW",
         "uuWRRRWWWWWW",
         "...RRR......"]
AUFBAU = (150, 155, 175)
DACH = (215, 225, 250)
DACH_BLAU = (110, 150, 255)
STREIFEN = (255, 50, 0)
RAD = (55, 55, 65)
STOSS = (75, 75, 90)
INNEN = (255, 185, 60)                         # Licht aus der offenen Hecktür
BLAU_AN, BLAU_AUS, BLAU_HOF = (70, 140, 255), (0, 20, 95), (0, 35, 150)

# Ablauf
START = 8                                      # die Retter erscheinen oben links
WEG_HANG, WEG_ENDE = 46, 82                    # Hang mit 1/2 Pixel je Bild, im Tal mit 1/3
IM_WAGEN = START + WEG_HANG * 2 + (WEG_ENDE - WEG_HANG) * 3          # Bild 208: alle sind drin
TUER_AUF, TUER_ZU = 26, IM_WAGEN + 2
ABFAHRT, WEG = IM_WAGEN + 8, 21                # der Wagen fährt ab und ist nach 21 Bildern fort
ANKUNFT = 19                                   # so lange setzt er am Anfang rückwärts heran


def hang_y(x):
    """Oberkante des Hangs: oben flach, dann sechs Stufen, unten der Auslauf im Tal."""
    return 8 + sum(1 for s in STUFEN if x >= s)


def wagen_dx(f):
    """Verschiebung des Wagens nach rechts (12 = ganz aus dem Bild), None = fort."""
    if f < ANKUNFT:                                                  # setzt zurück, wird langsamer
        return round(12 * (1 - (f + 1) / ANKUNFT) ** 2)
    if f < ABFAHRT:
        return 0
    if f < ABFAHRT + WEG:                                            # fährt an, wird schneller
        return round(12 * ((f - ABFAHRT + 1) / WEG) ** 2)
    return None


def weg(f):
    """Strecke der Retter seit dem Start in Pixeln."""
    t = f - START
    if t < WEG_HANG * 2:
        return t // 2
    return WEG_HANG + (t - WEG_HANG * 2) // 3


def retter(bild, x, zeilen, grenze):
    """Retter mit der Körpermitte auf dem Hang; x = linke Spalte des Körpers."""
    unten = hang_y(x + 1) - 1
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != "." and x - 1 + dx < grenze:
                bild.setze(x - 1 + dx, unten - 7 + dy, FARBEN[c])


def akja(bild, x0, grenze):
    """Der Akja sitzt Spalte für Spalte auf dem Hang auf (knickt über die Stufen)."""
    for dx in range(12):
        x = x0 + dx
        if x >= grenze:
            break
        for dy, zeile in enumerate(AKJA_BILD):
            if zeile[dx] != ".":
                bild.setze(x, hang_y(x) - 4 + dy, FARBEN[zeile[dx]])


def tanne(bild, x, hoehe):
    """Schlanke Tanne: alle drei Zeilen eine Stufe breiter, Schneehaube."""
    fuss = hang_y(x)
    for k in range(hoehe):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, fuss - hoehe + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, fuss - hoehe, KANTE)


def wagen(bild, dx, blitz, tuer):
    """Rettungswagen; tuer = Zahl der offenen Türspalten (0 bis 2)."""
    farben = {"L": BLAU_AN if blitz else BLAU_AUS, "D": DACH_BLAU if blitz else DACH, "W": AUFBAU,
              "K": ROT, "S": STREIFEN, "R": RAD, "u": STOSS}
    for dy, zeile in enumerate(WAGEN):
        for k, c in enumerate(zeile):
            if c == "t":
                if k >= 2 - tuer:                                    # offen: Innenlicht bleibt stehen
                    continue
                c = "W"
            if c != ".":
                bild.setze(WAGEN_X + dx + k, 2 + dy, farben[c])
    if blitz:                                                        # Lichthof um die Leuchte
        for k, dy in ((3, 0), (6, 0), (3, 1), (6, 1), (4, -1), (5, -1)):
            bild.setze(WAGEN_X + dx + k, 2 + dy, BLAU_HOF)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        dx = wagen_dx(f)
        blitz = dx is not None and dx < 8 and f % 10 in (0, 1, 3, 4)  # Doppelblitz, einmal je Sekunde
        licht_x = WAGEN_X + 4 + (dx or 0)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for x, hoehe in TANNEN:
            tanne(bild, x, hoehe)
        for x in range(B):                                           # Hang, im Blitz abschnittsweise blau
            y0 = hang_y(x)
            nah, fern = blitz and x >= licht_x - 13, blitz and x >= licht_x - 30
            bild.setze(x, y0, KANTE_NAH if nah else KANTE_FERN if fern else KANTE)
            for y in range(y0 + 1, 16):
                bild.setze(x, y, HANG_NAH if nah else HANG)

        tuer = 0
        if TUER_AUF <= f < TUER_ZU + 2:                              # Tür geht in zwei Schritten auf und zu
            tuer = 1 if f < TUER_AUF + 2 or f >= TUER_ZU else 2
            bild.rechteck(WAGEN_X + 2 - tuer, 5, tuer, 7, INNEN)

        if START <= f < IM_WAGEN:                                    # Retter und Akja
            s = weg(f)
            grenze = WAGEN_X + 2                                     # dahinter im Wagen verschwunden
            xv = s - 5                                               # vorderer Retter
            xa = xv - 14                                             # Akja
            xh = xa - 6                                              # hinterer Retter
            im_tal = xh >= STUFEN[-1]
            for x, haltungen in ((xh, HINTEN), (xv, VORN)):
                stufe = hang_y(x + 1) != hang_y(x - 1)               # eben über eine Stufe: Knie federn
                schritt = x >= STUFEN[-1] + 2 and (f // 6) % 2      # im Tal: Gleitschritt
                retter(bild, x, haltungen[2 if schritt else 1 if stufe else 0], grenze)
            for x, hoch in ((xh + 4, 4), (xh + 5, 3), (xv - 2, 4)):   # Bremsseil und Holm
                if 0 <= x < grenze:
                    bild.setze(x, hang_y(x) - hoch, SEIL if x < xa else HOLM)
            akja(bild, xa, grenze)
            if not im_tal and xh > 2:                                # Schnee stäubt hinter den Bremsskiern
                for k in range(2):
                    sx = xh - 3 - k * 2 - f % 2
                    bild.setze(sx, hang_y(sx) - 1 - (k + f // 2) % 2 * k, dimmen(STAUB, 1 - k * 0.35))

        if dx is not None:
            wagen(bild, dx, blitz, tuer)
        liste.append(bild)
    return liste
