"""Schneemobil: Polarnacht auf der weiten Schnee-Ebene. Ein rotes Schneemobil mit gelbem Streifen
füllt ein Drittel des Bildes: der Fahrer in grüner Jacke mit weißem Helm und blauem Visier sitzt
vorgebeugt am Lenker, vorn die weiße Kufe, hinten die Raupe, und hinter der Raupe steht eine hohe
weiße Schneefahne. Die Kamera fährt mit, das Schneemobil bleibt die ganze Runde im Bild und hüpft
über kleine Buckel: vorn huschen Markierstangen vorbei, dahinter ziehen Tannen und eine rote Hütte
mit hellem Fenster, ganz hinten langsam die Fjällhügel unter Mond und Sternen. Zweimal kommt von
rechts eine Schneewelle: das Schneemobil zieht vor, klettert mit der Nase voran hinauf, fliegt in
weitem Bogen (unten bleibt sein Schatten, die Fahne reißt ab, die Spur auch), setzt mit der Raupe
zuerst auf, der Fahrer duckt sich, und der Schnee spritzt nach hinten und vorn. Die Runde geht ohne
Sprung in sich über – 255 Bilder.

Anders als Pistenraupe (Hang, Cordspur), Schneepflug (Dorfstraße) und Hundeschlitten (Gespann):
hier ist das Fahrzeug groß und schnell, und es springt.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert, und jede Spalte, die anders ist als ihre Nachbarin, kostet
etwa 10 Bytes. Darum ist das Schneemobil aus Spaltenpaaren gebaut, die Schneefahne aus fünf
Blöcken von drei gleichen Spalten, die Hügel haben breite Stufen, der Mond ist ein Quadrat, und es
gibt nur vier Tannen und zwei Sterne. Der Boden zieht je Bild zwei Spalten (510 je Runde), die
Tannen eine, die Hügel eine alle drei Bilder – alles geht in 255 Bildern genau auf.
"""
import math

from basis import WEISS, Bild

NAME = "schneemobil"
TITEL = "Schneemobil im hohen Norden"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (0, 4, 36)
STERN = (255, 240, 200)
STERN_MATT = (120, 112, 96)
STERNE = [(7, 1, 0, 51), (42, 0, 20, 85)]      # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 170)
FERN = (26, 36, 88)                            # Fjällhügel, dunkel (große Fläche)
KAMM = (104, 120, 180)                         # verschneiter Kamm
HORIZONT = (112, 124, 178)                     # ferner Rand der Ebene
EBENE = (66, 78, 130)                          # Ebene, gedämpft (große Fläche)
WELLE = (150, 164, 214)                        # Schneewelle
KANTE = (228, 236, 255)                        # ihr Kamm
SPUR = (38, 46, 94)                            # Raupenspur und Schatten
TANNE = (0, 95, 35)
HUETTE = (150, 0, 20)
FENSTER = (255, 190, 40)
STANGE = (150, 150, 170)
STANGE_KOPF = (255, 40, 0)
STAUB = [WEISS, (190, 205, 240), (122, 136, 190)]      # Schneefahne: frisch, älter, verweht

# Schneemobil mit Fahrer (Blick nach rechts), 22 breit, 10 hoch. Nachbarspalten sind möglichst
# paarweise gleich (das spart Speicher).
# h Helm, v Visier, j Jacke und Arm, p Hose und Stiefel, w Scheibe, r rot, y Streifen,
# l Scheinwerfer, k Raupe, c Kufe und Strebe
MOBIL = [".....hh...............",
         "....hhhhvv............",
         "....hhhhvv............",
         "....jjjj....ww........",
         "..jjjjjjjjjjww........",
         "..jjjjjj....rrrrrr....",
         "rrpppppppprrrrrrrrll..",
         "rrrrrrrrppyyyyyyyyrr..",
         "kkkkkkkkkk..cc......cc",
         "kkkkkkkkkk..cccccccc.."]
FARBEN = {"h": (240, 242, 250), "v": (0, 130, 255), "j": (0, 205, 80), "p": (30, 60, 200),
          "w": (70, 170, 230), "r": (235, 14, 8), "y": (255, 205, 0), "l": (255, 240, 150),
          "k": (58, 58, 74), "c": (236, 240, 255)}
BREIT = 22
HECK, BUG = 5, 17                              # Spalten, auf denen Raupe und Kufe aufliegen
# Schneefahne: Blöcke von drei Spalten hinter der Raupe, vom Heck nach hinten:
# (oberste Zeile über dem Boden, Höhe, Farbe aus STAUB) – ein Bogen, der steigt und wieder fällt
FAHNE = [(2, 3, 0), (4, 4, 0), (6, 4, 1), (5, 3, 2), (3, 2, 2)]
SPRITZER = [3, 5, 6, 6, 5, 4, 3, 2, 1, 1]      # Höhe des Schnees bei der Landung, Bild für Bild

# ── Ablauf ─────────────────────────────────────────────────────────
RUNDE = 255
TEMPO = 2                                      # Boden: Spalten je Bild
WELT = RUNDE * TEMPO                           # nach 510 Spalten ist der Boden wieder derselbe
BODEN = 14                                     # Zeile, auf der Raupe und Kufe laufen
X0, VOR = 20, 5                                # Platz im Bild; vor dem Sprung zieht es so weit vor
# Wellen: Bild des Absprungs, Länge und Höhe der Rampe, Steigen und Schwerkraft im Flug
WELLEN = [(70, 18, 3, 0.36, 0.032), (190, 12, 2, 0.30, 0.040)]
HOPSER = (4, 5, 21, 22, 38, 39)                 # kleine Buckel: so oft je 51 Bilder hüpft es eine Zeile
STANGEN = 102                                  # Markierstangen alle 102 Spalten
TANNEN = [40, 82, 125, 133]                # in der mittleren Ebene (255 Spalten je Runde)
HUETTE_X = 205
# Fjällhügel: (Höhe, Breite), zusammen 85 Spalten, breite Stufen
HUEGEL = [h for h, b in [(1, 17), (2, 20), (3, 14), (2, 12), (1, 12), (0, 10)]
          for _ in range(b)]


def glatt(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def flugdauer(hoch, steig, fall):
    """Bilder vom Absprung bis zum Aufsetzen (aufgerundet)."""
    return math.ceil((steig + math.sqrt(steig ** 2 + 2 * fall * hoch)) / fall)


SPRUENGE = [(ab, ab + flugdauer(hoch, steig, fall), lang, hoch, steig, fall)
            for ab, lang, hoch, steig, fall in WELLEN]


def platz(f):
    """Linke Spalte des Schneemobils: vor der Welle zieht es vor, nach der Landung fällt es zurück."""
    f %= RUNDE
    d = max(glatt((f - (ab - 48)) / 40) * (1 - glatt((f - land - 5) / 40)) for ab, land, *_ in SPRUENGE)
    return X0 + round(VOR * d)


# Kamm jeder Welle in der Welt: dort steht die Raupe im Bild des Absprungs
KAEMME = [TEMPO * ab + platz(ab) + HECK for ab, *_ in SPRUENGE]


def welle(wx):
    """Höhe der Schneewelle an der Weltspalte wx (0 = Ebene)."""
    wx %= WELT
    for kamm, (_, _, lang, hoch, _, _) in zip(KAEMME, SPRUENGE):
        d = wx - (kamm - lang)
        if 0 < d <= lang:
            return math.ceil(d * hoch / lang)
    return 0


def lage(f):
    """Höhe der Raupe über der Ebene, wie weit die Nase höher steht, ob es fliegt, Bilder seit der Landung."""
    f %= RUNDE
    xr = TEMPO * f + platz(f) + HECK
    seit = 99
    for kamm, (ab, land, lang, hoch, steig, fall) in zip(KAEMME, SPRUENGE):
        if ab < f < land:
            t = f - ab
            h = max(0.0, hoch + steig * t - fall * t * t / 2)
            return h, (2 if t < 0.35 * (land - ab) else 1), True, 99
        if land <= f < land + 12:
            seit = f - land
        if kamm - lang - (BUG - HECK) < xr <= kamm:           # Nase oder Raupe auf der Rampe
            hinten = welle(xr)
            vorn = welle(xr + BUG - HECK) if xr + BUG - HECK <= kamm else hinten + 2
            return hinten, vorn - hinten, False, 99
    ruhig = all(not ab - 14 < f < land + 10 for ab, land, *_ in SPRUENGE)
    return (1 if ruhig and f % 51 in HOPSER else 0), (1 if seit < 2 else 0), False, seit


def kulisse(bild, f):
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, STERN if (f + phase) % periode < periode * 0.6 else STERN_MATT)
    bild.rechteck(55, 1, 3, 3, MOND)
    for x in range(64):                                    # Fjäll, ganz langsam
        h = HUEGEL[(x + f // 3) % len(HUEGEL)]
        if h:
            bild.setze(x, 9 - h, KAMM)
            bild.rechteck(x, 10 - h, 1, h - 1, FERN)
    bild.rechteck(0, 9, 64, 1, HORIZONT)
    bild.rechteck(0, 10, 64, 6, EBENE)
    for tx in TANNEN:                                      # Tannen und Hütte, halb so schnell wie der Boden
        x = (tx - f) % RUNDE - 8
        bild.figur(x, 5, [".e.", ".t.", "ttt", "ttt", ".t."], {"t": TANNE, "e": KANTE})
    x = (HUETTE_X - f) % RUNDE - 10
    bild.figur(x, 6, ["..eeee..", ".eeeeee.", ".rrrrrr.", ".rfrrrr."], {"e": KANTE, "r": HUETTE, "f": FENSTER})
    for x in range(64):                                    # Boden: Stangen, Wellen
        wx = (TEMPO * f + x) % WELT
        if wx % STANGEN < 1:
            bild.setze(x, 10, STANGE_KOPF)
            bild.rechteck(x, 11, 1, 3, STANGE)
        h = welle(wx)
        if h:
            bild.setze(x, BODEN + 1 - h, KANTE)
            bild.rechteck(x, BODEN + 2 - h, 1, h - 1, WELLE)
        elif welle(wx - 1) or welle(wx - 2):                 # Schatten hinter dem Kamm
            bild.setze(x, BODEN, SPUR)


def spur(bild, f):
    """Raupenspur links vom Schneemobil; wo es flog, reißt sie ab."""
    for x in range(0, platz(f) + 1):
        wx = (TEMPO * f + x) % WELT
        frei = True
        for kamm, (ab, land, lang, *_) in zip(KAEMME, SPRUENGE):
            gelandet = TEMPO * land + platz(land) + HECK
            if kamm - lang < wx <= gelandet:
                frei = False
        if frei:
            bild.setze(x, BODEN, SPUR)


def schneemobil(bild, f):
    x0 = platz(f)
    h, nase, fliegt, seit = lage(f)
    if fliegt:                                             # Schatten auf dem Schnee
        bild.rechteck(x0 + 2, BODEN, 16, 1, SPUR)
    ducken = 1 if 2 <= seit < 6 else 0
    for dx in range(BREIT):
        teil = 0 if dx <= 9 else 0.5 if dx <= 17 else 1    # Heck mit Fahrer, Haube, Nase
        auf = math.floor(h + nase * teil + 0.5)
        for dy in range(10):
            c = MOBIL[dy][dx]
            if c == ".":
                continue
            bild.setze(x0 + dx, BODEN - 9 + dy + (1 if ducken and dy < 4 else 0) - auf, FARBEN[c])


def schnee(bild, f):
    """Schneefahne hinter der Raupe und der Schnee, der bei der Landung aufspritzt."""
    x0 = platz(f)
    flug = seit = None
    for ab, land, *_ in SPRUENGE:
        if ab < f < land:
            flug = f - ab
        if land <= f < land + 10:
            seit = f - land
    for k, (oben, hoch, farbe) in enumerate(FAHNE):
        if flug is not None and 3 * k < 2 * flug or seit is not None and 3 * k > 2 * seit:
            continue                                       # in der Luft reißt die Fahne ab, danach wächst sie neu
        x = x0 - 3 * k - 3
        oben += welle(TEMPO * f + x + 1) + round(0.8 * math.sin(2 * math.pi * (k / 3 - f / 5)))
        bild.rechteck(x, BODEN - oben, 3, hoch, STAUB[farbe])
    if seit is not None:                                   # Landung: Schnee spritzt nach hinten und vorn
        hoch = SPRITZER[seit]
        farbe = STAUB[0 if seit < 5 else 1]
        hinten = platz(f - seit) - 2 - round(seit * 1.5)
        vorn = platz(f - seit) + 21 + seit // 2
        bild.rechteck(hinten, BODEN + 1 - hoch, 2, hoch, farbe)
        bild.rechteck(vorn, BODEN + 1 - hoch, 2, hoch, farbe)
        if hoch > 2:
            bild.rechteck(hinten - 2, BODEN + 3 - hoch, 2, hoch - 2, farbe)
            bild.rechteck(vorn + 2, BODEN + 3 - hoch, 2, hoch - 2, farbe)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        kulisse(bild, f)
        spur(bild, f)
        schneemobil(bild, f)
        schnee(bild, f)
        liste.append(bild)
    return liste
