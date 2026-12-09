"""Stiefel putzen: Am Abend vor dem 6. Dezember kniet ein Kind in der Stube vor seinen zwei großen
blauen Winterstiefeln und wischt mit dem Lappen erst den einen, dann von der anderen Seite den
zweiten sauber – der Dreck verschwindet, die Stiefel blitzen. Das Kind geht schlafen, das Licht
geht aus, im Fenster steht der Mond. Der Nikolaus kommt mit Mitra und Stab herein und wirft
Zuckerstange, Stern, Mandarine und Apfel im Bogen in die Stiefel, dann geht er wieder. Es wird
hell, die Sonne steht im Fenster, das Kind kommt im Schlafanzug und hüpft vor Freude vor den
vollen Stiefeln. 255 Bilder; die Runde blendet am Ende ins Schwarze und am Anfang wieder auf, so
schließt sie ohne Sprung (der Schnitt ist die Nacht zum nächsten Abend).

Sparsam gezeichnet (09.12.2026, Neubau): Die Matrix speichert nur 80 KB je Animation, jedes Bild
wird einzeln und spaltenweise komprimiert. Darum eine einzige Stube aus zwei Flächen (Wand, Boden)
mit einem Fenster als Uhr (Mond, Stern, Sonne), die zwei Stiefel sind gleich und stehen die ganze
Runde am selben Platz, es ist immer nur eine Figur im Bild. Die Stiefel sind blau statt braun:
Braun wäre auf den LEDs dunkles Orange und vor der dunklen Wand kaum zu sehen.
"""
from basis import B, GELB, GOLD, GRUEN, HAUT, ORANGE, ROT, WEISS, Bild, dimmen

NAME = "stiefel_putzen"
TITEL = "Stiefel putzen für den Nikolaus"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
# Licht in der Stube: Wand, Boden, Himmel im Fenster, Fensterrahmen, Lampenschirm
LICHT = {"abend": ((0, 42, 30), (70, 28, 0), (0, 0, 80), (150, 150, 170), GOLD),             # Lampe an
         "halb": ((0, 26, 18), (44, 18, 0), (0, 0, 80), (90, 90, 110), (110, 60, 0)),        # Lampe geht aus
         "nacht": ((0, 0, 14), (30, 12, 0), (0, 0, 60), (56, 58, 80), (36, 36, 52)),
         "frueh": ((10, 14, 30), (44, 18, 0), (130, 30, 80), (100, 100, 120), (50, 50, 66)),  # Morgenrot
         "morgen": ((22, 52, 80), (80, 34, 4), (50, 140, 235), (200, 205, 225), (120, 120, 140))}
BIRNE = (255, 230, 140)
LAMPE_X = 60                                   # Deckenlampe rechts oben
MOND = (240, 230, 170)
STERN = (255, 240, 200)
FX, FY = 3, 1                                  # Fenster: linke obere Ecke (13 breit, 10 hoch)

STIEFEL = (0, 70, 255)                         # sauber: kräftiges Blau
STIEFEL_MATT = (0, 38, 130)                    # schmutzig: stumpf
SOHLE = (0, 30, 120)
PELZ = (200, 210, 240)                         # Stulpe
PELZ_MATT = (100, 100, 112)
DRECK = (120, 60, 0)
GLANZ = (150, 200, 255)
LAPPEN = WEISS
HAAR = GELB
PULLI = ROT
HOSE = (0, 150, 60)
AUGE = (50, 25, 10)
PYJAMA = (0, 215, 150)

# ── Stiefel (Spitze nach rechts), 8 breit, 8 hoch; stehen auf Zeile 13 ─────────────────────
STIEFEL_FORM = ["cccccc..", ".bbbb...", ".bbbb...", ".bbbb...", ".bbbb...", ".bbbbbb.", ".bbbbbbb", ".sssssss"]
STIEFEL_A, STIEFEL_B, STIEFEL_Y = 34, 43, 6
FLECKEN = [(2, 2), (4, 3), (2, 5), (6, 6)]     # Dreck, von oben nach unten weggewischt
WISCH = [8, 9, 10, 11, 10, 9]                  # Zeile des Lappens: auf und ab am Schaft
SAUBER = 28                                    # so viele Bilder Wischen, bis der Stiefel blitzt

# Gaben: (Stiefel, Farbe im Flug, Pixel im Stiefel)
GABEN = [("A", ROT, [(35, 5, ROT), (35, 4, WEISS), (35, 3, ROT), (36, 2, WEISS), (37, 3, ROT)]),      # Zuckerstange
         ("B", GELB, [(45, 2, GELB), (44, 3, GELB), (45, 3, WEISS), (46, 3, GELB), (45, 4, GELB),
                      (45, 5, GOLD)]),                                                                # Stern am Stiel
         ("A", ORANGE, [(38, 4, ORANGE), (39, 4, ORANGE), (38, 5, ORANGE), (39, 5, ORANGE),
                        (39, 3, GRUEN)]),                                                             # Mandarine mit Blatt
         ("B", ROT, [(47, 4, ROT), (48, 4, ROT), (47, 5, ROT), (48, 5, ROT), (47, 3, GRUEN)])]         # Apfel mit Stiel

# ── Kind (Blick nach rechts): h Haar, f Gesicht, a Auge, p Pulli, t Hose, w Socken, s Hand ──
KNIET = [".hhhh..", "hhhhh..", "hhfaf..", ".ffff..", ".pppp..", ".pppp..", ".pppp..", ".tttttt", "wwttttt"]
STEHT = [".hhhh", "hhhhh", "hhfaf", ".ffff", ".ppp.", "ppppp", "ppppp", ".ppp.", ".ttt.", ".t.t.", ".w.w."]
SCHRITT = STEHT[:9] + ["..t..", "..w.."]
JUBEL = ["..hhhh.", ".hhhhh.", "shhfafs", "p.ffffp", ".ppppp.", "..ppp..", "..ppp..", "..ppp..", "..ttt..",
         "..t.t..", "..w.w.."]
KLEIDER = {"h": HAAR, "f": HAUT, "a": AUGE, "p": PULLI, "t": HOSE, "w": WEISS, "s": HAUT}
NACHTZEUG = {"h": HAAR, "f": HAUT, "a": AUGE, "p": PYJAMA, "t": PYJAMA, "w": HAUT, "s": HAUT}

# ── Nikolaus (Blick nach rechts): Stab hinten, Mitra rot mit Gold, weißer Bart, roter Mantel ──
NIKOLAUS = [".g...g...", "g.g.rgr..", "g..rrgrr.", "g..ggggg.", "g..wffaf.", "g..wwwww.", "g.rrwwwrr",
            "grrrrwrrr", "g.rrrrrrr", "g.rrrrrrr", "g.rrrrrrr", "g.rrrrrrr", "g.wwwwwww"]
NIKOLAUS_SCHRITT = NIKOLAUS[:12] + ["g.rrrrrrr", "g.wwwwwww"]         # ein Pixel größer: er schreitet
NIK_FARBEN = {"g": GOLD, "r": ROT, "w": WEISS, "f": HAUT, "a": AUGE}

# ── Ablauf ─────────────────────────────────────────────────────────
PUTZ_A, AUF_A, GEHT, PUTZ_B, AUF_B, AB = 0, 36, 39, 52, 88, 95
HALB, NACHT = 103, 106
NIK_KOMMT, WURF, WURF_TAKT, NIK_GEHT = 108, 127, 12, 178
NIK_X, NIK_TEMPO = 17, 1.5                     # dort bleibt er stehen (das Fenster mit dem Mond bleibt frei)
FRUEH, MORGEN, KIND_KOMMT, STAUNT, FREUDE, AUS = 198, 204, 207, 214, 219, 251
KIND_X = 52                                    # Platz des Kindes rechts neben den Stiefeln
HUPF = [0, 1, 2, 2, 1, 0, 0, 0]                # hüpfen, kurz stehen


def licht(f):
    if f < HALB:
        return "abend"
    if f < NACHT:
        return "halb"
    if f < FRUEH:
        return "nacht"
    return "frueh" if f < MORGEN else "morgen"


def stube(bild, f):
    """Wand, Boden und das Fenster, an dem man die Tageszeit sieht."""
    art = licht(f)
    wand, boden, himmel, rahmen, schirm = LICHT[art]
    bild.rechteck(0, 0, B, 14, wand)
    bild.rechteck(0, 14, B, 2, boden)
    bild.rechteck(FX, FY, 13, 10, rahmen)
    bild.rechteck(FX + 1, FY + 1, 11, 8, himmel)
    bild.rechteck(FX + 6, FY + 1, 1, 8, rahmen)                      # Mittelsprosse
    if art in ("abend", "halb"):
        bild.rechteck(FX + 2, FY + 5, 2, 2, MOND)                    # Mond steht noch tief
    elif art == "nacht":
        bild.rechteck(FX + 9, FY + 2, 2, 2, MOND)                    # … und ist weitergewandert
        bild.setze(FX + 3, FY + 3, dimmen(STERN, 1.0 if f % 32 < 20 else 0.5))
    elif art == "morgen":
        bild.rechteck(FX + 2, FY + 5, 3, 3, GELB)                    # Sonne
        bild.rechteck(FX + 1, FY + 6, 5, 1, GELB)
    bild.rechteck(LAMPE_X - 1, 0, 3, 1, schirm)                      # Deckenlampe: nur zwei Zeilen hoch,
    bild.rechteck(LAMPE_X - 2, 1, 5, 1, schirm)                      # damit das Kind darunter durchgeht
    if art == "abend":
        bild.rechteck(LAMPE_X - 1, 1, 3, 1, BIRNE)                   # sie brennt


def stiefel(bild, x0, flecken, sauber):
    """Ein Stiefel; flecken = wie viele Dreckflecken noch dran sind."""
    farben = ({"c": PELZ, "b": STIEFEL, "s": SOHLE} if sauber else
              {"c": PELZ_MATT, "b": STIEFEL_MATT, "s": SOHLE})
    bild.figur(x0, STIEFEL_Y, STIEFEL_FORM, farben)
    for dx, dy in FLECKEN[len(FLECKEN) - flecken:]:
        bild.setze(x0 + dx, STIEFEL_Y + dy, DRECK)
    if sauber:
        bild.setze(x0 + 2, STIEFEL_Y + 2, GLANZ)                     # Glanzlicht am Schaft


def blitz(bild, x, y, t):
    """Der saubere Stiefel blitzt: Kreuz und Punkt im Wechsel."""
    bild.setze(x, y, WEISS)
    if t % 4 < 2:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, WEISS)


def putzt(bild, x0, t, von_rechts):
    """Das Kind kniet und wischt mit dem Lappen am Schaft auf und ab."""
    bild.figur(x0, 5, KNIET, KLEIDER, spiegeln=von_rechts)
    if t >= SAUBER + 2:                                              # fertig: Arm ruht
        return
    r = -1 if von_rechts else 1
    schulter = x0 + (1 if von_rechts else 5)
    zeile = WISCH[t % len(WISCH)]
    bild.linie(schulter, 9, schulter + 3 * r, zeile, PULLI)
    bild.setze(schulter + 4 * r, zeile, HAUT)
    for k in (5, 6):
        bild.setze(schulter + k * r, zeile - 1, LAPPEN)
        bild.setze(schulter + k * r, zeile, LAPPEN)


def flecken(t):
    """Dreckflecken, die nach t Bildern Wischen noch übrig sind."""
    return max(0, len(FLECKEN) - max(0, t) // 7) if t < SAUBER else 0


def nikolaus(bild, f):
    """Der Nikolaus kommt von links, wirft vier Gaben in die Stiefel und geht wieder."""
    if f < NIK_KOMMT:
        return
    if f < WURF:                                                     # schreitet herein
        x = min(NIK_X, -9 + round((f - NIK_KOMMT) * NIK_TEMPO))
        gross = x < NIK_X and (f // 3) % 2
        bild.figur(x, 0 if gross else 1, NIKOLAUS_SCHRITT if gross else NIKOLAUS, NIK_FARBEN)
    elif f < NIK_GEHT:                                               # wirft
        bild.figur(NIK_X, 1, NIKOLAUS, NIK_FARBEN)
        k, u = divmod(f - WURF, WURF_TAKT)
        if k < len(GABEN):
            wohin, farbe, _ = GABEN[k]
            ziel, dauer = (36, 7) if wohin == "A" else (45, 9)
            if u < 4:                                                # Arm hoch
                bild.setze(NIK_X + 9, 6, ROT)
                bild.setze(NIK_X + 10, 5, HAUT)
            if u < 2:                                                # Gabe in der Hand
                bild.rechteck(NIK_X + 10, 3, 2, 2, farbe)
            elif u < 2 + dauer:                                      # fliegt im Bogen
                s = (u - 1) / dauer
                x = round(NIK_X + 11 + (ziel - NIK_X - 11) * s)
                y = round(3 - 3 * 4 * s * (1 - s))
                bild.rechteck(x, y, 2, 2, farbe)
            elif u < 4 + dauer:                                      # gelandet: es blitzt
                blitz(bild, ziel, 1, u)
    else:                                                            # geht nach links hinaus
        x = NIK_X - round((f - NIK_GEHT) * NIK_TEMPO)
        if x > -10:
            gross = (f // 3) % 2
            bild.figur(x, 0 if gross else 1, NIKOLAUS_SCHRITT if gross else NIKOLAUS, NIK_FARBEN,
                       spiegeln=True)


def gaben(bild, f):
    """Was schon in den Stiefeln steckt."""
    for k, (wohin, _, pixel) in enumerate(GABEN):
        if f >= WURF + k * WURF_TAKT + 2 + (7 if wohin == "A" else 9):
            for x, y, farbe in pixel:
                bild.setze(x, y, farbe)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        stube(bild, f)
        # Kind hinter den Stiefeln (geht hinter ihnen vorbei)
        if AUF_A <= f < GEHT:
            bild.figur(27, 3, STEHT, KLEIDER)
        elif GEHT <= f < PUTZ_B:
            x = min(KIND_X, 27 + 2 * (f - GEHT + 1))
            bild.figur(x, 3, SCHRITT if (f // 2) % 2 else STEHT, KLEIDER)
        nikolaus(bild, f)
        # Stiefel
        ta, tb = f - PUTZ_A - 2, f - PUTZ_B - 2
        stiefel(bild, STIEFEL_A, flecken(ta), ta >= SAUBER)
        stiefel(bild, STIEFEL_B, flecken(tb), tb >= SAUBER)
        gaben(bild, f)
        # Kind vor oder neben den Stiefeln
        if f < AUF_A:
            putzt(bild, 25, max(0, ta), False)
        elif PUTZ_B <= f < AUF_B:
            putzt(bild, KIND_X - 1, max(0, tb), True)
        elif AUF_B <= f < AB:
            bild.figur(KIND_X, 3, STEHT, KLEIDER, spiegeln=True)
        elif AB <= f < HALB:
            x = KIND_X + 2 * (f - AB + 1)
            bild.figur(x, 3, SCHRITT if (f // 2) % 2 else STEHT, KLEIDER)
        elif KIND_KOMMT <= f < STAUNT:
            x = max(KIND_X, 66 - 2 * (f - KIND_KOMMT))
            bild.figur(x, 3, SCHRITT if (f // 2) % 2 else STEHT, NACHTZEUG, spiegeln=True)
        elif STAUNT <= f < FREUDE:
            bild.figur(KIND_X, 3, STEHT, NACHTZEUG, spiegeln=True)
        elif f >= FREUDE:
            hoch = HUPF[(f - FREUDE) % len(HUPF)]
            bild.figur(KIND_X - 1, 3 - hoch, JUBEL, NACHTZEUG, spiegeln=True)
        # frisch geputzt: der Stiefel blitzt
        if SAUBER <= ta < SAUBER + 10:
            blitz(bild, STIEFEL_A + 3, STIEFEL_Y + 2, f)
        if SAUBER <= tb < SAUBER + 10:
            blitz(bild, STIEFEL_B + 3, STIEFEL_Y + 2, f)
        if AUF_B + 2 <= f < AB:                                      # beide noch einmal, das Kind schaut
            blitz(bild, STIEFEL_A + 3, STIEFEL_Y + 3, f)
        # Auf- und Abblenden schließt die Runde
        hell = (0.35, 0.6, 0.85)[f] if f < 3 else (0.85, 0.6, 0.35, 0.0)[f - AUS] if f >= AUS else 1
        if hell < 1:
            bild.px = [[dimmen(p, hell) for p in zeile] for zeile in bild.px]
        liste.append(bild)
    return liste
