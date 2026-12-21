"""Um Mitternacht pfeift die kleine Lok im verschneiten Bahnhof, und aus ihrem Schlot steigen statt Dampf bunte Kringel, die oben als Feuerwerk platzen. Beim letzten Pfiff kommt nur noch ein winziges weißes Wölkchen heraus."""
from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "dampfwerk"
TITEL = "Das Dampfwerk"
MODELL = "Opus 5.5"

LX = 16                                             # linke Kante der Lok
SX, SY = LX + 12, 4                                 # Schlot (links oben)
LOK, LF = gestalt("lok")
SCHIENE, POSTEN, ZIFFERBLATT, ZEIGER = (110, 110, 135), (90, 90, 100), (230, 230, 240), (0, 0, 0)
# Pfiffe: (Bild, Ziel x, Ziel y, Farbe); der Kringel steigt TAKT Bilder lang schräg auf und platzt
PFIFFE = ((16, 8, 4, (255, 0, 160)), (52, 46, 4, (0, 200, 255)), (88, 6, 4, (255, 200, 0)),
          (124, 45, 4, (0, 230, 80)), (160, 38, 2, (190, 90, 255)))
TAKT, LETZTER = 22, 196


def uhr(b):
    """Bahnhofsuhr auf dem Pfosten, beide Zeiger auf zwölf."""
    b.rechteck(58, 8, 1, 5, POSTEN)
    b.kreis(58, 5, 3, ZIFFERBLATT)
    b.rechteck(58, 3, 1, 3, ZEIGER)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(0, 13, 64, 1, SCHIENE)
        uhr(b)


def kringel(bild, x, y, farbe):
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        bild.setze(x + dx, y + dy, farbe)


def extra(bild, f, leer):
    bild.figur(LX, 4, LOK, LF)
    for t, zx, zy, farbe in PFIFFE:
        u = f - t
        if 0 <= u < TAKT:                           # Kringel steigt aus dem Schlot
            p = u / TAKT
            kringel(bild, round(SX + (zx - SX) * p), round(SY - 1 + (zy - SY + 1) * p - 3 * 4 * p * (1 - p)), farbe)
        blume(bild, f, t + TAKT, zx, zy, farbe, 4)
    u = f - LETZTER                                 # das letzte, winzige Wölkchen
    if 0 <= u < 30:
        y = SY - 1 - u // 10
        bild.rechteck(SX, y, 2, 1, (220, 220, 235) if u < 20 else (110, 110, 130))


bilder = szene("kammer", [],
    [eff("note", t - 6, 12, LX + 2, 0) for t, *_ in PFIFFE] +
    [eff("note", LETZTER - 6, 12, LX + 2, 0), eff("frage", LETZTER + 26, 20, SX - 1, 0)],
    ende=240, hinten=hinten, extra=extra)
