"""Das Glücksschwein träumt von einem vierblättrigen Kleeblatt, doch als es im Schnee eines findet und nachzählt, sind es nur drei Blätter. Traurig lässt es die Ohren hängen, da schwebt um Mitternacht ein grüner Funke aus dem Feuerwerk herab und setzt sich als viertes Blatt daran."""
import math

from szene import blume, eff, szene
from _pfad import pfad

NAME = "viertes_blatt"
TITEL = "Das vierte Blatt"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (6, 10, 46), (235, 241, 255), (118, 134, 192)
KLEE, KLEE_H, STIEL, WOLKE = (0, 190, 60), (150, 255, 120), (0, 130, 50), (225, 232, 255)
F = {"p": (255, 105, 155), "d": (205, 45, 105), "h": (255, 185, 210), "k": (20, 6, 18)}
SCHWEIN = ["...........dd.dd.", "....pppppppddpdd.", "...hhppppppppppp.", "dd.hppppppppkppp.", ".dpppppppppppphhh", "..pppppppppppphdd", "..pppppppppppphhh", "..ppppppppppppph.", "...pppppppppppp.."]
FROH = SCHWEIN[:3] + ["dd.hpppppppkkkpp."] + SCHWEIN[4:7] + ["..pppppppppdddph."] + SCHWEIN[8:]
TRAURIG = [".................", "....ppppppppppp..", "...hhppppddpppppd", "...hpppppddpkppdd", ".ddppppppddppphhh", "..pppppppddppphdd", "..pppppppppppphhh", "..ppppppppppppph.", "...pppppppppppp.."]
BEINE = ("...ddd.....ddd...", "....ddd...ddd....")
MINI = ["gg.gg", "ggggg", "..g..", "ggggg", "gg.gg"]
# die vier Blätter (linke obere Ecke, waagerecht/senkrecht gespiegelt?) um die Mitte (KX, 5)
KX = 46
BLATT = [".gg.", "gghg", "ghgg", ".ggg"]
BLAETTER = ((KX - 4, 1, False, False), (KX - 4, 6, False, True), (KX + 1, 6, True, True), (KX + 1, 1, True, False))
TRAUM, SIEHT, GEHT, DA, ZAEHLT, FEHLT, SENKT, KNALL, FUNKE, WAECHST, TANZT, ENDE = 8, 34, 42, 58, 62, 88, 98, 118, 142, 172, 186, 250
FEUERWERK = ((KNALL, 8, 4, (255, 50, 70)), (KNALL + 10, 29, 3, (70, 170, 255)), (KNALL + 20, 58, 4, (70, 255, 90)), (TANZT + 34, 59, 4, (255, 210, 0)), (TANZT + 40, 4, 4, (230, 70, 255)))
FUNKENWEG = [(FUNKE, 58, 1), (FUNKE + 7, 61, 4), (FUNKE + 16, 54, 6), (FUNKE + 23, 53, 2), (WAECHST, KX + 3, 3)]        # er schaukelt wie ein Blatt


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    for t, x, y, farbe in FEUERWERK:
        blume(bild, f, t, x, y, farbe, 4)


def kleeblatt(bild, f):
    bild.rechteck(KX, 5, 1, 6, STIEL)
    bild.rechteck(KX - 1, 10, 1, 4, STIEL)
    for k, (x, y, sx, sy) in enumerate(BLAETTER):
        hell = ZAEHLT + 8 * k <= f < ZAEHLT + 8 * k + 7 and k < 3 or f >= WAECHST and (f - WAECHST) % 30 < 6    # eins, zwei, drei …
        if k == 3 and f < WAECHST + 8:
            if f >= WAECHST:                            # das vierte Blatt wächst
                n = 1 + (f - WAECHST) // 3
                bild.rechteck(x, 5 - n, n, n, KLEE_H)
            continue
        zeilen = BLATT[::-1] if sy else BLATT
        bild.figur(x, y, zeilen, {"g": KLEE_H if hell else KLEE, "h": KLEE_H}, spiegeln=sx)


def traum(bild, f):
    """Die Gedankenblase mit dem vierblättrigen Kleeblatt."""
    u = f - TRAUM
    if 0 <= u < SIEHT - TRAUM + 6:
        if u > 3:
            bild.rechteck(23, 6, 2, 1, WOLKE)
        if u > 7:
            bild.rechteck(26, 1, 11, 5, WOLKE)
            bild.rechteck(27, 0, 9, 7, WOLKE)
            bild.figur(29, 1, MINI, {"g": KLEE})


def schwein(bild, f):
    x = pfad(f, [(GEHT, 4, 0), (DA, 22, 0)])[0]
    geht = GEHT <= f < DA
    traurig = SENKT <= f < WAECHST + 4
    froh = f >= WAECHST + 8
    links, y = False, 0
    if froh:
        y = -round(2.4 * abs(math.sin((f - WAECHST - 8) * math.pi / 11)))
    if f >= TANZT:                                      # es tanzt im Kreis herum
        w = (f - TANZT) * 2 * math.pi / 44
        x = 17 + 5 * math.cos(w)
        links = (f - TANZT) % 44 < 22
    zeilen = TRAURIG if traurig else FROH if froh or f < SIEHT and f % 50 < 40 and f > TRAUM + 8 else SCHWEIN
    x = round(x)
    bein = BEINE[(f // 3) % 2] if geht or f >= TANZT and (f // 4) % 2 else BEINE[0]
    bild.figur(x, 13 + y, [bein], F, spiegeln=links)
    bild.figur(x, 4 + y, zeilen, F, spiegeln=links)
    if SENKT + 6 <= f < FUNKE and (f - SENKT) % 22 < 16:            # eine Träne kullert
        bild.rechteck(x + 13, 9 + (f - SENKT) % 22 // 4, 1, 1, (110, 210, 255))


def extra(bild, f, leer):
    kleeblatt(bild, f)
    traum(bild, f)
    schwein(bild, f)
    if FUNKE <= f < WAECHST:                            # der grüne Funke schwebt herüber
        for k in range(5, -1, -1):
            if f - k * 2 >= FUNKE:
                x, y = pfad(f - k * 2, FUNKENWEG)
                if k:
                    bild.setze(x, y, (30, 160 - 22 * k, 40))
                else:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        bild.setze(x + dx, y + dy, (90, 255, 90))
                    bild.setze(x, y, (255, 255, 255))
    u = f - WAECHST - 6
    if 0 <= u < 12:                                     # es blitzt ringsum
        for k in range(8):
            w = k * math.pi / 4 + 0.2
            bild.setze(KX + (6 + u // 3) * math.cos(w), 5 + (6 + u // 3) * math.sin(w), (255, 255, 180))


bilder = szene("kammer", [], [eff("ausruf", SIEHT, 12, 23, 0), eff("frage", FEHLT, 26, KX + 3, 0), eff("herz", WAECHST + 18, 26, 57, 6)], ende=ENDE, hinten=hinten, extra=extra)
