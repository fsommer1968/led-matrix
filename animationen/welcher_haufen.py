"""Nach der Schneenacht stehen drei gleiche Schneehügel am Straßenrand, und Opa sucht darunter sein Auto. Im ersten findet er einen kleinen Schneemann, aus dem zweiten springt der Hund, und erst im dritten steckt endlich sein Auto."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "welcher_haufen"
TITEL = "Welcher Haufen?"
MODELL = "Opus 5.5"

HUEGEL, RAND, STIEL, BLATT = (230, 235, 250), (140, 150, 195), (49, 19, 0), (120, 125, 150)
BREITEN = (8, 12, 14, 16, 16, 16, 16, 16)           # Hügel von Zeile 5 bis 12
HAUFEN = (2, 24, 46)                                # linke Kanten
OPA, OF = gestalt("opa", "steht")
GEHT = [gestalt("opa", "geht", k)[0] for k in range(2)]
AUTO, AF = gestalt("auto")
HUND, HF = gestalt("hund", "steht")
SPRUNG, _ = gestalt("hund", "geht", 1)
MANN = [".hhh.", "..w..", ".waw.", ".wwn.", "wwwww", "wwkww", "wwwww"]
MANN_F = {"h": (40, 40, 60), "w": (255, 255, 255), "a": (0, 0, 0), "n": (255, 90, 0), "k": (0, 0, 0)}
GRABEN = [(20, 50), (84, 104), (138, 178)]          # wann welcher Hügel abgetragen wird
OWEG = [(0, 19, 0), (60, 19, 0), (76, 41, 0), (128, 41, 0)]


def hoehe(f, k):
    """Wie viele Zeilen des Hügels noch stehen (8 = ganz)."""
    a, b = GRABEN[k]
    return round(8 - 8 * min(1, max(0, (f - a) / (b - a))))


def huegel(bild, x, h):
    for i in range(8 - h, 8):
        w = BREITEN[i]
        x0 = x + (16 - w) // 2
        bild.rechteck(x0, 5 + i, w, 1, HUEGEL)
        bild.setze(x0, 5 + i, RAND)
        bild.setze(x0 + w - 1, 5 + i, RAND)
    if 0 < h:
        w = BREITEN[8 - h]
        bild.rechteck(x + (16 - w) // 2, 13 - h, w, 1, RAND if h < 8 else HUEGEL)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def schaufel(bild, f, x, links):
    """Opa schippt: das Schaufelblatt geht auf und ab, ein Klecks Schnee fliegt nach hinten."""
    oben = (f // 6) % 2
    d = -1 if links else 1
    bild.linie(x + d, 7, x + 3 * d, 10 - 2 * oben, STIEL)
    bild.rechteck(x + 3 * d - (1 if links else 0), 11 - 2 * oben, 2, 1, BLATT)
    if oben:
        bild.rechteck(x - 3 * d - (1 if links else 0), 4 + (f // 3) % 2, 2, 1, HUEGEL)


def extra(bild, f, leer):
    # was in den Hügeln steckt
    bild.figur(HAUFEN[0] + 2, 6, MANN, MANN_F)
    if f < 104:
        bild.figur(HAUFEN[1] + 1, 7, HUND, HF)
    bild.figur(HAUFEN[2] + 1, 7, AUTO, dict(AF, l=AF["l"] if f < 184 or (f // 6) % 2 else (90, 90, 110)))
    for k, x in enumerate(HAUFEN):
        huegel(bild, x, hoehe(f, k))
    # der Hund springt heraus und tollt neben dem Schneemann
    if f >= 104:
        p = min(1, (f - 104) / 22)
        hx = HAUFEN[1] + 1 - 16 * p
        hy = 7 - 6 * 4 * p * (1 - p)
        if p < 1:
            bild.figur(round(hx), round(hy), SPRUNG, HF, spiegeln=True)
        else:
            bild.figur(round(hx), 7 - (f // 8) % 2 * (f > 180), HUND, HF, spiegeln=(f // 40) % 2 == 0)
    # Opa
    ox = round(pfad(f, OWEG)[0])
    links = f < 120 and not 60 <= f < 76
    gehen = 60 <= f < 76
    bild.figur(ox, 3, GEHT[(f // 5) % 2] if gehen else OPA, OF, spiegeln=links)
    if any(a <= f < b for a, b in GRABEN):
        schaufel(bild, f, ox + 1, links)


bilder = szene("kammer", [],
    [eff("frage", 6, 18, 18, 0), eff("frage", 52, 20, 18, 0), eff("ausruf", 106, 16, 40, 0),
     eff("frage", 118, 14, 40, 0), eff("herz", 182, 30, 40, 0)],
    ende=240, hinten=hinten, extra=extra)
