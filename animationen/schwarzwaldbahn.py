"""Schwarzwaldbahn: Zwischen zwei verschneiten Bergflanken spannt sich ein steinernes Viadukt mit
fünf Bögen über das Tal, unten steht der Tannenwald, an jedem Hang eine verschneite Tanne, darüber
Mond und zwei Sterne. Eine Dampflok mit sechs roten Wagen kommt aus dem linken Tunnel, zieht mit
erleuchteten Fenstern und langer Dampffahne über die Brücke und verschwindet im rechten Tunnel –
255 Bilder, die Runde geht ohne Sprung in sich über (letztes und erstes Bild sind gleich).

0–20     Signallicht über dem rechten Tunnel ist grün (seit Bild 246), Dampf quillt aus dem linken
         Portal, im Tunnel glimmt das Licht der Lok auf
20–112   die Lok kommt heraus und fährt über das Viadukt; die Dampffahne bleibt hinter ihr stehen,
         steigt und verblasst
112–224  die Lok ist im rechten Tunnel, das Licht fällt auf Rot, Dampf quillt nach; die Wagen folgen
         als Lichterkette über die ganze Brücke
224–255  das Tal liegt still, eine Sternschnuppe (231), das Licht springt wieder auf Grün (246)

Anders als zug.py (Weihnachtszug groß von nah, bunte Ladung, Schrift, die Landschaft zieht vorbei)
ist das hier die Landschaft von weit: Sie steht fest, ein kleiner Zug fährt als Lichterkette durch
die Berge. Keine Schrift, keine Zeichen am Zug.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum haben Bögen, Tannenwipfel und Wagen denselben Takt von
acht Spalten (jeder weitere Wagen über dem nächsten Bogen ist eine Kopie des ersten), der Himmel
hinter dem Zug ist fast leer, die Berge steigen in Stufen aus gleichen Nachbarspalten und fallen
unter der Brücke senkrecht ab, der rechte Berg samt Tanne ist das Spiegelbild des linken (die
Tanne steht in sechs gleichen Spalten und ist darum rechts eine einzige Kopie), die Räder der Wagen
verdeckt die Brüstung, das Signal ist ein Licht im Portal statt eines Masts, und die Dampffahne
besteht aus Kacheln von vier gleichen Spalten. Mond und Sterne stehen dort, wo sie am wenigsten
kosten (ausprobiert: der Mond eine Spalte weiter kostet rund 700 Bytes mehr).
"""
from basis import B, NACHTBLAU, ROT, SCHWARZ, Bild, dimmen, sternschnuppe

NAME = "schwarzwaldbahn"
TITEL = "Schwarzwaldbahn: Dampfzug auf dem Viadukt"

KANTE = (215, 225, 250)                        # Schneekante der Berge, Schnee auf den Tannen
HANG = (78, 90, 140)                           # Bergflanke, gedämpft (große Fläche)
FAHRBAHN = (150, 160, 200)                     # Schnee auf der Brüstung
STEIN = (78, 76, 84)                           # Mauerwerk des Viadukts
PORTAL = (155, 148, 140)                       # Tunnelportal, heller als das Mauerwerk
WALD = (0, 62, 28)                             # Tannenwald im Tal hinter den Bögen
TANNE = (0, 120, 45)
STERN = (255, 240, 200)
STERNE = [(20, 1, 10, 51), (36, 2, 20, 85)]    # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 175)
DAMPF = (230, 230, 240)
LOK_GRAU = (85, 85, 105)
LOK_DACH = (150, 150, 170)
FEUER = (255, 110, 0)
LAMPE = (255, 245, 170)
WAGEN = (200, 0, 25)
WAGENDACH = (130, 140, 175)
FENSTER = (255, 200, 60)
KUPPLUNG = (95, 95, 115)
GRUEN_LICHT = (0, 255, 60)

GLEIS = 8                                      # Zeile der Fahrbahn; die Wagen stehen auf Zeile 5 bis 7
MUND_L, MUND_R = 9, 54                         # zwischen diesen Spalten ist der Zug zu sehen
TAL_L, TAL_R = 12, 51                          # freier Himmel zwischen den Bergen
TAKT = 8                                       # Bogen, Wipfel und Wagen: je acht Spalten
BERG_OBEN = (-1, -1, -1, -1, -1, -1, 0, 0, 1, 1, 1, 1)               # Schneekante des linken Bergs (-1: über dem Bild)
BOGEN = (12, 11, 10, 10, 11, 12)               # erste offene Zeile je Spalte des Bogens
WIPFEL = (14, 13, 14, 14, 13, 14)              # Oberkante des Waldes je Spalte des Bogens
TANNE_X = 3                                    # Tanne am linken Hang (Mitte), rechts gespiegelt
MOND_X = 43

# Lok (fährt nach rechts), 9 breit: k Schlot, h Dach, g Kessel, f Feuerschein, l Lampe, r Räder
LOK = ["......kk.",
       "hhhh..kk.",
       "gffgggggl",
       "ggggggggg",
       ".rr.rrrr."]
LOK_FARBEN = {"k": LOK_DACH, "h": LOK_DACH, "g": LOK_GRAU, "f": FEUER, "l": LAMPE, "r": ROT}
# Wagen, 7 breit und eine Spalte Kupplung: d Dach, w Wagenkasten, f Fenster, k Kupplung; die Räder
# verdeckt die Brüstung
WAGEN_BILD = ["ddddddd.",
              "wffwffw.",
              "wwwwwwwk"]
WAGEN_FARBEN = {"d": WAGENDACH, "w": WAGEN, "f": FENSTER, "k": KUPPLUNG}
WAGENZAHL = 6

# Ablauf
GRUEN_AB = 246                                 # Licht springt auf Grün (bleibt es über die Naht hinweg)
LOS = 20                                       # die Lampe der Lok erscheint im linken Tunnelmund
SCHEIN_AB = 8                                  # vorher glimmt ihr Licht im Tunnel auf
SCHNUPPE = 231                                 # Sternschnuppe, wenn der Zug fort ist
QUALM_L = (2, 10, 18, 26)                      # Dampf quillt aus dem linken Portal, bevor die Lok kommt
QUALM_R = (108, 116, 124)                      # … und aus dem rechten, wenn sie drin ist
QUALM_DAUER = 26
# Dampffahne: Zeilen und Helligkeit je Kachel hinter dem Schlot (die vorderste wächst noch)
FAHNE = ((1, 2, 0.85), (0, 2, 0.6), (0, 2, 0.38), (0, 1, 0.22))


def kopf(f):
    """Vorderste Spalte der Lok; alle zwei Bilder eine Spalte weiter."""
    return MUND_L + (f - LOS) // 2


def tanne(bild, x):
    """Verschneite Tanne am Hang: fünf Spalten breit, reicht bis zum unteren Bildrand."""
    bild.setze(x, 8, KANTE)
    for k, halb in enumerate((0, 1, 1, 2, 2, 2, 2)):
        bild.rechteck(x - halb, 9 + k, 2 * halb + 1, 1, TANNE)
    for dx in (-2, 2):                                               # Schnee auf den unteren Ästen
        bild.setze(x + dx, 12, KANTE)


def berge(bild, gruen):
    """Linker Berg mit Tunnelportal und Tanne, der rechte ist sein Spiegelbild."""
    for seite in (0, 1):
        sp = (lambda x: B - 1 - x) if seite else (lambda x: x)
        for x in range(12):
            oben = BERG_OBEN[x]
            bild.setze(sp(x), oben, KANTE)
            for y in range(oben + 1, 16):
                if x >= 9 and (y >= 4 or (y == 3 and x >= 10)) and y <= GLEIS:
                    continue                                         # Tunnelmund und Fahrbahn bleiben
                bild.setze(sp(x), y, HANG)
        for x, y in ((9, 3), (10, 2), (11, 2), (8, 4), (8, 5), (8, 6), (8, 7)):   # Portal aus Stein
            bild.setze(sp(x), y, PORTAL)
        tanne(bild, sp(TANNE_X))
    bild.setze(B - 1 - 10, 2, GRUEN_LICHT if gruen else ROT)         # Signallicht im Scheitel des rechten Portals


def viadukt(bild):
    bild.rechteck(MUND_L, GLEIS, MUND_R - MUND_L + 1, 1, FAHRBAHN)
    bild.rechteck(TAL_L, GLEIS + 1, TAL_R - TAL_L + 1, 1, STEIN)
    for x in range(TAL_L, TAL_R + 1):
        u = (x - 13) % TAKT                                          # 0–5 Bogen, 6–7 Pfeiler
        if u >= 6:
            bild.rechteck(x, GLEIS + 2, 1, 6, STEIN)
        else:
            bild.rechteck(x, GLEIS + 2, 1, BOGEN[u] - GLEIS - 2, STEIN)
            bild.rechteck(x, WIPFEL[u], 1, 16 - WIPFEL[u], WALD)


def zug(bild, f):
    """Zug nur zwischen den Tunnelmündern zeichnen."""
    k = kopf(f)
    teile = [(k - 8, GLEIS - 5, LOK, LOK_FARBEN)]
    for n in range(WAGENZAHL):
        teile.append((k - 8 - (n + 1) * TAKT, GLEIS - 3, WAGEN_BILD, WAGEN_FARBEN))
    for x0, y0, zeilen, farben in teile:
        for dy, zeile in enumerate(zeilen):
            for dx, c in enumerate(zeile):
                if c != "." and MUND_L <= x0 + dx <= MUND_R:
                    bild.setze(x0 + dx, y0 + dy, farben[c])


def dampf(bild, f):
    """Dampffahne: Was der Schlot zurücklässt, bleibt in Kacheln von vier Spalten über dem Gleis
    stehen, steigt und verblasst in deutlichen Stufen."""
    schlot = kopf(f) - 2
    for x in range(TAL_L, min(schlot, TAL_R + 1)):
        n = schlot // 4 - x // 4
        if n < len(FAHNE):
            oben, hoch, hell = FAHNE[n]
            bild.rechteck(x, oben, 1, hoch, dimmen(DAMPF, hell))
    if TAL_L <= schlot < TAL_R:                                      # frischer Dampf über dem Schlot
        bild.rechteck(schlot, 2, 2, 1, DAMPF)


def qualm(bild, f, starts, x, drift):
    """Dampf quillt aus einem Tunnelportal: Wölkchen (zwei Spalten) steigen übereinander auf."""
    for start in starts:
        alter = f - start
        if alter < 0:
            continue
        if alter < 4:
            bild.rechteck(x, 3, 2, 1, DAMPF)
        elif alter < 9:
            bild.rechteck(x, 2, 2, 2, dimmen(DAMPF, 0.85))
        elif alter < 15:
            bild.rechteck(x + drift, 1, 2, 2, dimmen(DAMPF, 0.6))
        elif alter < 21:
            bild.rechteck(x + drift, 0, 2, 2, dimmen(DAMPF, 0.38))
        elif alter < QUALM_DAUER:
            bild.rechteck(x + drift, 0, 2, 1, dimmen(DAMPF, 0.22))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        sternschnuppe(bild, f, SCHNUPPE, 30, 0, laenge=7)
        bild.rechteck(MOND_X, 1, 4, 2, MOND)                         # Mond: 4×4 ohne Ecken
        bild.rechteck(MOND_X + 1, 0, 2, 4, MOND)
        # Tunnelmünder: dunkel; im linken glimmt das Licht der Lok auf, bevor sie herauskommt
        schein = dimmen(FENSTER, 0.28 if f >= SCHEIN_AB + 6 else 0.14) if SCHEIN_AB <= f < LOS else SCHWARZ
        bild.rechteck(MUND_L, 3, 3, 5, schein)
        bild.rechteck(MUND_R - 2, 3, 3, 5, SCHWARZ)
        viadukt(bild)
        zug(bild, f)
        # Signallicht: Grün für die Einfahrt, Rot, sobald die Lok im rechten Tunnel ist
        berge(bild, gruen=f >= GRUEN_AB or kopf(f) <= MUND_R)
        dampf(bild, f)
        qualm(bild, f, QUALM_L, TAL_L, 1)
        qualm(bild, f, QUALM_R, TAL_R - 1, -1)
        liste.append(bild)
    return liste
