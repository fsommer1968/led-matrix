"""Der Bär stemmt ächzend eine riesige Hantel in die Höhe, seine Beine zittern, und der Schweiß tropft. Da setzt sich ein Vögelchen auf die eine Kugel und pickt hinein, peng, sie war nur ein Luftballon, und mit der anderen schwebt gleich darauf die kleine Maus davon, und der Bär bekommt knallrote Backen."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import maus
from _krimskrams import wegpunkt
from _neubau import DUNKEL
from _raffen import gerafft
from _rappelkiste import splitter
from _setzkasten import herzchen
from _stell import zu

NAME = "hantelballon"
TITEL = "Der starke Bär"
MODELL = "Opus 5.6"

WAND, VORHANG, VORHANG_D, BUEHNE, BUEHNE_D = (52, 66, 160), (200, 40, 80), (140, 20, 64), (220, 150, 90), (150, 90, 60)
KUGEL, KUGEL_H, STANGE = (96, 84, 130), (190, 184, 226), (230, 234, 255)
BAER = [".bb....bb.", "bbbbbbbbbb", "bbkbbbbkbb", "bbbbnnbbbb", ".bbnkknbb.", ".bbbnnbbb.", "brrrrrrrrb", ".rrrrrrrr.", ".rrryyrrr.", ".bb....bb.", ".bb....bb."]
BF = {"b": (196, 120, 60), "n": (250, 214, 160), "k": DUNKEL, "r": (60, 130, 240), "y": (255, 214, 60), "d": (120, 66, 40)}
HEBT, OBEN, VOGEL, SITZT, PICKT, PENG, KIPPT, MAUS_, HAENGT, STEIGT, ROT, ENDE = 26, 46, 70, 92, 98, 112, 118, 134, 160, 168, 172, 226
CX = 32


def kugel(b, x, y, knoten=False):
    """Schwarze Kugel mit Glanz, 9 breit und 9 hoch, Mitte (x, y); knoten = man sieht, dass es ein Ballon ist."""
    x, y = round(x), round(y)
    for r, w in enumerate((3, 7, 7, 9, 9, 9, 7, 7, 3)):
        b.rechteck(x - w // 2, y - 4 + r, w, 1, KUGEL)
    b.rechteck(x - 3, y - 2, 1, 2, KUGEL_H)
    b.rechteck(x - 2, y - 3, 2, 1, KUGEL_H)
    if knoten:
        b.rechteck(x - 1, y + 5, 3, 1, KUGEL)


def baer(b, x, y, f, augen="auf", rot=False, arme="hoch", hoehe=5):
    z = list(BAER)
    if augen == "zu" or augen == "auf" and zu(f, 50, 14):
        z[2] = "bddbbbbddb"
    fb = dict(BF)
    mal(b, x, y, z, fb)
    x, y = round(x), round(y)
    for s in (-1, 1):
        if arme == "hoch":
            b.rechteck(x + 5 * s - (s < 0), hoehe, 2, y - 4 - hoehe, BF["b"])
        elif arme == "gesicht":                         # dicke rote Backen, die Tatzen am Mund
            b.rechteck(x + 4 * s - (s < 0) * 2 - (s > 0), y - 7, 2, 2, (255, 60, 70))
            b.rechteck(x + 3 * s - (s < 0) * 2 - (s > 0), y - 5, 3, 2, (228, 150, 84))


def vogel(b, x, y, f, fliegt=False, pickt=False):
    z = [".gg..", "gkgg.", "yggg.", ".gggg", "..g.."] if not (fliegt and (f // 2) % 2) else [".gg.g", "gkggg", "ygggg", ".ggg.", "....."]
    mal(b, x + 0.5, y + (1 if pickt else 0), z, {"g": (120, 230, 110), "k": DUNKEL, "y": (255, 170, 40)})


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, WAND)
        e.rechteck(0, 14, 64, 1, BUEHNE)
        e.rechteck(0, 15, 64, 1, BUEHNE_D)
        for x in (0, 59):
            e.rechteck(x, 0, 5, 14, VORHANG)
            e.rechteck(x + 2, 0, 1, 14, VORHANG_D)
    # Höhe der Stange: am Boden, dann stöhnend nach oben
    hoch = wegpunkt(f, ((HEBT, 9), (HEBT + 8, 7), (HEBT + 12, 8), (OBEN, 4)))
    zittert = (f // 2) % 2 if HEBT <= f < PENG else 0
    if f < PENG:
        augen = "zu" if HEBT <= f and (f // 12) % 2 else "auf"
        y = round(hoch) + (zittert if f < OBEN or (f // 10) % 2 else 0)
        baer(bild, CX + (zittert if f >= OBEN else 0), 13, f, augen=augen, hoehe=min(8, y))
        bild.rechteck(CX - 14, y, 29, 1, STANGE)
        for s in (-1, 1):
            kugel(bild, CX + 18 * s, y)
        if f >= HEBT:                                   # Schweißtropfen
            for k in range(2):
                u = (f + 9 * k) % 18
                if u < 12:
                    bild.rechteck(CX + (-8 if k else 7), 6 + u // 2, 1, 2, (150, 220, 255))
    else:
        u = f - PENG
        splitter(bild, f, PENG, CX + 18, 4, (255, 240, 170), 8, 12)
        for k in range(5):                              # Gummifetzen fallen herunter
            py = 4 + 0.12 * u * u * 0.5 + k % 3
            if py < 13:
                bild.rechteck(round(CX + 13 + 2.6 * k), round(py), 2, 1, KUGEL)
        # die Stange mit der übrigen Kugel: sie zieht nach oben, hängt also als Ballon über der Hand
        rot = f >= ROT
        baer(bild, CX + 9, 13, f, augen="zu" if rot and (f // 14) % 2 else "weit", rot=rot, arme="gesicht" if rot else "")
        if not rot:
            zeichen(bild, f, "ausruf", PENG + 4, 24, CX + 18, 1, (255, 236, 90))
        bx = wegpunkt(f, ((KIPPT, CX - 18), (KIPPT + 10, 25)))
        # die kleine Maus greift nach der Schnur und schwebt mit hinauf
        hebt = round(wegpunkt(f, ((STEIGT, 0), (STEIGT + 16, 3))))
        pendel = round(1.4 * math.sin(f * 0.18)) if f >= STEIGT + 10 else 0
        by = 4 - hebt
        mx = wegpunkt(f, ((MAUS_, -5), (HAENGT, 25)))
        my = 13 - max(0, hebt - 1)
        if my < 13:                                        # ihr Schatten bleibt unten zurück
            bild.rechteck(22 + pendel, 14, 6, 1, BUEHNE_D)
        for y in range(by + 6, (my - 4) if f >= HAENGT else 13):
            bild.setze(bx + pendel, y, (180, 200, 255))
        if f >= MAUS_:
            maus(bild, mx + pendel, my - ((f // 3) % 2 if f < HAENGT else 0), f)
        if f >= HAENGT:                                 # beide Pfoten an der Schnur
            bild.rechteck(bx + pendel, my - 5, 1, 2, (255, 130, 170))
        kugel(bild, bx + pendel, by, knoten=True)
        if f >= STEIGT + 16:
            herzchen(bild, 53, 1 + (f // 10) % 2)
    # das Vögelchen
    if VOGEL <= f:
        if f < SITZT:
            vogel(bild, wegpunkt(f, ((VOGEL, 70), (SITZT, CX + 24))), wegpunkt(f, ((VOGEL, 2), (SITZT, 6))), f, fliegt=True)
        elif f < PENG:
            vogel(bild, CX + 24, 6, f, pickt=f >= PICKT and (f // 3) % 2)
            if f >= PICKT and (f // 3) % 2:
                bild.setze(CX + 21, 4, (255, 240, 170))
        elif f < PENG + 26:
            vogel(bild, CX + 24 + 0.5 * (f - PENG), 6 - 0.2 * (f - PENG), f, fliegt=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)
