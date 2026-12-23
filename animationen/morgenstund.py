"""Am Neujahrsmorgen steigt der Hahn auf den Misthaufen und kräht, doch statt Tönen fliegen lauter Goldstücke aus seinem Schnabel, denn Morgenstund hat Gold im Mund. Die Mäuse sammeln sie eifrig in ihren Sack, und als sie eines auspacken, ist es Schokolade, da halten sie dem heiseren Hahn auch eines hin."""
from szene import szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _kramladen import goldstueck
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "morgenstund"
TITEL = "Morgenstund hat Gold im Mund"
MODELL = "Opus 5.6"

HIMMEL, HIMMEL2, SCHNEE, SCHATTEN = (90, 130, 226), (150, 160, 236), (240, 244, 255), (150, 166, 220)
HAHN = [".....r.r..", ".....rrr..", "g....wwww.", "gg...wwkoo", "ggg..wwwr.", ".gwwwwwwr.", ".wwwwwww..", "..wwwww...", "...o.o...."]
KRAEHT = [".....r.r.o", ".....rrro.", "g....wkw..", "gg...wwwoo", "ggg..wwwr.", ".gwwwwwwr.", ".wwwwwww..", "..wwwww...", "...o.o...."]
HF = {"w": (255, 250, 240), "r": (240, 45, 60), "k": (24, 16, 40), "o": (255, 175, 40), "g": (50, 190, 140)}
HX, HY = 11, 9                                          # der Hahn auf dem Haufen
RUFE = (30, 62, 94)                                     # drei lange Kikeriki
PACKT, SCHOKO, HEISER, WIRFT, FROH, ENDE = 134, 156, 128, 184, 200, 254
SX = 42                                                 # der Sack


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 7, HIMMEL)
        b.rechteck(0, 7, 64, 7, HIMMEL2)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    y = 13 - 9 * weich(f, 2, 60)                        # die Sonne geht auf
    scheibe(bild, 59, y, 3, (255, 170, 60))
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    # der Misthaufen
    for x in range(1, 22):
        h = round(4.6 * (1 - (abs(x - HX) / 10.5) ** 2.4))
        bild.rechteck(x, 14 - h, 1, h, (200, 146, 60))
        for k in range(14 - h, 14):
            if (x * 3 + k * 5) % 7 == 0:
                bild.setze(x, k, (250, 206, 110))
            elif (x * 5 + k * 2) % 9 == 0:
                bild.setze(x, k, (140, 90, 40))


def sack(b, voll):
    """Der Sack wird immer dicker."""
    w = 2 + round(2 * voll)
    h = 3 + round(2 * voll)
    b.rechteck(SX - w, 14 - h, 2 * w + 1, h, (190, 110, 200))
    b.rechteck(SX - w + 1, 13 - h, 2 * w - 1, 1, (230, 160, 236))
    if voll > 0.3:
        b.rechteck(SX - 1, 12 - h, 3, 1, (255, 205, 50))


def extra(bild, f, leer):
    # der Hahn
    ruft = any(t <= f < t + 24 for t in RUFE)
    z = list(KRAEHT if ruft else HAHN)
    if not ruft and zu(f, 44, 8):
        z[3] = "gg...wwwoo"
    froh = f >= FROH
    if HEISER <= f < WIRFT:                             # ganz heiser
        z[2] = "g....wwww."
        if (f // 10) % 2:
            z[3] = "gg...wwwoo"
    mal(bild, HX, HY - (huepft(f, 1, 7) if ruft or froh else 0), z, HF)
    # die Goldstücke fliegen in den Sack
    da = 0
    for t in RUFE:
        for k in range(4):
            u = (f - t - 2 - 5 * k) / 22
            if 0 <= u < 1:
                goldstueck(bild, *bogen(u, HX + 7, 2, SX, 9, 2 + (k % 2)))
            da += u >= 1
    sack(bild, da / 12)
    # zwei Mäuse
    huepf = any(t + 10 <= f < t + 40 for t in RUFE)
    if f < PACKT:
        maus(bild, 29, 13 - (huepft(f, 2, 6) if huepf else 0), f)
        maus(bild, 52, 13 - (huepft(f + 4, 2, 6) if huepf else 0), f, links=True, versatz=8)
    else:
        isst = f >= SCHOKO + 6
        maus(bild, 29, 13 - (huepft(f, 1, 5) if froh else 0), f, zu_=isst and (f // 6) % 2 == 0)
        maus(bild, 52, 13 - (huepft(f + 4, 1, 5) if froh else 0), f, links=True, zu_=isst and (f // 6 + 1) % 2 == 0, versatz=8)
        # eines wird ausgepackt: unter dem Gold steckt Schokolade
        if f < WIRFT:
            q = weich(f, PACKT, PACKT + 8)
            x, y = 34, 9 - q
            if f < SCHOKO:
                goldstueck(bild, x, y)
                bild.setze(33, round(y) - 2, (255, 225, 100))
            else:
                rest = min(3, (f - SCHOKO) // 9)
                bild.rechteck(33 + rest, round(y) - 1, 3 - rest, 3, (110, 52, 30))
                bild.setze(33 + rest, round(y) - 1, (180, 100, 60))
                u = f - SCHOKO
                if u < 12:                              # das Goldpapier flattert weg
                    for s in (-1, 1):
                        bild.rechteck(round(34 + s * (3 + u * 0.4)), round(y - 1 + u * 0.3), 2, 1, (255, 205, 50))
    if WIRFT <= f < FROH:                               # und eines ist für den Hahn
        q = (f - WIRFT) / (FROH - WIRFT)
        x, y = bogen(q, 34, 8, HX + 6, 4, 3)
        bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, (110, 52, 30))
        bild.setze(round(x) - 1, round(y) - 1, (190, 110, 60))
    if froh:
        herzen(bild, f, FROH, ((22, 3),), farbe=(255, 50, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 198)
