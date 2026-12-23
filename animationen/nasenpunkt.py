"""Ein roter Lichtpunkt tanzt durch die Stube, der Kater jagt ihn hin und her und erwischt ihn nie, der Punkt klettert höher und bleibt am Fenster stehen. Dahinter steht das Rentier und wackelt lachend mit seiner leuchtenden roten Nase, der Kater tippt mit der Pfote darauf, und nun leuchtet auch seine."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _manege import funkeln, herzen
from _pfad import pfad
from _raffen import gerafft
from _stell import zimmer
from _form import mal
from _truhe import Ausschnitt, kater, katersitzt

NAME = "nasenpunkt"
TITEL = "Der rote Lichtpunkt"
MODELL = "Opus 5.6"

WAND, NACHT = (30, 96, 104), (16, 24, 92)
HOLZ, HOLZ_H = (214, 140, 84), (250, 190, 130)
ROT, SCHEIN = (255, 30, 40), (150, 40, 60)
NX = 53                                                 # Mitte des Rentierkopfs im Fenster
REN = ["g.g........g.g", ".ggg......ggg.", "..gg.bbbb.gg..", "bb.bbbbbbbb.bb", "...bwkbbkwb...", "...bbbbbbbb...", "...bbrrrrbb...", "....brrrrb....", "....brrrrb....", "....mmkkmm...."]
RENF = {"g": (240, 214, 150), "b": (206, 132, 68), "w": (255, 255, 255), "k": (24, 14, 34), "m": (244, 206, 160), "r": ROT}
FX, FY, FB, FH = 43, 0, 19, 12                          # das Fenster
KLETTERT, ZEIGT, STAUNT, HIN, STUPS, ENDE = 128, 150, 156, 172, 190, 254
WEG = ((0, 30, 11), (18, 30, 11), (28, 8, 11), (40, 8, 11), (52, 34, 12), (62, 34, 12), (74, 12, 5), (86, 12, 5), (96, 28, 3), (106, 28, 12), (116, 28, 12),
       (KLETTERT, 36, 8), (KLETTERT + 14, 40, 7), (ZEIGT, 52, 8))
SPRUENGE = ((40, 50, 14, 24), (84, 94, 20, 18), (112, 122, 22, 26))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 116, 70), (126, 74, 50))
    for b in (bild, leer):
        b.rechteck(FX, FY, FB, FH, HOLZ)
        b.rechteck(FX + 1, FY + 1, FB - 2, FH - 2, NACHT)
        b.rechteck(FX - 1, FY + FH, FB + 2, 1, HOLZ_H)
        b.rechteck(FX + 1, FY + FH - 2, FB - 2, 1, (225, 235, 255))
        for x, y in ((57, 3), (52, 4), (60, 6)):
            b.setze(x, y, (200, 205, 240))
    if f >= ZEIGT - 8:                                  # das Rentier schaut zum Fenster herein
        w = Ausschnitt(bild, FX + 1, FY + 1, FX + FB - 2, FY + FH - 2)
        lacht = f >= STAUNT
        x = NX - 0.5 + 16 * (1 - weich(f, ZEIGT - 8, ZEIGT)) + (1 if lacht and f < HIN and (f // 5) % 2 else 0)
        z = list(REN)
        if lacht and (f // 9) % 2:
            z[4] = z[4].replace("wk", "bb").replace("kw", "bb")
        mal(w, x, 10, z, RENF)


def punkt(b, x, y, f):
    x, y = round(x), round(y)
    for dx, dy in ((-1, 0), (-1, 1), (2, 0), (2, 1), (0, -1), (1, -1), (0, 2), (1, 2)):
        if y + dy < 14:
            b.setze(x + dx, y + dy, SCHEIN)
    b.rechteck(x, y, 2, 2, ROT)


def extra(bild, f, leer):
    x, y = pfad(f, WEG)
    if f < KLETTERT and f % 12 < 6:
        y -= 1 if y > 4 else 0
    if f < ZEIGT:
        punkt(bild, x, y, f)
    else:                                               # der Punkt war der Schein der Nase
        funkeln(bild, f, 53, 8, (255, 140, 120), 4) if f >= STAUNT else None
    # der Kater jagt hinterher
    if f < HIN:
        kx = pfad(f - 9 if f > 9 else 0, tuple((t, min(36, max(9, a - 4)), 0) for t, a, _ in WEG))[0]
        vor = pfad(max(0, f - 13), tuple((t, min(36, max(9, a - 4)), 0) for t, a, _ in WEG))[0]
        links = vor > kx + 0.05 or f < KLETTERT and abs(vor - kx) < 0.05 and x < kx - 2
        laeuft = abs(vor - kx) > 0.05
        hoch = 0
        for t0, t1, _, _ in SPRUENGE:
            if t0 <= f < t1:
                hoch = round(4 * math.sin(math.pi * (f - t0) / (t1 - t0)))
        if f >= KLETTERT:
            kx, laeuft, links = 26 + 2 * weich(f, KLETTERT, KLETTERT + 10), f < KLETTERT + 10, False
        kater(bild, kx, 13 - hoch, f, links=links, geht=laeuft and not hoch, augen="weit" if f >= STAUNT or hoch else "auf", maul="auf" if hoch or STAUNT <= f < HIN else "zu", nickt=0)
        if 60 <= f < 74:
            frage(bild, 30, 0)
        if STAUNT <= f < HIN:
            ausruf(bild, 39, 0)
    else:
        u = weich(f, HIN, HIN + 12)
        if u < 1:
            kater(bild, 28 + 7 * u, 13, f, geht=True)
        else:
            froh = f >= STUPS + 9
            katersitzt(bild, 39, 13 - (huepft(f, 1, 8) if froh and f < STUPS + 30 else 0), f, augen="zu" if froh and (f // 10) % 2 else "weit" if f < STUPS + 9 else "auf", maul="zu")
            if HIN + 14 <= f < STUPS + 9:               # die Pfote tippt auf die Nase
                bild.rechteck(42, 9, 7, 2, (255, 140, 40))
                bild.rechteck(49, 8, 2, 3, (255, 245, 230))
            if froh:                                    # nun leuchtet auch seine Nase
                hn = huepft(f, 1, 8) if f < STUPS + 30 else 0
                bild.rechteck(38, 7 - hn, 3, 2, ROT)
                bild.setze(38, 7 - hn, (255, 190, 180))
                funkeln(bild, f + 4, 39, 7, (255, 140, 120), 5)
                # zwei Lichtpunkte tanzen gemeinsam über die Wand
                for s in (0, 1):
                    w = f * 0.09 + math.pi * s
                    punkt(bild, 15 + 8 * math.cos(w), 6 + 3 * math.sin(w), f)
    if f >= STUPS + 12:
        herzen(bild, f, STUPS + 12, ((29, 3),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
