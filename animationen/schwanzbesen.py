"""Der Fuchs verwischt mit seinem buschigen Schwanz ordentlich alle Spuren hinter sich und versteckt sich zufrieden hinter dem Schneehaufen. Doch der Hund läuft einfach dem blank gefegten Streifen nach und findet ihn sofort."""
from szene import eff, szene
from _buehne import huepft, weich
from _stell import stell

NAME = "schwanzbesen"
TITEL = "Der Schwanzbesen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (22, 34, 116), (206, 216, 244), (150, 164, 214)
SPUR, BLANK, GLITZER = (84, 100, 170), (104, 186, 255), (255, 255, 255)
HX = 53                                                 # der Schneehaufen
STEHT, MERKT, FEGT, FERTIG, HUND, FINDET, ENDE = 46, 54, 82, 134, 152, 206, 252
TRITTE = [(4 + 5 * k, 12 if k % 2 else 14) for k in range(9)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 9, HIMMEL)
        b.rechteck(0, 9, 64, 7, SCHNEE)
        b.rechteck(0, 9, 64, 1, (245, 248, 255))
        for x, y in ((6, 2), (24, 1), (41, 3), (60, 1)):
            b.setze(x, y, (190, 200, 240))


def haufen(bild):
    for y, h in ((5, 3), (6, 5), (7, 6), (8, 7), (9, 7), (10, 8), (11, 8), (12, 8), (13, 8)):
        bild.rechteck(HX - h, y, 2 * h + 1, 1, (250, 252, 255))
        bild.rechteck(HX + h - 2, y, 3, 1, SCHATTEN)
    bild.rechteck(HX - 8, 14, 17, 1, SCHATTEN)


def fuchsort(f):
    if f < STEHT:
        return -10 + 48 * f / STEHT, False, True
    if f < MERKT + 6:
        return 38, f >= MERKT, False
    if f < FEGT:                                        # trabt zum Anfang zurück
        return 38 - 34 * (f - MERKT - 6) / (FEGT - MERKT - 6), True, True
    if f < FERTIG:                                      # und fegt sich vorwärts
        return 4 + 38 * (f - FEGT) / (FERTIG - FEGT), False, True
    return 42 + 10 * weich(f, FERTIG, FERTIG + 10), False, f < FERTIG + 10


def extra(bild, f, leer):
    x, links, laeuft = fuchsort(f)
    besen = x - 8 if FEGT <= f else 0                   # so weit ist gefegt
    if f >= FEGT:
        bis = min(44, round(x - 7)) if f < FERTIG + 6 else 44
        if bis > 0:
            bild.rechteck(0, 11, bis, 4, BLANK)
            for k, gx in enumerate((3, 14, 25, 36)):
                if gx + 3 < bis and (f // 10 + k) % 4:
                    bild.rechteck(gx, 12 + k % 2, 3, 1, GLITZER)
    for tx, ty in TRITTE:                               # die Spuren
        if f < STEHT and tx < x - 6 or STEHT <= f and tx > besen and f < FERTIG:
            bild.rechteck(tx, ty, 2, 1, SPUR)
    # hinter dem Haufen: Fuchs steckt, nur Ohren und Schwanzspitze schauen heraus
    if f < FERTIG + 10:
        if f >= FERTIG:
            stell(bild, "fuchs", x, 12, "geht", f // 3)
            haufen(bild)
        else:
            haufen(bild)
            stell(bild, "fuchs", x, 12, "geht" if laeuft else "steht", f // 4, links)
            if FEGT <= f:                               # der Schwanz wischt hin und her
                w = (f // 3) % 3
                sx = round(x) - 9
                for k in range(3):
                    bild.rechteck(sx - k + w - 1, 9 + 2 * k, 4, 2, (255, 105, 0) if k < 2 else (255, 255, 255))
                for k in range(2):
                    bild.setze(sx - 4 - k * 2 - w, 10 - (f + k) % 3, GLITZER)
    else:
        if f >= FINDET:
            stell(bild, "fuchs", HX, 8, "sitzt", 0, True)
        else:
            schaut = weich(f, FERTIG + 14, FERTIG + 20)
            if schaut > 0.5:
                for ex in (HX - 3, HX + 2):             # zwei spitze Ohren
                    bild.setze(ex, 3, (255, 105, 0))
                    bild.rechteck(ex - 1, 4, 3, 1, (255, 105, 0))
                bild.rechteck(HX - 4, 5, 9, 1, (255, 105, 0))
        haufen(bild)
    # der Hund
    if f >= HUND:
        if f < HUND + 14:
            dx, laeuft = -8 + 15 * weich(f, HUND, HUND + 12), f < HUND + 12
        elif f < HUND + 28:
            dx, laeuft = 7, False
        else:
            dx, laeuft = 7 + 30 * min(1, (f - HUND - 28) / (FINDET - HUND - 28)), f < FINDET
        y = 14 - (huepft(f, 2) if f > FINDET + 8 else 0)
        stell(bild, "hund", dx, y, "geht" if laeuft else "steht", f // 3)


bilder = szene("kammer", [], [eff("ausruf", MERKT, 14, 32, 1), eff("frage", HUND + 13, 14, 14, 2), eff("ausruf", FINDET, 14, 44, 2), eff("herz", FINDET + 18, 24, 43, 4)], ende=ENDE, hinten=hinten, extra=extra)
