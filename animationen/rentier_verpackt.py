"""Die Wichtel wickeln ein riesiges Geschenk ein und binden die Schleife, da wackelt das Paket und steht auf vier Beinen auf. Es läuft davon, und oben aus dem Papier schaut das Rentier heraus."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "rentier_verpackt"
TITEL = "Das lebendige Paket"
MODELL = "Opus 5.5"

PAPIER, KANTE, BAND = (200, 0, 30), (120, 0, 20), (255, 210, 0)
WICHTEL, WF = gestalt("wichtel", "steht")
ARBEIT = [gestalt("wichtel", "jubelt", k)[0] for k in range(2)]
RENTIER, RF = gestalt("rentier", "steht")
KOPF = RENTIER[:4]                                  # Geweih und Kopf
B, H = 14, 6                                        # Paketgröße
WEG = [(0, 24, 0), (126, 24, 0), (176, 44, 0), (240, 44, 0)]
BAND_SENK, BAND_QUER, SCHLEIFE, WACKELT, STEHT_AUF, KUCKT = 20, 44, 64, 84, 104, 182


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def paket(bild, f, x, y):
    bild.rechteck(x, y, B, H, PAPIER)
    bild.rechteck(x, y + H - 1, B, 1, KANTE)
    if f >= BAND_SENK:                              # das Band wird Stück für Stück herumgelegt
        n = min(H, 1 + (f - BAND_SENK) // 3)
        bild.rechteck(x + B // 2 - 1, y, 2, n, BAND)
    if f >= BAND_QUER:
        n = min(B, 1 + (f - BAND_QUER) // 2)
        bild.rechteck(x, y + 2, n, 1, BAND)
    if f >= SCHLEIFE and f < KUCKT:                 # Schleife obendrauf
        for dx, dy in ((-3, -1), (-2, -1), (1, -1), (2, -1), (-1, -1), (0, -1), (-3, -2), (2, -2)):
            bild.setze(x + B // 2 + dx, y + dy, BAND)


def beine(bild, f, x, laeuft):
    schritt = (f // 4) % 2 if laeuft else 0
    for i, dx in enumerate((2, 4, 9, 11)):
        versatz = (1 if (i % 2) == schritt else 0) if laeuft else 0
        bild.rechteck(x + dx + versatz, 10, 1, 3, RF["b"])


def extra(bild, f, leer):
    x = round(pfad(f, WEG)[0])
    laeuft = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
    if f < STEHT_AUF:                               # liegt am Boden, ab WACKELT zappelt es
        dx = ((f // 3) % 3 - 1) if f >= WACKELT else 0
        paket(bild, f, x + dx, 13 - H)
    else:
        hub = min(3, (f - STEHT_AUF) // 3)
        beine(bild, f, x, laeuft)
        if f >= KUCKT:                              # der Kopf schiebt sich oben heraus
            k = min(4, 1 + (f - KUCKT) // 3)
            bild.figur(x + 2, 4 - k, KOPF[:k], RF)
        paket(bild, f, x, 7 - hub)
    # die beiden Wichtel arbeiten links vom Paket
    for wx, k in ((8, 0), (16, 1)):
        arbeitet = BAND_SENK <= f < SCHLEIFE + 10
        zeilen = ARBEIT[(f // 5 + k) % 2] if arbeitet else WICHTEL
        bild.figur(wx, 5, zeilen, WF)


bilder = szene("kammer", [],
    [eff("frage", WACKELT + 4, 18, 18, 0), eff("ausruf", STEHT_AUF + 4, 14, 10, 0),
     eff("ausruf", KUCKT + 6, 14, 18, 0), eff("herz", KUCKT + 24, 26, 38, 1)],
    ende=240, hinten=hinten, extra=extra)
