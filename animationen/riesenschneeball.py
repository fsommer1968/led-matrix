"""Riesenschneeball: Oben auf dem Hang schiebt ein Kind eine kleine Schneekugel an, zwei weitere
winken weiter unten. Die Kugel kippt über die Kante, reißt das erste Kind mit, rollt los und
wächst; die beiden anderen reißen die Arme hoch, laufen noch ein paar Schritte und werden
ebenfalls eingerollt. Unten dreht sich die riesige Kugel mit drei Mützen und drei Paar Stiefeln
aus, zerplatzt zu einem Haufen, aus dem nacheinander die drei Köpfe auftauchen. Sie jubeln,
stapfen den Hang wieder hinauf, der Haufen sackt zusammen, und oben formt das erste Kind schon
die nächste Kugel – 255 Bilder.

Sparsam gezeichnet: Himmel und Hang sind zwei ruhige Flächen mit drei Sternen, Mond und einer
Tanne; es bewegen sich nur die Kugel und die Kinder. Was aus der Kugel ragt, wird aus dem
Drehwinkel gerechnet (Kopf: Gesicht und Mütze, Beine: Farbe der Jacke und Stiefel), die Kugel
selbst zeigt zwei wandernde Dellen, damit man das Rollen sieht. Standorte der Kinder und SCHLUPF
sind so gewählt, dass die drei Köpfe und Beinpaare rundum verteilt herausragen (mindestens 45°).
"""
import math

from basis import B, GELB, HAUT, HELLBLAU, NACHTBLAU, PINK, ROT, WEISS, Bild, dimmen

NAME = "riesenschneeball"
TITEL = "Der Riesenschneeball"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Oberkante des Schnees
HANG = (78, 90, 140)                           # darunter gedämpft (große Fläche)
DELLE = (120, 135, 195)                        # Schatten in der Kugel
AUGE = (50, 25, 10)
MOND = (240, 230, 170)
TANNE = (0, 95, 35)
STAMM = (33, 18, 7)
STERN = (255, 240, 200)
STERNE = [(21, 1, 0, 32), (30, 0, 11, 40), (46, 2, 23, 24)]          # x, y, Phase, Periode

RUNDE = 255
F_LOS = 24                                     # bis hierhin schiebt das erste Kind
X_START, X_KANTE, X_ENDE = 7.5, 10.5, 48.5     # Mitte der Kugel: Anfang, losgelassen, Ende
GROESSE = [(7.5, 3), (10.5, 4), (15, 6), (20, 8), (26, 10), (33, 12)]   # Mitte x → Durchmesser
SCHLUPF = 1.15                                 # Drehung je Weg (1 = rollt ohne zu rutschen)

# Kinder: Mütze, Jacke. Das erste schiebt, die beiden anderen stehen am Hang (linke Körperspalte).
KINDER = [(ROT, (0, 90, 255)), (GELB, (0, 190, 60)), (HELLBLAU, PINK)]
KIND_X = [1, 24, 35]
FANG_GRAD = [235, 335, 345]                    # Richtung des Kopfes, wenn die Kugel das Kind packt
BEINE = [-60, 55, 45]                          # die Beine ragen so viel Grad daneben heraus
HAUFEN_X = [39, 47, 55]                        # hier stecken die drei im Haufen
HAUFEN = [(39, 57), (38, 58), (37, 59), (37, 59)]                    # Zeilen 10 bis 13: von, bis
SACKT = [(16, 9), (20, 6)]                     # die geplatzte Kugel: Breite, Höhe, je zwei Bilder
T_DREHT, T_BUECKT, T_SCHIEBT = 226, 230, 247   # oben: umdrehen, neue Kugel formen, anschieben

# Figuren 7 breit (Körper in den Spalten 2–4), Blick nach rechts: m Mütze, h Gesicht, a Auge,
# j Jacke, g Handschuh, b Hose, k Stiefel
STEHT = ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjjg.", "..b.b..", "..k.k.."]
GEHT = [STEHT, STEHT[:6] + ["...b...", "...k..."]]
WINKT = ["..mmm..", "..mmm.g", "..hha.j", "..hhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."]
JUBEL = ["..mmm..", "g.mmm.g", "j.hha.j", ".jhhhj.", "..jjj..", "..jjj..", "..b.b..", "..k.k.."]
RENNT = [JUBEL, JUBEL[:6] + ["...b...", "...k..."]]
SCHIEBT = [["...mmm.", "...mmm.", "...hha.", "...hhh.", "..jjj..", "..jjjjg", "..b.b..", "..k.k.."],
           ["...mmm.", "...mmm.", "...hha.", "...hhh.", "..jjj..", "..jjjjg", "...b...", "...k..."]]
BUECKT = [".......", ".......", "...mmm.", "...mmm.", "...hha.", "..jjjj.", "..jjj.g", "..bbk.."]

# Schnee spritzt beim Zerplatzen: Richtungen in Grad (0 = rechts, 270 = oben)
SPRITZER = [180, 205, 230, 255, 280, 305, 330, 355]


def hang_y(x):
    """Oberkante des Schnees: links die Kuppe, dann alle vier Spalten eine Stufe, rechts der Auslauf."""
    if x <= 9:
        return 8
    return min(14, 8 + (x - 6) // 4)


def tanne(bild, x, hoehe):
    """Schlanke Tanne hinter der Bahn: alle drei Zeilen eine Stufe breiter, Schneehaube, Stamm."""
    fuss = hang_y(x)
    for k in range(hoehe - 1):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, fuss - hoehe + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, fuss - 1, STAMM)
    bild.setze(x, fuss - hoehe, KANTE)


def durchmesser(cx):
    """Die Kugel wächst mit dem Weg (ganze Pixel)."""
    for (xa, da), (xb, db) in zip(GROESSE, GROESSE[1:]):
        if cx < xb:
            return int(da + (db - da) * (cx - xa) / (xb - xa) + 0.5)
    return GROESSE[-1][1]


def links(cx, d):
    return math.floor(cx - d / 2 + 0.5)


def tempo(cx):
    """Am Hang schneller werdend, im Auslauf rollt die Kugel aus."""
    if cx < 26:
        return 0.35 + 0.5 * (cx - X_KANTE) / 15.5
    if cx < 34:
        return 0.85
    return max(0.3, 0.85 - (cx - 34) * 0.045)


def bahn():
    """Je Bild (Mitte x, Durchmesser, Drehwinkel im Bogenmaß), bis die Kugel unten liegen bleibt."""
    liste, cx, dreh = [], X_START, 0.0
    while cx < X_ENDE:
        liste.append((cx, durchmesser(cx), dreh))
        v = (X_KANTE - X_START) / F_LOS if len(liste) <= F_LOS else tempo(cx)
        cx += v
        dreh += SCHLUPF * v / (durchmesser(cx) / 2)
    return liste + [(X_ENDE, durchmesser(X_ENDE), dreh)] * 2


def plan():
    """Rechnet die Abfahrt einmal durch: die Bahn der Kugel, was die Kinder am Hang bis dahin tun
    (x, Haltung), in welchem Bild die Kugel sie packt und unter welchem Winkel sie dann stecken."""
    weg = bahn()
    fang, vor = [F_LOS, None, None], [None, [], []]
    for i in (1, 2):
        x = float(KIND_X[i])
        for f, (cx, d, _) in enumerate(weg):
            abstand = x - (links(cx, d) + d - 1)                     # bis zur rechten Spalte der Kugel
            if abstand <= 0:
                fang[i] = f
                break
            if abstand > 7:
                haltung = "winkt"
            elif abstand > 4:
                haltung = "schreck"
            else:
                haltung = "flieht"
                x += 0.3
            vor[i].append((x, haltung))
    versatz = [FANG_GRAD[i] - math.degrees(weg[fang[i]][2]) for i in range(3)]
    return weg, vor, fang, versatz


def kind(bild, x, fuss, zeilen, farben, nach_links=False):
    """Figur, deren Körper ab Spalte x steht; fuss = Zeile der Stiefel."""
    bild.figur(x - 2, fuss - 7, zeilen, farben, spiegeln=nach_links)


def ragt(bild, mx, my, r, grad, halb, stufen):
    """Ein Balken, der in Richtung grad aus der Kugel ragt (quer `halb` breit); stufen = [(bis, Farbe)]
    vom Rand der Kugel nach außen. Nichts davon liegt im Schnee."""
    ux, uy = math.cos(math.radians(grad)), math.sin(math.radians(grad))
    weit = r + stufen[-1][0] + 1
    for y in range(int(my - weit), int(my + weit) + 1):
        for x in range(int(mx - weit), int(mx + weit) + 1):
            if y >= hang_y(x):
                continue
            vx, vy = x + 0.5 - mx, y + 0.5 - my
            laengs = vx * ux + vy * uy - r
            if laengs <= -0.6 or abs(vx * uy - vy * ux) > halb:
                continue
            for bis, farbe in stufen:
                if laengs <= bis:
                    bild.setze(x, y, farbe)
                    break


def kugel(bild, x0, unten, d, dreh):
    """Runde Schneekugel, d Spalten breit, unterste Zeile `unten`; zwei Dellen wandern mit der Drehung."""
    m = d / 2
    for j in range(d):
        for i in range(d):
            if (i + 0.5 - m) ** 2 + (j + 0.5 - m) ** 2 <= (m - 0.1) ** 2:
                bild.setze(x0 + i, unten - d + 1 + j, WEISS)
    if d >= 5:
        for k in (0, 1):
            for dw in ((0, 0.4) if d >= 9 else (0,)):
                w = dreh + k * math.pi + 1.0 + dw
                bild.setze(int(x0 + m + 0.55 * m * math.cos(w)), int(unten + 1 - m + 0.55 * m * math.sin(w)),
                           DELLE)


def nachher(bild, i, f, platzt, farben):
    """Nach dem Zerplatzen: aus dem Haufen auftauchen, jubeln, den Hang wieder hinaufstapfen;
    das erste Kind formt oben die nächste Kugel."""
    auf, los = platzt + 10 + 6 * i, platzt + 60 + 6 * i
    if f < auf:
        return
    if f < los:                                                      # steckt bis zum Hals im Haufen
        tief = max(0, 4 - (f - auf) // 2)
        if platzt + 36 <= f < platzt + 58 and ((f + 2 * i) // 4) % 2 == 0:
            bild.figur(HAUFEN_X[i] - 2, 4, JUBEL, farben, spiegeln=True)     # hüpft mit erhobenen Armen
        else:
            bild.figur(HAUFEN_X[i] - 2, 6 + tief, STEHT[:8 - tief], farben, spiegeln=True)
        return
    x = HAUFEN_X[i] - 0.6 * (f - los)
    if x > KIND_X[i]:                                                # stapft hinauf
        xi = round(x)
        kind(bild, xi, hang_y(xi + 1) - 1, GEHT[((f - los) // 3) % 2], farben, True)
        return
    fuss = hang_y(KIND_X[i] + 1) - 1
    if i > 0 or f < T_DREHT:
        kind(bild, KIND_X[i], fuss, STEHT, farben, True)
    elif f < T_BUECKT:
        kind(bild, KIND_X[i], fuss, STEHT, farben)
    elif f < T_SCHIEBT:
        kind(bild, KIND_X[i], fuss, BUECKT, farben)
    else:
        kind(bild, KIND_X[i], fuss, SCHIEBT[0], farben)


def bilder():
    weg, vor, fang, versatz = plan()
    platzt = len(weg)
    assert platzt + 131 <= T_DREHT, platzt                           # das erste Kind muss rechtzeitig oben sein
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(61, 2, 2.2, MOND)
        tanne(bild, 16, 9)
        for x in range(B):
            y0 = hang_y(x)
            bild.setze(x, y0, KANTE)
            for y in range(y0 + 1, 16):
                bild.setze(x, y, HANG)

        rollt = f < platzt
        if rollt:
            cx, d, dreh = weg[f]
            x0, unten = links(cx, d), hang_y(int(cx)) - 1
        ragen = []
        for i, (muetze, jacke) in enumerate(KINDER):
            farben = {"m": muetze, "h": HAUT, "a": AUGE, "j": jacke, "g": muetze,
                      "b": dimmen(jacke, 0.5), "k": muetze}
            if not rollt:
                nachher(bild, i, f, platzt, farben)
            elif f >= fang[i]:                                       # steckt in der Kugel und dreht sich mit
                grad = math.degrees(dreh) + versatz[i]
                ragen.append((grad, 1.6, [(1.2, HAUT), (3.4, muetze)]))
                ragen.append((grad + BEINE[i], 1.1, [(1.8, jacke), (3.0, muetze)]))
            elif i == 0:                                             # schiebt die Kugel zur Kante
                kind(bild, x0 - 5, 7, SCHIEBT[(f // 4) % 2], farben)
            else:
                x, haltung = vor[i][f]
                xi = round(x)
                fuss = hang_y(xi + 1) - 1
                if haltung == "winkt":
                    kind(bild, xi, fuss, WINKT if (f // 6) % 2 else STEHT, farben, True)
                elif haltung == "schreck":
                    kind(bild, xi, fuss, JUBEL, farben, True)
                else:                                                # läuft mit erhobenen Armen davon
                    kind(bild, xi, fuss, RENNT[(f // 2) % 2], farben)

        if rollt:
            mx, my = x0 + d / 2, unten + 1 - d / 2
            for grad, halb, stufen in ragen:
                ragt(bild, mx, my, d / 2, grad, halb, stufen)
            kugel(bild, x0, unten, d, dreh)
        else:
            t = f - platzt
            if t < 4:                                                # die Kugel fällt in sich zusammen
                breit, hoch = SACKT[t // 2]
                for k in range(hoch):
                    halb = breit / 2 * math.sqrt(1 - ((hoch - k - 0.5) / hoch) ** 2)
                    bild.rechteck(int(X_ENDE - halb + 0.5), 14 - hoch + k, int(2 * halb + 0.5), 1, WEISS)
            else:
                hoch = max(0, min(4, 4 - (t - 74) // 10))            # der Haufen sackt langsam weg
                for k in range(hoch):
                    a, b = HAUFEN[k]
                    bild.rechteck(a, 14 - hoch + k, b - a + 1, 1, WEISS)
            if t < 8:                                                # Schnee spritzt auseinander
                for grad in SPRITZER:
                    w = math.radians(grad)
                    x = X_ENDE + math.cos(w) * (6 + 1.2 * t)
                    y = 8 + math.sin(w) * (6 + 1.2 * t) + 0.1 * t * t
                    if y < 14:
                        bild.setze(int(x), int(y), WEISS if t < 5 else dimmen(WEISS, 0.55))
            if f >= T_BUECKT + 13:                                   # die nächste Kugel entsteht
                kugel(bild, 6, 7, 3, 0)
            elif f >= T_BUECKT + 8:
                bild.rechteck(6, 6, 2, 2, WEISS)
            elif f >= T_BUECKT + 3:
                bild.setze(6, 7, WEISS)
        liste.append(bild)
    return liste
