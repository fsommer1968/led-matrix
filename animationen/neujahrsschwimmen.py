"""Neujahrsschwimmen: Neujahrsmorgen am verschneiten Seeufer, Morgenrot über dem dunklen Waldsaum,
rechts ragt ein verschneiter Holzsteg in den See. Vier Badegäste stehen in ihre bunten Decken
gewickelt am Ufer, zwei mit Weihnachtsmütze, zwei mit Bommelmütze; links schaut ein Zuschauer im
Wintermantel zu, die Thermoskanne in der einen, den dampfenden Becher in der anderen Hand. Einer
nach dem anderen lässt die Decke in den Schnee fallen, der Zuschauer hebt den Becher, und alle vier
rennen in bunten Badesachen jubelnd mit den Armen in der Luft in den eisigen See – es spritzt. Bis
zum Bauch im Wasser jubeln sie noch kurz, dann werden sie in deutlichen Stufen erst blass, dann
blau, sie schreien (Atemwölkchen), fuchteln mit den Armen, der Zuschauer hüpft vor Lachen – und sie
rennen sofort wieder heraus zu ihren Decken. Eingewickelt schlottern sie, der Zuschauer reicht
heißen Tee hinüber, und in Stufen werden die Gesichter wieder hautfarben. Kein Text – 255 Bilder.

0–24     alle stehen eingewickelt am Ufer, einer hüpft sich warm
24–34    die Decken fallen nacheinander in den Schnee, der Zuschauer hebt den Becher (31–42)
34–63    sie rennen jubelnd hinein, im Wasser langsamer, es spritzt
59–100   bis zum Bauch im Wasser: erst Jubel, ab 66 in drei Stufen blau, ab 88 Schreien und Fuchteln
100–128  kehrt marsch, sie rennen wieder heraus (es spritzt) zurück zu den Decken
120–212  eingewickelt schlottern sie, Tee vom Zuschauer (138–180), ab 160 in Stufen wieder hautfarben
212–255  sie stehen wieder still eingewickelt da wie am Anfang, eine hüpft sich warm

Die Runde schließt ohne Sprung: Am Ende stehen alle wieder eingewickelt und hautfarben an ihren
Plätzen; der Dampf aus dem Becher und das Hüpfen laufen im Takt von 17 Bildern (teilt 255).

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Himmel aus drei waagerechten Bändern, ein glatter
Waldsaum, einfarbiges Ufer und gedämpftes, einfarbiges Wasser, ein Steg aus gleichen Spalten, keine
Sonne, wenige Spritzer. Die Decken hängen schmal (drei Spalten) bis zum Boden, die beiden
Weihnachtsmützen sind gleich, und die Arme sieht man nur, wenn sie erhoben sind – so gleichen sich
viele Spalten der vier Figuren.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange, darum ist das Stegholz sehr
dunkel (BRAUN und HELLBRAUN) und trägt eine helle Schneekante, damit es sich vom dunklen Wald und
vom Wasser abhebt. Die Haut ist blass (HAUT) und wird im kalten Wasser in deutlichen Stufen blau.
"""
from basis import B, BRAUN, HAUT, HELLBRAUN, Bild

NAME = "neujahrsschwimmen"
TITEL = "Neujahrsschwimmen im eisigen See"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = [(6, 10, 40), (18, 22, 66), (52, 34, 78)]  # oben, Mitte, Morgenrot über dem Wald
HIMMEL_BIS = [3, 6, 8]                         # … bis vor diese Zeile
WALD = (0, 42, 24)
WALD_SCHNEE = (40, 62, 78)
KANTE = (215, 225, 250)                        # Schneeoberfläche, Schnee auf dem Steg
BODEN = (78, 90, 140)                          # Schnee darunter, gedämpft
WASSER = (0, 24, 66)                           # gedämpft (große Fläche)
SPIEGEL = (30, 58, 118)                        # Wasseroberfläche
WELLE = (90, 130, 200)
SPRITZER = [(235, 240, 255), (130, 190, 255), (60, 110, 200)]
HAUCH = [(210, 215, 240), (130, 135, 165), (62, 66, 96)]   # Atemwölkchen und Teedampf
# Haut im eisigen Wasser: in deutlichen Stufen von HAUT bis Blau
HAUTSTUFEN = [HAUT, (200, 188, 222), (145, 165, 250), (80, 125, 255)]
MUND = (110, 0, 35)
AUGE = (50, 25, 10)
ZITTER = (120, 220, 255)
WEISS = (245, 245, 255)
MUETZE_ROT = (230, 0, 20)

# Zuschauer
MANTEL = (0, 80, 200)
PUDEL = (255, 90, 0)
SCHAL = (255, 210, 0)
KANNE = (150, 150, 175)
BECHER = (235, 0, 40)

# ── Szene ──────────────────────────────────────────────────────────
WALD_OBEN = 8                                  # durchgehender Waldsaum in den Zeilen 8–10
UFER_Y = 11                                    # Schneekante am Ufer = Wasserspiegel
SEE_X = 26                                     # ab dieser Spalte Wasser
STEG_X = 54                                    # Steg ab hier bis zum Rand
H_UNTEN = 16 - UFER_Y - 1                      # Zeilen unter der Kante

# Badegäste: Heimplatz (linke Spalte), Platz im See, Mütze, Mützenfarbe, Bommel/Krempe,
# Badesachen, Frau (Badeanzug bis zur Brust), Decke, Zeitpunkt zum Deckenabwerfen, zur Umkehr
LEUTE = [
    dict(heim=6, ziel=29, muetze="weih", mf=MUETZE_ROT, bf=WEISS, bad=(0, 60, 255), frau=False,
         decke=(0, 170, 0), ab=30, kehrt=100),
    dict(heim=11, ziel=35, muetze="bommel", mf=(255, 210, 0), bf=(255, 0, 0), bad=(255, 0, 160),
         frau=True, decke=(0, 200, 170), ab=28, kehrt=101),
    dict(heim=16, ziel=41, muetze="weih", mf=MUETZE_ROT, bf=WEISS, bad=(255, 210, 0), frau=False,
         decke=(150, 0, 255), ab=26, kehrt=102),
    dict(heim=21, ziel=47, muetze="bommel", mf=(0, 180, 255), bf=WEISS, bad=(255, 0, 0), frau=True,
         decke=(255, 150, 0), ab=24, kehrt=103),
]
LOS = 34                                       # alle rennen los
JUBEL_BIS, SCHREI = 74, 88                     # im Wasser: jubeln bis, schreien ab
BLAU = [66, 76, 86]                            # ab hier Hautstufe 1, 2, 3
WARM = [160, 185, 205]                         # eingewickelt: zurück auf Stufe 2, 1, 0
ZITTERN_BIS = 212
TEE = (138, 180)                               # der Zuschauer reicht Tee
PROST = (31, 42)                               # … hebt den Becher
LACHT = (90, 112)                              # … hüpft vor Lachen


def fuss_y(cx):
    """Unterste Zeile der Figur, je nach Spalte der Körpermitte: am Ufer 10, im See tiefer."""
    if cx < SEE_X:
        return 10
    return min(13, 11 + (cx - SEE_X) // 2)


def wege():
    """Spielt die Läufe einmal durch: je Person und Bild (linke Spalte, Zustand)."""
    alle = []
    for p in LEUTE:
        x, bahn = float(p["heim"]), []
        for f in range(255):
            if f < p["ab"]:
                zustand = "decke"
            elif f < LOS:
                zustand = "steht"
            elif f < p["kehrt"] and x < p["ziel"]:
                x = min(p["ziel"], x + (0.8 if x + 2 >= SEE_X else 1.0))
                zustand = "rein"
            elif f < p["kehrt"]:
                zustand = "see"
            elif x > p["heim"]:
                x = max(p["heim"], x - (1.0 if x + 2 >= SEE_X else 1.3))
                zustand = "raus"
            else:
                zustand = "heim"
            bahn.append((round(x), zustand))
        alle.append(bahn)
    return alle


WEGE = wege()
ANKUNFT = [next(f for f, (x, z) in enumerate(b) if z == "heim") for b in WEGE]


def hautstufe(f):
    if f < 128:
        return sum(f >= t for t in BLAU)
    return 3 - sum(f >= t for t in WARM)


def figur(p, f, arme="", beine=0, mund=False, decke=False, links=False):
    """Zeilen einer Person, 5 Spalten breit, 9 hoch (Blick nach rechts; links = gespiegelt).
    m Mütze, w Bommel/Krempe, h Haut, a Auge, o Mund, s Badesachen, d Decke.
    arme: "" (am Körper, unsichtbar), "oben", "links" oder "rechts" (nur einer oben);
    beine: 0 stehen, 1 und 2 Laufschritte."""
    if p["muetze"] == "weih":                  # Zipfel mit Bommel nach hinten, weiße Krempe
        z = ["wm...", ".mmm.", ".www."]
    else:
        z = ["..w..", ".mmm.", ".www."]
    z += [".hha.", ".hho." if mund else ".hhh."]
    if decke:
        z += [".ddd.", ".ddd.", ".ddd.", ".ddd."]
    else:
        z += [".sss." if p["frau"] else ".hhh.", ".sss."]
        links_hoch = arme in ("oben", "links")  # vom Betrachter aus
        rechts_hoch = arme in ("oben", "rechts")
        for zeile in (1, 2):                   # erhobene Arme neben der Mütze
            z[zeile] = ("h" if links_hoch else z[zeile][0]) + z[zeile][1:4] + ("h" if rechts_hoch else ".")
        z += [[".h.h.", ".h.h."], [".h.h.", "h...h"], ["..h..", "..h.."]][beine]
    if links:
        z = [zeile[::-1] for zeile in z]
    return z


def zeichne(bild, x0, fuss, zeilen, farben, wackelt=0):
    """Mit den Füßen auf Zeile fuss; was über dem See unter dem Wasserspiegel liegt, bleibt verdeckt.
    wackelt = alles außer der untersten Zeile um so viele Spalten versetzt (Schlottern)."""
    oben = fuss - len(zeilen) + 1
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            x = x0 + dx + (wackelt if dy < len(zeilen) - 1 else 0)
            y = oben + dy
            if c != "." and not (x >= SEE_X and y >= UFER_Y):
                bild.setze(x, y, farben[c])


def landschaft(bild):
    y0 = 0
    for farbe, bis in zip(HIMMEL, HIMMEL_BIS):
        bild.rechteck(0, y0, B, bis - y0, farbe)
        y0 = bis
    bild.rechteck(0, WALD_OBEN, B, UFER_Y - WALD_OBEN, WALD)
    bild.rechteck(0, WALD_OBEN, B, 1, WALD_SCHNEE)     # verschneiter Waldrand
    bild.rechteck(0, UFER_Y, SEE_X, 1, KANTE)
    bild.rechteck(0, UFER_Y + 1, SEE_X, H_UNTEN, BODEN)
    bild.rechteck(SEE_X, UFER_Y, B - SEE_X, 1, SPIEGEL)
    bild.rechteck(SEE_X, UFER_Y + 1, B - SEE_X, H_UNTEN, WASSER)
    # Steg: Schneekante, Bohlen, zwei Pfähle im Wasser
    bild.rechteck(STEG_X, 9, B - STEG_X, 1, KANTE)
    bild.rechteck(STEG_X, 10, B - STEG_X, 1, HELLBRAUN)
    for px in (STEG_X + 1, STEG_X + 7):
        bild.rechteck(px, UFER_Y, 1, 3, BRAUN)


def hauch(bild, x, y, a, richtung):
    """Ein Atemwölkchen, a Bilder alt: steigt schräg auf und wird in zwei Stufen dünner."""
    if 0 <= a < 3:
        bild.setze(x, y, HAUCH[0])
    elif 3 <= a < 6:
        bild.setze(x + richtung, y - 1, HAUCH[1])
        bild.setze(x + 2 * richtung, y - 1, HAUCH[1])
    elif 6 <= a < 9:
        bild.setze(x + 2 * richtung, y - 2, HAUCH[2])


TROPFEN = [(-0.6, -1.5), (0.7, -1.4), (-1.3, -1.0), (1.2, -1.1)]     # Anfangstempo (x, y)


def spritzen(bild, f):
    """Wo einer durchs Wasser rennt, fliegen alle zwei Bilder Tropfen auf und fallen zurück;
    beim ersten Platscher (gleich am Ufer) doppelt so viele."""
    for bahn in WEGE:
        for a in range(6):
            s = f - a
            if s < 0 or s % 2:
                continue
            x, zustand = bahn[s]
            cx = x + 2
            if zustand not in ("rein", "raus") or cx < SEE_X:
                continue
            for vx, vy in TROPFEN[:4 if cx < SEE_X + 4 else 2]:
                y = UFER_Y + vy * a + 0.3 * a * a
                if y < UFER_Y:
                    bild.setze(cx + vx * a, y, SPRITZER[min(2, a // 2)])


def zuschauer(bild, f):
    """Der Zuschauer links im Mantel, Thermoskanne in der linken Hand, Becher in der rechten."""
    farben = {"m": PUDEL, "h": HAUT, "a": AUGE, "s": SCHAL, "k": MANTEL, "t": KANNE, "b": BECHER}
    z = [".....", ".mmm.", ".mmm.", ".hha.", ".sss.", ".kkkb", "tkkk.", "tkkk.", ".kkk."]
    becher = (4, 5)
    if PROST[0] <= f < PROST[1]:               # hebt den Becher: Prost Neujahr!
        z[3], z[4], z[5] = ".hhab", ".sssk", "kkkk."
        becher = (4, 3)
    elif TEE[0] <= f < TEE[1]:                 # reicht Tee hinüber
        z[5] = "kkkkk"
        becher = (5, 5)
    hops = 1 if LACHT[0] <= f < LACHT[1] and (f // 3) % 2 else 0          # hüpft vor Lachen
    zeichne(bild, 0, 10 - hops, z, farben)
    bx, by = becher[0], 2 + becher[1] - hops
    if becher[0] == 5:
        bild.setze(bx, by, BECHER)
    for start in range(-17, 255, 17):          # Dampf aus dem Becher
        hauch(bild, bx, by - 1, f - start, 1)


def huepft(i, f):
    """Eingewickelt am Ufer hüpft sich die zweite warm (alle 17 Bilder, nicht beim Schlottern)."""
    return 1 if i == 1 and (f < 28 or f >= ZITTERN_BIS + 5) and f % 17 < 2 else 0


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        landschaft(bild)
        zuschauer(bild, f)
        stufe = hautstufe(f)
        for i, p in enumerate(LEUTE):
            x, zustand = WEGE[i][f]
            h = HAUT if zustand in ("decke", "steht") else HAUTSTUFEN[stufe]
            farben = {"m": p["mf"], "w": p["bf"], "h": h, "a": AUGE, "o": MUND, "s": p["bad"],
                      "d": p["decke"]}
            stapel = zustand not in ("decke",) and not (zustand == "heim" and f >= ANKUNFT[i] + 2)
            if stapel:                         # die Decke liegt im Schnee
                bild.rechteck(p["heim"] + 1, 9, 3, 2, p["decke"])
            cx = x + 2
            fuss = fuss_y(cx)
            if zustand == "decke":
                zeichne(bild, x, 10 - huepft(i, f), figur(p, f, decke=True), farben)
            elif zustand == "steht":
                if f < p["ab"] + 2:            # die Decke rutscht herunter
                    zeichne(bild, x, 10, figur(p, f), farben)
                    bild.rechteck(x, 8 + (f - p["ab"]), 5, 2, p["decke"])
                else:
                    zeichne(bild, x, 10, figur(p, f, arme="oben" if f >= LOS - 3 else ""), farben)
            elif zustand == "rein":
                zeichne(bild, x, fuss, figur(p, f, arme="oben", beine=1 + (f // 2) % 2), farben)
            elif zustand == "see":
                if f < JUBEL_BIS:
                    arme = "oben" if (f // 4) % 2 else ""
                elif f < SCHREI:
                    arme = ""
                else:
                    arme = ("links", "rechts")[(f // 2 + i) % 2]
                schreit = f >= SCHREI
                zeichne(bild, x, fuss, figur(p, f, arme=arme, mund=schreit), farben)
                bild.setze(x - 1 + 6 * ((f // 4 + i) % 2), UFER_Y, WELLE)
                if schreit:
                    hauch(bild, x + 4, fuss - 4, (f + 3 * i) % 9, 1)
            elif zustand == "raus":
                zeichne(bild, x, fuss, figur(p, f, arme=("links", "rechts")[(f // 2) % 2],
                                              beine=1 + (f // 2) % 2, mund=True, links=True), farben)
            else:                              # wieder daheim: Decke um, schlottern
                a = f - ANKUNFT[i]
                if a < 2:
                    zeichne(bild, x, 10, figur(p, f, links=True), farben)
                    bild.rechteck(x, 8 - a, 5, 2, p["decke"])
                else:
                    wackelt = (f + i) % 2 if f < ZITTERN_BIS else 0
                    zeichne(bild, x, 10 - huepft(i, f), figur(p, f, decke=True, mund=stufe >= 2), farben,
                            wackelt)
                    if f < ZITTERN_BIS and not wackelt:    # Zitterstriche neben der Decke
                        bild.setze(x, 7, ZITTER)
                        bild.setze(x + 4, 7, ZITTER)
                    if stufe >= 1:
                        hauch(bild, x + 5, 6, (f + 5 * i) % 14, 1)
        spritzen(bild, f)
        liste.append(bild)
    return liste
