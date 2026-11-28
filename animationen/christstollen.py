"""Christstollen: Links glüht der Backofen, darin bräunt schon der nächste Stollen. Die Tür fährt
hoch, ein goldgelber Stollen gleitet dampfend auf seinem Blech heraus auf den Tisch. Ein Pinsel
tupft in das Butterstück rechts und streicht den Stollen zweimal ein (die Kruste glänzt hellgelb,
an den Flanken läuft ein Tropfen herunter), dann rüttelt ein Sieb darüber: Puderzucker rieselt, die
weiße Schicht wird dicker, und beim Klopfen bläht sich eine Puderwolke auf, steigt und verweht. Der
fertige Stollen funkelt, gleitet nach rechts hinaus, und aus dem Ofen kommt der nächste, noch
unbestäubte – die Runde geht ohne Sprung in sich über. 255 Bilder.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum ein Ofen aus gleichen Spalten (der Knopf sitzt in den Türspalten),
schwarze Wand, ein Stollen mit langem geradem Rücken und spiegelgleichen Hälften (auch die
Puderschicht), der rieselnde Zucker als gleichmäßiger Schleier mit wenigen Körnern, die Wolke links
wie rechts gleich. Goldgelb statt Braun, weil Braun auf den LEDs orange leuchtet.
"""
import math

from basis import B, GELB, HELLBRAUN, ROT, WEISS, Bild, dimmen

NAME = "christstollen"
TITEL = "Christstollen mit Butter und Puderzucker"

WAND = (0, 0, 0)
TISCH = HELLBRAUN
BLECH = (70, 75, 105)
OFEN = (62, 64, 80)
OFEN_HELL = (120, 125, 150)
GLUT = (110, 14, 0)                            # Ofenraum (große Fläche, gedämpft)
STAB = [(255, 100, 0), (255, 150, 20)]         # Heizstab, glüht langsam auf und ab
# Teig im Ofen: hell und blass, bräunt in deutlichen Stufen goldgelb (kein Braun)
TEIG = [(255, 240, 190), (255, 232, 150), (255, 220, 100), (255, 205, 50), (255, 190, 0)]
SCHATTEN = [(165, 145, 100), (170, 148, 85), (175, 145, 55), (180, 138, 20), (185, 135, 0)]
BUTTER = (255, 245, 140)
TELLER = (150, 160, 200)
GLANZ = (255, 255, 225)
STIEL = ROT
BORSTEN = (235, 225, 195)
ZWINGE = (150, 155, 175)
SIEB_RAND = (175, 178, 195)
SIEB_NETZ = (90, 90, 105)
SIEB_GRIFF = (0, 60, 255)
STAUB = [None, dimmen(WEISS, 0.2), dimmen(WEISS, 0.36), dimmen(WEISS, 0.55)]   # Puderstaub in drei deutlichen Stufen

RUNDE = 255
OFEN_B = 18                                    # Ofen: Spalten 0 bis 17, die Tür in 16 und 17
X_RUHE = 28                                    # linke Kante des Stollens auf dem Tisch
ABSTAND = 40                                   # so weit rückt alles je Runde nach rechts
Y_OBEN = 7                                     # oberste Zeile des Stollens
FORM = ["......xxxxxxxxxxxx......",
        "...xxxxxxxxxxxxxxxxxx...",
        ".xxxxxxxxxxxxxxxxxxxxxx.",
        "xxxxxxxxxxxxxxxxxxxxxxxx",
        "xxxxxxxxxxxxxxxxxxxxxxxx",
        "xxxxxxxxxxxxxxxxxxxxxxxx",
        ".xxxxxxxxxxxxxxxxxxxxxx."]
SB, SH = len(FORM[0]), len(FORM)
OBEN = [min(r for r in range(SH) if FORM[r][c] == "x") for c in range(SB)]
_DICKE = [1, 2, 2, 3, 3, 2, 2, 2, 3, 3, 2, 2]
DICKE = _DICKE + _DICKE[::-1]                  # Puderschicht je Spalte, links wie rechts
MITTE = SB // 2 - 1                            # das Sieb (10 breit) steht hier genau über der Mitte
XM = X_RUHE + SB / 2 - 0.5                     # Mitte des Stollens auf dem Tisch

# Ablauf (in Bildern, gezählt ab dem Öffnen der Tür)
T_SCHUB = 4                                    # die Stollen gleiten ein Feld weiter: sanft an, dann
SCHRITTE = [0, 0, 1, 0, 1, 0, 1] + [1] * 34 + [1, 0, 1, 0, 1, 0, 0]   # … je Bild eine Spalte, sanft aus
WEG = [sum(SCHRITTE[:i + 1]) for i in range(len(SCHRITTE))]
assert WEG[-1] == ABSTAND
T_ZU = T_SCHUB + len(SCHRITTE)                 # die Tür schließt
START = RUNDE - T_ZU                           # bei diesem Bild beginnt der Ablauf (die Tür geht auf); der
#                                                Schub liegt so am Ende der Runde, Bild 0: der neue Stollen ist da
T_DAMPF, T_DAMPF_ENDE = 14, 60                 # der frische Stollen dampft (so lange steigt neuer Dampf auf)
T_PINSEL = 56                                  # der Pinsel kommt von rechts oben …
PINSEL_HOLEN = (7, 4, 7)                       # … senkt sich, tupft in die Butter, trägt sie hinüber
T_STRICH, PINSEL_ZUG, PINSEL_RAUS = T_PINSEL + sum(PINSEL_HOLEN), 18, 7   # zwei Striche, dann hebt er ab
T_GLANZ = T_STRICH + 2 * PINSEL_ZUG + 1        # fertig gebuttert: ein Lichtstreif zieht über die Kruste
T_TROPFEN = (T_GLANZ + 1, T_GLANZ + 9)         # links, dann rechts läuft ein Buttertropfen herunter
T_SIEB, SIEB_REIN, SIEB_ZUG, SIEB_ZUR_MITTE, SIEB_KLOPFEN = 114, 8, 24, 5, 24
T_KLOPFEN = T_SIEB + SIEB_REIN + 2 * SIEB_ZUG + SIEB_ZUR_MITTE
KLOPFER = (2, 9, 16)                           # dreimal klopfen (Bilder ab T_KLOPFEN)
T_REIFEN = [80, 115, 150, 185]                 # der Stollen im Ofen bräunt in vier Stufen
T_FUNKELN, FUNKEN_DAUER = 232, 6               # fertig: vier Funken nacheinander, bis der Schub beginnt

PINSEL = [".....hh", "....hh.", "...hh..", "..hh...", "mmm....", "bbb....", "yyy...."]
PINSEL_FARBEN = {"h": STIEL, "m": ZWINGE, "b": BORSTEN, "y": BORSTEN}
BUTTER_X, BUTTER_Y, BUTTER_B, BUTTER_H = 58, 11, 5, 3                # Butterstück auf dem Teller rechts
SIEB = ["rrrrrrrrrrgggg", ".nnnnnnnn.....", "..nnnnnn......"]
VORRAT = ["...wwww.......", "....ww........", ".............."]             # Puderzucker im Sieb wird weniger
SIEB_FARBEN = {"w": WEISS, "r": SIEB_RAND, "n": SIEB_NETZ, "g": SIEB_GRIFF}
FUNKEN = [(X_RUHE + 1, 5), (X_RUHE + SB // 2, 3), (X_RUHE + SB - 2, 5)]
BALLEN = [(0, 4.4, 5.0, 0), (6.5, 3.6, 5.6, 5), (12.5, 2.8, 6.6, 10)]   # Wolke: Abstand von der Mitte, Radius, Höhe, Takt
#          bis Bild, Stufen (Kern, Ballen, Saum), gehoben
VERGEHT = [(28, (3, 2, 1), 0), (34, (2, 2, 1), 1), (40, (2, 1, 1), 1), (46, (1, 1, 1), 2), (51, (1, 1, 0), 3),
           (56, (1, 0, 0), 4)]


def _sanft(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def _spalte(c):
    return max(0, min(SB - 1, int(round(c))))


# ── Ofen ───────────────────────────────────────────────────────────
def ofen(bild, u):
    """Ofen im Schnitt: oben das Gehäuse mit Lampe und Knopf, darunter der glühende Backraum, rechts
    die Tür, die zum Herausgleiten nach oben fährt. Heizstab und Lampe gehen gemeinsam im Takt von
    51 Bildern auf und ab (51 teilt 255, damit die Runde auch hier ohne Sprung schließt)."""
    offen = min(9, 1 + u * 9 // 6) if u < T_ZU else max(0, 9 - (u - T_ZU) * 9 // 6)
    bild.rechteck(0, 5, OFEN_B, 10, GLUT)
    heizt = u % 51 < 26
    bild.rechteck(0, 5, OFEN_B - 2, 1, STAB[heizt])
    bild.rechteck(0, 1, OFEN_B, 1, OFEN_HELL)
    bild.rechteck(0, 2, OFEN_B, 3, OFEN)
    bild.rechteck(OFEN_B - 2, 5, 2, 1, OFEN)
    bild.rechteck(2, 3, 2, 1, dimmen(ROT, 1.0 if heizt else 0.6))               # Heizlampe
    bild.rechteck(OFEN_B - 2, 3, 2, 1, OFEN_HELL)                               # Drehknopf (in den Türspalten)
    bild.rechteck(OFEN_B - 2, 6, 2, 9 - offen, OFEN_HELL)                       # Tür


# ── Stollen ────────────────────────────────────────────────────────
def stollen(bild, x0, stufe=4, butter=None, puder=None, tropfen=(0, 0), glanz=None):
    """Stollen auf seinem Blech. butter(c) → 0/1/2 Pixel Butterglanz von oben, puder(c) → 0 nichts,
    1 Hauch, 2 Schicht, 3 dicke Schicht (eine Zeile über die Kruste hinaus); glanz ist die Spalte
    eines kurzen Lichtstreifs auf der Butter."""
    bild.rechteck(x0 - 2, 14, SB + 4, 1, BLECH)
    bild.setze(x0 - 2, 13, BLECH)
    bild.setze(x0 + SB + 1, 13, BLECH)
    for c in range(SB):
        x = x0 + c
        if not 0 <= x < B:
            continue
        for r in range(OBEN[c], SH):
            if FORM[r][c] == "x":
                bild.setze(x, Y_OBEN + r, SCHATTEN[stufe] if r == SH - 1 else TEIG[stufe])
        for r in range(OBEN[c], OBEN[c] + (butter(c) if butter else 0)):
            bild.setze(x, Y_OBEN + r, BUTTER)
        if glanz is not None and 0 <= c - glanz < 2 and not (puder and puder(c)):
            bild.setze(x, Y_OBEN + OBEN[c], GLANZ)                   # Lichtstreif über der Butter
        for seite, lang in enumerate(tropfen):                       # Buttertropfen an den Flanken
            if lang and c == (4, SB - 5)[seite]:
                for r in range(OBEN[c] + 2, OBEN[c] + 2 + lang):
                    bild.setze(x, Y_OBEN + r, BUTTER)
        stand = puder(c) if puder else 0
        if stand:
            for r in range(OBEN[c], OBEN[c] + (1 if stand == 1 else DICKE[c])):
                bild.setze(x, Y_OBEN + r, WEISS)
            if stand >= 3 and 0 < c < SB - 1:
                bild.setze(x, Y_OBEN + OBEN[c] - 1, WEISS)
            if stand >= 2 and c in (0, SB - 1):                      # Puder auch neben dem Stollen auf dem Blech
                bild.rechteck(x - (c == 0), 13, 2, 1, WEISS)


def dampf(bild, u, x0):
    """Frisch aus dem Ofen: zwei Dampffähnchen steigen über dem Stollen auf (je zwei Punkte, alle
    drei Bilder eine Zeile höher); der letzte Dampf ist fort, wenn der Pinsel zu streichen beginnt."""
    for n, c in enumerate((7, 16)):
        for versatz in (0, 9):
            t = (u + n * 5 + versatz) % 18
            x, y = x0 + c + round(math.sin(t / 2.5 + n)), 5 - t // 3
            if T_DAMPF <= u - t < T_DAMPF_ENDE and x > OFEN_B and bild.hole(x, y) == WAND:
                bild.setze(x, y, STAUB[2 if y > 2 else 1])


# ── Butter und Pinsel ──────────────────────────────────────────────
def butterteller(bild):
    bild.rechteck(BUTTER_X - 1, 14, BUTTER_B + 2, 1, TELLER)
    bild.rechteck(BUTTER_X, BUTTER_Y, BUTTER_B, BUTTER_H, BUTTER)


def _am_stollen(bc):
    """Pinsel über Spalte bc des Stollens → (linke Borstenspalte, unterste Borstenzeile)."""
    auf = min(OBEN[_spalte(bc + d)] for d in (-1, 0, 1))
    return X_RUHE + bc - 1, Y_OBEN + auf - 1


def pinsel_lage(u):
    """(linke Borstenspalte, unterste Borstenzeile, Zug, Spalte auf dem Stollen) oder None.
    Zug 0 kommt, 1 tupft in die Butter und trägt sie hinüber, 2 erster Strich, 3 zweiter, 4 hebt ab."""
    p = u - T_PINSEL
    if p < 0:
        return None
    senken, tupfen, tragen = PINSEL_HOLEN
    tx, ty = BUTTER_X + 1, BUTTER_Y
    if p < senken:                                                   # kommt von rechts oben
        a = 1 - _sanft((p + 1) / senken)
        return tx + round(a * 3), ty - round(a * 13), 0, None
    p -= senken
    if p < tupfen:                                                   # tupft zweimal in die Butter
        return tx + p // 2, ty + 1 - p % 2, 1, None
    p -= tupfen
    if p < tragen:                                                   # im Bogen hinüber zum Stollen
        a = _sanft((p + 1) / (tragen + 1))
        zx, zy = _am_stollen(SB - 2)
        return (round(tx + 1 + (zx - tx - 1) * a),
                round(ty + (zy - ty) * a - 3 * math.sin(math.pi * a)), 1, None)
    p -= tragen
    if p < PINSEL_ZUG:                                               # erster Strich nach links
        bc = round(SB - 2 - (SB - 3) * p / (PINSEL_ZUG - 1))
        return _am_stollen(bc) + (2, bc)
    p -= PINSEL_ZUG
    if p < PINSEL_ZUG:                                               # zweiter Strich zurück
        bc = round(1 + (SB - 3) * p / (PINSEL_ZUG - 1))
        return _am_stollen(bc) + (3, bc)
    p -= PINSEL_ZUG
    if p < PINSEL_RAUS:                                              # hebt nach rechts oben ab
        a = _sanft((p + 1) / PINSEL_RAUS)
        x, y = _am_stollen(SB - 2)
        return x + round(a * 7), y - round(a * 10), 4, None
    return None


def butter_stand(u):
    """→ Funktion Spalte → Dicke des Butterglanzes (0, 1 oder 2 Pixel)."""
    lage = pinsel_lage(u)
    if u < T_STRICH:
        return lambda c: 0
    if lage is None or lage[2] == 4:
        return lambda c: 2
    bc = lage[3]
    if lage[2] == 2:
        return lambda c: 1 if c >= bc - 1 else 0
    return lambda c: 2 if c <= bc + 1 else 1


def pinsel(bild, lage):
    x, y, zug, bc = lage
    farben = dict(PINSEL_FARBEN, y=BUTTER) if 1 <= zug <= 3 else PINSEL_FARBEN   # Butter an den Borsten
    bild.figur(x, y - len(PINSEL) + 1, PINSEL, farben)
    if zug == 3 and bc >= 4:                                         # Glanz hinter dem Pinsel
        bild.setze(X_RUHE + bc - 3, Y_OBEN + OBEN[bc - 3], GLANZ)


# ── Sieb, Puder und Wolke ──────────────────────────────────────────
def sieb_lage(u):
    """(linke Spalte der Mitte auf dem Stollen, Höhe, Klopfen, rieselt) oder None."""
    q = u - T_SIEB
    if q < 0:
        return None
    if q < SIEB_REIN:                                                # senkt sich von oben
        return 1, 5 - (q + 1) * 5 // SIEB_REIN, 0, False
    q -= SIEB_REIN
    if q < SIEB_ZUG:                                                 # erster Gang nach rechts
        return 1 + (SB - 4) * q / (SIEB_ZUG - 1), 0, 0, True
    q -= SIEB_ZUG
    if q < SIEB_ZUG:                                                 # zweiter Gang zurück
        return SB - 3 - (SB - 4) * q / (SIEB_ZUG - 1), 0, 0, True
    q -= SIEB_ZUG
    if q < SIEB_ZUR_MITTE:
        return 1 + (MITTE - 1) * _sanft((q + 1) / SIEB_ZUR_MITTE), 0, 0, True
    q -= SIEB_ZUR_MITTE
    if q < SIEB_KLOPFEN:
        return MITTE, 0, 1 if any(k <= q < k + 2 for k in KLOPFER) else 0, q < KLOPFER[-1] + 4
    q -= SIEB_KLOPFEN
    if q < SIEB_REIN:
        return MITTE, (q + 1) * 5 // SIEB_REIN, 0, False
    return None


def puder_stand(u):
    """→ Funktion Spalte → Puderstand 0 bis 3."""
    q = u - T_SIEB - SIEB_REIN
    if q < 0:
        return lambda c: 0
    lage = sieb_lage(u)
    sc = round(lage[0]) if lage else MITTE
    if q < SIEB_ZUG:
        return lambda c: 1 if c <= sc + 1 else 0
    if q < 2 * SIEB_ZUG:
        return lambda c: 2 if c >= sc else 1
    k = u - T_KLOPFEN
    weit = (0, 5, 9, 13)[sum(1 for t in KLOPFER if k >= t + 2)]      # je Klopfer wächst die dicke Schicht
    return lambda c: 3 if abs(c - (SB - 1) / 2) < weit else 2


def schleier(bild, u, lage):
    """Rieselnder Puderzucker unter dem Sieb: matter Schleier bis auf den Stollen, darin vier Körner."""
    sc = round(lage[0])
    for dx in range(-3, 5):
        c = sc + dx
        if not 0 <= c < SB:
            continue
        rand = dx in (-3, 4)
        for y in range(5 if rand else 4, Y_OBEN + OBEN[c]):
            if bild.hole(X_RUHE + c, y) == WAND:
                bild.setze(X_RUHE + c, y, STAUB[1 if rand else 3 if lage[2] else 2])
    for dx, phase in ((-2, 0), (0, 2), (1, 3), (3, 1)):
        c = sc + dx
        y = 4 + (u + phase) % 4
        if 0 <= c < SB and bild.hole(X_RUHE + c, y) in STAUB:
            bild.setze(X_RUHE + c, y, WEISS)


def wolke(bild, u):
    """Puderwolke beim Klopfen: bläht sich mit jedem Klopfer hinter dem Stollen auf (fünf Ballen,
    links wie rechts gleich, dicht über dem Stollen ein heller Kern), steigt dann langsam und
    verblasst in Stufen. Nur auf der schwarzen Wand."""
    k = u - T_KLOPFEN
    stufe = next((v for v in VERGEHT if k < v[0]), None)
    if k <= KLOPFER[0] or stufe is None:
        return
    _, (kern, mitte, saum), hub = stufe
    gross = sum(min(1.0, (k - t) / 4) for t in KLOPFER if k > t) / len(KLOPFER)
    ballen = [(d, r * (0.5 + 0.5 * gross) + 0.3 * math.sin((u + takt) * math.pi / 7), cy - hub)
              for d, r, cy, takt in BALLEN[:1 + round(gross * 2.4)]]
    for y in range(0, 14):
        for x in range(OFEN_B + 1, B):
            if bild.hole(x, y) not in (WAND, STAUB[1], STAUB[2]):
                continue
            n = 0
            if ((x - XM) / (10.5 * gross)) ** 2 + ((y - 5.5 + hub) / 2.3) ** 2 <= 1:
                n = kern
            for d, r, cy in ballen:
                e = (abs(x - XM) - d) ** 2 + (y - cy) ** 2
                n = max(n, mitte if e <= r * r else saum if e <= (r + 1) ** 2 else 0)
            if n and (bild.hole(x, y) == WAND or STAUB.index(bild.hole(x, y)) < n):
                bild.setze(x, y, STAUB[n])


def sieb(bild, u, lage):
    sc, hoch, klopf, rieselt = lage
    ruck = (0, 1, 0, -1)[(u // 2) % 4] if rieselt and u < T_KLOPFEN else 0
    q = u - T_SIEB - SIEB_REIN
    vorrat = VORRAT[0 if q < SIEB_ZUG else 1 if u < T_KLOPFEN + KLOPFER[-1] else 2]
    bild.figur(X_RUHE + round(sc) - 4 + ruck, klopf - hoch, [vorrat] + SIEB, SIEB_FARBEN)


def funkeln(bild, u):
    """Fertig: Funken blitzen nacheinander über dem Stollen auf (Punkt, Kreuz, Punkt)."""
    k = (u - T_FUNKELN) % RUNDE
    if k < 4 * FUNKEN_DAUER:
        x, y = FUNKEN[(k // FUNKEN_DAUER) % len(FUNKEN)]
        bild.setze(x, y, WEISS)
        if k % FUNKEN_DAUER in (2, 3):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x + dx, y + dy, GELB)


def bilder():
    liste = []
    for f in range(RUNDE):
        u = (f - START) % RUNDE
        bild = Bild(WAND)
        bild.rechteck(0, 15, B, 1, TISCH)
        ofen(bild, u)
        butterteller(bild)
        if u < T_ZU:                                                 # alle rücken ein Feld weiter
            s = WEG[u - T_SCHUB] if u >= T_SCHUB else 0
            stollen(bild, X_RUHE + s, 4, lambda c: 2, lambda c: 3, (2, 2))     # der fertige, hinaus
            stollen(bild, X_RUHE - ABSTAND + s)                                 # der neue aus dem Ofen
            stollen(bild, X_RUHE - 2 * ABSTAND + s, 0)                          # der nächste, noch blass
            dampf(bild, u, X_RUHE - ABSTAND + s)
        else:
            tropfen = tuple(min(2, max(0, (u - t) // 4 + 1)) for t in T_TROPFEN)
            glanz = (u - T_GLANZ) * 3 if 0 <= u - T_GLANZ < SB // 3 else None
            stollen(bild, X_RUHE, 4, butter_stand(u), puder_stand(u), tropfen, glanz)
            stollen(bild, X_RUHE - ABSTAND, sum(1 for t in T_REIFEN if u >= t))
            dampf(bild, u, X_RUHE)
            lage = sieb_lage(u)
            if lage and lage[3]:
                schleier(bild, u, lage)
            wolke(bild, u)
            if lage:
                sieb(bild, u, lage)
            lage = pinsel_lage(u)
            if lage:
                pinsel(bild, lage)
        funkeln(bild, u)
        liste.append(bild)
    return liste
