"""Dem Teddy fehlen ein Ohr und ein Auge. Oma näht alles wieder an, und er fällt ihr vor Freude um den Hals."""
from basis import GELB, ROT, WEISS
from szene import eff, gestalt, szene, zwischen

NAME = "teddy_naehen"
TITEL = "Der Teddy wird genäht"
MODELL = "Opus 5.5"

OHR, AUGE, FROH, SPRUNG = 100, 160, 176, 202
FELL = {"b": (190, 95, 20), "h": (255, 200, 130), "k": (0, 0, 0), "n": (110, 40, 10), "r": ROT}


def teddy(bild, x, y, ohr, auge):
    z, _ = gestalt("teddy")
    for dy, zeile in enumerate(z):
        for dx, c in enumerate(zeile):
            if c == "." or not ohr and dx >= 7 and dy <= 1:
                continue
            if c == "k" and dx > 5 and not auge:
                c = "b"
            bild.setze(x + dx, y + dy, FELL[c])


def extra(bild, f, leer):
    z, farben = gestalt("oma")
    for b in (bild, leer):
        b.figur(6, 14 - len(z), z, farben)
    fertig = f >= FROH
    ohr, auge = f >= OHR, f >= AUGE
    if f < SPRUNG:
        x, y = 36, 2 - (f // 5 % 2 if fertig else 0)
    elif f < SPRUNG + 16:
        p = (f - SPRUNG) / 16
        x, y = round(36 - 18 * p), round(2 - 1 * p - 3 * 4 * p * (1 - p) * 0.5)
    else:
        x, y = 18, 1
    if not fertig:                              # Stich für Stich
        ziel = (44, 3) if not ohr else (43, 5)
        zug = f // 8 % 4
        nx, ny = ziel[0] + (0, 2, 4, 2)[zug], ziel[1] - (0, 1, 2, 1)[zug]
        if f >= 34:
            bild.linie(20, 7, 28, 10, ROT)      # der Faden
            bild.linie(28, 10, 35, 8 if not ohr else 9, ROT)
    teddy(bild, x, y, ohr, auge)
    if not fertig:
        if f >= 34:
            bild.linie(x + 8, y + (2 if not ohr else 3), nx + 3, ny - 1, WEISS)
            bild.setze(nx + 4, ny - 2, (255, 255, 200))
        if not ohr:                             # das lose Ohr liegt bereit
            bild.rechteck(56, 12, 3, 2, FELL["b"])
            bild.setze(57, 13, FELL["h"])
        elif not auge:
            bild.rechteck(57, 12, 2, 2, (0, 0, 0))
        if f < AUGE:
            bild.rechteck(60, 13, 2, 1, (0, 0, 0))


bilder = szene("kammer", [], [eff("stern", OHR, 20, 52, 0), eff("stern", AUGE, 18, 50, 2), eff("herz", FROH, 26, 50, 3), eff("herz", SPRUNG + 16, 26, 34, 2), eff("herz", SPRUNG + 28, 20, 30, 1)], ende=248, extra=extra)
