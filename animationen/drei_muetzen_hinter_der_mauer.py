"""Hinter der Mauer wandern drei rote Zipfelmützen vorbei, und die Maus läuft aufgeregt nebenher, denn da kommen gleich drei Weihnachtsmänner. Am Ende der Mauer wartet sie. Doch heraus kommt ein einziger, sehr langer Dackel, und er trägt eine Mütze auf dem Kopf, eine auf dem Rücken und eine auf dem Schwanz."""
from szene import szene
from _form import mal, zeichen
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "drei_muetzen_hinter_der_mauer"
TITEL = "Drei Mützen hinter der Mauer"
MODELL = "Opus 5.6"

HIMMEL = (26, 44, 126)
STEIN, FUGE, SCHNEE, WEISS = (150, 128, 190), (112, 92, 156), (240, 244, 255), (255, 255, 255)
FELL, FELL_D, OHR, K = (226, 134, 56), (178, 92, 36), (140, 66, 34), (24, 14, 34)
MUETZE = ["...ww", "..rr.", ".rrr.", "wwwww"]
KOMMT, STEHT, MERKT, FROH, ENDE = 12, 190, 200, 228, 292
MAUER = 25                                              # hier hört die Mauer auf


def muetze(b, x, y):
    mal(b, x + 0.5, y, MUETZE, {"w": WEISS, "r": (236, 40, 62)})


def dackel(b, x, f, geht, froh):
    """Sehr langer Dackel, schaut nach rechts: Nase bei x, das Hinterteil 23 Spalten dahinter; alle drei Mützen sitzen auf gleicher Höhe."""
    x = round(x)
    b.rechteck(x - 21, 8, 14, 3, FELL)                  # Leib
    b.rechteck(x - 21, 11, 15, 1, FELL_D)
    b.rechteck(x - 8, 9, 2, 2, FELL)
    for k, dx in enumerate((-21, -18, -11, -8)):        # kurze Beine
        v = (f // 4 + k) % 2 if geht else 0
        b.rechteck(x + dx + v, 12, 2, 2, FELL_D if k % 2 else FELL)
    w = (f // 4) % 2 if froh else 0                     # der Schwanz steht hoch und trägt die dritte Mütze
    b.rechteck(x - 23, 10, 3, 1, FELL)
    b.rechteck(x - 24 + w, 8, 2, 3, FELL)
    b.rechteck(x - 7, 8, 6, 4, FELL)                    # Kopf mit Schnauze und kurzem Schlappohr
    b.rechteck(x - 1, 10, 2, 2, FELL)
    b.rechteck(x, 10, 1, 1, K)
    b.rechteck(x - 7, 9, 2, 2, OHR)
    if zu(f, 50, 14) or froh and (f // 9) % 2:
        b.rechteck(x - 4, 9, 2, 1, K)
    else:
        b.rechteck(x - 4, 9, 2, 2, WEISS)
        b.rechteck(x - 3, 9, 1, 2, K)
    muetze(b, x - 4, 7)
    muetze(b, x - 14, 7)
    muetze(b, x - 24 + w, 7)


def extra(bild, f, leer):
    winternacht(bild, leer, ((44, 1), (9, 1)), HIMMEL)
    nase = -2 + 56 * min(1, max(0, (f - KOMMT) / (STEHT - KOMMT)))
    dackel(bild, nase, f, KOMMT <= f < STEHT, f >= FROH)
    for e in (bild, leer):                              # Mauer davor
        e.rechteck(0, 9, MAUER, 5, STEIN)
        for y in (10, 12):
            e.rechteck(0, y, MAUER, 1, FUGE)
        for k in range(5):
            for y, v in ((9, 0), (11, 3), (13, 0)):
                if 6 * k + v < MAUER - 1:
                    e.setze(6 * k + v, y, FUGE)
        e.rechteck(0, 8, MAUER + 1, 1, SCHNEE)
    # die Maus läuft vor der Mauer mit, wartet am Ende und weicht zurück
    mx = wegpunkt(f, ((26, -6), (84, 36), (100, 36), (160, 60)))
    geht = 26 <= f < 84 or 100 <= f < 160
    links = 84 <= f < 100 or f >= 152
    hop = (f // 3) % 2 if geht else huepft(f, 2, 8) if 84 <= f < 100 else huepft(f, 1, 10) if f >= FROH else 0
    maus(bild, mx, 13 - hop, f, links=links, schal=(255, 214, 60))
    zeichen(bild, f, "ausruf", MERKT, 24, 60, 1, (255, 230, 90))
    if f >= FROH:
        herzchen(bild, 60, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
