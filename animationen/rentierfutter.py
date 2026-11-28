"""Rentierfutter: im Stall beim Weihnachtsmann. Zwei Rentiere stehen sich gegenüber, in der Mitte der
Möhrenkorb und ein Heuhaufen, darüber am Balken eine Laterne. Der linke Wichtel (rote Mütze) holt
eine Möhre und füttert das linke Rentier Biss für Biss aus der Hand. Der rechte Wichtel (grüne
Mütze) schleppt einen Arm voll Heu zum rechten Rentier. Das schnuppert, das Heu kitzelt in der
Nase – „Ha … Haa … HAAA…“, der Kopf geht immer höher, der Wichtel hüpft mit dem Heu hinterher –
und HATSCHI: das Heu fliegt durch den ganzen Stall, der Wichtel gleich mit, kopfüber in den
Heuhaufen (nur die Beine schauen heraus), die Laterne flackert. Ein Büschel landet auf der Mütze
des anderen Wichtels, eins im Geweih des linken Rentiers; die beiden lachen. Der Wichtel taucht
mit Heu auf der Mütze wieder auf, hüpft heraus, schimpft, das Rentier lässt den Kopf hängen. Dann
lieber eine Möhre: der linke Wichtel wirft eine im hohen Bogen hinüber, der rechte hält sie ganz
vorsichtig hin und zuckt beim Schnuppern zurück – diesmal schmeckt es, ein Herz steigt auf. Am
Ende steht alles wieder wie am Anfang – 255 Bilder, die Runde schließt ohne Sprung.

Rentiere ohne Namen und ohne leuchtende Nase (matte, helle Schnauzenspitze).

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarze Stallwand, Balken und Strohboden in allen
Spalten gleich, beide Rentiere in denselben Farben mit vier gleichen Läufen (dunklere hintere
Läufe hätten 3,9 KB gekostet), Wichtel drei Spalten breit mit dem Zipfel über dem Rücken,
Heuhaufen einfarbig in drei Stufen, Laterne aus zwei gleichen Spalten über der Haufenmitte
(2,7 KB), kein Fenster (4,4 KB), Heu fliegt in elf Halmen.

0–30     linker Wichtel nimmt eine Möhre aus dem Korb und trippelt zum linken Rentier
30–68    das Rentier senkt den Kopf und beißt viermal ab, der Wichtel rückt nach; dann zurück
8–46     rechter Wichtel nimmt Heu vom Haufen und schleppt es zum rechten Rentier
48–92    schnuppern, kitzeln, dreimal Anlauf: Kopf immer höher, Augen zu, Wichtel hüpft hinterher
92–102   HATSCHI: Heu fliegt, der Wichtel wirbelt in den Heuhaufen
102–138  Beine zappeln, Wichtel taucht auf, hüpft heraus, schüttelt das Heu ab; die anderen lachen
138–148  schimpft, das Rentier schämt sich; das linke schüttelt das Heu aus dem Geweih
148–168  Möhre aus dem Korb, im hohen Bogen hinübergeworfen und gefangen
170–226  vorsichtig hingehalten, vier Bissen, Herz
226–255  zurück auf den Platz, zwei Hüpfer, alles wie im ersten Bild
"""
import math

from basis import B, GRUEN, HAUT, ORANGE, ROT, SCHWARZ, WEISS, Bild, dimmen

NAME = "rentierfutter"
TITEL = "Wichtel füttern die Rentiere"

BALKEN = (66, 30, 4)                           # Deckenbalken (Holz dunkel, sonst leuchtet es orange)
STROH = (120, 92, 12)                          # Strohboden: Kante
STROH_UNTEN = (60, 44, 4)
HEU = (225, 180, 25)                           # Heuhaufen, Bündel, fliegende Halme
FELL = (70, 36, 10)                            # auf den LEDs Braun, am Bildschirm fast schwarz
GEWEIH = (225, 190, 130)
AUGE = (220, 220, 255)
SCHNAUZE = (120, 105, 95)                      # matte, helle Schnauzenspitze – keine rote Nase
KRAGEN = (255, 0, 0)
GLOCKE = (255, 190, 0)
KORB = (66, 38, 9)
KRAUT = (40, 220, 40)                          # Möhrengrün
STIEFEL = (150, 0, 20)
STRUMPF = (220, 220, 235)
PUPILLE = (50, 25, 10)
LATERNE = (90, 90, 100)
LICHT = (255, 210, 0)
TROPFEN = (130, 200, 255)                      # Niesen
HERZ = (255, 30, 90)

FUSS = 13                                      # hier stehen Hufe und Stiefel, darunter Stroh
LX, RX = 0, 53                                 # linke Kante der beiden Rentiere (je 11 breit)

# Rentierkopf (Blick nach rechts): a Geweih, h Fell, e Auge, s Schnauze
KOPF = ["a.a.a", ".aaa.", ".heh.", ".hhhs"]

# Wichtel (Blick nach rechts), 5 breit: r Mütze, h Gesicht, a Auge, w Bart, g Gewand, b Stiefel
W_STEHT = [".r...", ".rr..", ".rrr.", ".hah.", ".www.", ".ggg.", ".ggg.", ".b.b."]
W_GEHT = [".r...", ".rr..", ".rrr.", ".hah.", ".www.", ".ggg.", ".ggg.", "..b.."]
W_HAND = [".r...", ".rr..", ".rrr.", ".hahg", ".www.", ".ggg.", ".ggg.", ".b.b."]      # Arm vor
W_HAND_GEHT = [".r...", ".rr..", ".rrr.", ".hahg", ".www.", ".ggg.", ".ggg.", "..b.."]
W_TRAGEN = [".r...", ".rr..", ".rrr.", ".hah.", ".wwwg", ".ggg.", ".ggg.", ".b.b."]    # Arm tiefer: trägt Heu
W_TRAGEN_GEHT = [".r...", ".rr..", ".rrr.", ".hah.", ".wwwg", ".ggg.", ".ggg.", "..b.."]
W_HOCH = [".r...", ".rr.g", ".rrrg", ".hah.", ".www.", ".ggg.", ".ggg.", ".b.b."]      # Arm hoch
W_BUECKT = [".....", ".r...", ".rr..", ".rrr.", ".hahg", ".www.", ".ggg.", ".b.b."]    # in der Hocke
A_FARBEN = {"r": ROT, "h": HAUT, "a": PUPILLE, "w": WEISS, "g": GRUEN, "b": STIEFEL}
B_FARBEN = {"r": GRUEN, "h": HAUT, "a": PUPILLE, "w": WEISS, "g": ROT, "b": STIEFEL}

BUENDEL = [".yy.", "yyyy", "yyy."]             # ein Arm voll Heu
HERZFORM = ["x.x", "xxx", ".x."]

# ── Ablauf ─────────────────────────────────────────────────────────
A_HEIM, A_FUTTER = 21, 16                      # linker Wichtel: Platz am Korb, vor dem Rentier
B_HEIM, B_FUTTER = 40, 44                      # rechter Wichtel: Platz am Heuhaufen, vor dem Rentier
KORB_X = 27
HAUFEN_X = 31                                  # Heuhaufen: linke Kante, 11 breit
LATERNE_X = 36

A_BUECKT, A_HAT, A_LOS, A_DA = 6, 10, 14, 30
BISSE_L = (40, 48, 56, 64)                     # drei Bissen Möhre, dann das Grün
A_ZURUECK, A_WIEDER = 68, 84
B_BUECKT, B_HAT, B_DREHT, B_LOS, B_DA, B_HEBT = 8, 12, 16, 20, 44, 46
HA, HAA, HAAA, NIEST = 62, 72, 83, 92            # dreimal Anlauf, dann das Niesen
B_LANDET, B_TAUCHT, B_HUEPFT, B_UNTEN = 102, 116, 124, 130
B_SCHUETTELT, B_SCHIMPFT, B_RUHE = 132, 138, 146
HUT_AB, A_SCHUETTELT, A_LACHT, A_LACHT_BIS = 110, 120, 126, 138
GEWEIH_AB, L_SCHUETTELT = 114, 142
A_KORB, A_MOEHRE, A_HOLT_AUS, WURF, FANG = 148, 152, 154, 156, 166
B_WARTET, B_UM, B_SCHLEICHT, B_VORN = 158, 170, 172, 186
BISSE_R = (198, 206, 214, 222)
B_HEIMWEG, B_WIEDER, JUBEL = 226, 238, 240


def gedreht(zeilen, n):
    """Figur n-mal um 90° gegen den Uhrzeigersinn gedreht."""
    for _ in range(n % 4):
        breit = len(zeilen[0])
        zeilen = ["".join(zeile[breit - 1 - r] for zeile in zeilen) for r in range(breit)]
    return zeilen


def bisse(f, zeiten):
    """Wie viele Bissen sind schon ab (0–4)?"""
    return sum(1 for b in zeiten if f >= b)


# ── Rentier ────────────────────────────────────────────────────────
def rentier(bild, x0, links, dx=0, dy=0, auge=True, maul=False, schweif=False):
    """Rentier, 11 breit, Blick nach rechts (links=True: gespiegelt). Der Kopf ist um (dx, dy)
    versetzt: dy < 0 reckt den Hals, dy > 0 senkt den Kopf vor die Brust."""
    def p(lx, y, farbe):
        bild.setze(x0 + (10 - lx if links else lx), y, farbe)

    for lx in range(1, 8):                                           # Rumpf
        p(lx, 9, FELL)
        p(lx, 10, FELL)
    p(0, 8 if schweif else 9, WEISS)
    for y in (11, 12, 13):                                           # vier gleiche Läufe (gleiche Spalten)
        for lx in (1, 3, 5, 7):
            p(lx, y, FELL)
    ky = 6 + dy                                                      # Zeile der Stirn
    for y in range(min(ky + 2, 8), 9):                               # Hals, lehnt sich mit dem Kopf
        hx = 7 + (round(dx * (8 - y) / max(1, 6 - ky)) if dy < 0 else 0)
        p(hx, y, FELL)
        p(hx + 1, y, FELL)
    p(7, 8, KRAGEN)                                                  # Halsband mit Glöckchen
    p(8, 8, KRAGEN)
    p(8, 9, GLOCKE)
    farben = {"a": GEWEIH, "h": FELL, "e": AUGE if auge else FELL, "s": SCHNAUZE}
    for i, zeile in enumerate(KOPF):
        for k, c in enumerate(zeile):
            if c != ".":
                p(6 + dx + k, ky - 2 + i, farben[c])
    if maul:                                                         # Unterkiefer klappt auf
        p(6 + dx + 3, ky + 2, FELL)


def rentier_links(bild, f):
    dx = dy = 0
    maul = schweif = False
    if A_DA + 2 <= f < BISSE_L[-1] + 4:                              # senkt den Kopf zur Möhre
        dx, dy = 1, (1 if f < A_DA + 4 or f >= BISSE_L[-1] + 2 else 2)
        if any(b <= f < b + 2 for b in BISSE_L):                     # schnappt zu
            dx = 2
    if BISSE_L[0] + 2 <= f < BISSE_L[-1] + 14:                       # kaut, der Schweif wedelt
        maul = (f // 2) % 2 == 0
        schweif = (f // 4) % 2 == 0
    if NIEST + 1 <= f < NIEST + 6:                                   # erschrickt
        dy = -1
    if NIEST + 12 <= f < NIEST + 20:                                 # … und lacht: nickt
        dy = (f // 2) % 2
    if 242 <= f < 250:                                               # wedelt zufrieden
        schweif = (f // 4) % 2 == 0
    if L_SCHUETTELT <= f < L_SCHUETTELT + 6:                         # schüttelt das Heu aus dem Geweih
        dx = 1 if f % 2 else -1
    rentier(bild, LX, False, dx, dy, True, maul, schweif)
    if GEWEIH_AB <= f < L_SCHUETTELT + 2:                            # Heu im Geweih
        bild.setze(LX + 8 + dx, 3, HEU)
        bild.setze(LX + 9 + dx, 3, HEU)


def rentier_rechts(bild, f):
    dx = dy = 0
    auge, maul, schweif = True, False, False
    if 48 <= f < 53 or 56 <= f < 60:                                 # schnuppert am Heu
        dx = 1
    elif 60 <= f < HA:                                               # es kitzelt
        auge = False
    elif HA <= f < HA + 6:                                           # „Ha …“
        dy, maul = -1, True
    elif HAA <= f < HAA + 8:                                         # „Haa …“
        dx, dy, auge, maul = -1, -2, False, True
    elif HAA + 8 <= f < HAAA:
        dy = -1
    elif HAAA <= f < NIEST:                                          # „HAAA…“ – zittert
        dx, dy, auge, maul = (-2 if f >= HAAA + 4 and f % 2 else -1), -3, False, True
    elif NIEST <= f < NIEST + 4:                                     # HATSCHI
        dx, dy, auge, maul = 2, 1, False, True
    elif NIEST + 4 <= f < NIEST + 7:
        dx = 1
    elif 104 <= f < 110:                                             # schnieft
        auge = (f // 2) % 2 == 0
    elif B_SCHIMPFT <= f < B_RUHE + 2:                               # schämt sich: Kopf hängt, Augen zu
        dy, auge = 2, False
    elif B_VORN + 2 <= f < BISSE_R[-1] + 4:                          # die Möhre: erst schnuppern, dann fressen
        dx, dy = 1, (1 if f < B_VORN + 10 or f >= BISSE_R[-1] + 2 else 2)
        if any(b <= f < b + 2 for b in BISSE_R):
            dx = 2
    if BISSE_R[0] + 2 <= f < BISSE_R[-1] + 14:                       # kaut, der Schweif wedelt
        maul = (f // 2) % 2 == 0
        schweif = (f // 4) % 2 == 0
    if 2 <= f < 12 or 24 <= f < 44:                                  # wedelt erwartungsvoll
        schweif = (f // 4) % 2 == 0
    rentier(bild, RX, True, dx, dy, auge, maul, schweif)
    a = f - NIEST                                                    # Niesen: Tropfen stieben nach vorn
    if 0 <= a < 4:
        for sx, sy in (((49, 8), (48, 7), (48, 9)), ((47, 8), (46, 6), (46, 10)),
                       ((45, 7), (44, 9)), ((43, 8),))[a]:
            bild.setze(sx, sy, TROPFEN if a < 2 else dimmen(TROPFEN, 0.5))


# ── Stall, Korb, Heuhaufen ─────────────────────────────────────────
def stall(bild, f):
    bild.rechteck(0, 0, B, 1, BALKEN)
    bild.rechteck(LATERNE_X, 1, 2, 3, LATERNE)                       # Laterne am Balken: zwei gleiche Spalten
    hell = f % 2 == 0 if NIEST + 2 <= f < NIEST + 14 else f % 15 < 10     # flackert ruhig, im Niesen wild
    bild.rechteck(LATERNE_X, 2, 2, 1, LICHT if hell else dimmen(LICHT, 0.6))


def korb(bild):
    bild.rechteck(KORB_X, 12, 4, 2, KORB)
    bild.rechteck(KORB_X, 11, 4, 1, ORANGE)
    bild.setze(KORB_X, 10, KRAUT)
    bild.setze(KORB_X + 2, 10, KRAUT)


def haufen(bild, f):
    voll = not B_HAT <= f < B_LANDET                                 # dazwischen fehlt ein Arm voll
    x = HAUFEN_X
    bild.rechteck(x, 12, 11, 2, HEU)                                 # drei Stufen, je zwei Spalten gleich
    bild.rechteck(x + 2, 10, 7, 2, HEU)
    if voll:
        bild.rechteck(x + 4, 9, 3, 1, HEU)


def moehre(bild, x, y, laenge, richtung):
    """Möhre: Grün bei (x, y), die Rübe (laenge Pixel) in richtung (−1 links, +1 rechts)."""
    bild.setze(x, y, KRAUT)
    for k in range(1, laenge + 1):
        bild.setze(x + richtung * k, y, ORANGE)


def bueschel(bild, x, oben, links):
    """Heu auf der Mütze eines Wichtels."""
    bild.setze(x + (1 if links else 3), oben, HEU)
    bild.setze(x + 2, oben, HEU)


def wichtel(bild, x, zeilen, farben, links, hoch=0):
    bild.figur(x, FUSS + 1 - len(zeilen) - hoch, zeilen, farben, spiegeln=links)


# ── Linker Wichtel (Möhren) ────────────────────────────────────────
def wichtel_a(bild, f):
    x, zeilen, links, hoch = A_HEIM, W_STEHT, False, 0
    if A_BUECKT <= f < A_HAT:                                        # greift in den Korb
        zeilen = W_BUECKT
    elif A_HAT <= f < A_LOS:                                         # dreht sich mit der Möhre um
        zeilen, links = W_HAND, True
    elif A_LOS <= f < A_DA:                                          # trippelt zum Rentier
        x = round(A_HEIM + (A_FUTTER - A_HEIM) * (f - A_LOS) / (A_DA - A_LOS))
        zeilen, links = (W_HAND_GEHT if (f // 2) % 2 else W_HAND), True
    elif A_DA <= f < BISSE_L[-1] + 2:                                # füttert, rückt nach jedem Bissen nach
        x = A_FUTTER - sum(1 for b in BISSE_L[:3] if f >= b + 2)
        zeilen, links = W_HAND, True
    elif BISSE_L[-1] + 2 <= f < A_ZURUECK:                           # alles weg: kleiner Hüpfer
        x, links, hoch = A_FUTTER - 3, True, int(f < BISSE_L[-1] + 4)
    elif A_ZURUECK <= f < A_WIEDER:                                  # zurück an den Korb
        x = round(A_FUTTER - 3 + (A_HEIM - A_FUTTER + 3) * (f - A_ZURUECK) / (A_WIEDER - A_ZURUECK))
        zeilen = W_GEHT if (f // 2) % 2 else W_STEHT
    elif NIEST + 1 <= f < NIEST + 4:                                 # erschrickt
        hoch = 1
    elif A_SCHUETTELT <= f < A_SCHUETTELT + 4:                       # schüttelt das Heu von der Mütze
        x += 1 if f % 2 else -1
    elif A_LACHT <= f < A_LACHT_BIS:                                 # lacht sich schief
        hoch = (f // 2) % 2
    elif A_KORB <= f < A_MOEHRE:                                     # noch eine Möhre
        zeilen = W_BUECKT
    elif A_MOEHRE <= f < A_HOLT_AUS:
        zeilen = W_HAND
    elif A_HOLT_AUS <= f < WURF:                                     # holt aus
        zeilen = W_HOCH
    elif WURF <= f < WURF + 3:                                       # … und wirft
        zeilen = W_HAND
    elif BISSE_R[1] <= f < BISSE_R[1] + 8:                           # freut sich mit
        hoch = (f // 2) % 2
    elif JUBEL <= f < JUBEL + 6:                                     # geschafft: beide hüpfen
        hoch = (1, 1, 0, 0, 1, 1)[f - JUBEL]
    wichtel(bild, x, zeilen, A_FARBEN, links, hoch)
    if A_HAT <= f < BISSE_L[-1]:                                     # Möhre in der Hand (Blick nach links)
        moehre(bild, x - 1, 9, 3 - min(3, bisse(f, BISSE_L)), -1)
    elif A_MOEHRE <= f < A_HOLT_AUS:
        moehre(bild, x + 5, 9, 3, 1)
    elif A_HOLT_AUS <= f < WURF:                                     # hoch über dem Kopf
        bild.setze(x + 4, 6, KRAUT)
        bild.rechteck(x + 4, 3, 1, 3, ORANGE)
    if HUT_AB <= f < A_SCHUETTELT + 2:                               # Heu auf der Mütze
        bueschel(bild, x, 6 - hoch, False)


# ── Rechter Wichtel (Heu) ──────────────────────────────────────────
def flug_b(f):
    """Vom Niesen in den Heuhaufen geweht: Mitte der Figur und Drehung (am Ende kopfüber)."""
    t = (f - NIEST) / (B_LANDET - NIEST)
    return (46.5 + (36 - 46.5) * (1 - (1 - t) ** 1.5), 9.5 - 5 * math.sin(math.pi * t) + t,
            min(2, (f - NIEST) // 3))


def wichtel_b(bild, f):
    x, zeilen, links, hoch = B_HEIM, W_STEHT, True, 0
    heu = None                                                       # Bündel: (x, y) links oben
    rest = 0                                                         # Möhre in der Hand: Länge + 1
    if B_BUECKT <= f < B_DREHT:                                      # greift ins Heu
        zeilen = W_BUECKT
        if f >= B_HAT:
            heu = (x - 3, 8)
    elif B_DREHT <= f < B_LOS:                                       # dreht sich mit dem Heu um
        zeilen, links, heu = W_TRAGEN, False, (x + 4, 7)
    elif B_LOS <= f < B_DA:                                          # schleppt es zum Rentier
        x = round(B_HEIM + (B_FUTTER - B_HEIM) * (f - B_LOS) / (B_DA - B_LOS))
        zeilen, links, heu = (W_TRAGEN_GEHT if (f // 3) % 2 else W_TRAGEN), False, (x + 4, 7)
    elif B_DA <= f < NIEST:                                          # hält es dem Rentier unter die Nase
        x, links = B_FUTTER, False
        if f < B_HEBT:
            zeilen, heu = W_TRAGEN, (x + 4, 7)
        elif f < HA:
            zeilen, heu = W_HAND, (x + 4, 6)
        else:                                                        # … und der steigenden Nase hinterher
            hoch = (f // 2) % 2 if f >= HAAA else 0                  # hüpft, um noch dranzukommen
            zeilen, heu = W_HOCH, (x + 4, 4 - hoch)
    elif NIEST <= f < B_LANDET:                                      # wird weggeweht
        mx, my, n = flug_b(f)
        zeilen = gedreht(W_STEHT, n)
        bild.figur(round(mx - (len(zeilen[0]) - 1) / 2), round(my - (len(zeilen) - 1) / 2), zeilen, B_FARBEN)
        if n == 2:                                                   # taucht kopfüber ins Heu ein
            haufen(bild, f)
        return
    elif B_LANDET <= f < B_TAUCHT:                                   # steckt im Heu, die Stiefel zappeln
        a = (f // 2) % 2 if f >= B_LANDET + 2 else 0
        for bx, oben in ((HAUFEN_X + 4, 7 - a), (HAUFEN_X + 6, 6 + a)):
            bild.rechteck(bx, oben, 1, 9 - oben, STRUMPF)
            bild.setze(bx, oben, STIEFEL)
        return
    elif B_TAUCHT <= f < B_HUEPFT:                                   # taucht auf, Heu auf der Mütze
        n = 3 if f < B_TAUCHT + 2 else 5
        links = B_TAUCHT + 4 <= f < B_TAUCHT + 6                     # schaut sich verdutzt um
        bild.figur(HAUFEN_X + 3, 10 - n, W_STEHT[:n], B_FARBEN, spiegeln=links)
        bueschel(bild, HAUFEN_X + 3, 10 - n, links)
        return
    elif B_HUEPFT <= f < B_UNTEN:                                    # hüpft heraus
        i = f - B_HUEPFT
        x, hoch, links = HAUFEN_X + 4 + i, (1, 2, 2, 1, 1, 0)[i], False
    elif B_UNTEN <= f < B_SCHIMPFT:                                  # schüttelt das Heu ab
        links = False
        if B_SCHUETTELT <= f < B_SCHUETTELT + 4:
            x += 1 if f % 2 else -1
    elif B_SCHIMPFT <= f < B_RUHE:                                   # schimpft mit erhobenem Arm
        zeilen, links = (W_HOCH if (f // 2) % 2 == 0 else W_HAND), False
    elif B_RUHE <= f < B_WARTET:                                     # tippt mit dem Fuß
        zeilen, links = (W_GEHT if B_RUHE + 3 <= f < B_WARTET - 3 and (f // 2) % 2 else W_STEHT), False
    elif B_WARTET <= f < B_UM:                                       # dreht sich zum Fangen
        zeilen = W_HAND
        rest = 4 if f >= FANG else 0
    elif B_UM <= f < B_HEIMWEG:                                      # bringt die Möhre – vorsichtig
        links = False
        ab = bisse(f, BISSE_R)
        if f < B_SCHLEICHT:
            pass
        elif f < B_VORN:                                             # schleicht: Schritt, Pause, Schritt
            x = B_HEIM + (f - B_SCHLEICHT) * 3 // (B_VORN - B_SCHLEICHT)
        else:
            x = B_HEIM + 3 + sum(1 for b in BISSE_R[:3] if f >= b + 2)
            if B_VORN + 3 <= f < B_VORN + 8:                         # zuckt zurück, als es schnuppert
                x -= 1
        zeilen = W_HAND if ab < 4 else W_STEHT
        if B_SCHLEICHT <= f < B_VORN and (f // 3) % 2:
            zeilen = W_HAND_GEHT
        rest = 4 - min(3, ab) if ab < 4 else 0
    elif B_HEIMWEG <= f < B_WIEDER:                                  # zurück an den Heuhaufen
        x = round(B_HEIM + 6 - 6 * (f - B_HEIMWEG) / (B_WIEDER - B_HEIMWEG))
        zeilen = W_GEHT if (f // 2) % 2 else W_STEHT
    elif JUBEL <= f < JUBEL + 6:                                     # geschafft: beide hüpfen
        hoch = (1, 1, 0, 0, 1, 1)[f - JUBEL]
    wichtel(bild, x, zeilen, B_FARBEN, links, hoch)
    if heu:
        bild.figur(heu[0], heu[1], BUENDEL, {"y": HEU}, spiegeln=links)
    if rest:
        if links:
            moehre(bild, x - 1, 9, rest - 1, -1)
        else:
            moehre(bild, x + 5, 9, rest - 1, 1)
    if B_HUEPFT <= f < B_SCHUETTELT + 2:                             # Heu auf der Mütze
        bueschel(bild, x, 6 - hoch, False)


# ── Fliegendes Heu ─────────────────────────────────────────────────
# Halme: Start (Bild), von (x, y), nach (x, y), Dauer, Bogenhöhe, lang (zwei Pixel)
HALME = [(NIEST, 49, 7, 36, 9, 10, 3, True),                         # zurück auf den Heuhaufen
         (NIEST, 50, 6, 34, 10, 13, 5, False),
         (NIEST, 49, 6, 23, 6, HUT_AB - NIEST, 4, True),              # auf die Mütze des linken Wichtels
         (NIEST, 50, 7, 9, 3, GEWEIH_AB - NIEST, 2, True),            # ins Geweih des linken Rentiers
         (NIEST, 49, 8, 45, 14, 9, 2, False),                        # auf den Boden
         (NIEST + 1, 50, 7, 29, 14, 17, 3, True),
         (NIEST + 1, 49, 6, 16, 14, 26, 6, False),
         (NIEST + 2, 50, 8, 41, 14, 24, 7, True),
         (NIEST + 1, 48, 6, 38, 10, 30, 4, False),                    # schweben lange
         (NIEST + 2, 49, 5, 51, 14, 34, 3, True),
         (NIEST + 3, 48, 7, 20, 14, 36, 5, False),
         (A_SCHUETTELT + 1, 23, 6, 19, 14, 6, 1, True),               # von der Mütze geschüttelt
         (L_SCHUETTELT + 1, 9, 3, 12, 14, 8, 1, True),                # aus dem Geweih geschüttelt
         (B_SCHUETTELT + 1, 42, 6, 46, 14, 6, 1, True)]


def heu_fliegt(bild, f):
    for start, x0, y0, x1, y1, dauer, bogen, lang in HALME:
        if not start <= f < start + dauer:
            continue
        t = (f - start) / dauer
        x = round(x0 + (x1 - x0) * (1 - (1 - t) ** 1.6))             # stiebt los, schwebt dann aus
        y = round(y0 + (y1 - y0) * t - 4 * bogen * t * (1 - t))
        bild.setze(x, y, HEU)
        if lang:                                                     # Halm dreht sich im Flug
            bild.setze(x + 1, y - ((f // 2) % 2), HEU)


def wurf(bild, f):
    """Die Möhre fliegt im hohen Bogen über den Heuhaufen."""
    if not WURF <= f < FANG:
        return
    t = (f - WURF) / (FANG - WURF)
    x = round(26 + (37.5 - 26) * t)
    y = round(5 + 3 * t - 18 * t * (1 - t))                          # Scheitel knapp unter dem Balken
    if (f // 2) % 2:                                                 # überschlägt sich
        bild.setze(x, y + 1, KRAUT)
        bild.rechteck(x, y - 2, 1, 3, ORANGE)
    else:
        moehre(bild, x + 1, y, 3, -1)


def herz(bild, f):
    a = f - (BISSE_R[1] + 2)
    if 0 <= a < 16:
        bild.figur(54, 3 - a // 6, HERZFORM, {"x": HERZ if a < 12 else dimmen(HERZ, 0.5)})


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(SCHWARZ)
        stall(bild, f)
        rentier_links(bild, f)
        rentier_rechts(bild, f)
        korb(bild)
        haufen(bild, f)
        wichtel_a(bild, f)
        wichtel_b(bild, f)
        wurf(bild, f)
        herz(bild, f)
        heu_fliegt(bild, f)
        bild.rechteck(0, FUSS + 1, B, 1, STROH)                      # Strohboden
        bild.rechteck(0, FUSS + 2, B, 1, STROH_UNTEN)
        liste.append(bild)
    return liste
