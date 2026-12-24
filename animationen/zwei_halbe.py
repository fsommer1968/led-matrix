"""Am Himmel hängt nur ein halber Mond und schaut traurig, die andere Hälfte liegt unten im Schnee. Die Maus findet sie und spielt damit, sie ist ein Dach, und umgedreht ist sie ein Schaukelboot. Da sieht sie die Träne des Mondes, gibt der Hälfte einen Schubs, sie schwebt hinauf, und er ist wieder ganz und lacht."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _stell import zu

NAME = "zwei_halbe"
TITEL = "Die andere Hälfte vom Mond"
MODELL = "Opus 5.6"

STERNE = ((5, 2), (22, 4), (33, 1), (61, 3))
MOND, SCHATTEN, K = (255, 224, 110), (240, 184, 70), (70, 40, 90)
OBEN = ["....mmmmm....", "..mmmmmmmmm..", ".mmmmmmmmmmm.", ".mmmmmmmmmmm.", "mmmmmmmmmmmmm", "mmmmmmmmmmmmm"]
UNTEN = ["mmmmmmmmmmmmm", "mmmmmmmmmmmmm", ".mmmmmmmmmmm.", ".mmmmmmmmmmm.", "..mmmmmmmmm..", "....mmmmm...."]
MF = {"m": MOND}
HX = 47                                                 # Mitte des Mondes, die Naht liegt zwischen Zeile 5 und 6
SX = 17                                                 # hier liegt die andere Hälfte
DRUNTER, RAUS, DREHT, BOOT, TRAENE, STEIGT_AUS, SCHUB, GANZ, ENDE = 36, 74, 88, 104, 150, 168, 178, 206, 270


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    ganz = f >= GANZ
    hop = huepft(f, 1, 10) if f >= GANZ + 14 else 0
    # die obere Hälfte mit den Augen
    oy = 5 - hop
    if not ganz or f < GANZ + 6:
        oy = 5
    mal(bild, HX + 0.5, oy, OBEN, MF)
    if zu(f, 50, 12) or ganz and (f // 10) % 3 == 0:
        for s in (-3, 2):
            bild.rechteck(HX + s, oy - 1, 2, 1, K)
    else:
        for s in (-3, 3):
            bild.rechteck(HX + s, oy - 2, 1, 2, K)
    if not ganz and (f // 12) % 3:                      # ein gestrichelter Rand zeigt, was ihm fehlt
        for k, (dx, y) in enumerate(((-6, 7), (-5, 9), (-3, 11), (0, 11), (3, 11), (5, 9), (6, 7))):
            bild.rechteck(HX + dx, y, 1, 1, (150, 130, 110))
    if TRAENE - 24 <= f < SCHUB:                        # eine dicke Träne fällt
        u = (f - TRAENE + 24) % 26
        if u < 18:
            bild.rechteck(HX - 4, 5 + round(u * 0.45), 1, 2, (130, 210, 255))
    # die untere Hälfte: Dach, Boot, und dann wieder Mond
    if f < DREHT:                                       # Dach über der Maus, das ein Stück läuft
        dx = 0
        heb = 1 + (f // 4) % 2 if DRUNTER + 6 <= f < RAUS else 0
        if DRUNTER + 6 <= f < RAUS:
            dx = round(3 * math.sin((f - DRUNTER - 6) * math.pi / 16))
        mal(bild, SX + 0.5 + dx, 13 - heb, OBEN, MF)
        if DRUNTER + 6 <= f < RAUS:                     # darunter schauen ihre Füße heraus
            for s in (-2, 2):
                bild.setze(SX + dx + s, 13, (255, 130, 165))
    elif f < SCHUB:
        if f < BOOT:
            w = math.pi * weich(f, DREHT, BOOT)
        else:
            w = 0.34 * math.sin((f - BOOT) * 0.2) * (1 - weich(f, STEIGT_AUS - 6, STEIGT_AUS))
        muster = OBEN if f < BOOT else UNTEN
        dreh(bild, SX, 10.5 - (1.5 * math.sin(math.pi * (f - DREHT) / (BOOT - DREHT)) if f < BOOT else 0), muster, MF, w)
    elif not ganz:
        p = weich(f, SCHUB, GANZ - 2)
        x, y = SX + (HX - SX) * p, 13 + (11 - 13) * p
        mal(bild, x + 0.5, y, UNTEN, MF)
    else:
        mal(bild, HX + 0.5, oy + 6, UNTEN, MF)
        bild.rechteck(HX - 2, oy + 4, 5, 1, K)
        bild.setze(HX - 3, oy + 3, K)
        bild.setze(HX + 3, oy + 3, K)
        for s in (-5, 5):
            bild.setze(HX + s, oy + 2, (255, 150, 130))
        if f < GANZ + 10:                               # klick: kleine Strahlen an der Naht
            for s in (-1, 1):
                bild.rechteck(HX + s * 8 - (s < 0), 5, 2, 1, (255, 255, 255))
                bild.setze(HX + s * 8, 3, (255, 255, 255))
                bild.setze(HX + s * 8, 8, (255, 255, 255))
    # die Maus
    if f < DRUNTER + 6:
        x = wegpunkt(f, ((0, -5), (22, 5), (DRUNTER - 4, 5), (DRUNTER + 6, 13)))
        maus(bild, x, 13, f, schal=(255, 110, 170))
        if f >= DRUNTER - 2:                            # sie schlüpft unter das Dach
            mal(bild, SX + 0.5, 13 - (1 if f < DRUNTER + 6 else 0), OBEN, MF)
    elif RAUS <= f < DREHT:
        x = wegpunkt(f, ((RAUS, 13), (DREHT - 4, 4)))
        maus(bild, x, 13, f, schal=(255, 110, 170))
        mal(bild, SX + 0.5, 13, OBEN, MF)
    elif DREHT <= f < BOOT:
        maus(bild, 4, 13 - huepft(f - DREHT, 2, 8), f, schal=(255, 110, 170))
    elif BOOT <= f < STEIGT_AUS:                        # sie sitzt im Boot und schaukelt
        p = min(1, (f - BOOT) / 8)
        w = 0.34 * math.sin((f - BOOT) * 0.2) * (1 - weich(f, STEIGT_AUS - 6, STEIGT_AUS))
        x, y = 4 + (SX - 4) * p, 13 + (7 - 13) * p - 3 * math.sin(math.pi * p)
        maus(bild, x + (4 * math.sin(w) if p >= 1 else 0), y, f, schal=(255, 110, 170), zu_=p >= 1 and f < TRAENE and (f // 10) % 2 == 1)
    else:
        p = min(1, (f - STEIGT_AUS) / 8)
        x, y = SX + (7 - SX) * p, 7 + 6 * p - 3 * math.sin(math.pi * p)
        maus(bild, x, y - (3 if SCHUB - 2 <= f < SCHUB + 6 else huepft(f, 2, 9) if ganz else 0), f, schal=(255, 110, 170))
    if TRAENE <= f < STEIGT_AUS:
        ausruf(bild, 26, 1)
    if f >= GANZ + 14:
        herzchen(bild, 14, 3 + (f // 10) % 2)
        herzchen(bild, 30, 5 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
