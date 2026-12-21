"""Das Eichhörnchen sucht seine vergrabene Nuss und gräbt überall Löcher in den Schnee, doch nirgends ist sie. Da hoppelt der Hase heran und zeigt ihm mit der Pfote die richtige Stelle."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "nussversteck"
TITEL = "Wo ist die Nuss?"
MODELL = "Opus 5.5"

LOCH, NUSS, SCHNEE = (90, 100, 150), (200, 120, 30), (240, 245, 255)
EICH, EF = gestalt("eichhoernchen", "steht")
EGEHT = [gestalt("eichhoernchen", "geht", k)[0] for k in range(2)]
HASE, HF = gestalt("hase", "steht")
HSATZ = [gestalt("hase", "satz", k)[0] for k in range(2)]
MAENNCHEN, _ = gestalt("hase", "maennchen")
# Grabstellen (Bild, Mitte x des Lochs); die letzte ist die richtige
LOECHER = ((24, 14), (64, 30), (104, 42))
GRAB = 18
RICHTIG = 52                                        # hier liegt die Nuss
EWEG = [(0, -12, 0), (18, 4, 0), (42, 4, 0), (58, 20, 0), (82, 20, 0), (98, 32, 0), (160, 32, 0), (170, 42, 0), (240, 42, 0)]
HWEG = [(0, 70, 0), (112, 70, 0), (132, 55, 0), (240, 55, 0)]
ZEIGT, FINDET = 136, 172


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    for t, x in LOECHER:                            # gegrabene Löcher bleiben
        if f >= t + GRAB:
            bild.rechteck(x - 2, 13, 4, 1, LOCH)
    if f >= FINDET:
        bild.rechteck(RICHTIG - 2, 13, 4, 1, LOCH)


def extra(bild, f, leer):
    x = round(pfad(f, EWEG)[0])
    laeuft = pfad(f + 1, EWEG)[0] != pfad(f, EWEG)[0]
    graebt = any(t <= f < t + GRAB for t, _ in LOECHER) or FINDET <= f < FINDET + 10
    links = False
    if laeuft:
        bild.figur(x, 7, EGEHT[(f // 4) % 2], EF, spiegeln=links)
    else:
        bild.figur(x, 5 + (1 if graebt and (f // 3) % 2 else 0), EICH, EF, spiegeln=links)
    if graebt:                                      # Schnee fliegt nach hinten
        for k in range(3):
            u = (f + k * 3) % 9
            bild.setze(x - 1 - u // 2, 12 - u + u * u // 12, SCHNEE)
    if f >= FINDET + 10:                            # die Nuss, stolz hochgehalten
        bild.rechteck(x + 10, 6, 2, 2, NUSS)
    # der Hase
    hx = round(pfad(f, HWEG)[0])
    hlaeuft = pfad(f + 1, HWEG)[0] != pfad(f, HWEG)[0]
    if hlaeuft:
        u = f % 8
        bild.figur(hx, 7 - (1 if u < 4 else 0), HSATZ[(f // 4) % 2], HF, spiegeln=True)
    elif ZEIGT <= f < FINDET:
        bild.figur(hx, 3, MAENNCHEN, HF, spiegeln=True)
        if (f // 6) % 2:                            # tippt mit der Pfote auf die Stelle
            bild.setze(hx - 1, 12, (255, 255, 255))
            bild.setze(RICHTIG, 12, (255, 210, 0))
    elif f >= 112:
        bild.figur(hx, 5, HASE, HF, spiegeln=True)


bilder = szene("kammer", [],
    [eff("frage", LOECHER[0][0] + GRAB, 16, 8, 0), eff("frage", LOECHER[1][0] + GRAB, 16, 24, 0),
     eff("frage", LOECHER[2][0] + GRAB, 16, 36, 0), eff("ausruf", FINDET + 10, 14, 46, 0),
     eff("herz", FINDET + 30, 40, 54, 0)],
    ende=240, hinten=hinten, extra=extra)
