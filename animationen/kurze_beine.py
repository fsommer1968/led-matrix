"""Der Kuchen ist weg, und der Fuchs hat noch Sahne am Maul, die Maus zeigt auf den leeren Teller, und er schüttelt den Kopf, da werden seine Beine ein Stück kürzer, sie fragt noch einmal, und er schüttelt wieder den Kopf, bis er auf dem Bauch liegt. Beschämt nickt er und schiebt ihr den Kuchen hin, und sofort wachsen ihm die Beine wieder."""
from szene import szene
from _beiwerk import frage
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _kramladen import kreuz
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "kurze_beine"
TITEL = "Lügen haben kurze Beine"
MODELL = "Opus 5.6"

WAND = (40, 116, 130)
RUMPF = ["ww..............", "wfff............", ".ffffffffffffff.", "..fffffffffff...", "...ffffffffff...", "...ffffffffff..."]
KOPF = ["f...f..", "ff.ff..", "ffffff.", "ffkffff", "fffwwwn", ".wwww.."]
FF = {"f": (255, 120, 30), "w": (255, 252, 245), "k": (24, 14, 30), "n": (24, 14, 30)}
KUCHEN = ["...r.....", "..www....", ".wwwww...", "ppppppp..", "yyyyyyyyy", "ppppppppp"]
KF = {"r": (255, 40, 60), "w": (255, 255, 255), "p": (255, 130, 180), "y": (255, 215, 120)}
FRAGT1, NEIN1, FRAGT2, NEIN2, FRAGT3, NEIN3, NICKT, WIRFT, DA, WAECHST, ENDE = 14, 34, 62, 82, 108, 126, 152, 176, 194, 204, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def extra(bild, f, leer):
    bein = 5 - 2 * weich(f, NEIN1 + 8, NEIN1 + 16) - 2 * weich(f, NEIN2 + 8, NEIN2 + 16) - weich(f, NEIN3 + 6, NEIN3 + 12)
    bein += 5 * weich(f, WAECHST, WAECHST + 14)
    bein = round(bein)
    # der Teller am rechten Rand
    bild.rechteck(49, 13, 13, 1, (235, 240, 255))
    bild.rechteck(51, 14, 9, 1, (170, 180, 220))
    # der Kuchen, erst hinter dem Fuchs
    if f < WIRFT:
        mal(bild, 5, 13, KUCHEN, KF)
    elif f < DA:
        mal(bild, *bogen((f - WIRFT) / (DA - WIRFT), 5, 13, 55.5, 12, 7), KUCHEN, KF)
    else:
        mal(bild, 55.5, 12, KUCHEN, KF)
    # der Fuchs
    fx, unten = 20, 13 - bein
    for x in (15, 17, 23, 25):
        bild.rechteck(x, unten + 1, 2 if x in (15, 23) else 1, bein, (190, 80, 24) if x in (17, 25) else FF["f"])
        if bein:
            bild.setze(x, 13, (120, 50, 40))
    if WIRFT - 6 <= f < WIRFT + 4:                      # der Schwanz schnellt hoch
        z = [".ww.............", ".fff............"] + RUMPF[2:]
    else:
        z = RUMPF
    mal(bild, fx, unten, z, FF)
    schuettelt = any(t <= f < t + 20 for t in (NEIN1, NEIN2, NEIN3))
    nickt = 1 if NICKT <= f < WIRFT and (f // 5) % 2 else 0
    kx = 29 + ((-1, 0, 1, 0)[(f // 3) % 4] if schuettelt else 0)
    k = list(KOPF)
    if zu(f, 50, 6) or nickt or f > WAECHST + 14 and (f // 10) % 2:
        k[3] = "fffffff"
    mal(bild, kx, unten - 1 + nickt, k, FF)
    if f < WAECHST:                                     # Sahne an der Nase
        for dx, dy in ((3, -3), (4, -3), (2, -2)):
            bild.setze(kx + dx, unten - 1 + nickt + dy + 1, (255, 255, 255))
        bild.setze(kx + 3, unten - 4 + nickt + 1, KF["p"])
    if schuettelt:
        kreuz(bild, 38, 2)
    # die Maus fragt
    fragt = any(t <= f < t + 18 for t in (FRAGT1, FRAGT2, FRAGT3))
    if fragt:
        frage(bild, 44, 2, (255, 230, 90))
    zeigt = fragt and (f // 6) % 2
    maus(bild, 44, 13 - (huepft(f, 1, 7) if f > DA else 0), f, links=not (zeigt or f > DA + 4))
    if f >= WAECHST + 8:
        herzen(bild, f, WAECHST + 8, ((43, 4),), farbe=(255, 90, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
