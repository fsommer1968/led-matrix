"""Po-Rutscher: Drei Kinder sausen nacheinander auf runden bunten Rutschtellern den Hang hinab,
heben an der kleinen Schneeschanze ab und landen aufeinander – das erste bäuchlings im Schnee,
das zweite bäuchlings obendrauf, das dritte thront sitzend auf dem Haufen und jubelt. Die Teller
kullern nach jeder Landung hochkant aus dem Bild. Zum Schluss stehen die drei von oben nach
unten wieder auf, springen herunter und laufen den Tellern nach; die Runde beginnt mit leerem
Hang neu – 255 Bilder.

Neu gezeichnet (07.12.2026): wenige, große Figuren (Kopf 3×4, auf dem Teller neun Zeilen hoch),
jedes Kind mit eigener Mützen-, Jacken- und Tellerfarbe, damit der Haufen als drei einzelne
Kinder lesbar bleibt. Sparsam: Hang in breiten Stufen, liegende Kinder mit gleichen
Nachbarspalten, drei Sterne, kein Schneefall.
"""
from basis import B, GELB, HAUT, NACHTBLAU, ROT, WEISS, Bild, dimmen

NAME = "po_rutscher"
TITEL = "Po-Rutscher-Knäuel"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Oberkante des Schnees
HANG = (78, 90, 140)                           # darunter gedämpft (große Fläche)
HOSE = (70, 70, 95)
AUGE = (50, 25, 10)
MOND = (240, 230, 170)
TANNE = (0, 95, 35)
STAMM = (33, 18, 7)
STERN = (255, 240, 200)
STERNE = [(15, 1, 0, 32), (33, 3, 11, 40), (46, 0, 23, 24)]          # x, y, Phase, Periode

BODEN = 14                                     # Schneezeile im Auslauf
RUTSCH, FLUG = 22, 12                          # Bilder auf dem Hang, Bilder in der Luft
LANDUNG = RUTSCH + FLUG
X_EIN, X_AB = -10, 20                          # linke Kante der Figur: Start und Absprung

# Kinder: Mütze, Jacke, Teller, Start, Landeplatz (x, Zeile unter der Figur), Flughöhe, Aufstehen
KINDER = [
    dict(muetze=ROT, jacke=(0, 90, 255), teller=GELB, start=0, x=43, y=14, hub=3.6, auf=228),
    dict(muetze=GELB, jacke=(0, 190, 60), teller=(255, 90, 0), start=56, x=39, y=11, hub=2.4, auf=216),
    dict(muetze=(0, 200, 255), jacke=(255, 0, 160), teller=(170, 0, 255), start=112, x=39, y=9,
         hub=1.2, auf=204),
]

# auf dem Teller (Blick nach rechts), 10 breit; s Schal, g Handschuh, k Stiefel, t Teller
FAHRT = [["...mmm....", "...mmm....", "...hha....", "...hhh....", ".ssjjj....", "...jjjjg..",
          "...bbbbbk.", "tttttttttt", ".tttttttt."],
         ["...mmm....", "...mmm....", "...hha....", ".s.hhh....", "..sjjj....", "...jjjjg..",
          "...bbbbbk.", "tttttttttt", ".tttttttt."]]
# Arme hoch im Flug (der Teller kommt darunter)
FLIEGT = ["...mmm....", ".g.mmm.g..", ".j.hha.j..", ".j.hhh.j..", "..jjjjj...", "...jjj....",
          "...bbbbbk."]
TELLER = ["tttttttttt", ".tttttttt."]
# oben auf dem Haufen, Beine angezogen: Arme hoch und halb hoch (jubelt)
SITZT = [["...mmm....", ".g.mmm.g..", ".j.hha.j..", ".j.hhh.j..", "..jjjjj...", "...jjj....",
          "...bbbk..."],
         ["...mmm....", "...mmm....", ".g.hha.g..", ".j.hhh.j..", "..jjjjj...", "...jjj....",
          "...bbbk..."]]
# bäuchlings, Kopf rechts und aufgestützt, 11 breit und 4 hoch: Beine gerade, Unterschenkel hoch
# (strampelt), Fuß wippt (wenn schon jemand obendrauf liegt). Das obere Kind liegt vier Spalten
# weiter links, so bleibt jeder Kopf frei.
LIEGT = ["........mmm", "....jjjjmmm", "kbbbjjjjhha", "kbbbjjjghhh"]
STRAMPELT = ["..k.....mmm", "..b.jjjjmmm", "..bbjjjjhha", "..bbjjjghhh"]
WIPPT = ["........mmm", "k...jjjjmmm", "bbbbjjjjhha", ".bbbjjjghhh"]
# zu Fuß nach rechts, 4 breit
GEHT = [["mmm.", "mmm.", "hha.", "hhh.", "jjj.", "jjjg", "b.b.", "k.k."],
        ["mmm.", "mmm.", "hha.", "hhh.", "jjj.", "jjjg", ".b..", ".k.."]]
# Teller hochkant (rollt): rund, der dunkle Punkt wandert
RAD = [".ttt.", "ttttt", "ttttt", "ttttt", ".ttt."]
PUNKT = [(1, 2), (2, 1), (3, 2), (2, 3)]


def hang_y(x):
    """Oberkante des Schnees: links der Hang in Stufen, eine Mulde, die Schanze, rechts der Auslauf."""
    if x >= 30:
        return BODEN
    if x >= 24:
        return 12 - (x - 24) // 2                                    # Schanze: 12, 11, 10
    if x < 0:
        return 8
    return min(13, 8 + (x + 3) // 4)


def stand(x0):
    """Zeile unter dem Teller: die höchste Stelle unter dem Sitz (die Figur bleibt gerade)."""
    return min(hang_y(x) for x in range(x0 + 3, x0 + 8))


def setze(bild, x0, unten, zeilen, farben):
    """Zeichnet die Figur so, dass ihre letzte Zeile über der Zeile `unten` liegt."""
    bild.figur(x0, unten - len(zeilen), zeilen, farben)


def tanne(bild, x, hoehe):
    """Schlanke Tanne am Hang: alle drei Zeilen eine Stufe breiter, Schneehaube, Stamm."""
    fuss = hang_y(x)
    for k in range(hoehe - 1):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, fuss - hoehe + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, fuss - 1, STAMM)
    bild.setze(x, fuss - hoehe, KANTE)


def staub(bild, cx, cy, k):
    """Schnee spritzt bei der Landung nach beiden Seiten (fünf Bilder)."""
    if 0 <= k < 5:
        farbe = WEISS if k < 3 else dimmen(WEISS, 0.5)
        for vx, vy in ((-1.7, -0.9), (-0.8, -1.5), (0.8, -1.5), (1.7, -0.9)):
            bild.setze(cx + vx * (k + 1), cy + vy * (k + 1) + 0.25 * k * k, farbe)


def abgang(k, x0, y0, x_sprung, x_lande, hub):
    """Aufstehen, bis zum Rand des Haufens gehen, herunterspringen, hinauslaufen.
    Liefert (x, Zeile unter der Figur, Schrittbild)."""
    if k < 3:
        return x0, y0, 0
    k -= 3
    if k < x_sprung - x0:
        return x0 + k, y0, (k // 2) % 2
    k -= x_sprung - x0
    dauer = 7 if y0 < BODEN else 0                                   # vom Haufen herunter
    if k < dauer:
        s = (k + 1) / (dauer + 1)
        return (round(x_sprung + (x_lande - x_sprung) * s),
                round(y0 + (BODEN - y0) * s - 4 * hub * s * (1 - s)), 0)
    k -= dauer
    return x_lande + k, BODEN, (k // 2) % 2


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(60, 2, 2.2, MOND)
        tanne(bild, 16, 10)                                          # Tanne hinter der Bahn
        for x in range(B):
            y0 = hang_y(x)
            bild.setze(x, y0, KANTE)
            for y in range(y0 + 1, 16):
                bild.setze(x, y, HANG)

        vorn = []                                                    # was vor dem Haufen liegt
        for i, kind in enumerate(KINDER):
            t = f - kind["start"]
            farben = {"m": kind["muetze"], "h": HAUT, "a": AUGE, "j": kind["jacke"],
                      "g": kind["muetze"], "k": kind["muetze"], "b": HOSE,
                      "s": kind["teller"], "t": kind["teller"]}
            if t < 0:
                continue
            if t < RUTSCH:                                           # den Hang hinunter, schneller werdend
                x = X_EIN + round((X_AB - X_EIN) * (t / RUTSCH) ** 1.5)
                unten = stand(x)
                if t > 9:                                            # Schnee stäubt hinter dem Teller
                    bild.setze(x - 1, unten - 1, WEISS)
                    bild.setze(x - 3 - f % 2, unten - 2 - f % 2, dimmen(WEISS, 0.6))
                setze(bild, x, unten, FAHRT[(f // 2) % 2], farben)
            elif t < LANDUNG:                                        # Flug von der Schanze im Bogen
                s = (t - RUTSCH) / FLUG
                x = round(X_AB + (kind["x"] - X_AB) * s)
                y = 11 + (kind["y"] - 11) * s - 4 * kind["hub"] * s * (1 - s)
                vorn.append((x, round(y), FLIEGT + TELLER, farben))
            elif f < kind["auf"]:                                    # auf dem Haufen
                k = t - LANDUNG
                if i < 2:                                            # bäuchlings, Kopf rechts
                    oben_frei = i == 0 and f < KINDER[1]["start"] + LANDUNG or \
                        i == 1 and f < KINDER[2]["start"] + LANDUNG
                    if oben_frei:
                        zeilen = STRAMPELT if (k // 5) % 2 else LIEGT
                    else:
                        zeilen = WIPPT if ((f + i * 4) // 8) % 2 else LIEGT
                    setze(bild, kind["x"], kind["y"], zeilen, farben)
                else:                                                # sitzt obenauf und jubelt
                    setze(bild, kind["x"], kind["y"] - 1, SITZT[(k // 4) % 2], farben)
                # der Teller schießt unten heraus und kullert hochkant davon
                rx = round(53 + k * 1.2)
                if rx < B:
                    setze(bild, rx, BODEN, RAD, farben)
                    px, py = PUNKT[k % 4]
                    bild.setze(rx + px, BODEN - 5 + py, dimmen(kind["teller"], 0.35))
                staub(bild, kind["x"] + 5, kind["y"] - 2, k)
            else:                                                    # steht auf und läuft den Tellern nach
                k = f - kind["auf"]
                if i == 0:
                    x, y, schritt = abgang(k, 47, BODEN, 47, 47, 0)
                elif i == 1:
                    x, y, schritt = abgang(k, 47, 11, 47, 56, 2.0)
                else:
                    x, y, schritt = abgang(k, 43, 8, 43, 56, 1.4)
                if x < B:
                    vorn.append((x, y, GEHT[schritt], farben))
        for x, y, zeilen, farben in vorn:
            setze(bild, x, y, zeilen, farben)
        liste.append(bild)
    return liste
