"""Ein Stern fällt aus der Reihe am Himmel, und die Robbe fängt ihn mit der Nase auf. Sie balanciert ihn zum Jubel des Pinguins und wirft ihn dann zurück an seinen Platz, dort leuchtet er wieder mit den anderen."""
from szene import P, L, eff, fig, gestalt, szene, sternchen
from _pfad import pfad

NAME = "sternball"
TITEL = "Der Stern auf der Nase"
MODELL = "Opus 5.6"

GELB, HELL, LUECKE, SCHWEIF = (255, 210, 0), (255, 245, 170), (45, 45, 80), (150, 95, 0)
HIMMEL, KANTE, EIS = (4, 6, 30), (240, 245, 255), (120, 170, 225)
RF = gestalt("robbe")[1]
# eine junge Robbe, 14 breit; HOCH: die Nase zeigt zum Himmel
STEHT = ["..........aaa.", "..........abac", "...aaaaaaaaaa.", "caaaaaaaaaaa..", "cc.aaaaa.ccc.."]
GEHT = [STEHT, [".....aaa......", "...aaaaaaaaa..", "..aaaaaaaabac.", ".caaaaaaaaaa..", ".cc.aaaa.cc..."]]
HOCH = ["...........cc.", "..........aaa.", "..........aba.", "...aaaaaaaaaa.", "caaaaaaaaaaa..", "cc.aaaaa.ccc.."]
GROSS = ["..g..", "ggggg", ".ggg.", ".g.g."]
STERNE = ((6, 1), (18, 2), (32, 1), (45, 1), (61, 2))
WACKELT, FAELLT, FANG, WURF, DA = 22, 40, 62, 146, 166
HOPSER = (86, 114)                                  # hier wirft sie ihn ein Stück hoch und fängt ihn wieder
WEG = [(0, 1, 0), (FAELLT + 4, 1, 0), (FANG - 2, 13, 0), (240, 13, 0)]    # linke Kante der Robbe


def grosser_stern(bild, x, y):
    """Stern 5×4, unten Mitte bei (x, y)."""
    bild.figur(x - 2, y - 3, GROSS, {"g": GELB})
    bild.setze(x, y - 2, HELL)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, EIS)
        for k, (x, y) in enumerate(STERNE):
            weg = k == 2 and FAELLT <= f < DA and b is bild
            dx = (f // 2) % 2 if k == 2 and WACKELT <= f < FAELLT and b is bild else 0
            hell = f >= DA and (f // 6 + k) % 3 == 0
            sternchen(b, x + dx, y, farbe=LUECKE if weg else HELL if hell else GELB)


def extra(bild, f, leer):
    x = round(pfad(f, WEG)[0])
    duckt = WURF - 8 <= f < WURF or any(t - 4 <= f < t for t in HOPSER)     # Schwung holen
    form = GEHT[(f // 4) % 2] if FAELLT + 4 <= f < FANG - 8 else HOCH if FANG - 8 <= f < DA + 14 and not duckt else STEHT
    streckt = 1 if WURF <= f < WURF + 4 else 0
    bild.figur(x, 13 - len(form) - streckt, form, RF)
    nx, ny = 24, 6                                  # hier sitzt der Stern auf der Nase
    sx0, sy0 = STERNE[2]
    if FAELLT <= f < FANG:                          # der Stern fällt mit Schweif
        p = (f - FAELLT) / (FANG - FAELLT)
        for k in range(6, -1, -1):
            q = max(0, p - k * 0.05)
            sx, sy = sx0 + (nx - sx0) * q, sy0 + (ny - sy0) * q * q
            if k > 1:
                bild.setze(sx, sy - 1, SCHWEIF)
        if p < 0.4:
            sternchen(bild, round(sx), round(sy))
        else:
            grosser_stern(bild, round(sx), round(sy))
    elif FANG <= f < WURF:                          # und tanzt auf der Nase
        kippt = (0, 1, 1, 0, -1, -1)[(f // 5) % 6] if not duckt else 0
        hoch = 0
        for t in HOPSER:
            if t <= f < t + 12:
                p = (f - t) / 11
                hoch, kippt = 3 * 4 * p * (1 - p), 0
        grosser_stern(bild, nx + kippt, round(ny - hoch) + (1 if duckt else 0))
    elif WURF <= f < DA:                            # zurück an seinen Platz
        p = (f - WURF) / (DA - WURF)
        for k in range(5, -1, -1):
            q = max(0, p - k * 0.06)
            sx, sy = nx + (sx0 - nx) * q, ny + (sy0 - ny) * (1 - (1 - q) ** 2)
            if k > 1 and p > 0.15:
                bild.setze(sx, sy + 1, SCHWEIF)
        if p < 0.6:
            grosser_stern(bild, round(sx), round(sy))
        else:
            sternchen(bild, round(sx), round(sy), farbe=HELL)
    if DA <= f < DA + 12:                           # er blitzt auf
        r = 2 + (f - DA) // 3
        for dx, dy in ((r, 0), (-r, 0), (0, r), (r - 1, r - 1), (1 - r, r - 1)):
            bild.setze(sx0 + dx, sy0 + dy, HELL)


bilder = szene("kammer", [
    fig("pinguin", P(0, 54, y=12, **L), P(FANG + 6, 54, y=12, haltung="jubelt", bewegung="huepfen", **L), P(FANG + 23, 54, y=12, **L),
        P(HOPSER[0] + 8, 54, y=12, haltung="jubelt", bewegung="huepfen", **L), P(HOPSER[0] + 25, 54, y=12, **L),
        P(HOPSER[1] + 8, 54, y=12, haltung="jubelt", bewegung="huepfen", **L), P(HOPSER[1] + 25, 54, y=12, **L),
        P(DA + 4, 54, y=12, haltung="jubelt", bewegung="huepfen", **L), P(DA + 38, 54, y=12, **L), P(240, 54, y=12, **L))],
    [eff("ausruf", FAELLT + 2, 16, 45, 5), eff("note", HOPSER[0] - 10, 22, 41, 7), eff("note", HOPSER[1] + 2, 22, 43, 8), eff("herz", DA + 20, 36, 40, 9)],
    ende=240, hinten=hinten, extra=extra)
