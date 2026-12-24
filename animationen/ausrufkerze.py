"""Mitten in der Nacht raschelt es im Dunkeln, und die Maus erschrickt so sehr, dass über ihr ein großes Ausrufezeichen steht. Es fällt herunter, sie stellt es auf den Kopf, da leuchtet der Punkt, und es ist eine Kerze. Nun ist es hell, und geraschelt hat nur der kleine Bär, der heimlich ihr Geschenk einpackt."""
import math

from szene import szene
from _figurinen import bogen, zittern
from _gestalten import huepft, maus
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _spielkiste import baeumchen
from _stell import mischen
from _stoeberkiste import flaemmchen
from _wunderkammer import schaubaer

NAME = "ausrufkerze"
TITEL = "Aus dem Schreck wird ein Licht"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, NACHT = (92, 52, 104), (206, 128, 76), (134, 80, 60), (8, 8, 40)
GELB = (255, 214, 60)
RUF = ["yyy", "yyy", "yyy", "yyy", ".y.", "...", "yyy", "yyy"]
MX, KX = 17, 25                                         # Maus und Kerze
SCHRECK, FAELLT, LIEGT, DREHT, STEHT, LICHT, HELL, FREUT, GIBT, ENDE = 46, 66, 80, 94, 114, 120, 146, 166, 180, 262


def dunkelheit(f, x, y):
    """Wie dunkel ist es an der Stelle (0 = hell)? Der Schein der Kerze wächst als Kreis."""
    if f < LICHT:
        return 0.82
    r = 4 + 62 * (min(1, (f - LICHT) / (HELL - LICHT))) ** 1.5
    d = math.hypot(x - KX, (y - 6) * 1.3)
    return 0 if d <= r else 0.4 if d <= r + 5 else 0.82


def hinten(bild, f, leer):
    for b, hell in ((leer, False), (bild, True)):
        for y in range(16):
            c = WAND if y < 14 else BODEN if y == 14 else BODEN_D
            for x in range(64):
                b.px[y][x] = c if hell else mischen(c, NACHT, 0.82)


def paeckchen(b, x, y):
    """Grünes Päckchen mit Band und Schleife, 7 breit und 7 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x - 3, y - 4, 7, 5, (40, 190, 110))
    b.rechteck(x, y - 4, 1, 5, GELB)
    for dx, dy in ((-2, -6), (-1, -5), (0, -5), (1, -5), (2, -6)):
        b.setze(x + dx, y + dy, GELB)


def extra(bild, f, leer):
    raschelt = 22 <= f < 44 or 100 <= f < 112
    w = (f // 3) % 2 if raschelt else 0
    baeumchen(bild, 59, 13, f, licht=f >= HELL)
    bx = 50
    ertappt = HELL - 12 <= f < FREUT
    froh = f >= FREUT
    schaubaer(bild, bx + w, 13 - (huepft(f, 1, 9) if f >= GIBT + 18 else 0), f, blick=-1 if f >= HELL - 12 else 0, staunt=ertappt, froh=froh and f >= GIBT + 18)
    px = wegpunkt(f, ((GIBT, 41), (GIBT + 18, 37)))
    paeckchen(bild, px + (1 - w if raschelt else 0), 13)
    # alles, wohin der Schein nicht reicht, liegt im Dunkeln
    if f < HELL:
        for y in range(16):
            for x in range(64):
                p = dunkelheit(f, x, y)
                if p:
                    bild.px[y][x] = mischen(bild.px[y][x], NACHT, p)
    else:                                               # ein warmer Hof um die Flamme
        for y in range(13):
            for x in range(KX - 7, KX + 8):
                if bild.px[y][x] == WAND and math.hypot(x - KX, y - 4) < 6.4:
                    bild.px[y][x] = (150, 92, 100)
    if raschelt:                                        # kleine Striche, wo es raschelt
        for k, (dx, dy) in enumerate(((-4, 3), (0, 1), (4, 3))):
            if (f // 4 + k) % 2:
                bild.linie(45 + dx, dy + 1, 45 + dx + (dx > 0) - (dx < 0), dy - 1, (150, 160, 230))
    # die Maus schleicht herein und erschrickt
    x = wegpunkt(f, ((0, -5), (24, MX), (GIBT + 20, MX), (GIBT + 21, MX)))
    schreck = SCHRECK <= f < SCHRECK + 8
    schiebt = DREHT <= f < STEHT
    hop = 1 if schreck and f < SCHRECK + 5 else huepft(f, 2, 9) if f >= GIBT + 22 else 0
    maus(bild, x + (zittern(f) if SCHRECK + 8 <= f < FAELLT else 0) + (1 if schiebt else 0), 13 - hop, f, schal=(255, 90, 120))
    # das Ausrufezeichen
    if SCHRECK <= f < LICHT + 400:
        if f < FAELLT:
            bild.figur(MX - 1, 0, RUF, {"y": GELB})
        elif f < LIEGT:
            q = (f - FAELLT) / (LIEGT - FAELLT)
            ex, ey = bogen(q, MX, 3.5, KX, 9.5, 0.6)
            dreh(bild, round(ex), round(ey) + 0.5, RUF, {"y": GELB}, 0)
        elif f < STEHT:
            u = f - LIEGT
            hopp = 1 if u < 4 else 0
            q = min(1, max(0, (f - DREHT) / (STEHT - DREHT - 4)))
            dreh(bild, KX, 9.5 - hopp, RUF, {"y": GELB}, math.pi * q)
        else:                                           # auf dem Kopf ist es eine Kerze
            bild.rechteck(KX - 1, 9, 3, 5, (255, 236, 190) if f >= LICHT else GELB)
            bild.setze(KX, 8, (150, 110, 120) if f >= LICHT else GELB)
            if f < LICHT:
                bild.rechteck(KX - 1, 6, 3, 2, GELB)
            else:
                flaemmchen(bild, KX, 7, f)
    if froh and f >= GIBT + 22:
        herzchen(bild, 42, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
