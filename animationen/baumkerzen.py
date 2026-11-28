"""Baumkerzen: Heiligabend in der dunklen Stube. Opa (weißes Haar, Schnauzbart, rote Strickjacke)
reißt ein Streichholz an, der Docht an seinem langen Anzündstab brennt. Er zündet die echten
Wachskerzen am Christbaum an, eine nach der anderen: erst die linke Seite von außen nach innen,
dann geht er mit dem Stab hinter dem Baum herum (man sieht ihn durch die Zweige, das Flämmchen
wandert über den Wipfel) und zündet die rechte Seite an. Um den Baum wächst ein warmer Schein auf
der Wand, der mit den Flammen atmet; mit den Kerzen wird die Stube wärmer und der Baum heller,
die Flammen flackern unruhig – jede für sich, anders als eine Lichterkette. Dann tritt Opa
zurück, das Enkelkind darf im Nachthemd herein, hüpft vor Freude und zeigt staunend auf den Baum;
links steht der Wassereimer bereit, auf dem Wasser blinkt das Kerzenlicht. Am Ende pustet Opa den
Stab aus, das Kind geht zu Bett, und er löscht die Kerzen mit dem Löschhütchen am Stab, von jeder
steigt ein Rauchfaden auf; er geht zurück nach links, die Stube ist dunkel, und alles beginnt von
vorn – 255 Bilder, die Runde schließt ohne Sprung (letztes und erstes Bild: dunkle Stube, Opa
links, er richtet den Stab auf).

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Baum in einer Farbe und spiegelgleich (auch die roten
Äpfel), Kerzen eine Spalte breit, Opa und Kind drei gleiche Spalten breit (nur Auge und Hand
weichen ab), der Stab meist flach gehalten (gleiche Nachbarspalten), der Schein auf der Wand als
senkrechte Streifen über die ganze Höhe und immer um die Baummitte (kostet nur die Kanten). Wand,
Baum und Figuren werden in deutlichen Stufen heller (die Matrix kennt nur 32 Helligkeitsstufen).
"""
import math
import random

from basis import B, HAUT, Bild, dimmen

NAME = "baumkerzen"
TITEL = "Opa zündet die Baumkerzen an"

RUNDE = 255
CX = 31                                        # Mitte des Baums

# Helligkeit: Stufe 0 dunkel (keine Flamme), 1 nur der Stab brennt, 2…5 je nach Zahl der Kerzen
NACHT = (0, 0, 22)
# Wand in den Helligkeitsstufen 3…9 der Matrix (jede ist auf den LEDs eine sichtbare Stufe)
WAND = [(26, 8, 2), (33, 10, 2), (41, 13, 3), (50, 16, 3), (58, 19, 4), (66, 21, 4), (74, 24, 5)]
FERN = [0, 0, 0, 0, 1, 2]                      # Wand fern vom Baum je Stufe (Index in WAND)
# Schein um den Baum je Stufe: (halbe Breite des inneren Streifens, des äußeren Streifens); außen
# zwei Wandstufen heller als fern, innen vier. Immer um die Baummitte – so bleiben die beiden
# Baumhälften für die Kompression gleich (ein Schein um die einzelne Kerze kostete 50 Bytes je Bild).
SCHEIN = [None, None, (0, 12), (11, 15), (12, 17), (13, 19)]
SCHEIN_STAB = 3                                # brennt nur der Stab: schmaler Schein um sein Flämmchen
TANNE = [(0, 44, 14), (0, 58, 16), (0, 75, 20), (0, 92, 24), (0, 110, 28), (0, 128, 32)]
HELL = [0.45, 0.55, 0.65, 0.78, 0.9, 1.0]      # Figuren, Eimer, Wachs, Stab je Stufe
BODEN = (33, 17, 5)
STAMM = (41, 21, 5)
SPITZE = (230, 0, 40)                          # rote Glasspitze (Gold sähe wie eine Flamme aus)
WACHS = (255, 235, 190)
FLAMME = (255, 200, 50)
FLAMME_HELL = (255, 240, 150)
FLAMME_SPITZE = (255, 100, 0)
BLITZ = (255, 255, 255)
RAUCH = (110, 110, 130)
STAB = (150, 110, 50)                          # Messingstab
HUETCHEN = (200, 200, 225)                     # Löschhütchen
EIMER = (90, 90, 105)
WASSER = (0, 130, 255)
HAAR = (205, 210, 230)
JACKE = (175, 0, 35)
HOSE = (90, 90, 100)
AUGE = (50, 25, 10)
BLOND = (255, 200, 40)
HEMD = (0, 200, 255)                           # Nachthemd des Kindes

# Baum: halbe Breite je Zeile (y = 2…13), drei Etagen; die Astspitzen tragen die Kerzen
HALB = {2: 0, 3: 1, 4: 1, 5: 2, 6: 3, 7: 2, 8: 3, 9: 4, 10: 6, 11: 4, 12: 6, 13: 9}

# Kerzen: (Spalte ab Baummitte, Zeile der Flamme), Wachs in den zwei Zeilen darunter.
# Reihenfolge = Reihenfolge beim Anzünden: links von außen nach innen, Mitte, rechts von innen nach außen
KERZEN = [(-9, 10), (-6, 7), (-3, 3), (-3, 10), (0, 7), (3, 10), (3, 3), (6, 7), (9, 10)]
N = len(KERZEN)
AEPFEL = [(0, 4), (-5, 12), (5, 12), (0, 11)]   # rote Äpfel im Grün, spiegelgleich (Spalte ab Mitte, Zeile)
APFEL = (220, 0, 20)
LINKS = 5                                      # so viele zündet Opa von links an (samt der Mitte)
HAND = [9, 9, 8, 9, 8, 9, 8, 9, 9]             # Zeile der Hand je Kerze
STABLAENGE = 10

# Opa (Blick nach rechts), 10 Zeilen: h Haar, s Haut, a Auge, w Schnauzbart, j Jacke, b Hose
OPA_STEHT = ["hhh", "hsa", "ssw", "jjj", "jjj", "jjj", "bbb", "b.b", "b.b", "b.b"]
OPA_GEHT = ["hhh", "hsa", "ssw", "jjj", "jjj", "jjj", "bbb", ".b.", ".b.", ".b."]
OPA = {"h": HAAR, "s": HAUT, "a": AUGE, "w": HAAR, "j": JACKE, "b": HOSE}
OPA_OBEN = 5                                   # oberste Zeile (Haar)

# Enkelkind (Blick nach rechts): h Haar, s Haut, a Auge, p Nachthemd
KIND_STEHT = ["hhh", "hsa", "ppp", "ppp", "ppp", "s.s"]
KIND_GEHT = ["hhh", "hsa", "ppp", "ppp", "ppp", ".s."]
KIND_JUBEL = ["s...s", "phhhp", ".hsa.", ".ppp.", ".ppp.", ".ppp.", ".s.s."]
KIND_ZEIGT = ["hhh.", "hsa.", "ppps", "ppp.", "ppp.", "s.s."]         # zeigt auf den Baum
KIND = {"h": BLOND, "s": HAUT, "a": AUGE, "p": HEMD}
KIND_X = 13                                    # hier steht das Kind (linke Spalte)
KIND_WEG = 12                                  # so viele Bilder braucht es von der Tür bis dorthin
KIND_HUEPFER = 3

EIMER_X = 1
GLANZ = (150, 220, 255)
GLANZ_TAKT = 17                                # alle 17 Bilder ein kurzer Lichtblitz auf dem Wasser


# ── Ablauf ─────────────────────────────────────────────────────────
def stand(i):
    """Opa an Kerze i: (Mitte x, Zeile der Hand, Winkel des Stabs, Länge, Arm). Der Arm ist der
    Versatz der Hand zur Körpermitte: +2 nach rechts (Blick nach rechts), −2 nach links."""
    dx, fy = KERZEN[i]
    rechts = i >= LINKS
    if rechts:                                  # rechte Seite: an der Baummitte gespiegelt rechnen
        dx = -dx
    dy = fy - HAND[i]
    weit = round(math.sqrt(STABLAENGE ** 2 - dy ** 2))
    hand_x = dx - weit                          # ab Baummitte, links gedacht
    winkel = math.degrees(math.atan2(dy, weit))
    laenge = math.hypot(weit, dy)
    if rechts:
        return (CX - hand_x + 2, HAND[i], -180 - winkel, laenge, -2)
    return (CX + hand_x - 2, HAND[i], winkel, laenge, 2)


def aufrecht(x, blick):
    """Opa hält den Stab aufrecht vor sich."""
    return (x, 11, -90, 9, 2 * blick)


def ablauf():
    """Baut den Ablauf: Stützpunkte (Bild, Stand) und die Zeiten der Ereignisse."""
    punkte, z = [], {"an": [0] * N, "aus": [0] * N}
    f = [0]

    def zu(st, dauer):
        f[0] += dauer
        punkte.append((f[0], st))

    def halte(dauer):
        zu(punkte[-1][1], dauer)

    links, rechts = stand(0)[0], stand(N - 1)[0]
    punkte.append((0, aufrecht(links, 1)))
    z["streichholz"] = 3                        # das Streichholz flammt auf, der Stab brennt
    halte(7)
    for i in range(N):                          # anzünden
        if i == LINKS:                          # hinter dem Baum herum auf die rechte Seite
            zu(aufrecht(stand(i - 1)[0], 1), 4)
            zu(aufrecht(stand(i)[0], -1), 14)
            zu(stand(i), 4)
        else:
            zu(stand(i), 5)
        z["an"][i] = f[0] + 1
        halte(4)
    zu(aufrecht(rechts + 2, -1), 5)             # tritt zurück und schaut
    z["schauen"] = f[0]
    schauen_bei = len(punkte)                   # hier wird die Pause eingefügt
    for i in reversed(range(N)):                # löschen, in umgekehrter Reihenfolge
        if i == LINKS - 1:
            zu(aufrecht(stand(i + 1)[0], -1), 3)
            zu(aufrecht(stand(i)[0], 1), 13)
            zu(stand(i), 3)
        else:
            zu(stand(i), 4)
        z["aus"][i] = f[0] + 1
        halte(2)
    zu(aufrecht(links, 1), 4)
    rest = RUNDE - f[0]                         # der Rest der Runde: alle schauen den brennenden Baum an
    assert rest >= 40, rest
    punkte = punkte[:schauen_bei] + [(g + rest, st) for g, st in punkte[schauen_bei - 1:]]
    z["aus"] = [g + rest for g in z["aus"]]
    z["pusten"] = z["schauen"] + rest - 8       # kurz vor dem Löschen pustet Opa den Stab aus
    z["kind_rein"] = z["an"][N - 1] + 2         # die letzte Kerze brennt: das Kind darf herein
    z["kind_raus"] = z["pusten"] - 6
    return punkte, z


PUNKTE, ZEIT = ablauf()


def opa(f):
    """Stand des Opas im Bild f, zwischen den Stützpunkten gleichmäßig überführt:
    (Mitte x, Zeile der Hand, Winkel, Länge, Arm, Blick)."""
    f = max(0, min(RUNDE, f))
    for (f0, a), (f1, b) in zip(PUNKTE, PUNKTE[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / (f1 - f0) if f1 > f0 else 0
            x, hy, w, l, arm = (a[k] + (b[k] - a[k]) * t for k in range(5))
            x, arm = round(x), round(arm)
            blick = (1 if arm > 0 else -1) if arm else (1 if x < CX else -1)
            return x, round(hy), w, l, arm, blick


def stabspitze(f):
    x, hy, winkel, laenge, arm, _ = opa(f)
    w = math.radians(winkel)
    return round(x + arm + laenge * math.cos(w)), round(hy + laenge * math.sin(w))


def brennt(i, f):
    return ZEIT["an"][i] <= f < ZEIT["aus"][i]


def stab_brennt(f):
    return ZEIT["streichholz"] <= f < ZEIT["pusten"]


def stufe(f):
    n = sum(brennt(i, f) for i in range(N))
    if n == 0:
        return 1 if stab_brennt(f) else 0
    return 2 if n <= 2 else 3 if n <= 4 else 4 if n <= 7 else 5


def folgen(werte, dauern, anzahl, saat):
    """Unruhige Folgen: jeder Wert bleibt ein paar Bilder stehen."""
    alle = []
    for i in range(anzahl):
        z, folge = random.Random(saat + i), []
        while len(folge) < RUNDE:
            folge += [z.choice(werte)] * z.choice(dauern)
        alle.append(folge[:RUNDE])
    return alle


# je Kerze (und für den Stab) eine eigene Folge: 0 kleine Flamme, 1 mit Spitze, 2 hell mit Spitze
FLACKERN = folgen([0, 0, 1, 1, 2], [2, 3, 3, 4, 5], N + 1, 69)
ATMEN = folgen([0, 0, 1], [3, 4, 6, 8], 1, 7)[0]                     # der Schein auf der Wand: mal eine Spalte breiter


def flamme(bild, x, y, art):
    bild.setze(x, y, FLAMME_HELL if art == 2 else FLAMME)
    if art:
        bild.setze(x, y - 1, FLAMME_SPITZE)


def wand(bild, f, st):
    """Wand mit dem Schein der Kerzen: senkrechte Streifen über die ganze Höhe, um die Baummitte."""
    if st == 0:
        return
    bild.rechteck(0, 0, B, 15, WAND[FERN[st]])
    if st == 1:
        bild.rechteck(stabspitze(f)[0] - SCHEIN_STAB, 0, 2 * SCHEIN_STAB + 1, 15, WAND[2])
    if SCHEIN[st]:
        innen, aussen = SCHEIN[st]
        bild.rechteck(CX - aussen, 0, 2 * aussen + 1, 15, WAND[FERN[st] + 2])
        if innen:
            innen += ATMEN[f]
            bild.rechteck(CX - innen, 0, 2 * innen + 1, 15, WAND[FERN[st] + 4])


def baum(bild, f, st):
    for y, halb in HALB.items():
        bild.rechteck(CX - halb, y, 2 * halb + 1, 1, TANNE[st])
    bild.setze(CX, 14, STAMM)
    for dx, y in AEPFEL:
        bild.setze(CX + dx, y, dimmen(APFEL, HELL[st]))
    bild.rechteck(CX, 0, 1, 2, dimmen(SPITZE, HELL[st]))
    for i, (dx, fy) in enumerate(KERZEN):
        x = CX + dx
        bild.rechteck(x, fy + 1, 1, 2, dimmen(WACHS, HELL[st]))
        if brennt(i, f):
            flamme(bild, x, fy, FLACKERN[i][f])
        else:
            t = f - ZEIT["aus"][i]
            if 0 <= t < 6 and f > ZEIT["schauen"]:                   # Rauchfaden steigt auf
                bild.setze(x, fy - 1 - t // 2, dimmen(RAUCH, 1 - t * 0.1))


def aufflammen(bild, f):
    """Eben angezündet: die Kerze flammt zwei Bilder lang hell auf (vor dem Stab gezeichnet)."""
    for i, (dx, fy) in enumerate(KERZEN):
        t = f - ZEIT["an"][i]
        if 0 <= t < 2:
            x = CX + dx
            bild.setze(x, fy, BLITZ)
            bild.setze(x, fy - 1, FLAMME)
            if t == 0:
                bild.setze(x - 1, fy, FLAMME)
                bild.setze(x + 1, fy, FLAMME)


def figur_opa(bild, f, st):
    x, hy, winkel, laenge, arm, blick = opa(f)
    geht = opa(f - 1)[0] != x or opa(f + 1)[0] != x
    zeilen = OPA_GEHT if geht and (f // 2) % 2 else OPA_STEHT
    farben = {k: dimmen(v, HELL[st]) for k, v in OPA.items()}
    bild.figur(x - 1, OPA_OBEN, zeilen, farben, spiegeln=blick < 0)
    hx = x + arm
    bild.setze(hx, hy, farben["s"])
    tx, ty = stabspitze(f)                      # Stab: von der Hand zur Spitze
    n = max(abs(tx - hx), abs(ty - hy), 1)
    for k in range(1, n + 1):
        bild.setze(hx + (tx - hx) * k / n, hy + (ty - hy) * k / n, dimmen(STAB, HELL[st]))
    if stab_brennt(f):
        if f < ZEIT["streichholz"] + 2:         # das Streichholz flammt auf
            for ax, ay in ((0, 0), (-1, 0), (1, 0), (0, -1)):
                bild.setze(tx + ax, ty + ay, BLITZ if (ax, ay) == (0, 0) else FLAMME)
        else:
            flamme(bild, tx, ty, FLACKERN[N][f])
    else:
        bild.setze(tx, ty, dimmen(HUETCHEN, HELL[st]))
        t = f - ZEIT["pusten"]
        if 0 <= t < 6:                          # ausgepustet: Rauch
            bild.setze(tx, ty - 1 - t // 2, dimmen(RAUCH, 1 - t * 0.1))


def figur_kind(bild, f, st):
    """Das Enkelkind kommt von links herein, hüpft dreimal, staunt und geht wieder."""
    rein, raus = ZEIT["kind_rein"], ZEIT["kind_raus"]
    if not rein <= f < raus + KIND_WEG:
        return
    farben = {k: dimmen(v, HELL[st]) for k, v in KIND.items()}
    start = -3
    if f < rein + KIND_WEG:                     # herein
        x = round(start + (KIND_X - start) * (f - rein) / KIND_WEG)
        bild.figur(x, 9, KIND_GEHT if (f // 2) % 2 else KIND_STEHT, farben)
    elif f >= raus:                             # hinaus, Blick nach links
        x = round(KIND_X + (start - KIND_X) * (f - raus + 1) / KIND_WEG)
        bild.figur(x, 9, KIND_GEHT if (f // 2) % 2 else KIND_STEHT, farben, spiegeln=True)
    else:
        t = f - rein - KIND_WEG - 2
        hoch = [0, 1, 2, 2, 2, 1, 0, 0][t % 8] if 0 <= t < 8 * KIND_HUEPFER else 0
        if hoch:
            bild.figur(KIND_X - 1, 8 - hoch, KIND_JUBEL, farben)
        else:                                   # nach dem Hüpfen: zeigt staunend auf den Baum
            bild.figur(KIND_X, 9, KIND_ZEIGT if t >= 8 * KIND_HUEPFER + 4 else KIND_STEHT, farben)


def eimer(bild, f, st):
    """Zinkeimer mit Henkel, nach unten schmaler; das Wasser steht bis zum Rand."""
    grau, x = dimmen(EIMER, HELL[st]), EIMER_X
    bild.rechteck(x + 1, 9, 3, 1, grau)                              # Henkel
    bild.setze(x, 10, grau)
    bild.setze(x + 4, 10, grau)
    bild.rechteck(x, 11, 5, 2, grau)
    bild.rechteck(x + 1, 11, 3, 1, dimmen(WASSER, HELL[st]))
    bild.rechteck(x + 1, 13, 3, 2, grau)
    if st >= 3 and f % GLANZ_TAKT < 2:                               # das Kerzenlicht blinkt auf dem Wasser
        bild.setze(x + 1 + f // GLANZ_TAKT % 3, 11, dimmen(GLANZ, HELL[st]))


def bilder():
    liste = []
    for f in range(RUNDE):
        st = stufe(f)
        bild = Bild(NACHT)
        wand(bild, f, st)
        bild.rechteck(0, 15, B, 1, BODEN)
        eimer(bild, f, st)
        hinten = abs(opa(f)[0] - CX) <= 11      # geht hinter dem Baum herum
        if hinten:
            figur_opa(bild, f, st)
        baum(bild, f, st)
        if not hinten:
            figur_opa(bild, f, st)
        aufflammen(bild, f)
        figur_kind(bild, f, st)
        liste.append(bild)
    return liste
