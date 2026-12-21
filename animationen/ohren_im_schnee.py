"""Der Fuchs entdeckt zwei weiße Öhrchen, die aus dem Schnee schauen, und schleicht sich ganz leise an. Da erhebt sich darunter ein riesiger Eisbär, und der Fuchs macht sich schleunigst davon."""
from szene import gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "ohren_im_schnee"
TITEL = "Zwei Ohren im Schnee"
MODELL = "Opus 5.6"

FELL, SCHATTEN, SCHWARZ, ROSA = (255, 250, 232), (170, 165, 160), (0, 0, 0), (255, 150, 170)
KANTE = (240, 245, 255)
FF = gestalt("fuchs")[1]
GEHT = [gestalt("fuchs", "geht", k)[0] for k in range(2)]
SCHLEICHT = [gestalt("fuchs", "schleicht", k)[0] for k in range(2)]
DUCKT = [gestalt("fuchs", "duckt", k)[0] for k in range(2)]
LAUSCHT, _ = gestalt("fuchs", "lauscht")
STEHT, _ = gestalt("fuchs", "steht")
FLUG, _ = gestalt("fuchs", "flug")
# der Eisbär von vorn, 19 breit: erst schauen nur die Ohren heraus
BAER = ["..aaa.........aaa..",
        ".aapaa.......aapaa.",
        ".aaaaaaaaaaaaaaaaa.",
        "..aaaaaaaaaaaaaaa..",
        "..aaaabaaaaabaaaa..",
        "..aaaabaaaaabaaaa..",
        "..aaaaaaaaaaaaaaa..",
        "..aaaaaacccaaaaaa..",
        "...aaaaacccaaaaa...",
        "..aaaaaaacaaaaaaa..",
        ".aaaaaaasssaaaaaaa.",
        "aaaaaaaaaaaaaaaaaaa",
        "aaaaaaaaaaaaaaaaaaa"]
BF = {"a": FELL, "b": SCHWARZ, "c": (30, 30, 40), "p": ROSA, "s": SCHATTEN}
BX = 40                                             # linke Kante des Bären
ENTDECKT, SCHLEICH, LAUER, HOCH, OBEN, FLUCHT = 30, 46, 96, 120, 150, 158
WEG = [(0, -17, 0), (ENTDECKT, 2, 0), (SCHLEICH, 2, 0), (LAUER, 21, 0), (HOCH + 14, 21, 0), (HOCH + 18, 15, 0), (FLUCHT, 15, 0), (FLUCHT + 24, -18, 0), (240, -18, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    # der Bär steigt aus dem Schnee: hoch = sichtbare Zeilen
    if f < HOCH:
        hoch = 1 if 62 <= f < 66 or 104 <= f < 108 else 2   # die Ohren zucken
    elif f < OBEN:
        hoch = 2 + round(11 * (f - HOCH) / (OBEN - HOCH))
    else:                                           # am Ende sinkt er wieder in sein Schneebett
        hoch = max(2, min(13, 13 - round(11 * (f - 208) / 18)))
    zittert = 1 if HOCH <= f < OBEN and (f // 3) % 2 else 0
    zeilen = list(BAER)
    if f >= 192 and (f % 24) < 4 or f >= 206:       # blinzelt, dann fallen ihm die Augen zu
        zeilen = [z.replace("b", "a") if i == 4 else z for i, z in enumerate(zeilen)]
    bild.figur(BX + zittert, 13 - hoch, zeilen[:hoch], BF)
    if HOCH <= f < OBEN + 6:                        # Schnee rieselt herunter
        for k in range(6):
            u = (f + k * 5) % 12
            if 13 - hoch + u < 13:
                bild.setze(BX - 1 + k * 4, 13 - hoch + u, KANTE)
    # der Fuchs
    x = round(pfad(f, WEG)[0])
    if f < ENTDECKT:
        bild.figur(x, 6, GEHT[(f // 4) % 2], FF)
    elif f < SCHLEICH:
        bild.figur(x, 5, LAUSCHT, FF)
    elif f < LAUER:
        bild.figur(x, 6, SCHLEICHT[(f // 6) % 2], FF)
    elif f < HOCH + 14:
        bild.figur(x, 6, DUCKT[(f // 4) % 2], FF)
    elif f < HOCH + 18:                             # Satz zurück
        bild.figur(x, 3, FLUG, FF)
    elif f < FLUCHT:
        bild.figur(x + (f // 2) % 2, 6, STEHT, FF)
    elif f < FLUCHT + 24:
        bild.figur(x, 6 - (f // 3) % 2, FLUG if (f // 3) % 2 else GEHT[0], FF, spiegeln=True)
    if HOCH + 18 <= f < FLUCHT + 4:
        for dy in (0, 1, 2, 4):
            bild.setze(28, dy, (255, 210, 0))
    if ENTDECKT + 2 <= f < SCHLEICH:
        for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
            bild.setze(21 + dx, dy, (255, 210, 0))


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
