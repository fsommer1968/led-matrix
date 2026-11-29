"""Schneetunnel: Eine dicke Schneewand steht quer durchs Bild, man sieht sie im Querschnitt. Von
links und rechts stapft je ein Kind mit Schaufel heran (links rote Mütze, blaue Jacke; rechts pinke
Mütze, grüne Jacke), kniet sich hin und gräbt: stechen, heben, Schnee über die Schulter nach hinten
werfen, ein Stück vorrutschen. Die beiden Gänge wachsen aufeinander zu, bis nur noch eine dünne Wand
dazwischen steht. Beide klopfen dagegen, sie bekommt Risse und bricht. Die Kinder legen die Schaufeln
hin, strecken die Arme durch das Loch, die Handschuhe treffen sich und klatschen ab; dann rutschen
sie vor, bis die Mützen sich berühren, und jubeln (über der Wand blitzen Freudensterne). Das rechte
Kind dreht sich um und krabbelt hinaus, das linke krabbelt durch den ganzen Tunnel hinterher, die
Schaufeln am Fuß. Draußen springen beide jubelnd mit erhobener Schaufel und laufen davon; hinter
ihnen sackt der Tunnel von links nach rechts in sich zusammen, bis die Wand wieder ganz ist. Kein
Text – 255 Bilder.

0–18     die Kinder kommen heran und knien sich an die Wand (das rechte fünf Bilder später)
18–150   links zwölf Grabzüge zu je 11 Bildern (rechts 23–155), je Zug ein bis zwei Spalten
150–164  beide klopfen an die letzte Wand; 158 und 161 Risse, 164 bricht sie, Brocken fallen
166–176  die Arme strecken sich durch, die Handschuhe treffen sich und klatschen ab
176–182  vorrutschen, bis die Mützen sich berühren; 182–192 Jubel, Freudensterne über der Wand
192–216  das rechte Kind krabbelt hinaus, steht auf, springt (216–226) und läuft davon (226–231)
202–230  das linke krabbelt hinterher, springt draußen (230–240) und läuft davon (240–251)
196–253  der Tunnel sackt Spalte für Spalte in fünf Stufen zu

Die Runde schließt ohne Sprung: Das letzte Bild zeigt die geschlossene Wand ohne Kinder, und im
ersten stehen beide noch außerhalb des Bildes; die Sterne funkeln im Takt von 51 und 85 Bildern.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel, Wand und Boden als waagerechte Bänder (gleiche Spalten), der
Tunnel ein einfarbiger dunkler Gang, die Kinder blockig, drei Sterne und ein kleiner Mond, kein
Schneefall. Das rechte Kind ist beim Graben das Spiegelbild des linken (eigene Koordinaten x → 63−x).
"""
from basis import B, BLAU, GELB, HAUT, HELLBRAUN, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, dimmen

NAME = "schneetunnel"
TITEL = "Kinder graben einen Schneetunnel"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (215, 225, 250)                        # Oberkante von Wand und Boden
WAND = (72, 84, 132)                           # Schneewand, gedämpft (große Fläche)
GANG = (6, 8, 26)                              # Tunnel innen, dunkel: der Schaufelstiel bleibt sichtbar
RISS = (30, 36, 70)                            # Risse in der letzten Wand
BROCKEN = (190, 200, 235)
STIEL = HELLBRAUN                              # Holz sehr dunkel (sonst leuchtet es orange)
AUGE = (50, 25, 10)
MOND = (240, 230, 175)
STERN = (255, 240, 200)
STERNE = [(61, 1, 0, 51), (23, 2, 20, 85), (44, 0, 37, 51)]           # x, y, Phase, Periode (teilen 255)

KIND_A = {"m": ROT, "h": HAUT, "a": AUGE, "j": (0, 110, 255), "b": (40, 40, 85), "g": GELB,
          "s": STIEL, "o": ORANGE, "w": WEISS}
KIND_B = {"m": PINK, "h": HAUT, "a": AUGE, "j": (0, 190, 70), "b": (40, 40, 85), "g": ORANGE,
          "s": STIEL, "o": GELB, "w": WEISS}

# ── Wand ───────────────────────────────────────────────────────────
W0, W1 = 8, 55                                 # Wand von Spalte 8 bis 55 (symmetrisch: 63 − 8 = 55)
TUNNEL_OBEN, TUNNEL_UNTEN = 9, 13              # Gang in den Zeilen 9 bis 13
LETZTE = (31, 32)                              # die letzte Wand in der Mitte
GRABEN = 23                                    # so viele Spalten gräbt jedes Kind (8–30 bzw. 33–55)
ZUSACKEN = 196                                 # ab hier sackt Spalte 8 zu, je Bild eine Spalte weiter


def wand_oben(x):
    """Oberkante der Wand: steile Flanken, oben eben."""
    rand = min(x - W0, W1 - x)
    return 4 if rand >= 3 else 7 - rand


# ── Figuren (eigene Koordinaten, Blick nach rechts) ───────────────
# stehend mit Schaufel, Zeilen 7–13; zwei Schritte
STEHEN = [["mmm..", "hha..", "jjjgs", "jjj.s", "jjj.s", "bbb.s", "b.boo"],
          ["mmm..", "hha..", "jjjgs", "jjj.s", "jjj.s", "bbb.s", ".bboo"]]
# kniend beim Graben, Zeilen 9–13, x0 = Unterschenkel; Schaufelspitze bei x0 + 8
STECHEN = ["..mmm....", "..hha....", ".jjjgs...", "bjjj..s..", "bbbb...oo"]
HEBEN = ["..mmm....", "..hha....", ".jjjgsww.", "bjjj..oo.", "bbbb....."]
WERFEN = ["o.mmm....", ".shha....", ".gjjj....", "bjjj.....", "bbbb....."]
# kniend ohne Schaufel; die Schaufel liegt hinter den Füßen (drei Spalten davor, Zeichnung ab x0 − 3)
LIEGT = ["...", "...", "...", "...", "oss"]
KNIEN = [a + b for a, b in zip(LIEGT, ["..mmm....", "..hha....", ".jjjj....", "bjjjg....", "bbbb....."])]
STRECKEN = [[a + b for a, b in zip(LIEGT, z)] for z in (
    ["..mmm....", "..hha....", ".jjjjjjjg", "bjjj.....", "bbbb....."],
    ["..mmm....", "..hhajjjg", ".jjjj....", "bjjj.....", "bbbb....."])]
JUBELN = [a + b for a, b in zip(LIEGT, [".gmmm....", ".jhha....", ".jjj.....", "bjjj.....", "bbbb....."])]
# krabbelnd (Zeilen 10–13), die Schaufel schleift hinten am Fuß
KRABBELN = [[".......mmm", "....jjjjha", "....bjjjg.", "oossb..g.."],
            [".......mmm", "....jjjjha", "...bbjjj.g", "ooss.b...g"]]
# draußen jubelnd mit erhobener Schaufel, Zeilen 4–13 (Körper eine Spalte weiter rechts als STEHEN)
HOCH = ["....o", "....o", "g...s", "jmmmg", ".hha.", ".jjj.", ".jjj.", ".jjj.", ".bbb.", ".b.b."]

ZUG = 11                                       # Bilder je Grabzug: 0–3 stechen, 4–6 heben, 7–10 werfen
ZUEGE = 12
BROCKEN_START = [(31, 9), (32, 10), (31, 11), (32, 12)]


def figur(bild, x0, y0, zeilen, farben, spiegel=False):
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                x = x0 + dx
                bild.setze(B - 1 - x if spiegel else x, y0 + dy, farben[c])


def gegraben(t):
    """Gegrabene Spalten nach t Bildern Graben (je Zug zwei, der letzte nur eine)."""
    if t < 0:
        return 0
    zug, phase = divmod(t, ZUG)
    fertig = min(zug, ZUEGE) * 2 + (2 if zug < ZUEGE and phase >= 4 else 0)
    return min(GRABEN, fertig)


def kind_graben(bild, t, farben, spiegel):
    """Ein Kind in eigenen Koordinaten, t = Bilder seit Beginn seines Auftritts (0 … 150)."""
    if t < 0:
        return
    if t < 16:                                                       # stapft heran
        figur(bild, -6 + t // 2, 7, STEHEN[(t // 2) % 2], farben, spiegel)
        return
    g = t - 18                                                       # Bilder seit Grabbeginn
    if g < 0:                                                        # kniet sich hin
        figur(bild, 0, 9, STECHEN, farben, spiegel)
        return
    zug, phase = divmod(g, ZUG)
    if zug >= ZUEGE:                                                 # fertig: klopft an die letzte Wand
        figur(bild, W0 + GRABEN - 8, 9, STECHEN if (g // 3) % 2 else HEBEN, farben, spiegel)
        return
    x0 = W0 + gegraben(zug * ZUG) - 8
    if phase < 4:
        figur(bild, x0, 9, STECHEN, farben, spiegel)
    elif phase < 7:
        figur(bild, x0, 9, HEBEN, farben, spiegel)
    else:
        figur(bild, x0 + 1, 9, WERFEN, farben, spiegel)


def wurfschnee(bild, t, spiegel):
    """Schnee fliegt über die Schulter nach hinten und fällt auf den Boden."""
    g = t - 18
    for zug in range(ZUEGE):
        w = g - zug * ZUG - 7                                        # Bilder seit dem Wurf
        if 0 <= w <= 5:
            x0 = W0 + gegraben(zug * ZUG) - 8 + 1
            for i, (vx, fall) in enumerate([(1.0, 0.25), (1.5, 0.18), (2.0, 0.12)]):
                x = round(x0 - 1 - vx * w)
                y = round(9 - 0.6 * w + fall * w * w + i * 0.4)
                if 9 <= y <= 13 or (x < W0 and 0 <= y <= 13):
                    bild.setze(B - 1 - x if spiegel else x, y, dimmen(WEISS, 0.9 - 0.1 * i))


def offen(x, f, links, rechts, durch):
    """Oberste offene Zeile des Gangs in Spalte x (None: kein Gang)."""
    if not W0 <= x <= W1:
        return None
    if durch:
        oben = TUNNEL_OBEN
    elif x < W0 + links:
        oben = TUNNEL_OBEN + (x == W0 + links - 1)                   # vorn an der Grabstelle gerundet
    elif x > W1 - rechts:
        oben = TUNNEL_OBEN + (x == W1 - rechts + 1)
    else:
        return None
    if f >= ZUSACKEN:                                                # Decke sinkt in fünf Stufen
        oben += max(0, min(5, (f - ZUSACKEN - (x - W0)) // 2))
    return oben if oben <= TUNNEL_UNTEN else None


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(2.5, 1.5, 1.3, MOND)
        # Freudensterne über der Wand beim Jubel
        if 182 <= f < 192:
            for k, (x, y) in enumerate([(27, 2), (31, 1), (35, 2), (29, 0), (34, 0), (38, 1)]):
                if (f // 3 + k) % 2:
                    bild.setze(x, y, GELB if k % 2 else WEISS)

        links = gegraben(f - 18)
        rechts = gegraben(f - 23)
        durch = 164 <= f
        for x in range(B):
            if W0 <= x <= W1:
                y0 = wand_oben(x)
                bild.setze(x, y0, KANTE)
                for y in range(y0 + 1, 16):
                    bild.setze(x, y, WAND)
                oben = offen(x, f, links, rechts, durch)
                if oben is not None:
                    for y in range(oben, TUNNEL_UNTEN + 1):
                        bild.setze(x, y, GANG)
            else:
                bild.setze(x, 14, KANTE)
                bild.setze(x, 15, WAND)
        # Risse in der letzten Wand, dann Brocken
        if 158 <= f < 164:
            risse = [(31, 11), (32, 12)] + ([(31, 10), (32, 11), (31, 12), (32, 10)] if f >= 161 else [])
            for x, y in risse:
                bild.setze(x, y, RISS)
        if 164 <= f < 172:
            for x, y in BROCKEN_START:
                bild.setze(x, min(TUNNEL_UNTEN, y + (f - 164) // 2 * 2), BROCKEN)

        # Graben (bis 166): das rechte Kind ist das Spiegelbild des linken, 5 Bilder später
        if f < 166:
            kind_graben(bild, f, KIND_A, False)
            kind_graben(bild, f - 5, KIND_B, True)
            wurfschnee(bild, f, False)
            wurfschnee(bild, f - 5, True)
        elif f < 192:                                                # Hände, Mützen, Jubel
            if f < 176:
                x0, zeilen = 23, STRECKEN[(f // 3) % 2]
                zb = za = zeilen
            elif f < 182:
                x0, za, zb = 23 + (f - 175) * 4 // 6, KNIEN, KNIEN
            else:
                x0 = 27
                za = JUBELN if (f // 3) % 2 else KNIEN
                zb = KNIEN if (f // 3) % 2 else JUBELN
            figur(bild, x0 - 3, 9, zb, KIND_B, True)
            figur(bild, x0 - 3, 9, za, KIND_A, False)

        # rechtes Kind: dreht sich um, krabbelt hinaus, springt, läuft davon
        if 192 <= f < 216:
            figur(bild, 32 + (f - 192), 10, KRABBELN[(f // 2) % 2], KIND_B)
        elif 216 <= f < 226:
            figur(bild, 58, 4 - ((f - 216) // 3) % 2, HOCH, KIND_B)
        elif 226 <= f < 232:
            figur(bild, 59 + (f - 226), 7, STEHEN[(f // 2) % 2], KIND_B)
        # linkes Kind: wartet kniend, krabbelt hinterher, springt, läuft davon
        if 192 <= f < 202:
            figur(bild, 24, 9, KNIEN, KIND_A)
        elif 202 <= f < 230:
            figur(bild, 24 + (f - 202), 10, KRABBELN[(f // 2) % 2], KIND_A)
        elif 230 <= f < 240:
            figur(bild, 56, 4 - ((f - 230) // 3) % 2, HOCH, KIND_A)
        elif 240 <= f < 252:
            figur(bild, 57 + (f - 240) * 2 // 3, 7, STEHEN[(f // 3) % 2], KIND_A)
        liste.append(bild)
    return liste
