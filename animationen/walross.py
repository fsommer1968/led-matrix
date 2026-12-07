"""Walross: Zwei dicke Walrosse dösen auf der Eisscholle, die Scholle ist voll. Ein drittes schwimmt
heran, schlägt die weißen Stoßzähne ins Eis und zieht sich Ruck um Ruck die schräge Kante hinauf.
Oben ist kein Platz: Es drängelt, das vordere richtet sich auf und schiebt zurück – der Kletterer
verliert den Halt, rutscht rückwärts die Kante hinunter und platscht ins Meer. Blasen steigen auf,
er taucht wieder auf, schüttelt sich und schaut hinauf; gleich versucht er es noch einmal. Die
Runde geht ohne Sprung in sich über – 255 Bilder.

Neu gezeichnet (07.12.2026): Die Walrosse sind groß (17 × 7) und keilförmig – vorn die hohen
Schultern, hinten flach bis zu den Flossen –, graubraun gedämpft (wenig Sättigung, damit sie auf den
LEDs nicht orange leuchten) mit hellem Rand auf dem Rücken, blasser Bartschnauze und weißen
Stoßzähnen vor dem dunklen Himmel. Der Leib folgt Spalte für Spalte dem Untergrund, darum liegt der
Kletterer schräg auf der Kante und das Abrutschen ist eine klare Bewegung; der Kopf bleibt starr.
Sparsam: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und spaltenweise
komprimiert. Darum Himmel, Eis und Meer in waagerechten Bändern, drei Sterne, eine Welle, kein Mond;
jede Einzelheit im Hintergrund kostet in allen 255 Bildern (ein Stern rund 2 KB), die Bytes gehören
den Walrossen.
"""
from basis import B, WEISS, Bild, dimmen

NAME = "walross"
TITEL = "Gedränge auf der Scholle"
MODELL = "Fable xhigh"

HIMMEL = (0, 4, 30)                            # oben: Nacht
DAEMMER = (4, 16, 54)                          # darunter etwas heller, dunkler als die Walrosse
STERN = (255, 240, 200)
STERNE = [(5, 1, 0, 51), (41, 0, 20, 85), (58, 1, 40, 51)]           # x, y, Phase, Periode (teilt 255)
EIS_KANTE = (170, 205, 245)                    # Oberfläche der Scholle: hell
EIS = (52, 92, 165)                            # Vorderseite der Scholle
EIS_TIEF = (16, 44, 100)                       # Eis unter Wasser
MEER = (0, 16, 52)                             # große Fläche: gedämpft
WELLE = (0, 60, 130)
TROPFEN = (170, 215, 255)
KOERPER = (92, 74, 68)                         # Walross: Graubraun, ein Viertel Sättigung (Stufe 11 von 31)
RUECKEN = (130, 106, 98)                       # heller Rand auf Rücken und Kopf (Stufe 16)
DUNKEL = (50, 38, 34)                          # Flossen und Nackenfalte (Stufe 6)
SCHNAUZE = (180, 154, 136)                     # blasse Bartschnauze
ZAHN = (255, 255, 235)                         # Stoßzähne: weiß
AUGE = (0, 0, 0)

WASSER_Y = 13                                  # oberste Zeile des Meers
OBEN_Y = 9                                     # Oberfläche der Scholle
RAMPE_X, SCHOLLE_X = 10, 19                    # schräge Kante von RAMPE_X bis SCHOLLE_X, dann eben

FARBEN = {"R": RUECKEN, "b": KOERPER, "h": KOERPER, "d": DUNKEL, "f": DUNKEL, "m": SCHNAUZE,
          "w": ZAHN, "a": AUGE}
# Leib (Blick nach rechts), 13 Spalten: vorn hohe Schultern, hinten flach; f Vorder-, d Hinterflossen
LEIB_EIN = [".............", "......RRRRRbb", "...RRRbbbbdbb", ".RRbbbbbbbdbb", "Rbbbbbbbbbbbb",
            "dbbbbbbbbbbbb", "dd.bbbbbbfff."]
LEIB_AUS = [".............", "...........bb", "...RRRRRRRdbb", ".RRbbbbbbbdbb", "Rbbbbbbbbbbbb",
            "dbbbbbbbbbbbb", "dd.bbbbbbfff."]                         # ausgeatmet: Schultern eine Zeile tiefer
# Kopf, 6 Spalten (ab Spalte 11 des Leibs), starr: Auge, Bartschnauze, zwei Stoßzähne bis zum Boden
KOPF = [".RRR..", "hhhhh.", "hhhahh", "hhmmmm", ".hwmw.", "..w.w.", "..w.w."]
FONTAENE = [(0, 1, 2, 1, 0), (1, 3, 4, 3, 1), (2, 4, 6, 4, 2), (2, 5, 7, 5, 2), (1, 3, 5, 3, 1),
            (0, 2, 3, 2, 0), (0, 1, 1, 1, 0)]                        # Höhe je Spalte, Bild für Bild

# Ablauf (Bildnummern)
KLETTERT, RUCK, RUCKE = 20, 14, 6              # sechs Rucke zu je drei Spalten die Kante hinauf
OBEN = KLETTERT + RUCK * RUCKE                 # 104: oben angekommen
A_WACH = 92                                    # das vordere hebt den Kopf
DRAENGELT, SCHUBS, RUTSCHT = 110, 132, 136     # drängelt, wird zurückgeschoben, rutscht
ZOEGERT = 10                                   # so lange rutscht er langsam und sucht Halt
PLATSCH = RUTSCHT + ZOEGERT + 10
AUFTAUCHT, SCHUETTELT, SCHNAUBT = 194, 210, 234
A_LIEGT, B_LIEGT = 190, 178                    # die beiden legen den Kopf wieder ab
N_SCHWIMMT, N_OBEN = 8, 28                     # Schnauzenspitze des Kletterers: im Wasser, oben
A_NASE, B_NASE = 30, 45                        # die beiden auf der Scholle (Blick nach links)


def boden(x):
    """Zeile der Eisoberfläche in Spalte x: die Kante steigt alle drei Spalten um eine Zeile."""
    return OBEN_Y if x >= SCHOLLE_X else OBEN_Y + (SCHOLLE_X - x + 2) // 3


def schwimmt(x):
    """Untergrund für den Kletterer: im Wasser trägt ihn das Meer (nur Rücken und Kopf schauen heraus)."""
    return min(15, boden(x))


def rutscht(x):
    """Beim Abrutschen: unter Wasser fällt das Eis steil ab, das Walross verschwindet ganz."""
    return boden(x) if x >= RAMPE_X else WASSER_Y + RAMPE_X - x


def walross(bild, nase, grund, dx=0, dy=0, links=False, ein=True, wach=True):
    """Walross mit der Schnauzenspitze in Spalte nase. Der Leib sitzt Spalte für Spalte auf grund(x)
    auf, der Kopf ist starr und um dx vorgestreckt, um dy gehoben. Unter Wasser ist nichts zu sehen."""
    def spalte(c):
        return nase + 16 - c if links else nase - 16 + c

    def punkt(x, y, farbe):
        if y < WASSER_Y:
            bild.setze(x, y, farbe)

    leib = LEIB_EIN if ein else LEIB_AUS
    for c in range(13):
        x = spalte(c)
        for r, zeile in enumerate(leib):
            if zeile[c] != ".":
                punkt(x, grund(x) - 7 + r, FARBEN[zeile[c]])
    ky = grund(spalte(14 + dx)) - 7 + dy                             # oberste Zeile des Kopfs
    for c in range(11, 13 + dx):                                     # Hals und Brust unter dem Kopf
        x = spalte(c)
        for y in range(ky + 3, grund(x) - 1):
            punkt(x, y, KOERPER)
    for r, zeile in enumerate(KOPF):
        for c, z in enumerate(zeile):
            if z != ".":
                punkt(spalte(11 + c + dx), ky + r, KOERPER if z == "a" and not wach else FARBEN[z])
    return spalte(13 + dx), ky                                       # Kopfmitte, für Tropfen


def hintergrund(bild, f):
    bild.rechteck(0, 5, B, WASSER_Y - 5, DAEMMER)
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(0, WASSER_Y, B, 16 - WASSER_Y, MEER)
    welle = (4 - f * 10 // 255) % 10                                 # eine Welle im offenen Wasser
    bild.rechteck(welle, WASSER_Y + 1, 2 if welle < RAMPE_X - 2 else 0, 1, WELLE)
    bild.rechteck(RAMPE_X - 1, WASSER_Y, B, 1, EIS_TIEF)
    for x in range(RAMPE_X, B):                                      # Scholle mit schräger Kante
        bild.setze(x, boden(x), EIS_KANTE)
        bild.rechteck(x, boden(x) + 1, 1, WASSER_Y - boden(x) - 1, EIS)


def platsch(bild, t, x0):
    """Fontäne mit Schaumkrone, Tropfen im Bogen und ein Wellenring; das Wasser schwappt die Kante hinauf."""
    if 0 <= t < len(FONTAENE):
        for k, h in enumerate(FONTAENE[t]):
            bild.rechteck(x0 - 2 + k, WASSER_Y - h, 1, h, TROPFEN)
            if h > 1:
                bild.setze(x0 - 2 + k, WASSER_Y - h, WEISS)
    if 3 <= t < 18:
        for vx, vy in ((-1.0, 1.1), (-0.4, 1.6), (0.5, 1.5), (1.1, 1.1)):
            y = WASSER_Y - 6 - vy * (t - 3) + 0.12 * (t - 3) ** 2
            if y < WASSER_Y - 0.5:
                bild.setze(x0 + vx * (t - 1), y, dimmen(TROPFEN, 1 if t < 10 else 0.6))
    if 4 <= t < 20:
        bild.rechteck(round(x0 - 1 - t * 0.4), WASSER_Y, 2, 1, TROPFEN if t < 10 else WELLE)
        if t < 10:
            bild.setze(RAMPE_X + (t - 4) // 2, boden(RAMPE_X + (t - 4) // 2), TROPFEN)


def kletterer(bild, f):
    """Die Hauptfigur: schwimmt, klettert in Rucken, drängelt, rutscht ab, taucht auf, schüttelt sich."""
    if f < KLETTERT:                                                 # treibt auf die Kante zu
        walross(bild, N_SCHWIMMT + f // 10, schwimmt)
    elif f < OBEN:                                                   # Ruck um Ruck hinauf
        k, t = divmod(f - KLETTERT, RUCK)
        n0 = N_SCHWIMMT + 2 + 3 * k
        if t < 5:                                                    # Kopf hoch, vor, Zähne ins Eis
            walross(bild, n0, schwimmt, dx=min(3, t + 1), dy=(-1, -2, -2, -1, 0)[t])
        else:                                                        # zieht den Leib nach
            zug = min(3, (t - 3) // 2)
            walross(bild, n0 + zug, schwimmt, dx=3 - zug, ein=t < 11 or t % 2 == 0)
    elif f < DRAENGELT:                                              # oben: schnauft
        walross(bild, N_OBEN, schwimmt, ein=(f // 3) % 2 == 0)
    elif f < SCHUBS:                                                 # drängelt gegen das vordere
        walross(bild, a_nase(f) - 1, schwimmt)
    elif f < RUTSCHT:                                                # wird zurückgeschoben
        walross(bild, a_nase(f) - 1, schwimmt, dy=-2)
    elif f < AUFTAUCHT:                                              # rutscht rückwärts ins Wasser
        t = f - RUTSCHT
        if t < ZOEGERT:                                              # erst langsam, sucht Halt
            n, dy = round(27 - 0.2 * t), -2 + (t // 2) % 2
        else:                                                        # dann schnell
            n, dy = round(25 - 0.12 * (t - ZOEGERT) ** 2), -2
        if n > -3:
            walross(bild, n, rutscht, dy=dy)
            if ZOEGERT <= t and n > RAMPE_X + 1:                     # Eis spritzt vor den Zähnen
                bild.setze(n + 2, boden(n + 2) - 1 - f % 2, EIS_KANTE)
    else:                                                            # taucht auf, schüttelt sich, treibt
        t = f - AUFTAUCHT
        tief = max(0, 7 - t // 2)
        wippt = 1 if 16 <= t < 56 and ((t - 16) // 8) % 2 else 0
        s = f - SCHUETTELT
        kx, ky = walross(bild, N_SCHWIMMT, lambda x: schwimmt(x) + tief + wippt,
                         dx=(s // 2) % 2 if 0 <= s < 14 else 0)
        if 0 <= s < 14:                                              # Tropfen fliegen vom Kopf
            for seite in (-1, 1):
                bild.setze(kx + seite * (3 + s % 7), ky + 1 - (s % 7) // 2, TROPFEN)
        p = f - SCHNAUBT
        if 0 <= p < 9:                                               # schnaubt: Atemwolke vor der Schnauze
            bild.setze(kx + 4 + p // 3, ky + 2 - p // 2, dimmen(TROPFEN, 1 if p < 6 else 0.5))
            if p < 6:
                bild.setze(kx + 5 + p // 3, ky + 3 - p // 3, TROPFEN)


def a_nase(f):
    """Schnauzenspitze des vorderen Walrosses auf der Scholle: wird weggedrängt, schiebt zurück."""
    if f < DRAENGELT:
        return A_NASE
    if f < DRAENGELT + 9:                                            # der Kletterer schiebt es zurück
        return A_NASE + min(2, (f - DRAENGELT) // 3)
    if f < SCHUBS:                                                   # hin und her
        return A_NASE + 2 - (f // 3) % 2
    if f < SCHUBS + 4:                                               # es schiebt zurück
        return A_NASE + 2 - (f - SCHUBS + 1)
    return min(A_NASE, A_NASE - 2 + max(0, f - PLATSCH - 4) // 4)    # und rückt wieder an seinen Platz


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        hintergrund(bild, f)
        a = a_nase(f)
        # B: hinten, Kopf auf dem Hinterteil von A; wird wach, wenn gedrängelt wird
        b_wach = DRAENGELT + 4 <= f < B_LIEGT
        walross(bild, max(B_NASE, a + 15), lambda x: OBEN_Y, links=True, dy=-2 if b_wach else 0,
                ein=(f + 20) % 51 < 26, wach=b_wach)
        # A: vorn an der Kante, hebt den Kopf, richtet sich auf, schiebt zurück, schaut hinterher
        if f < A_WACH or f >= A_LIEGT:
            a_dy = 0
        elif SCHUBS - 8 <= f < SCHUBS:
            a_dy = -3
        elif SCHUBS <= f < RUTSCHT + 2:
            a_dy = 0
        else:
            a_dy = -1 if f < A_WACH + 2 else -2
        walross(bild, a, lambda x: OBEN_Y, links=True, dy=a_dy, ein=f % 51 < 26,
                wach=A_WACH <= f < A_LIEGT + 14)
        kletterer(bild, f)
        platsch(bild, f - PLATSCH, 7)
        for x, start in ((6, PLATSCH + 12), (3, PLATSCH + 20), (5, PLATSCH + 28)):   # Blasen steigen auf
            t = f - start
            if 0 <= t < 10:
                bild.setze(x, 15 - t // 4, TROPFEN if t >= 8 else WELLE)
        liste.append(bild)
    return liste
