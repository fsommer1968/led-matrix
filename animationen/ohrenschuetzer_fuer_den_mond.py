"""Eine Rakete nach der anderen kracht direkt neben dem Mond, und bei jedem Knall zuckt er zusammen und kneift die Augen zu. Da läuft die Maus los und holt ihm dicke rosa Ohrenschützer, wirft sie hinauf, und sie passen genau. Nun ist es schön leise, und er lächelt und wiegt sich zum bunten Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe
from _form import oval
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import BUNT
from _setzkasten import aufstieg, feuerblume
from _stell import zu
from _wunderkammer import schaubaer

NAME = "ohrenschuetzer_fuer_den_mond"
TITEL = "Dem Mond ist es zu laut"
MODELL = "Opus 5.6"

MOND, FLECK, STRICH, ROSA, ROSA_H, BUEGEL = (255, 236, 164), (230, 200, 124), (96, 50, 70), (255, 80, 130), (255, 180, 206), (120, 170, 255)
KNALLE = ((14, 16, 4, 0), (38, 48, 4, 1), (62, 16, 4, 2), (84, 48, 4, 3))
IDEE, HOLT, WIRFT, SITZT, WIEDER, ENDE = 98, 108, 146, 164, 174, 280
SPAETER = ((172, 16, 4, 4), (186, 48, 4, 0), (204, 16, 4, 1), (218, 48, 4, 2), (236, 16, 4, 3), (246, 48, 4, 5))


def hinten(bild, f, leer):
    winternacht(bild, leer, ())
    for b in (bild, leer):                              # ferne Hügel, dahinter steigen die Raketen auf
        oval(b, 16, 15, 11, 3.4, (34, 48, 130))
        oval(b, 48, 15, 11, 3.4, (34, 48, 130))
        b.rechteck(0, 14, 64, 1, (238, 242, 255))
        b.rechteck(0, 15, 64, 1, (150, 168, 226))


def ohrenschuetzer(b, x, y):
    """Zwei dicke rosa Polster mit blauem Bügel, 19 breit und 10 hoch; y = Zeile der Polster."""
    x, y = round(x), round(y)
    for dy, orte in ((-7, range(-3, 4)), (-6, (-5, -4, -3, 3, 4, 5)), (-5, (-6, -5, 5, 6)), (-4, (-7, -6, 6, 7)), (-3, (-7, 7))):
        for dx in orte:
            b.setze(x + dx, y + dy, BUEGEL)
    for s in (-1, 1):
        scheibe(b, x + 7 * s, y, 2.5, ROSA)
        b.rechteck(x + 7 * s - 1, y - 1, 2, 1, ROSA_H)


def extra(bild, f, leer):
    schutz = f >= SITZT
    # Feuerwerk links und rechts vom Mond
    schreck = 0
    for t, x, y, k in KNALLE + SPAETER:
        aufstieg(bild, f - t, x, y, y0=12, steigt=10)
        feuerblume(bild, f - t - 10, x, y, BUNT[k], 4, 26)
        if 0 <= f - t - 10 < 12 and not schutz:
            schreck = 12 - (f - t - 10)
    zittert = (1 if (f // 2) % 2 else -1) if schreck else 0
    wiegt = round(1.2 * math.sin((f - WIEDER) * 0.16)) if f >= WIEDER else 0
    mx, my = 32 + zittert + wiegt, 7
    scheibe(bild, mx, my, 5.2, MOND)
    for dx, dy in ((3, -3), (-3, 3), (2, 4)):
        bild.setze(mx + dx, my + dy, FLECK)
    # sein Gesicht
    for s in (-1, 1):
        if schreck:                                     # fest zugekniffen: > <
            bild.setze(mx + 3 * s, my - 2, STRICH)
            bild.setze(mx + 2 * s, my - 1, STRICH)
            bild.setze(mx + 3 * s, my, STRICH)
        elif schutz and f >= WIEDER:                    # genießt mit geschlossenen Augen
            bild.setze(mx + 2 * s, my - 2, STRICH)
            bild.setze(mx + 2 * s - 1, my - 1, STRICH)
            bild.setze(mx + 2 * s + 1, my - 1, STRICH)
        elif zu(f, 50, 30):
            bild.rechteck(mx + 2 * s, my - 1, 1, 1, STRICH)
        else:
            bild.rechteck(mx + 2 * s, my - 2, 1, 2, STRICH)
    if schreck:
        bild.rechteck(mx - 1, my + 2, 3, 2, STRICH)
    elif schutz:
        bild.rechteck(mx - 1, my + 3, 3, 1, (226, 60, 90))
        bild.setze(mx - 2, my + 2, (226, 60, 90))
        bild.setze(mx + 2, my + 2, (226, 60, 90))
    else:
        bild.rechteck(mx - 1, my + 2, 3, 1, STRICH)
    # Maus und Bär
    froh = f >= WIEDER
    if f < HOLT:
        mausx, links = 5, False
    elif f < HOLT + 12:                                 # sie läuft schnell nach Hause
        mausx, links = 5 - 1.2 * (f - HOLT), True
    else:
        mausx, links = wegpunkt(f, ((HOLT + 14, -12), (WIRFT - 6, 13), (SITZT - 6, 13), (WIEDER - 2, 5))), SITZT - 6 <= f < WIEDER - 2
    rennt = HOLT <= f < WIRFT - 6
    maus(bild, mausx, 13 - (huepft(f, 2, 9) if froh or IDEE <= f < HOLT else (f // 3) % 2 if rennt else 0), f, links=links, schal=(90, 210, 255))
    if IDEE <= f < HOLT:
        ausruf(bild, 8, 3)
    schaubaer(bild, 58, 13 - (huepft(f + 5, 2, 9) if froh or WIRFT <= f < SITZT else 0), f, blick=-1, froh=froh)
    # die Ohrenschützer: über dem Kopf getragen, hochgeworfen, aufgesetzt
    if f >= SITZT:
        ohrenschuetzer(bild, mx, my)
    elif f >= WIRFT:
        p = (f - WIRFT) / (SITZT - WIRFT)
        ohrenschuetzer(bild, 13 + (mx - 13) * min(1, p * 1.5), 7 - 4 * 9 * p * (1 - p))
    elif f >= HOLT + 14:
        ohrenschuetzer(bild, mausx, 7)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
