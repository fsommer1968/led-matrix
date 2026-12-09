"""Lebkuchenherz: Am Stand unter der Lichterkette steht ein großes, noch nacktes Lebkuchenherz auf
der Theke, links daneben die Bäckerin mit weißer Mütze, ganz links hängt ein kleines fertiges Herz.
Mit der Spritztüte zieht die Bäckerin den Zuckerguss: erst den weißen Rand einmal rundherum, dann
einen rosa Kringel quer über die Mitte, zuletzt einen gelben Zuckerpunkt. Inzwischen kommt von
rechts die Kundin und wartet vor der Theke. Die Bäckerin bindet ein rotes Band an, das Herz
glitzert kurz, sie hebt es hoch, trägt es hinüber und hängt es der Kundin um; die hüpft zweimal vor
Freude (kleine rosa Herzen steigen auf) und geht mit dem Herzen vor dem Bauch davon. Die Bäckerin
winkt, geht zurück, bückt sich und holt das nächste nackte Herz unter der Theke hervor – die Runde
geht ohne Sprung in sich über, 255 Bilder. Kein Text auf dem Herzen.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Wand, Thekenkante und Theke als einfarbige Streifen
über die ganze Breite, die Lichterkette einfarbig in festem Raster ohne Blinken (zweifarbig kostet
2,7 KB mehr), nur EIN hängendes Herz (jedes kostet 7–14 KB), kein Schnee, keine Sterne. Die Bytes
gehen in das Herz (13×10) und die beiden Figuren. Der Teig ist sehr dunkel (Braun leuchtet auf den
LEDs sonst orange) und steht vor einer blauen Wand, damit er nicht verschmilzt.
"""
from basis import B, GELB, HAUT, HELLBLAU, PINK, ROT, WEISS, Bild

NAME = "lebkuchenherz"
TITEL = "Lebkuchenherz verzieren"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
WAND = (30, 40, 90)                            # große Fläche, gedämpft
KANTE = (150, 160, 200)                        # Tuch auf der Theke
THEKE = (0, 60, 25)
TEIG = (60, 24, 0)                             # dunkel, sonst leuchtet es orange
TUETE = (120, 190, 255)                        # Spritztüte, damit sie sich vom weißen Guss abhebt
AUGE = (50, 25, 10)
KLEID = (220, 0, 30)
JACKE = GELB
HOSE = (0, 60, 255)
SCHUH = (120, 120, 140)
SCHNUR = (120, 0, 15)

# ── Herz 13×10 ─────────────────────────────────────────────────────
HERZ = ["..xxx...xxx..",
        ".xxxxx.xxxxx.",
        "xxxxxxxxxxxxx",
        "xxxxxxxxxxxxx",
        ".xxxxxxxxxxx.",
        "..xxxxxxxxx..",
        "...xxxxxxx...",
        "....xxxxx....",
        ".....xxx.....",
        "......x......"]
# Zuckerguss in der Reihenfolge, in der die Tüte ihn zieht (Spalte, Zeile im Herz)
RAND = [(6, 2), (7, 1), (8, 0), (9, 0), (10, 0), (11, 1), (12, 2), (12, 3), (11, 4), (10, 5), (9, 6),
        (8, 7), (7, 8), (6, 9), (5, 8), (4, 7), (3, 6), (2, 5), (1, 4), (0, 3), (0, 2), (1, 1), (2, 0),
        (3, 0), (4, 0), (5, 1)]                                      # weiß, einmal rundherum
KRINGEL = [(3, 4), (4, 3), (5, 3), (6, 4), (7, 4), (8, 4), (9, 3)]   # rosa Welle über die Mitte
PUNKT = (6, 6)                                                       # gelber Zuckerpunkt
BAND = [(5, 0), (6, 1), (7, 0)]                                      # rotes Band in der Kerbe
# ein fertiges kleines Herz hängt links an der Lichterkette (gedämpft, damit das große Herz führt)
KLEIN = [".oo.oo.", "oxxoxxo", "oxxpxxo", ".oxxxo.", "..oxo..", "...o..."]
KLEIN_X = 6
F_KLEIN = {"o": (190, 0, 120), "x": TEIG, "p": (170, 170, 190)}
FREUDE = ["x.x", "xxx", ".x."]                 # rosa Herzchen neben der hüpfenden Kundin

# ── Figuren ────────────────────────────────────────────────────────
# Bäckerin hinter der Theke (Blick nach rechts), 5 breit, oben bei y = 1
BAECKERIN = ["wwwww", ".www.", ".hha.", ".hhh.", "rrrrr", "rwwwr", "rwwwr", "rwwwr", "rwwwr", "rwwwr",
             "rwwwr", "rwwwr", "rwwwr", "rwwwr", "rwwwr"]
# Kundin vor der Theke (Blick nach links), 5 breit, y = 1 … 15; zwei Schritte
KUNDIN = [[".mmm.", "mmmmm", ".ahh.", ".hhh.", "jjjjj", "jjjjj", "jjjjj", "jjjjj", "hjjjh", ".jjj.",
           ".jjj.", ".b.b.", ".b.b.", ".b.b.", ".k.k."],
          [".mmm.", "mmmmm", ".ahh.", ".hhh.", "jjjjj", "jjjjj", "jjjjj", "jjjjj", "hjjjh", ".jjj.",
           ".jjj.", ".b.b.", ".b.b.", ".b.k.", ".k..."]]
F_BAECKERIN = {"w": WEISS, "h": HAUT, "a": AUGE, "r": KLEID}
F_KUNDIN = {"m": HELLBLAU, "h": HAUT, "a": AUGE, "j": JACKE, "b": HOSE, "k": SCHUH}

# ── Orte ───────────────────────────────────────────────────────────
HX0, HY0 = 24, 2                               # Herz auf der Theke (linke obere Ecke)
HX1, HY1 = 38, 5                               # Herz vor dem Bauch der Kundin
KX = 44                                        # Kundin (Mitte) vor der Theke
BX0, BX1 = 17, HX1 - 7                         # Bäckerin (Mitte): am Herz, bei der Übergabe
RUHE = (23, 9)                                 # Spitze der Tüte in Ruhe
UNTEN = (23, 16)                               # Tüte unter der Theke

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
RAND_AB = 6                                    # 26 Punkte, je zwei Bilder
KRINGEL_AB = 66                                # 7 Punkte, je drei Bilder
PUNKT_AB = 92
BAND_AB = 109
HEBEN, TRAGEN, HAENGT = 124, 126, 154          # anheben, hinübertragen, hängt um
GEHT, FORT = 177, 222                          # Kundin geht, ist aus dem Bild
KOMMT, DA = 64, 110                            # Kundin kommt, steht vor der Theke
BUECKEN, NEU = 201, 213                        # Bäckerin bückt sich, neues Herz steigt auf
TUETE_AB = 237                                 # Bäckerin nimmt die Tüte wieder


def weg(a, b, t):
    """Punkt zwischen a und b, t von 0 bis 1."""
    t = max(0.0, min(1.0, t))
    return (round(a[0] + (b[0] - a[0]) * t), round(a[1] + (b[1] - a[1]) * t))


def im_herz(p, x0=HX0, y0=HY0):
    return (x0 + p[0], y0 + p[1])


def spitze(f):
    """Spitze der Spritztüte: (x, y, Farbe des Gusses) oder None."""
    if f < RAND_AB:
        return weg(RUHE, im_herz(RAND[0]), f / RAND_AB) + (WEISS,)
    if f < 58:
        return im_herz(RAND[(f - RAND_AB) // 2]) + (WEISS,)
    if f < 62:
        return weg(im_herz(RAND[-1]), RUHE, (f - 57) / 4) + (WEISS,)
    if f < KRINGEL_AB:
        return weg(RUHE, im_herz(KRINGEL[0]), (f - 61) / 4) + (PINK,)
    if f < 87:
        return im_herz(KRINGEL[min(6, (f - KRINGEL_AB) // 3)]) + (PINK,)
    if f < 90:
        return weg(im_herz(KRINGEL[-1]), RUHE, (f - 86) / 3) + (PINK,)
    if f < PUNKT_AB:
        return weg(RUHE, im_herz(PUNKT), (f - 89) / 3) + (GELB,)
    if f < 96:
        return im_herz(PUNKT) + (GELB,)
    if f < 104:
        return weg(im_herz(PUNKT), UNTEN, (f - 95) / 8) + (GELB,)
    if f >= TUETE_AB:
        return weg(UNTEN, RUHE, (f - TUETE_AB + 1) / 10) + (WEISS,)
    return None


def herz_ort(f):
    """Linke obere Ecke des verzierten Herzens."""
    if f < HEBEN:
        return HX0, HY0
    if f < GEHT:
        x = HX0 + round((HX1 - HX0) * max(0.0, min(1.0, (f - TRAGEN) / 24)))
        y = HY0 - 1 + round((HY1 - HY0 + 1) * max(0.0, min(1.0, (f - 146) / 8)))
        return x, y + huepfer(f)
    return kundin_x(f) - 6, HY1


def huepfer(f):
    return -1 if 160 <= f < 164 or 168 <= f < 172 else 0


def kundin_x(f):
    if f < DA:
        return KX + 23 - round(23 * (f - KOMMT) / (DA - KOMMT))
    if f < GEHT:
        return KX
    return KX + round(27 * (f - GEHT) / (FORT - GEHT))


def baeckerin_lage(f, tip):
    """Mitte der Bäckerin und wie tief sie sich bückt."""
    tief = 0
    if BUECKEN <= f < NEU:
        tief = min(4, round(4 * (f - BUECKEN + 1) / 10))
    elif NEU <= f < NEU + 9:
        tief = 4 - round(4 * (f - NEU + 1) / 9)
    if tip:                                                          # beim Verzieren geht sie mit
        return BX0 + max(0, min(4, (tip[0] - HX0 - 2) // 2)), tief
    if HEBEN <= f < GEHT:
        return herz_ort(f)[0] - 7, tief
    if GEHT <= f < BUECKEN:
        return BX1 - round((BX1 - BX0) * (f - GEHT) / (BUECKEN - GEHT)), tief
    return BX0, tief


def hand(f, bx, tip, neu_y):
    """Hand der Bäckerin (x, y) oder None, wenn der Arm am Körper bleibt."""
    seite = (BX0 + 3, 10)
    kerbe = (HX0 + 6, HY0 - 1)
    griff = (HX0 - 1, HY0 + 3)
    if tip:
        return tip[0] - 3, tip[1] - 2
    if f < BAND_AB:
        return weg(seite, kerbe, (f - 103) / 5)
    if f < 113:
        return kerbe
    if f < 117:
        return weg(kerbe, seite, (f - 112) / 4)
    if f < 123:
        return weg(seite, griff, (f - 116) / 6)
    if f < 155:
        x, y = herz_ort(f)
        return x - 1, y + 3
    if f < 159:
        return weg((HX1 - 1, HY1 + 3), (BX1 + 3, 10), (f - 154) / 4)
    if f < GEHT:                                                     # winkt
        return bx + 4 + (f // 3) % 2, 2
    if neu_y is not None and neu_y <= 8 and f < 235:                 # hält das neue Herz
        return HX0 - 1, neu_y + 3
    if 235 <= f < TUETE_AB:
        return weg(griff, seite, (f - 234) / 2)
    return None


def herz(bild, x0, y0, rand, kringel, punkt, band):
    bild.figur(x0, y0, HERZ, {"x": TEIG})
    for dx, dy in RAND[:rand]:
        bild.setze(x0 + dx, y0 + dy, WEISS)
    for dx, dy in KRINGEL[:kringel]:
        bild.setze(x0 + dx, y0 + dy, PINK)
    if punkt:
        bild.setze(x0 + PUNKT[0], y0 + PUNKT[1], GELB)
    if band:
        for dx, dy in BAND:
            bild.setze(x0 + dx, y0 + dy, ROT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        for x in range(2, B, 4):                                     # Lichterkette, festes Raster
            bild.setze(x, 0, GELB)
        bild.setze(KLEIN_X, 1, SCHNUR)
        bild.figur(KLEIN_X - 3, 2, KLEIN, F_KLEIN)

        tip = spitze(f)
        neu_y = 12 - min(10, (f - NEU + 1) // 2) if f >= NEU else None
        bx, tief = baeckerin_lage(f, tip)
        bild.figur(bx - 2, 1 + tief, BAECKERIN, F_BAECKERIN)

        rand = 0 if f < RAND_AB else min(len(RAND), (f - RAND_AB) // 2 + 1)
        kringel = 0 if f < KRINGEL_AB else min(len(KRINGEL), (f - KRINGEL_AB) // 3 + 1)
        fertig = (rand, kringel, f >= PUNKT_AB, f >= BAND_AB)
        if f < HEBEN:                                                # Herz auf der Theke
            herz(bild, HX0, HY0, *fertig)
        if neu_y is not None:                                        # das nächste, noch nackt
            herz(bild, HX0, neu_y, 0, 0, False, False)

        h = hand(f, bx, tip, neu_y)
        if h:
            bild.linie(bx + 2, 6 + tief, h[0], h[1], KLEID)
            bild.setze(h[0], h[1], HAUT)
        if tip:
            bild.rechteck(tip[0] - 2, tip[1] - 2, 2, 2, TUETE)
            bild.setze(tip[0], tip[1], tip[2])
        if 113 <= f < 123:                                           # fertig: das Herz glitzert
            bild.setze(*((HX0 + 13, HY0) if f % 4 < 2 else (HX0 + 12, HY0 + 6)), GELB)
        for x, ab in ((52, 158), (57, 164)):                         # Freude: Herzchen steigen auf
            if ab <= f < ab + 14:
                bild.figur(x, 9 - (f - ab) // 2, FREUDE, {"x": PINK})

        bild.rechteck(0, 12, B, 1, KANTE)
        bild.rechteck(0, 13, B, 3, THEKE)

        if KOMMT <= f < FORT:                                        # Kundin vor der Theke
            kx = kundin_x(f)
            geht = f < DA or f >= GEHT
            bild.figur(kx - 2, 1 + huepfer(f), KUNDIN[(f // 3) % 2 if geht else 0], F_KUNDIN,
                       spiegeln=f >= GEHT - 4)
            if 130 <= f < HAENGT:                                    # streckt die Arme aus
                bild.setze(kx - 3, 7, JACKE)
                bild.setze(kx - 4, 6, HAUT)
        if HEBEN <= f < FORT:                                        # Herz in der Luft und umgehängt
            herz(bild, *herz_ort(f), *fertig)
        liste.append(bild)
    return liste
