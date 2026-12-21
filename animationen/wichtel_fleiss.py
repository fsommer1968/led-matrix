"""Der Weihnachtsmann nickt im Sessel ein, und die Wichtel tragen leise ein Paket nach dem anderen zum Schlitten. Als er aufwacht, ist alles fertig gepackt, und die Wichtel jubeln."""
from szene import eff, gestalt, schnarchen, szene
from _pfad import pfad

NAME = "wichtel_fleiss"
TITEL = "Die fleißigen Wichtel"
MODELL = "Opus 5.5"

WAND, LEISTE, BODEN = (45, 20, 55), (80, 40, 90), (33, 11, 0)
SESSEL, POLSTER = (120, 0, 40), (170, 20, 60)
MANN, MF = gestalt("weihnachtsmann", "steht")
SITZT = MANN[:10]
SCHLAEFT = [z.replace("a", "h") for z in SITZT]     # Augen zu
FREUT, _ = gestalt("weihnachtsmann", "jubelt", 0)
FREUT = FREUT[:10]
WICHTEL, WF = gestalt("wichtel", "steht")
GEHT = [gestalt("wichtel", "geht", k)[0] for k in range(2)]
JUBEL = [gestalt("wichtel", "jubelt", k)[0] for k in range(2)]
SCHLITTEN, SF = gestalt("schlitten")
PAKETE = (((230, 0, 40), (255, 210, 0)), ((0, 90, 255), (255, 210, 0)), ((0, 170, 50), (255, 0, 60)))
HAUFEN_X, SCHL_X = 20, 50
# Gänge: (Start, Wichtel 0/1, Paket); hin in 26 Bildern, zurück in 20
GAENGE = ((20, 0, 2), (50, 1, 1), (84, 0, 0))
HIN, ZURUECK = 26, 20
WACHT = 150
AUF_SCHLITTEN = ((SCHL_X + 2, 6), (SCHL_X + 6, 6), (SCHL_X + 4, 3))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 11, 64, 2, LEISTE)
        b.rechteck(0, 13, 64, 3, BODEN)
        b.rechteck(1, 2, 3, 11, SESSEL)             # Rückenlehne
        b.rechteck(3, 10, 12, 3, SESSEL)            # Sitz
        b.rechteck(12, 7, 3, 3, POLSTER)            # Armlehne


def paket(bild, x, y, farben):
    grund, band = farben
    bild.rechteck(x, y, 4, 3, grund)
    bild.rechteck(x + 1, y, 1, 3, band)


def wichtel_x(f, k):
    """Position eines Wichtels: wartet am Haufen oder trägt / kommt zurück."""
    for t, w, _ in GAENGE:
        if w != k:
            continue
        if t <= f < t + HIN:
            return HAUFEN_X + 4 + (SCHL_X - 8 - HAUFEN_X - 4) * (f - t) / HIN, "hin"
        if t + HIN <= f < t + HIN + ZURUECK:
            return SCHL_X - 8 - (SCHL_X - 8 - HAUFEN_X - 4 - 6 * k) * (f - t - HIN) / ZURUECK, "zurueck"
    return HAUFEN_X + 4 + 6 * k, "steht"


def extra(bild, f, leer):
    # der Weihnachtsmann im Sessel
    wach = f >= WACHT
    bild.figur(4, 2, FREUT if wach and (f // 6) % 2 else (SITZT if wach else SCHLAEFT), MF)
    bild.rechteck(3, 10, 12, 3, SESSEL)
    bild.rechteck(12, 7, 3, 3, POLSTER)
    if not wach:
        schnarchen(bild, f, 12, 0)
    # der Schlitten und was schon darauf liegt
    bild.figur(SCHL_X, 7, SCHLITTEN, SF)
    for n, (t, _, i) in enumerate(GAENGE):
        if f >= t + HIN:
            x, y = AUF_SCHLITTEN[n]
            paket(bild, x, y, PAKETE[i])
        elif f < t:                                 # liegt noch im Haufen
            paket(bild, HAUFEN_X + (n % 2) * 4 - 2, 10 - 3 * (n // 2), PAKETE[i])
    # die Wichtel
    for k in range(2):
        x, was = wichtel_x(f, k)
        if wach and f >= WACHT + 8:
            bild.figur(round(x), 5, JUBEL[(f // 5 + k) % 2], WF)
            continue
        zeilen = GEHT[(f // 4) % 2] if was != "steht" else WICHTEL
        bild.figur(round(x), 5, zeilen, WF, spiegeln=was == "zurueck")
        if was == "hin":                            # trägt das Paket über dem Kopf
            i = next(i for t, w, i in GAENGE if w == k and t <= f < t + HIN)
            paket(bild, round(x), 2, PAKETE[i])


bilder = szene("kammer", [],
    [eff("ausruf", WACHT + 2, 14, 8, 0), eff("herz", WACHT + 20, 34, 30, 1)],
    ende=240, hinten=hinten, extra=extra)
