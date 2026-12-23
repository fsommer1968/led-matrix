"""Das Rentier wartet brav im Flur, da kommen die Gäste herein, und der Bär wirft ihm seinen Hut ans Geweih, der Hase seine Mütze und die Maus ihren Schal auf den Rücken, denn sie halten es für den Kleiderständer. Das Rentier schaut an sich hinauf und spaziert mit allem davon."""

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _pfad import pfad
from _raffen import gerafft
from _sammelsurium import baerchen, hut
from _spielkiste import haeschen
from _stell import zimmer
from _tiere import rentier

NAME = "garderobenhirsch"
TITEL = "Das Rentier als Kleiderständer"
MODELL = "Opus 5.6"

WAND = (40, 96, 150)
RX = 20
# wer: Platz, Ankunft; danach fliegt sein Kleidungsstück
GAST = ((39, 14, 44), (48, 60, 88), (57, 104, 130))
FLUG, MERKT, GEHT, ENDE = 16, 158, 176, 254
# der Schal steigt erst hoch, fliegt über alle Köpfe und legt sich dann auf den Rücken
WURF = ((0, 57, 8), (0.2, 53, 1), (0.7, 30, 1), (1, RX + 1, 8))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def zylinder(b, x, y):
    mal(b, x + 0.5, y, [".hhh.", ".hhh.", ".ooo.", "hhhhh"], {"h": (150, 90, 235), "o": (255, 214, 70)})


def schal(b, x, y, weit=4):
    """Rot-weißer Schal, der über etwas hängt: zwei Enden, 3 breit."""
    for k in range(weit):
        c = (250, 60, 90) if k % 2 == 0 else (255, 255, 255)
        b.rechteck(x, y + k, 3, 1, c)


def extra(bild, f, leer):
    weg = 27 * weich(f, GEHT, ENDE - 4)
    rx = RX - weg
    geht = GEHT <= f
    wackel = (f // 4) % 2 if geht else 0
    y = 13 - (1 if wackel else 0)
    # Rentier: steht stocksteif, bis es merkt, was los ist
    if MERKT <= f < MERKT + 8:
        zu_ = (f // 3) % 2 == 0
    else:
        zu_ = False
    rentier(bild, rx, y, f, links=True, geht=geht, zu_=zu_)
    # was schon am Geweih hängt
    hut_da, muetze_da, schal_da = (f >= a + 2 + FLUG for _, _, a in GAST)
    if hut_da:
        zylinder(bild, rx - 6, y - 10)
    if muetze_da:
        hut(bild, rx + 2, y - 10, "pudel")
    if schal_da:
        schal(bild, round(rx) + 1, y - 5, 5)
    # die Gäste kommen von rechts herein und werfen
    for k, (x, t, a) in enumerate(GAST):
        if f < t:
            continue
        gx = 70 + (x - 70) * weich(f, t, a - 6)
        laeuft = f < a - 6
        wirft = a <= f < a + 6
        staunt = f >= GEHT + 4
        hoch = 1 if wirft else (f // 4) % 2 if laeuft else huepft(f, 1, 9) if staunt else 0
        yy = 13 - hoch
        if k == 0:
            baerchen(bild, gx, yy, f, geht=laeuft, staunt=staunt)
            if f < a:
                zylinder(bild, gx, yy - 6)
        elif k == 1:
            haeschen(bild, gx, yy, f)
            if f < a:
                hut(bild, gx, yy - 6, "pudel")
        else:
            maus(bild, gx, yy, f, links=True)
            if f < a:                                   # der Schal liegt ihr über dem Rücken
                schal(bild, round(gx) + 1, yy - 4, 4)
        if a <= f < a + FLUG + 2:
            p = min(1, (f - a) / FLUG)
            if k == 0:
                hx, hy = bogen(p, gx, 6, RX - 6, 3, 1)
                zylinder(bild, hx, hy)
            elif k == 1:
                hx, hy = bogen(p, gx, 6, RX + 2, 3, 1)
                hut(bild, hx, hy, "pudel")
            else:
                hx, hy = pfad(p, WURF)
                schal(bild, round(hx), round(hy), 4)
    if MERKT + 4 <= f < GEHT - 2:
        frage(bild, 8, 4)
    if f >= GEHT + 6:
        ausruf(bild, 33, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
