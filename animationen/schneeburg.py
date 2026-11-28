"""Schneeburg: Zwei Kinder bauen aus einem Schneehaufen eine Burg – erst die Mauer, dann zwei Türme
mit Zinnen und Fensterschlitz, ein Tor und obenauf die rote Fahne. Kaum steht sie, kommt ein drittes
Kind von rechts und greift mit Schneebällen an; die beiden ducken sich hinter die Mauer und werfen
zurück, bis der Angreifer getroffen davonläuft. Vor lauter Jubel springen die zwei so hoch, dass die
Burg bei der Landung in sich zusammensackt; die Fahne kippt und fällt in den Schnee, die beiden
zucken mit den Schultern – und fangen von vorn an. Waldsaum, zwei Tannen, Mond und zwei Sterne.
Kein Text – 255 Bilder.

0–8      die Kinder kommen hinter dem Haufen hervor (A nach links, B nach rechts)
10–52    bauen: Schnee greifen, heben, aufsetzen – Mauer in vier, Türme in sechs Schüben
50–62    A hebt die Fahne aus dem Schnee und steckt sie im Sprung auf den linken Turm (59)
52–80    B läuft hinter die Mauer, gräbt das Tor (68–72) und schaut hindurch; A kommt nach (70–79)
68–78    der Angreifer kommt; 86–189 fliegen sieben Schneebälle hin und her: der erste schlägt eine
         Zinne vom rechten Turm, einer geht daneben, einer trifft die Mauer, einer A, drei treffen
         den Angreifer
193–203  der Angreifer läuft davon; A und B jubeln (190–207) und machen einen großen Satz (208–214)
215–240  die Burg sackt in sechs Stufen ein (Türme sinken, Schnee stiebt), die Fahne fällt (215–223)
243–251  die beiden schauen sich an und zucken mit den Schultern

Die Runde schließt ohne Sprung: Das letzte Bild zeigt denselben Haufen mit der Fahne daneben und
den Kindern dahinter, mit dem das erste beginnt (sie gehen dort gerade los); die Sterne funkeln im
Takt von 51 und 85 Bildern (Teiler von 255).

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel, Waldsaum und Schneefeld als waagerechte Bänder (gleiche
Spalten), zwei gleich geformte Türme, Zinnen im festen Zweiertakt, Kinder drei Spalten breit, die
Tannen am Rand angeschnitten, der Mond außerhalb der Flugbahnen, kein Schneefall.
"""
from basis import B, GELB, HAUT, PINK, ROT, WEISS, Bild, dimmen

NAME = "schneeburg"
TITEL = "Kinder bauen und verteidigen eine Schneeburg"

HIMMEL = (4, 16, 50)                           # früher Abend, gedämpft (große Fläche)
KANTE = (125, 140, 195)                        # Horizont: Schneekante, deutlich dunkler als die Burg
FELD = (78, 90, 140)                           # Schneefeld, gedämpft (große Fläche)
BURG = (235, 240, 255)
SCHATTEN = (150, 165, 215)                     # Mauer zwischen den Türmen (liegt zurück)
TOR = (0, 0, 0)
WALD = (0, 52, 26)                             # Waldsaum am Horizont: ein durchgehendes Band
MOND = (240, 230, 170)
MOND_X, MOND_Y = 54, 2                         # rechts oben, außerhalb der Flugbahnen
STERN = (255, 240, 200)
STERNE = [(28, 1, 0, 51), (40, 3, 30, 85)]     # x, y, Phase, Periode (teilen 255)
TANNE = (0, 95, 35)
STAMM = (33, 18, 7)
HAUBE = (215, 225, 250)
TANNEN = [(1, 7), (62, 9)]                     # Mitte x, Höhe
STANGE = (150, 130, 90)
HOSE = (41, 27, 15)
AUGE = (50, 25, 10)

HORIZONT = 12                                  # Zeile der Schneekante; darunter das Feld
FUSS = 14                                      # unterste Zeile der Figuren und der Burg
MITTE = 23                                     # Mitte der Burg
TURM_L, TURM_R = 12, 30                        # linke Spalte der Türme (je fünf breit)
MAUER_OBEN = 11
TURM_OBEN = [11, 9, 7, 6]                      # oberste Zeile des Turms je Baustufe
FAHNE_X = 14                                   # Stange auf dem linken Turm (Zeilen 1–4)

KIND_A = {"m": ROT, "j": (0, 110, 255), "g": GELB}                  # Mütze, Jacke, Handschuh
KIND_B = {"m": PINK, "j": (0, 190, 70), "g": (255, 120, 0)}
KIND_C = {"m": GELB, "j": (200, 40, 255), "g": (0, 220, 220)}       # der Angreifer

# Kinder (Blick nach rechts), 7 breit, Rumpf in den Spalten 2–4; m Mütze, h Gesicht, a Auge,
# j Jacke, g Handschuh, o Schnee in der Hand, W Schnee im Gesicht. Darunter zwei Zeilen Beine.
POSEN = {
    "steht": ["..mmm..", "..mmm..", "..hha..", "..jjj..", "..jjj.."],
    "bueckt": [".......", "...mmm.", "...mmm.", "..jhha.", "..jjjjg"],
    "hebt": ["..mmm..", "..mmm..", "..hha.o", "..jjjjg", "..jjj.."],
    "setzt": ["..mmm.o", "..mmm.g", "..hhaj.", "..jjj..", "..jjj.."],
    "jubel": ["g.mmm.g", ".jmmmj.", "..hha..", "..jjj..", "..jjj.."],
    "ausholen": ["o.mmm..", "g.mmm..", ".jhha..", "..jjj..", "..jjj.."],
    "wurf": ["..mmm..", "..mmm.g", "..hhaj.", "..jjj..", "..jjj.."],
    "getroffen": ["..mmm..", "..mWWW.", "..hWWW.", ".gjjjg.", "..jjj.."],
    "zuckt": ["..mmm..", "..mmm..", "gjhhajg", "..jjj..", "..jjj.."],
    "traegt": ["..mmm..", "..mmm..", "..hha..", "..jjjjg", "..jjj.."],
    "streckt": ["..mmm.g", "..mmmj.", "..hha..", "..jjj..", "..jjj.."],
}
BEINE = [["..bbb..", "..b.b.."], ["..bbb..", "...b..."]]
HOCKE = ["..bbb..", "..bbb.."]

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
A_BAUT = [10, 18, 26, 34, 42]                  # Beginn der Schübe (je 8 Bilder); aufgesetzt wird bei +6
B_BAUT = [14, 22, 30, 38, 46]
FAHNE_HOLEN, FAHNE_STEHT = 50, 59
A_HINTER = 70                                  # A läuft hinter die Mauer (da 79)
B_HINTER = 52                                  # B läuft hinter die Mauer (da 64)
TOR_AB, B_SCHAUT, B_HOCH = 68, 73, 78
C_KOMMT, C_DA = 68, 78
A_HINTEN_X, B_HINTEN_X, C_X = 17, 23, 54      # linke Spalte der Figuren (7 breit)
A_BAU_X, B_BAU_X = 5, 35
# Würfe: Abwurf, Flugdauer, von, nach, Bogenhöhe, Treffer stäubt
VON_A, VON_B, VON_C = (24, 7), (30, 7), (52, 8)
AUF_C, AUF_A = (57, 10), (20, 9)
WUERFE = [(86, 12, VON_C, (35, 5), 5, True),       # C schlägt eine Zinne vom rechten Turm
          (104, 15, VON_A, (68, 9), 5, False),     # A wirft über C hinweg (flach, unter dem Mond durch)
          (112, 13, VON_B, AUF_C, 6, True),        # B trifft C
          (138, 12, VON_C, (23, 9), 8, True),      # C trifft die Mauerkrone
          (150, 13, VON_C, AUF_A, 7, True),        # C trifft A
          (164, 13, VON_B, AUF_C, 6, True),        # B trifft C
          (176, 13, VON_A, AUF_C, 7, True)]        # A trifft C noch einmal
ZINNE_AB = 86 + 12
C_WIRFT = (86, 138, 150)
A_WIRFT = (104, 176)
B_WIRFT = (112, 164)
DUCKEN = ((91, 99), (142, 152))                # A und B hinter der Mauer
C_DUCKT = (110, 119)
C_TREFFER = ((125, 129), (177, 181), (189, 192))
A_TREFFER = (163, 167)
C_FLIEHT = 193
JUBEL, SPRUNG = 190, 208                       # Jubel; ab SPRUNG der große Satz (sieben Bilder)
EINSACKEN, STUFE = 215, 5                      # alle fünf Bilder eine Stufe (sechs Stufen)
ZUCKEN_A, ZUCKEN_B = (243, 248), (246, 251)


def tanne(bild, x, hoehe):
    """Schlanke Tanne am Waldrand: alle drei Zeilen eine Stufe breiter (höchstens fünf Spalten),
    Schneehaube, Stamm."""
    for k in range(hoehe - 1):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, HORIZONT - hoehe + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, HORIZONT - 1, STAMM)
    bild.setze(x, HORIZONT - hoehe, HAUBE)


def haufen_oben(x):
    """Oberste Zeile des Schneehaufens in Spalte x (15 = kein Schnee)."""
    d = abs(x - MITTE)
    return 11 if d <= 4 else 12 if d <= 7 else 13 if d <= 10 else 14 if d <= 12 else 15


def burg_zustand(f):
    """Baustand: Mauer links/rechts (0–2), Türme links/rechts (0–3), Tor (0–3), Stufe beim Einsacken."""
    z = {"ml": 0, "mr": 0, "tl": 0, "tr": 0, "tor": 0, "sack": 0}
    for k, start in enumerate(A_BAUT):
        if f >= start + 6:
            z["ml" if k < 2 else "tl"] = k + 1 if k < 2 else k - 1
    for k, start in enumerate(B_BAUT):
        if f >= start + 6:
            z["mr" if k < 2 else "tr"] = k + 1 if k < 2 else k - 1
    z["tor"] = max(0, min(3, (f - TOR_AB) // 2 + 1)) if f >= TOR_AB else 0
    if f >= EINSACKEN:
        z["sack"] = min(6, (f - EINSACKEN) // STUFE + 1)
    return z


def profil(z):
    """Oberste Schneezeile je Spalte (Liste über alle 64 Spalten; 15 = nichts)."""
    oben = [15] * B
    for x in range(MITTE - 12, MITTE + 13):
        links = x <= MITTE
        stufe = z["ml"] if links else z["mr"]
        if stufe == 0:
            oben[x] = haufen_oben(x)
        elif abs(x - MITTE) <= 11:
            oben[x] = min(haufen_oben(x), 12) if stufe == 1 else MAUER_OBEN
        turm = z["tl"] if links else z["tr"]
        if turm and abs(x - MITTE) in range(7, 12):
            oben[x] = TURM_OBEN[turm]
    s = z["sack"]
    if s:
        for x in range(MITTE - 12, MITTE + 13):
            d = abs(x - MITTE)
            if s <= 3:                                               # Türme sinken mit runden Köpfen
                turm = [6, 8, 10][s - 1] + (1 if d in (7, 11) else 0)
                oben[x] = turm if 7 <= d <= 11 else MAUER_OBEN if d < 7 else 14 if s >= 2 else 15
            elif s == 4:                                             # der Schnee quillt seitlich heraus
                oben[x] = 11 if d <= 9 else 12 if d <= 11 else 14
            elif s == 5:                                             # die Ecken runden sich
                oben[x] = 11 if d <= 6 else 12 if d <= 10 else 13 if d <= 11 else 14
            else:
                oben[x] = haufen_oben(x)
    return oben


def burg(bild, z, f):
    oben = profil(z)
    for x in range(B):
        if oben[x] < 15:
            turmspalte = abs(x - MITTE) >= 7
            for y in range(oben[x], FUSS + 1):
                bild.setze(x, y, BURG if turmspalte or y == oben[x] else SCHATTEN)
    for seite, x0 in (("l", TURM_L), ("r", TURM_R)):
        if z["t" + seite] == 3 and z["sack"] == 0:
            for dx in (0, 2, 4):                                     # Zinnen auf dem Turm …
                if not (seite == "r" and dx == 4 and f >= ZINNE_AB):
                    bild.setze(x0 + dx, 5, BURG)
            for x in range(MITTE - 5, MITTE, 2) if seite == "l" else range(MITTE + 1, MITTE + 6, 2):
                bild.setze(x, MAUER_OBEN - 1, BURG)                  # … und auf der Mauer
            bild.rechteck(x0 + 2, 8, 1, 2, TOR)                      # Fensterschlitz
        if z["t" + seite] and z["sack"] == 0:                        # rechte Turmkante im Schatten
            for y in range(oben[x0 + 4] - (z["t" + seite] == 3), FUSS + 1):
                if bild.hole(x0 + 4, y) == BURG:
                    bild.setze(x0 + 4, y, SCHATTEN)
    tor = max(0, z["tor"] - max(0, z["sack"] - 1))                   # beim Einsacken drückt es das Tor zu
    if tor >= 1:
        bild.setze(MITTE, FUSS, TOR)
    if tor >= 2:
        bild.rechteck(MITTE - 1, FUSS - 1, 3, 2, TOR)
    if tor >= 3:
        bild.setze(MITTE, FUSS - 2, TOR)


def fahne(bild, x, unten, f, lage=0):
    """Fahne: lage 0 aufrecht (Stange in Spalte x, unterste Zeile `unten`), 1 schräg nach links,
    2 liegend (Tuch links)."""
    if lage == 0:
        bild.rechteck(x, unten - 3, 1, 4, STANGE)
        bild.rechteck(x + 1, unten - 3, 3, 2, ROT)
        if (f // 4) % 2:                                             # flattert
            bild.setze(x + 3, unten - 2, HIMMEL if unten <= 5 else None)
    elif lage == 1:
        for k in range(4):
            bild.setze(x - k, unten - k, STANGE)
        bild.rechteck(x - 3, unten - 2, 2, 2, ROT)
    else:
        bild.rechteck(x, unten, 2, 1, STANGE)
        bild.rechteck(x - 3, unten - 1, 3, 2, ROT)


def kind(bild, x, pose, farben, spiegeln=False, dy=0, schritt=0, hinten=False):
    """Kind mit linker Spalte x. Hinter der Burg steht es eine Zeile höher (weiter weg) und ist
    unterhalb seiner Fußzeile abgeschnitten (geduckt verschwindet es hinter der Mauer)."""
    palette = {"h": HAUT, "a": AUGE, "b": HOSE, "o": WEISS, "W": WEISS, **farben}
    zeilen = POSEN[pose] + (HOCKE if pose == "bueckt" else BEINE[schritt])
    fuss = FUSS - 1 if hinten else FUSS
    for k, zeile in enumerate(zeilen):
        y = fuss - 6 + dy + k
        if y <= fuss:
            for dx, c in enumerate(zeile):
                if c != ".":
                    bild.setze(x + (6 - dx if spiegeln else dx), y, palette[c])


def bau_pose(f, schuebe):
    """Haltung beim Bauen: bücken, heben, aufsetzen (mit kleinem Hüpfer, wenn der Turm hoch ist)."""
    for k, start in enumerate(schuebe):
        t = f - start
        if 0 <= t < 8:
            if t < 3:
                return "bueckt", 0
            if t < 5 or (t == 5 and k < 2):
                return "hebt", 0
            if k < 2:                                                # Mauer: unten andrücken
                return "traegt", 0
            return "setzt" if t == 5 else "wurf", (-1 if k == 3 else -2 if k == 4 else 0) if t < 7 else 0
    return "steht", 0


def wurf_pose(f, wuerfe):
    """Haltung um einen Abwurf herum: Schnee greifen, ausholen, werfen."""
    for t0 in wuerfe:
        if t0 - 8 <= f < t0 - 4:
            return "bueckt"
        if t0 - 4 <= f < t0:
            return "ausholen"
        if t0 <= f < t0 + 3:
            return "wurf"
    return None


def hinter_mauer(f, wuerfe, zucken, versatz, treffer=None):
    """Hinter der Mauer: ducken, werfen, jubeln, am Ende ratlos. → (Haltung, gespiegelt, dy, Schritt, hinten)."""
    pose = wurf_pose(f, wuerfe)
    if treffer and treffer[0] <= f <= treffer[1]:
        return "getroffen", False, 0, 0, True
    if pose == "bueckt":                                             # taucht ab und greift Schnee
        return "steht", False, 4, 0, True
    if pose:
        return pose, False, 0, 0, True
    if any(a <= f <= b for a, b in DUCKEN):
        return "steht", False, 2, 0, True
    if SPRUNG <= f < EINSACKEN:                                      # der große Satz
        return "jubel", False, [-1, -2, -3, -3, -2, -1, 0][f - SPRUNG], 0, True
    if JUBEL <= f < SPRUNG:
        return "jubel", False, -1 if ((f + versatz) // 3) % 2 else 0, 0, True
    if EINSACKEN < f <= EINSACKEN + 5 or zucken[0] <= f <= zucken[1]:    # erschrickt; später ratlos
        return "zuckt", False, 0, 0, True
    return "steht", False, 0, 0, True


def kind_a(f):
    """→ (x, Haltung, gespiegelt, dy, Schritt, hinter der Burg)."""
    if f < 9:                                                        # kommt hinter dem Haufen hervor
        x = round(A_HINTEN_X - 12 * (f + 1) / 9)
        return x, "steht", True, 0, (f // 2) % 2, x > 8
    if f < FAHNE_HOLEN:
        pose, dy = bau_pose(f, A_BAUT)
        return A_BAU_X, pose, False, dy, 0, False
    if f < FAHNE_HOLEN + 3:                                          # bückt sich nach der Fahne
        return A_BAU_X, "bueckt", True, 0, 0, False
    if f < FAHNE_HOLEN + 5:
        return A_BAU_X, "traegt", False, 0, 0, False
    if f < FAHNE_HOLEN + 7:
        return A_BAU_X + f - (FAHNE_HOLEN + 4), "traegt", False, 0, f % 2, False
    if f < FAHNE_HOLEN + 13:                                         # Sprung: steckt die Fahne auf
        dy = [-1, -2, -3, -2, -1, 0][f - (FAHNE_HOLEN + 7)]
        return A_BAU_X + 2, "streckt" if f <= FAHNE_STEHT else "steht", False, dy, 0, False
    if f < A_HINTER:
        return A_BAU_X + 2, "jubel", False, -1 if (f // 2) % 2 else 0, 0, False
    if f < A_HINTER + 10:                                            # läuft hinter die Mauer
        x = A_BAU_X + 2 + f - (A_HINTER - 1)
        return x, "steht", False, 0, (f // 2) % 2, x >= 8
    return (A_HINTEN_X,) + hinter_mauer(f, A_WIRFT, ZUCKEN_A, 0, A_TREFFER)


def kind_b(f):
    if f < 9:
        x = round(B_HINTEN_X + 12 * (f + 1) / 9)
        return x, "steht", False, 0, (f // 2) % 2, x < 32
    if f < B_HINTER:
        pose, dy = bau_pose(f, B_BAUT)
        return B_BAU_X, pose, True, dy, 0, False
    if f <= B_HINTER + 12:                                           # läuft hinter die Mauer
        x = B_BAU_X - (f - B_HINTER)
        return x, "steht", True, 0, (f // 2) % 2, x <= 32
    if f < B_HOCH + 3:                                               # taucht ab und gräbt das Tor
        dy = min(4, f - (B_HINTER + 12)) if f < B_HOCH else (B_HOCH + 2 - f) * 2
        return B_HINTEN_X, "steht", f < B_HOCH, dy, 0, True
    pose, spiegeln, dy, schritt, hint = hinter_mauer(f, B_WIRFT, ZUCKEN_B, 3)
    return B_HINTEN_X, pose, spiegeln or f >= 238, dy, schritt, hint   # am Ende schaut B zu A


def kind_c(f):
    if f < C_KOMMT or f >= C_FLIEHT + 12:
        return None
    if f < C_DA:
        return 64 - (f - C_KOMMT), "steht", True, 0, (f // 2) % 2, False
    if f >= C_FLIEHT:                                                # läuft mit erhobenen Armen davon
        return round(C_X + 1 + (f - C_FLIEHT + 1) * 1.5), "jubel", False, 0, f % 2, False
    for a, b in C_TREFFER:
        if a <= f <= b:
            return C_X + 1, "getroffen", True, 0, 0, False
    if C_DUCKT[0] <= f <= C_DUCKT[1]:
        return C_X, "bueckt", True, 0, 0, False
    pose = wurf_pose(f, C_WIRFT)
    return C_X, pose or "steht", True, 0, 0, False


def ball(t, n, von, nach, hoch):
    a = t / n
    return (von[0] + (nach[0] - von[0]) * a,
            von[1] + (nach[1] - von[1]) * a - 4 * hoch * a * (1 - a))


STAUB = [(-1, -1), (1, -1), (0, -1.5), (-1.5, 0.3), (1.5, 0.3)]


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        for x, y, phase, periode in STERNE:                          # zwei Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(MOND_X, MOND_Y, 2.2, MOND)
        bild.rechteck(0, HORIZONT - 2, B, 2, WALD)
        for x, hoehe in TANNEN:
            tanne(bild, x, hoehe)
        bild.rechteck(0, HORIZONT, B, 1, KANTE)
        bild.rechteck(0, HORIZONT + 1, B, 3, FELD)
        z = burg_zustand(f)
        a, b, c = kind_a(f), kind_b(f), kind_c(f)
        kinder = [(a, KIND_A), (b, KIND_B)] + ([(c, KIND_C)] if c else [])
        # Fahne liegt im Schnee (bis A sie aufhebt und wieder, wenn sie gefallen ist)
        if f < FAHNE_HOLEN + 3 or f >= EINSACKEN + 9:
            fahne(bild, 4, FUSS, f, lage=2)
        for (x, pose, spiegeln, dy, schritt, hint), farben in kinder:
            if hint:
                kind(bild, x, pose, farben, spiegeln, dy, schritt, hinten=True)
        burg(bild, z, f)
        if B_SCHAUT <= f < B_HOCH:                                   # B schaut durchs Tor
            bild.rechteck(MITTE - 1, FUSS - 1, 3, 1, KIND_B["m"])
            bild.rechteck(MITTE - 1, FUSS, 3, 1, HAUT)
            bild.setze(MITTE + 1, FUSS, AUGE)
        if FAHNE_STEHT <= f < EINSACKEN:
            fahne(bild, FAHNE_X, 4, f)
        for (x, pose, spiegeln, dy, schritt, hint), farben in kinder:
            if not hint:
                kind(bild, x, pose, farben, spiegeln, dy, schritt)
        if FAHNE_HOLEN + 3 <= f < FAHNE_STEHT:                       # A trägt die Fahne
            hand = FUSS - 6 + a[3] + (0 if a[1] == "streckt" else 3)
            fahne(bild, a[0] + 6 + (1 if a[1] == "streckt" else 0), hand - 1, f)
        if EINSACKEN <= f < EINSACKEN + 9:                           # die Fahne kippt und fällt
            t = f - EINSACKEN
            if t < 3:
                fahne(bild, FAHNE_X - 1, 5, f, lage=1)
            elif t < 5:
                fahne(bild, FAHNE_X - 3, 7 + (t - 3) * 2, f, lage=1)
            else:
                fahne(bild, [9, 7, 5, 4][t - 5], [10, 12, 13, 14][t - 5], f, lage=2)
        for t0, n, von, nach, hoch, staubt in WUERFE:
            t = f - t0
            if 0 <= t < n:
                if t:                                                # kurzer Schweif
                    x, y = ball(t - 1, n, von, nach, hoch)
                    bild.setze(round(x) + (nach[0] < von[0]), round(y) + 1, dimmen(WEISS, 0.4))
                x, y = ball(t, n, von, nach, hoch)
                bild.rechteck(round(x), round(y), 2, 2, WEISS)
            elif staubt and n <= t < n + 3:
                k = t - n
                for dx, dy in STAUB:
                    bild.setze(nach[0] + dx * (k + 1), nach[1] + dy * (k + 1), dimmen(WEISS, (1, 0.7, 0.45)[k]))
        if 0 <= f - ZINNE_AB < 4:                                    # die abgeschlagene Zinne fällt
            bild.setze(TURM_R + 5 + (f > ZINNE_AB), 6 + 2 * (f - ZINNE_AB), BURG)
        if f >= EINSACKEN and z["sack"] < 6:                         # Schnee stiebt zu beiden Seiten
            u = (f - EINSACKEN) % STUFE
            for seite in (-1, 1):
                if u < 3:
                    bild.setze(MITTE + seite * (13 + u), 13 - u, dimmen(WEISS, (0.9, 0.7, 0.45)[u]))
                if 1 <= u < 3:
                    bild.setze(MITTE + seite * (14 + u), 12, dimmen(WEISS, 0.45))
                if z["sack"] == 1 and u < 3:                         # die Zinnen purzeln herunter
                    bild.setze(MITTE + seite * (13 + u // 2), 6 + 2 * u, BURG)
                    bild.setze(MITTE + seite * 5, 6 + 2 * u, BURG)
        liste.append(bild)
    return liste
