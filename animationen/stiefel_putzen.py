"""Stiefel putzen: Am Abend vor dem 6. Dezember sitzt ein Kind in der Stube auf dem Hocker und
putzt seine braunen Stiefel, bis der Dreck weg ist und sie glänzen. Dann trägt es sie durch die
Haustür hinaus, stellt sie auf die verschneite Schwelle und geht schlafen, das Licht geht aus.
Nachts stehen Mond und Sterne über dem Haus; der Nikolaus kommt nur als dunkler Schatten mit
goldenem Glanz an Stab und Mitra, es glitzert über den Stiefeln, und er zieht weiter (seine Spur
bleibt im Schnee). Am Morgen wird es hell, das Kind kommt im Schlafanzug heraus: Die Stiefel sind
voller Mandarinen, Nüsse und Schokolade, und es springt vor Freude. 255 Bilder; die Runde blendet
am Ende kurz ab und am Anfang wieder auf, so schließt sie ohne Sprung.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Stubenwand und Hauswand, ein Fenster und
eine Lampe, das Kind drei Spalten breit, die Stiefel ein Paar aus gleichen Spalten, drei Sterne.
"""
from basis import B, GELB, GOLD, HAUT, HELLBRAUN, ROT, Bild, dimmen

NAME = "stiefel_putzen"
TITEL = "Stiefel putzen für den Nikolaus"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
WAND_HELL = (0, 34, 26)                        # Stube bei Lampenlicht: dunkelgrün (das braune Holz hebt sich ab)
WAND_DUNKEL = (0, 11, 9)                       # Stube nachts
TEPPICH = (90, 0, 28)
HOLZ = HELLBRAUN                               # Hocker, Tür, Stiefel: sehr dunkel (Braun leuchtet sonst orange)
LEDER = HELLBRAUN
SOHLE = (40, 40, 48)
DRECK = (80, 80, 80)
GLANZ = (230, 225, 255)
FASSADE = (85, 85, 105)                        # weiß verputzte Hauswand, gedämpft
LICHT = (120, 85, 10)                          # warmes Licht in der offenen Tür
LICHT_SCHNEE = (235, 205, 130)
KANTE = (190, 200, 235)                        # Schneedecke
SCHNEE = (100, 110, 155)
SPUR = (95, 105, 150)
SIMS = (190, 200, 235)                         # Schnee auf dem Fenstersims
LAMPE_AN, LAMPE_AUS = GOLD, (40, 25, 0)
KABEL = (40, 40, 55)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(40, 2, 0, 34), (50, 1, 11, 51), (45, 6, 23, 34)]           # x, y, Phase, Periode
SCHATTEN = (26, 26, 72)                        # der Nikolaus: nur ein Schatten …
GLANZ_GOLD = GOLD                              # … mit goldenem Glanz an Stab und Mitra
HAAR = (255, 190, 30)
AUGE = (50, 25, 10)
PULLI, HOSE, PANTOFFEL = ROT, (0, 40, 130), (200, 200, 215)          # abends
PYJAMA, FUSS = (0, 110, 255), (255, 0, 160)                          # morgens: Schlafanzug, Hausschuhe
TUCH = GELB
MANDARINE = (255, 105, 0)
NUSS = (66, 38, 9)
SCHOKO_GOLD = (255, 200, 0)
SCHOKO_ROT = (220, 0, 40)

# Himmel in deutlichen Stufen: Abend, Dämmerung, Nacht, Morgengrauen, Tag
ABEND = (22, 12, 62)
DAEMMERUNG = (10, 6, 40)
NACHT = (0, 0, 22)
GRAUEN = (24, 8, 54)
FRUEH = (50, 35, 105)
TAG = (30, 75, 150)

# ── Orte ───────────────────────────────────────────────────────────
STUBE_BIS = 28                                 # x < 28: Stube; 28…34 Hauswand mit Tür; danach draußen
FASSADE_X, FASSADE_B = 28, 7
TUER_X, TUER_Y, TUER_B = 29, 4, 4
FENSTER_X, FENSTER_Y = 19, 2                   # Fenster 5×4 in der Stubenwand
LAMPE_X = 12
HOCKER_X = 3
BODEN = 14                                     # erste Zeile von Teppich bzw. Schnee
PLATZ_STUBE = (13, 19)                         # wo die Stiefel in der Stube stehen
PLATZ_DRAUSSEN = (36, 42)                      # … und vor der Tür
SCHOSS = (8, 4)                                # Stiefel auf dem Schoß (x, oberste Zeile)

# ── Ablauf ─────────────────────────────────────────────────────────
EIN, AUS = 6, 249                              # Aufblenden bis, Abblenden ab
PUTZ_A, PUTZ_B, PUTZ_ENDE = 0, 31, 61          # erst den einen, dann den anderen Stiefel
AUFSTEHEN, HOLT, TRAEGT = 68, 80, 82           # steht auf, nimmt die Stiefel, trägt sie hinaus
DRAUSSEN, ABSTELLEN, ZURUECK = 104, 106, 110
TUER_AUF1, TUER_ZU1 = 95, 122
INS_BETT, LICHT_AUS = 147, 150
NIKO_KOMMT, NIKO_STEHT, NIKO_GEHT, NIKO_WEG = 140, 158, 176, 194
NIKO_X = 47
MOND_X = 60                                    # rechts vom Nikolaus, er verdeckt ihn nicht
LICHT_AN, KIND_KOMMT, TUER_AUF2, JUBEL = 197, 200, 218, 229

# ── Figuren ────────────────────────────────────────────────────────
# Stiefel (Spitze nach rechts): s Leder, o Sohle, d Dreck, g Glanz
STIEFEL = ["sss..", "sgs..", "sss..", "dss..", "ssdsg", "ooooo"]
# Füllung über dem Schaft, eine Spalte links vom Stiefel beginnend: o Mandarine, n Nuss,
# c goldene, r rote Schokolade
FUELLE = [["...c.", ".ooc.", "noocn"], [".r...", "nrroo", ".rnoo"]]
# Kind (Blick nach rechts): h Haar, s Haut, a Auge, p Pulli, b Hose, f Pantoffel
SITZT = [".hhh..", ".hsa..", ".hss..", ".pppps", ".ppp..", ".ppp..", ".bbbbb", ".....b", ".....b",
         "....ff"]
STEHT = [".hhh.", ".hsa.", ".hss.", ".ppp.", ".ppp.", ".ppp.", ".bbb.", ".b.b.", ".f.f."]
GEHT = [".hhh.", ".hsa.", ".hss.", ".ppp.", ".ppp.", ".ppp.", ".bbb.", "..b..", "..f.."]
TRAEGT_ARM = [(4, 4, "p"), (4, 5, "s")]        # Arm nach vorn, die Stiefel hängen an der Hand
JUBELT = ["s...s", "p...p", "phhhp", ".hsa.", ".hss.", ".ppp.", ".ppp.", ".ppp.", ".bbb.", ".b.b.",
          ".f.f."]
JUBELT2 = ["s...s", ".p.p.", ".hhh.", ".hsa.", ".hss.", ".ppp.", ".ppp.", ".ppp.", ".bbb.", ".b.b.",
           ".f.f."]
# Nikolaus als Schatten (Blick nach links): s Schatten, g Glanz an der Krümme, m an der Mitra
NIKOLAUS = ["gg.......", "g.g..m...", "..g.sss..", "..s.sss..", "..s.sss..", "..sssssss",
            "..s.sssss", "..s.sssss", "..s.sssss", "..s.sssss", "..s.sssss", "..s.sssss",
            "..s.ss.ss"]
NIKOLAUS_SCHRITT = "..s..sss."


def himmel(f):
    if f < 112:
        return ABEND
    if f < 120:
        return DAEMMERUNG
    if f < 188:
        return NACHT
    if f < 196:
        return GRAUEN
    if f < 204:
        return FRUEH
    return TAG


def stiefel(bild, x, y, putz=1.0):
    """Ein Stiefel; putz 0 = schmutzig, 1 = blank (Glanz)."""
    farben = {"s": LEDER, "o": SOHLE, "d": DRECK if putz < 0.5 else LEDER,
              "g": GLANZ if putz >= 0.8 else LEDER}
    bild.figur(x, y, STIEFEL, farben)


def fuelle(bild, i, x, y, zeilen):
    farben = {"o": MANDARINE, "n": NUSS, "c": SCHOKO_GOLD, "r": SCHOKO_ROT}
    muster = FUELLE[i]
    for k in range(3 - zeilen, 3):
        bild.figur(x - 1, y - 3 + k, [muster[k]], farben)


def funkeln(bild, x, y, farbe=GLANZ):
    """Kleiner Stern aus fünf Punkten."""
    bild.setze(x, y, farbe)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(x + dx, y + dy, dimmen(farbe, 0.5))


def kind_farben(morgens):
    if morgens:
        return {"h": HAAR, "s": HAUT, "a": AUGE, "p": PYJAMA, "b": PYJAMA, "f": FUSS}
    return {"h": HAAR, "s": HAUT, "a": AUGE, "p": PULLI, "b": HOSE, "f": PANTOFFEL}


def stube(bild, f, hell):
    wand = WAND_HELL if hell else WAND_DUNKEL
    bild.rechteck(0, 0, STUBE_BIS, BODEN, wand)
    bild.rechteck(0, BODEN, STUBE_BIS, 16 - BODEN, TEPPICH)
    bild.rechteck(FENSTER_X, FENSTER_Y, 5, 4, himmel(f))             # Fenster zeigt die Tageszeit
    bild.rechteck(FENSTER_X + 2, FENSTER_Y, 1, 4, wand)              # Fensterkreuz
    bild.rechteck(FENSTER_X - 1, FENSTER_Y + 4, 7, 1, SIMS)
    bild.rechteck(LAMPE_X, 0, 1, 2, KABEL)                           # Hängelampe
    bild.rechteck(LAMPE_X - 1, 2, 3, 1, LAMPE_AN if hell else LAMPE_AUS)
    if hell:
        bild.setze(LAMPE_X, 3, GELB)
    bild.rechteck(HOCKER_X, 10, 4, 1, HOLZ)                          # Hocker
    bild.rechteck(HOCKER_X, 11, 1, 3, HOLZ)
    bild.rechteck(HOCKER_X + 3, 11, 1, 3, HOLZ)


def haus(bild, f, tuer_auf, hell):
    bild.rechteck(FASSADE_X, 0, FASSADE_B, BODEN, FASSADE)
    bild.rechteck(FASSADE_X - 1, 0, FASSADE_B + 3, 1, KANTE)          # Dachvorsprung mit Schnee
    if tuer_auf:
        bild.rechteck(TUER_X, TUER_Y, TUER_B, BODEN - TUER_Y, LICHT if hell else WAND_DUNKEL)
        if hell:                                                    # Lichtschein auf dem Schnee
            bild.rechteck(TUER_X, BODEN, 8, 1, LICHT_SCHNEE)
    else:
        bild.rechteck(TUER_X, TUER_Y, TUER_B, BODEN - TUER_Y, HOLZ)
        bild.setze(TUER_X + 3, 9, GOLD)                              # Türknauf


def draussen(bild, f):
    x0 = FASSADE_X + FASSADE_B
    bild.rechteck(x0, 0, B - x0, BODEN, himmel(f))
    if 122 <= f < 190:
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    if 120 <= f < 196:
        bild.kreis(MOND_X, 3, 2.2, MOND if f < 188 else dimmen(MOND, 0.5))
    bild.rechteck(FASSADE_X, BODEN, B - FASSADE_X, 1, KANTE)
    bild.rechteck(FASSADE_X, BODEN + 1, B - FASSADE_X, 1, SCHNEE)
    if f >= NIKO_KOMMT:                                             # Spur des Nikolaus im Schnee
        for x in range(NIKO_X + 3, B, 3):
            if f >= NIKO_KOMMT + (B - x) or f >= NIKO_GEHT:
                bild.setze(x, BODEN, SPUR)


def nikolaus(bild, f):
    if not NIKO_KOMMT <= f < NIKO_WEG:
        return
    if f < NIKO_STEHT:
        x, geht = B - (f - NIKO_KOMMT), True
    elif f < NIKO_GEHT:
        x, geht = NIKO_X, False
    else:
        x, geht = NIKO_X + (f - NIKO_GEHT), True
    figur = list(NIKOLAUS)
    if geht and (f // 3) % 2:
        figur[-1] = NIKOLAUS_SCHRITT
    funkelt = (f // 2) % 3 != 0
    bild.figur(x, 1, figur, {"s": SCHATTEN, "g": GLANZ_GOLD if funkelt else dimmen(GLANZ_GOLD, 0.5),
                             "m": GLANZ_GOLD if not funkelt else dimmen(GLANZ_GOLD, 0.5)},
               spiegeln=f >= NIKO_GEHT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        hell = f < LICHT_AUS or f >= LICHT_AN
        morgens = f >= INS_BETT
        tuer_auf = TUER_AUF1 <= f < TUER_ZU1 or TUER_AUF2 <= f
        stube(bild, f, hell)
        draussen(bild, f)
        haus(bild, f, tuer_auf, hell)
        farben = kind_farben(morgens)

        # Stiefel
        if f < PUTZ_B:                                              # der erste auf dem Schoß
            putz = (f - PUTZ_A) / (PUTZ_B - PUTZ_A - 4)
            stiefel(bild, *SCHOSS, putz)
            stiefel(bild, PLATZ_STUBE[1], BODEN - 6, 0)
        elif f < PUTZ_ENDE:                                         # der zweite
            putz = (f - PUTZ_B) / (PUTZ_ENDE - PUTZ_B - 4)
            stiefel(bild, PLATZ_STUBE[0], BODEN - 6, 1)
            stiefel(bild, *SCHOSS, putz)
        elif f < HOLT:
            for x in PLATZ_STUBE:
                stiefel(bild, x, BODEN - 6, 1)
        elif f >= ABSTELLEN:
            for i, x in enumerate(PLATZ_DRAUSSEN):
                zeilen = 0
                for k in range(3):                                  # Füllung kommt Zeile für Zeile
                    if f >= NIKO_STEHT + 4 + i * 6 + k * 2:
                        zeilen = k + 1
                fuelle(bild, i, x, BODEN - 6, zeilen)
                stiefel(bild, x, BODEN - 6, 1)
            if f >= NIKO_STEHT + 18:                                # eine Mandarine kullert daneben
                bild.rechteck(PLATZ_DRAUSSEN[1] + 6, BODEN - 2, 2, 2, MANDARINE)
            if NIKO_STEHT <= f < NIKO_GEHT:                         # es glitzert über den Stiefeln
                for k in range(2):
                    sx = PLATZ_DRAUSSEN[0] + (f * 5 + k * 7) % 12
                    sy = 3 + (f + k * 2) % 4
                    bild.setze(sx, sy, GOLD if k else GLANZ)
        # Kind
        if f < AUFSTEHEN:
            bild.figur(HOCKER_X - 1, 4, SITZT, farben)
            if f < PUTZ_ENDE:                                       # putzt mit dem Tuch
                ty = SCHOSS[1] + (0, 1, 2, 3, 2, 1)[(f // 2) % 6]
                bild.rechteck(SCHOSS[0], ty, 2, 1, TUCH)
                bild.setze(SCHOSS[0] - 1, min(ty + 1, 7), HAUT)
            for ende in (PUTZ_B - 4, PUTZ_ENDE - 4):                 # blank: es funkelt
                if 0 <= f - ende < 5:
                    funkeln(bild, SCHOSS[0] + 1, SCHOSS[1] + 1)
        elif f < HOLT:
            x = HOCKER_X - 1 + round((f - AUFSTEHEN) * 7 / (HOLT - AUFSTEHEN))
            bild.figur(x, 5, GEHT if (f // 3) % 2 and f > AUFSTEHEN + 1 else STEHT, farben)
        elif f < ZURUECK:
            if f < DRAUSSEN:
                x = 9 + round((f - TRAEGT) * 22 / (DRAUSSEN - TRAEGT)) if f >= TRAEGT else 9
                figur = GEHT if (f // 3) % 2 and f >= TRAEGT else STEHT
            else:
                x, figur = 31, STEHT
            bild.figur(x, 5, figur, farben)
            if f < ABSTELLEN:
                for dx, dy, c in TRAEGT_ARM:
                    bild.setze(x + dx, 5 + dy, farben[c])
                stiefel(bild, x + 4, 7, 1)
        elif f < INS_BETT:                                          # zurück ins Haus und ins Bett
            x = 31 - round((f - ZURUECK) * 37 / (INS_BETT - ZURUECK))
            bild.figur(x, 5, GEHT if (f // 3) % 2 else STEHT, kind_farben(False), spiegeln=True)
        elif f >= KIND_KOMMT:
            if f < JUBEL:
                x = -6 + round((f - KIND_KOMMT) * 36 / (JUBEL - KIND_KOMMT))
                bild.figur(x, 5, GEHT if (f // 3) % 2 else STEHT, farben)
            else:
                t = f - JUBEL
                if t < 3:
                    bild.figur(30, 5, STEHT, farben)
                else:
                    hoch = (t // 3) % 2
                    bild.figur(30, 3 - hoch, JUBELT if hoch else JUBELT2, farben)
        # Nikolaus
        nikolaus(bild, f)

        # Auf- und Abblenden an der Nahtstelle der Runde
        if f < EIN or f >= AUS:
            k = f / EIN if f < EIN else (254 - f) / (254 - AUS)          # Bild 254 und 0 schwarz
            bild.px = [[dimmen(p, k) for p in zeile] for zeile in bild.px]
        liste.append(bild)
    return liste
