"""Beim Neujahrskonzert trommelt der Bär und trompetet der Pinguin, und die Maus hält ihre zwei goldenen Becken und wartet und wartet, bis ihr die Augen zufallen. Da wird es still, und alle schauen sie an. Sie schreckt hoch und schlägt die Becken ein einziges Mal zusammen, und daraus platzt das größte Feuerwerk von allen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import oval
from _gestalten import huepft
from _manege import note
from _naehkaestchen import grosses_z
from _raffen import gerafft
from _setzkasten import feuerblume, nacht, pingu
from _stoeberkiste import mausgross
from _wunderkammer import schaubaer

NAME = "beckenschlag"
TITEL = "Ein einziger Schlag"
MODELL = "Opus 5.6"

GOLD, GOLD_H, GOLD_D = (255, 196, 40), (255, 240, 150), (206, 130, 30)
BX, MX, PX = 10, 32, 56
MUEDE, SCHLAEFT, STILL, WACH, HOLT, SCHLAG, ENDE = 44, 72, 118, 148, 158, 170, 256
NOTEN = ((18, (255, 226, 90)), (23, (120, 230, 255)), (41, (255, 150, 220)), (46, (140, 240, 140)))


def hinten(bild, f, leer):
    nacht(bild, leer, ((3, 1), (61, 2)))


def becken(b, x, y, breit=2.4):
    """Ein Becken: rund und golden mit einem Buckel in der Mitte; breit = 1 zeigt es beim Schlag von der Kante."""
    if breit < 1.5:
        oval(b, x, y, 1, 3, GOLD)
        b.rechteck(round(x), round(y) - 2, 1, 5, GOLD_H)
        return
    oval(b, x, y, breit, 2.4, GOLD)
    b.setze(round(x) - 1, round(y) - 1, GOLD_H)
    b.setze(round(x), round(y) - 1, GOLD_H)
    b.setze(round(x), round(y), GOLD_D)


def extra(bild, f, leer):
    spielt = f < STILL
    froh = f >= SCHLAG + 14
    # der Bär an der Trommel
    schlag = spielt and f > 10 and (f // 5) % 2
    schaubaer(bild, BX - 1, 10 - (huepft(f, 1, 9) if froh else 0), f, blick=1, froh=froh, staunt=SCHLAG <= f < SCHLAG + 14)
    bild.rechteck(BX - 5, 9, 10, 1, (255, 246, 230))
    bild.rechteck(BX - 5, 10, 10, 3, (230, 44, 66))
    bild.rechteck(BX - 5, 13, 10, 1, (255, 200, 60))
    for k in range(3):
        bild.rechteck(BX - 4 + 3 * k + (k > 0), 10, 1, 3, (255, 200, 60))
    for s in (-1, 1):                                   # die Schlägel
        tief = schlag if s < 0 else (spielt and f > 10 and not (f // 5) % 2)
        x = BX - 6 if s < 0 else BX + 4
        bild.rechteck(x, 6 if tief else 4, 1, 3, (214, 150, 90))
        bild.rechteck(x, 8 if tief else 6, 1, 1, (255, 246, 230))
    # der Pinguin mit der Trompete
    hoch = 1 if spielt and (f // 10) % 2 else 0
    pingu(bild, PX, 13 - (huepft(f + 4, 1, 9) if froh else 0), f, links=True, froh=froh, schal=(255, 90, 110))
    if spielt:
        bild.rechteck(PX - 9, 8 - hoch, 6, 1, GOLD)
        bild.rechteck(PX - 10, 7 - hoch, 1, 3, GOLD_H)
        bild.rechteck(PX - 11, 6 - hoch, 1, 5, GOLD)
    else:                                               # sie lehnt an seiner Seite im Schnee
        bild.rechteck(PX - 7, 8, 1, 5, GOLD)
        bild.rechteck(PX - 9, 13, 5, 1, GOLD_H)
        bild.rechteck(PX - 8, 12, 3, 1, GOLD)
    if spielt and f > 10:                               # Noten steigen auf
        for k, (x, c) in enumerate(NOTEN):
            u = (f + 9 * k) % 36
            if u < 26:
                note(bild, x + round(math.sin(u * 0.25)), 7 - u // 4, c)
    # die Maus mit den Becken
    zu_ = SCHLAEFT <= f < WACH or MUEDE <= f < SCHLAEFT and (f // 7) % 2 == 0
    p = 0
    if HOLT <= f < SCHLAG:
        p = -weich(f, HOLT, SCHLAG - 5) if f < SCHLAG - 5 else -1 + 2 * (f - SCHLAG + 5) / 5
    elif SCHLAG <= f:
        p = 1 if f < SCHLAG + 6 else 1 - 0.9 * weich(f, SCHLAG + 6, SCHLAG + 20)
    hop = 2 if WACH <= f < WACH + 6 else 0
    mausgross(bild, MX, 13 - hop, f, mund="o" if WACH <= f < HOLT or SCHLAG <= f < SCHLAG + 14 else "zu", zu_=zu_ or HOLT + 4 <= f < SCHLAG or froh and (f // 10) % 2 == 0)
    weit = 7 - 5.5 * max(0, p) + 2 * max(0, -p)
    tief = 10 + (1 if SCHLAEFT <= f < WACH else 0) - 1 * max(0, p) - hop
    for s in (-1, 1):
        becken(bild, MX + s * round(weit), tief, 1 if p > 0.3 else 2.4)
    if SCHLAEFT + 4 <= f < STILL + 10:
        u = (f - SCHLAEFT) % 32
        if u < 26:
            grosses_z(bild, 33 + u // 9, 3 - u // 13, (190, 200, 255), 1)
    if STILL + 8 <= f < WACH:                           # alle schauen sie an
        ausruf(bild, BX + 9, 3)
        ausruf(bild, PX - 11, 3)
    # der Schlag: ein Ring aus Licht und dann das größte Feuerwerk
    u = f - SCHLAG
    if 0 <= u < 12:
        r = 3 + 3 * u
        for k in range(40):
            w = 2 * math.pi * k / 40
            x, y = MX + r * math.cos(w), 8 + r * math.sin(w) * 0.6
            if 0 <= y < 13 and bild.hole(x, y) == (14, 22, 84):
                bild.setze(x, y, (255, 240, 170))
    if u >= 6:
        for t, x, y, c, r in ((6, 32, 1, (255, 214, 60), 4), (10, 21, 4, (255, 80, 130), 4), (13, 43, 4, (100, 220, 255), 4), (30, 32, 1, (150, 240, 130), 4), (36, 21, 4, (255, 160, 60), 4), (40, 43, 4, (230, 120, 255), 4),
                              (56, 32, 1, (255, 90, 160), 4), (60, 21, 4, (120, 220, 255), 4), (63, 43, 4, (255, 220, 80), 4)):
            feuerblume(bild, u - t, x, y, c, r, 26)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
