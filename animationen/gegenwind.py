"""Der Wanderer stemmt sich mit aller Kraft gegen den Schneesturm und kommt doch keinen Schritt voran. Plötzlich dreht der Wind, bläst ihn im Laufschritt durchs ganze Dorf bis vor die eigene Haustür, und er schlüpft ins warme Haus."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "gegenwind"
TITEL = "Rückenwind"
MODELL = "Opus 5.5"

WAND, DACH, FENSTER = (30, 32, 70), (150, 160, 200), (255, 190, 40)
TUER, LICHT, FLOCKE = (45, 18, 4), (255, 215, 110), (175, 185, 225)
WF = gestalt("wanderer")[1]
DREHT, LAEUFT, DA, AUF, DRIN, ZU, STURM = 104, 116, 166, 184, 196, 204, 214
WEG = [(0, 13, 0), (LAEUFT, 13, 0), (DA, 48, 0), (AUF + 4, 48, 0), (DRIN, 54, 0)]


def haus(b, x, breit, fenster):
    """Haus mit flachem verschneitem Dach; alle Häuser gleich hoch, das spart Speicher."""
    b.rechteck(x, 9, breit, 4, WAND)
    for i in range(breit // 4 + 1):
        b.rechteck(x + 2 * i, 8 - i, breit - 4 * i, 1, DACH)
    for fx in fenster:
        b.rechteck(fx, 10, 2, 2, FENSTER)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        haus(b, 2, 10, (4, 8))
        haus(b, 24, 12, (26, 32))
        haus(b, 50, 14, (52, 60))                     # sein eigenes Haus
        b.rechteck(56, 9, 2, 4, TUER)
        b.setze(57, 11, FENSTER)


def tempo(f):
    """Wie schnell der Schnee zieht: erst nach links, dann nach rechts, dann Ruhe, am Ende wieder Sturm."""
    if f < DREHT:
        return -3
    if f < LAEUFT:
        return 0
    if f < DA + 8:
        return 3
    if f < STURM:
        return None
    return -3


VERSATZ = [0]
for _f in range(1, 241):
    VERSATZ.append(VERSATZ[-1] + (tempo(_f) or 0))


def extra(bild, f, leer):
    v = tempo(f)
    if v is not None:                                   # Schneefahnen im Sturm
        for k in range(6):
            x = (k * 29 + VERSATZ[f]) % 80 - 8
            y = 1 + (k * 7) % 11
            lang = 1 if v == 0 else 3
            bild.rechteck(x, y, lang, 1, FLOCKE)
    if AUF <= f < ZU:                                   # die Haustür steht offen
        bild.rechteck(56, 9, 2, 4, LICHT)
    if f >= DRIN:
        return
    x = round(pfad(f, WEG)[0])
    if f < DREHT:                                       # stemmt sich vornübergebeugt, rutscht immer wieder zurück
        zeilen = gestalt("wanderer", "beugt", (f // 5) % 2)[0]
        x -= 1 if f % 20 < 8 else 0
    elif f < LAEUFT:
        zeilen = gestalt("wanderer", "steht")[0]
    elif f < DA:                                        # Laufschritt mit Rückenwind
        zeilen = gestalt("wanderer", "geht", (f // 2) % 2)[0]
    elif AUF - 14 <= f < AUF:
        zeilen = gestalt("wanderer", "jubelt", (f // 6) % 2)[0]
    else:
        zeilen = gestalt("wanderer", "geht", (f // 3) % 2)[0] if f >= AUF + 4 else gestalt("wanderer")[0]
    bild.figur(x, 5, zeilen, WF)


bilder = szene("kammer", [],
    [eff("frage", 60, 20, 16, 0), eff("ausruf", DREHT + 2, 12, 21, 1), eff("herz", AUF - 12, 24, 45, 4)],
    ende=240, hinten=hinten, extra=extra)
