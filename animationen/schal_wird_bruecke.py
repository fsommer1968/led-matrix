"""Die Maus steht auf der einen Seite vom tiefen Graben und der Bär auf der anderen, und sie winken sich traurig zu. Er wirft ihr das Ende seines langen Schals hinüber, doch der hängt schlaff durch, und sie traut sich nicht. Da bläst die kalte Wolke darüber, der Schal friert steif und gerade, und sie läuft darauf hinüber wie über eine Brücke."""
import math

from szene import szene
from _allerlei import wolke
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHNEE, herzchen
from _stell import mischen
from _wunderkammer import schaubaer

NAME = "schal_wird_bruecke"
TITEL = "Der steif gefrorene Schal"
MODELL = "Opus 5.6"

HIMMEL, EIS, TIEF = (14, 22, 84), (96, 140, 220), (8, 12, 48)
L, R = 17, 46                                           # letzte Spalte links, erste Spalte rechts
WIRFT, FAENGT, PROBIERT, ZURUECK, WOLKE, BLAEST, STEIF, GEHT, DA, FROH, ENDE = 34, 50, 70, 88, 100, 120, 152, 170, 214, 218, 262
ROT, GELB, FROST = (240, 50, 74), (255, 214, 60), (206, 240, 255)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(L + 1, 10, R - L - 1, 6, TIEF)
        for x0, x1 in ((0, L), (R, 63)):
            b.rechteck(x0, 9, x1 - x0 + 1, 1, SCHNEE)
            b.rechteck(x0, 10, x1 - x0 + 1, 6, EIS)
        for x, y in ((8, 12), (13, 14), (3, 14), (50, 12), (57, 14), (61, 11)):
            b.rechteck(x, y, 2, 1, (150, 190, 246))


def extra(bild, f, leer):
    froh = f >= FROH
    # der Schal
    starr = min(1, max(0, (f - BLAEST - 6) / (STEIF - BLAEST - 6)))
    mx = wegpunkt(f, ((FAENGT, 11), (PROBIERT - 6, 11), (PROBIERT + 6, 20), (ZURUECK - 6, 20), (ZURUECK + 2, 10), (GEHT, 10), (DA, 48)))
    if f >= WIRFT:
        p = min(1, (f - WIRFT) / (FAENGT - WIRFT))
        xe = R + 1 - (R - L + 1) * p                    # so weit ist das Ende schon geflogen
        sack = (5.0 if p >= 1 else 5 * p) * (1 - starr)
        if PROBIERT <= f < ZURUECK:
            sack += 0.6 * math.sin(f * 0.9)
        for x in range(round(xe), R + 1):
            q = (x - xe) / max(1, R + 1 - xe)
            y = 9 + sack * 4 * q * (1 - q)
            if p < 1:                                   # im Flug schwingt es nach oben
                y -= 9 * math.sin(math.pi * p) * (1 - q)
            c = ROT if ((x - R) // 4) % 2 else GELB
            if starr > 0:
                c = mischen(c, FROST, round(starr * 4) / 4 * 0.6)
            bild.rechteck(x, round(y), 1, 2, c)
            if starr >= 1 and (x + 1) % 5 == 0:
                bild.setze(x, 9, (255, 255, 255))
    # die Wolke kommt und bläst
    if f >= WOLKE:
        wx = wegpunkt(f, ((WOLKE, -10), (BLAEST - 4, 32), (STEIF + 6, 32), (STEIF + 34, 76)))
        blaest = BLAEST <= f < STEIF
        if wx < 72:
            wolke(bild, wx, 3, f, laune="froh")
            if blaest:                                  # spitzer Mund und rote Backen
                bild.rechteck(round(wx) - 2, 4, 5, 2, (236, 242, 255))
                bild.rechteck(round(wx) - 1, 5, 2, 2, (70, 80, 160))
                for s in (-4, 3):
                    bild.rechteck(round(wx) + s, 4, 2, 1, (255, 150, 170))
        if blaest:                                      # eisiger Atem fächert sich nach unten auf
            for k, w in enumerate((-1.05, -0.55, 0.0, 0.55, 1.05)):
                for q in range(2):
                    d = (f * 0.55 + k * 2.3 + q * 5) % 10
                    for lang in (0, 1):
                        y = 7 + (d + lang) * math.cos(w) * 0.75
                        if y < 13:
                            bild.setze(31.5 + (d + lang) * math.sin(w) * 1.6, y, FROST)
    # Maus und Bär
    hop = 0
    if froh:
        hop = huepft(f, 2, 9)
    elif 10 < f < WIRFT - 6:
        hop = huepft(f, 2, 9)
    elif GEHT <= f < DA:
        hop = (f // 4) % 2
    tiefer = 0
    if PROBIERT <= f < ZURUECK and mx > L + 1:          # der Schal gibt nach
        tiefer = 1 + ((f // 3) % 2)
    maus(bild, mx, 8 - hop + tiefer, f, links=ZURUECK - 8 <= f < ZURUECK + 2, schal=(120, 230, 120))
    wirft = WIRFT - 4 <= f < FAENGT
    schaubaer(bild, 55 - (1 if wirft else 0), 8 - (huepft(f + 4, 1, 9) if froh else 0), f, blick=-1, froh=froh, staunt=PROBIERT <= f < ZURUECK)
    if f >= WIRFT and starr < 1:                        # sein Ende hält der Bär fest
        bild.rechteck(R, 9, 3, 2, ROT)
    if PROBIERT + 4 <= f < ZURUECK - 8:
        ausruf(bild, 25, 0)
    if STEIF + 4 <= f < GEHT:
        ausruf(bild, 14, 0)
    if froh:
        herzchen(bild, 38, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
