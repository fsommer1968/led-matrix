"""Eine große Spinne seilt sich am kahlen Christbaum ab, und die Maus rennt erschrocken davon. Da spinnt die Spinne Runde um Runde silberne Fäden um den Baum, bis er glitzert wie mit Lametta, und die Maus kommt staunend zurück."""
import math

from szene import eff, szene
from _buehne import weich
from _form import anteil, glanz, halbbreit, tannenbaum
from _stell import stell, weg, zimmer, zu

NAME = "spinnenlametta"
TITEL = "Das Spinnenlametta"
MODELL = "Opus 5.6"

WAND = (84, 34, 64)
SILBER, SILBER_D = (240, 245, 255), (165, 185, 225)
C = {"l": (150, 90, 235), "b": (190, 140, 255), "w": (255, 255, 255), "k": (15, 5, 30), "m": (90, 30, 140)}
SPINNE = ["l..l...l..l", ".l..bbb..l.", "..lbbbbbl..", "llbwkbkwbll", "..lbbbbbl..", ".l..bmb..l.", "l..l...l..l"]
SPINNE2 = [".l.l...l.l.", ".l..bbb..l.", "..lbbbbbl..", "llbwkbkwbll", "..lbbbbbl..", ".l..bmb..l.", ".l.l...l.l."]
TX, OBEN = 38, 2                                        # Christbaum: Mitte und Spitze
SX = 10                                                 # hier hängt die Spinne zuerst
AB, HAENGT, FLIEHT, SPINNT, FERTIG, ZURUECK, HERZ, ENDE = 20, 46, 50, 84, 180, 186, 212, 246
RUNDEN = 4
REIHEN = (5, 8, 10, 12)                                 # hier liegen die Fäden vorn am Baum


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        tannenbaum(b, TX, OBEN)


def ort(f):
    """Mitte der Spinne und ob sie gerade hinter dem Baum ist."""
    if f < SPINNT - 14:
        return SX, -5 + 11 * weich(f, AB, HAENGT), False
    if f < SPINNT:                                      # sie schwingt sich zum Baum hinüber
        p = weich(f, SPINNT - 14, SPINNT)
        return SX + (TX - 13 - SX) * p, 6 - 2 * p, False
    if f < FERTIG:
        r = (f - SPINNT) / (FERTIG - SPINNT) * RUNDEN
        n, u = int(r), r % 1
        y = REIHEN[min(3, n)] - 2 + min(3, (REIHEN + (12,))[min(3, n) + 1] - REIHEN[min(3, n)]) * u * 0.6
        w = -math.pi + 2 * math.pi * u                  # erst vorn von links nach rechts, dann hinten zurück
        return TX - 13 * math.cos(2 * math.pi * u), min(10, y), u > 0.5
    p = weich(f, FERTIG, FERTIG + 14)
    return TX - 13 - 14 * p, 10 - 10 * p * (1 - p) * 2, False


def faeden(bild, f):
    for n, y in enumerate(REIHEN):
        p = anteil(f, SPINNT + 24 * n, SPINNT + 24 * n + 12)
        if p <= 0:
            continue
        halb = halbbreit(y, OBEN)
        bis = round(-halb + (2 * halb) * (0.5 - 0.5 * math.cos(math.pi * p)))
        for dx in range(-halb, bis + 1):
            haenge = 1 if abs(dx) < halb * 0.6 else 0
            hell = (dx + f // 8 + n) % 4 == 0
            bild.setze(TX + dx, y - 1 + haenge, SILBER if hell else SILBER_D)
        if f > SPINNT + 24 * n + 14:                    # herabhängende Enden
            for dx in range(-halb + 1, halb, 3):
                bild.setze(TX + dx, y + 1, SILBER_D if (dx + f // 8) % 2 else SILBER)


def spinne(bild, f):
    if f < AB:
        return
    x, y, _ = ort(f)
    x, y = round(x), round(y)
    if f < SPINNT:                                      # der Faden zur Decke
        for k in range(max(0, y - 3)):
            bild.setze(SX + (x - SX) * k / max(1, y - 3), k, SILBER_D)
    froh = f >= FERTIG + 14
    if froh and f % 14 < 7:
        y -= 1
    bild.figur(x - 5, y - 3, SPINNE if (f // 4) % 2 or HAENGT < f < SPINNT - 14 else SPINNE2, C)
    if zu(f, 50) or HAENGT + 24 < f < SPINNT - 14:      # traurig: alle laufen vor ihr davon
        bild.rechteck(x - 2, y, 2, 1, C["b"])
        bild.rechteck(x + 1, y, 2, 1, C["b"])
    if froh:
        bild.rechteck(x - 1, y + 2, 3, 1, C["w"])


def maus(bild, f):
    if f < 34:                                          # sie wartet auf Weihnachten
        stell(bild, "maeuschen", 23, 13, "steht", 0, f >= 24)
    elif f < FLIEHT:
        stell(bild, "maeuschen", 23 + f // 2 % 2, 13, "schreck")
    elif f < FLIEHT + 30:                               # vorn am Baum vorbei und hinaus
        stell(bild, "maeuschen", 23 + 48 * (f - FLIEHT) / 30, 13, "geht", f // 3)
    elif f >= ZURUECK:
        x, laeuft, _ = weg(f, [(ZURUECK, 70), (ZURUECK + 24, 56), (ENDE, 56)])
        hoch = 1 if f > HERZ and f % 12 < 6 else 0
        stell(bild, "maeuschen", x, 13 - hoch, "geht" if laeuft else "steht", f // 4, True)


def extra(bild, f, leer):
    dahinter = ort(f)[2]
    if dahinter:
        spinne(bild, f)
        tannenbaum(bild, TX, OBEN)
    faeden(bild, f)
    if f >= FERTIG:
        for x, y in ((38, 5), (34, 8), (42, 9), (31, 12), (45, 12), (38, 11)):
            glanz(bild, f, x, y)
        glanz(bild, f + 4, TX, OBEN, (255, 230, 90))
    if not dahinter:
        spinne(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", 34, 16, 29, 2), eff("herz", HERZ, 28, 55, 4)], ende=ENDE, hinten=hinten, extra=extra)
