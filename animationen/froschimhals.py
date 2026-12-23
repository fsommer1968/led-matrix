"""Der Bär steht auf der Silvesterbühne und will singen, doch heraus kommt nur ein Quak, er macht das Maul weit auf, und darin sitzt ein grüner Frosch, denn er hat einen Frosch im Hals. Die Maus lässt eine Fliege vor seiner Nase tanzen, der Frosch schnappt danach und springt heraus, und nun singt der Bär so schön, dass bunte Noten fliegen, und der Frosch quakt die zweite Stimme."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal, oval
from _fundus import faden
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _schelme import buehne
from _stell import zu
from _strahlen import strahlen
from _truhe import Ausschnitt

NAME = "froschimhals"
TITEL = "Der Frosch im Hals"
MODELL = "Opus 5.6"

WAND = (38, 56, 150)
FELL, FELL_D, HELL, NASE, RACHEN = (196, 118, 56), (150, 84, 40), (246, 208, 156), (40, 22, 40), (150, 24, 60)
GRUEN, GRUEN_H, ZUNGE = (80, 220, 90), (200, 250, 130), (255, 90, 130)
FROSCH = [".gg...gg.", "gwkg.gwkg", "ggggggggg", "grrrrrrrg", ".ggggggg.", ".gheeehg.", "ggheeehgg", "gg.ggg.gg"]
FF = {"g": GRUEN, "w": (255, 255, 255), "k": (16, 24, 40), "r": (40, 140, 70), "h": GRUEN, "e": GRUEN_H, "z": (200, 40, 90)}
NOTEN = ((255, 120, 170), (255, 225, 90), (130, 230, 255), (170, 255, 130))
HOLT, QUAK1, RAEUSPERT, QUAK2, ZU2, WEIT, FLIEGE, SCHNAPPT, SPRINGT, SITZT, SINGT, ENDE = 6, 20, 38, 56, 72, 82, 104, 136, 144, 158, 168, 254
CX, FX = 17, 38                                         # Bärenkopf, Platz des Frosches


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def baer(b, f, maul, augen="auf", dy=0, innen=None):
    """Großer Bärenkopf; maul = 0 (zu) bis 1 (weit offen)."""
    b = Ausschnitt(b, 0, 0, 63, 12)                     # hinter dem Bühnenrand
    y = 7 + dy
    for s in (-8, 8):
        scheibe(b, CX + s, y - 5, 2.5, FELL)
        scheibe(b, CX + s, y - 5, 1.2, FELL_D)
    oval(b, CX, y, 10, 6, FELL)
    b.rechteck(CX - 7, y + 5, 15, 1, FELL)
    oval(b, CX, y + 2, 6, 3.4 + 0.8 * maul, HELL)
    for s in (-5, 4):                                   # Augen
        if augen == "zu" or zu(f, 54, 14):
            b.rechteck(CX + s, y - 2, 2, 1, NASE)
        elif augen == "schielt":
            b.rechteck(CX + s, y - 3, 2, 2, (255, 255, 255))
            b.setze(CX + s + (1 if s < 0 else 0), y - 2, NASE)
        else:
            b.rechteck(CX + s, y - 3, 2, 2, NASE)
            b.setze(CX + s, y - 3, (255, 255, 255))
    b.rechteck(CX - 1, y - 1, 3, 2, NASE)
    if maul < 0.15:
        b.rechteck(CX - 2, y + 3, 5, 1, NASE)
        b.setze(CX - 3, y + 2, NASE)
        b.setze(CX + 3, y + 2, NASE)
    else:
        oval(b, CX, y + 2.7, 2.4 + 2.4 * maul, 0.6 + 1.5 * maul, RACHEN)
        if innen:
            innen(y + 2)


def quak(b, f, t, x, y):
    """Grüne Quak-Zacken statt schöner Noten."""
    u = f - t
    if 0 <= u < 14:
        for k in range(3):
            bx = x + 3 * k + u // 3
            b.linie(bx, y - 1 - k, bx + 2, y, GRUEN_H)
            b.linie(bx + 2, y, bx, y + 1 + k, GRUEN_H)


def fliege(b, x, y, f):
    b.rechteck(round(x), round(y), 2, 2, (20, 16, 44))
    for s in (-1, 2):
        b.setze(x + s, y - (1 if (f // 2) % 2 else 0), (235, 245, 255))


def extra(bild, f, leer):
    frei = f >= SPRINGT
    # wie weit das Maul offen ist
    if f < QUAK1:
        maul, augen = 0.3 * weich(f, HOLT, QUAK1 - 2), "zu"
    elif f < RAEUSPERT:
        maul, augen = (0.6 if f < QUAK1 + 12 else 0), "schielt"
    elif f < QUAK2:
        maul, augen = 0, "zu"
    elif f < ZU2:
        maul, augen = (0.7 if f < QUAK2 + 12 else 0), "schielt"
    elif f < SPRINGT:
        maul, augen = weich(f, WEIT, WEIT + 8), "schielt" if f > WEIT + 8 else "auf"
    elif f < SINGT:
        maul, augen = 1 - weich(f, SPRINGT + 6, SPRINGT + 12), "auf"
    else:
        maul, augen = (0.75 if (f // 9) % 3 else 0.3), "zu" if (f // 27) % 3 else "auf"
    fx, fy = 0, 0
    if FLIEGE <= f < SCHNAPPT + 6:                      # die Fliege an der Angel der Maus
        p = weich(f, FLIEGE, FLIEGE + 14)
        fx = 46 - 14 * p + 2 * math.sin(f * 0.35)
        fy = 5 + 1.6 * math.sin(f * 0.5)

    def drin(y):
        """Der Frosch schaut aus dem Hals."""
        if frei or f < WEIT + 6:
            return
        h = round(2 * weich(f, WEIT + 8, WEIT + 18))
        for s in (-3, 1):
            bild.rechteck(CX + s, y + 1 - h, 3, 2 + h, GRUEN)
            if f % 40 not in (3, 4, 5):
                bild.rechteck(CX + s, y + 1 - h, 2 if s < 0 else 2, 2, (255, 255, 255))
                bild.setze(CX + s + (1 if FLIEGE <= f or (f // 12) % 2 else 0), y + 2 - h, (16, 24, 40))
        bild.rechteck(CX - 3, y + 2, 7, 1, GRUEN)
    ruettelt = (f // 2) % 2 if RAEUSPERT <= f < QUAK2 - 4 else 0
    baer(bild, f, maul, augen, dy=ruettelt - (1 if f >= SINGT and (f // 9) % 3 == 1 else 0), innen=drin)
    if RAEUSPERT <= f < QUAK2 - 4 and (f // 4) % 2:     # chrm, chrm
        bild.rechteck(CX + 11, 11, 2, 1, (220, 230, 255))
        bild.rechteck(CX + 12, 9, 2, 1, (220, 230, 255))
    quak(bild, f, QUAK1, CX + 12, 10)
    quak(bild, f, QUAK2, CX + 12, 10)
    # die Fliege und die Zunge
    if FLIEGE <= f < SCHNAPPT:
        fliege(bild, fx, fy, f)
        faden(bild, 48, 4, fx + 1, fy, (150, 170, 240))
    if SCHNAPPT <= f < SPRINGT:
        u = (f - SCHNAPPT) / (SPRINGT - SCHNAPPT)
        n = 1 - abs(2 * u - 1)
        zx, zy = CX + 2 + 14 * min(1, 1.6 * n), 10 - 4 * min(1, 1.6 * n)
        faden(bild, CX + 2, 10, zx, zy, ZUNGE)
        bild.rechteck(round(zx), round(zy) - 1, 2, 2, ZUNGE)
        if u < 0.7:
            fliege(bild, zx, zy - 1, f)
    # der Frosch springt heraus und singt mit
    if SPRINGT <= f < SITZT:
        x, y = bogen((f - SPRINGT) / (SITZT - SPRINGT), CX + 5, 12, FX, 12, 2)
        mal(bild, x + 0.5, y, FROSCH, FF)
    elif f >= SITZT:
        z = list(FROSCH)
        if zu(f, 48, 9) or f >= SINGT and (f // 12) % 3 == 0:
            z[1] = "gggg.gggg"
        if f >= SINGT and (f // 9) % 3 == 0:            # er quakt immer, wenn der Bär Luft holt
            z[3], z[4] = "gzzzzzzzg", ".gzzzzzg."
        if SITZT + 2 <= f < SINGT:                      # er kaut
            z[3] = "grrrrrrrg" if (f // 3) % 2 else "ggrrrrrgg"
        mal(bild, FX + 0.5, 12, z, FF)
    # Noten und Feuerwerk
    if f >= SINGT:
        for k in range(3):
            u = (f - SINGT + 12 * k) % 36
            if u <= f - SINGT and u < 24:               # sie ziehen über den Frosch hinweg
                note(bild, CX + 11 + u * 0.7, (u // 6) % 2, NOTEN[((f - SINGT + 12 * k) // 36 + k) % 4])
        for t, x, c in ((SINGT + 14, 53, (255, 100, 150)), (SINGT + 40, 53, (120, 220, 255)), (SINGT + 62, 52, (255, 220, 80))):
            strahlen(bild, f, t, x, 3, ((255, 250, 210), c), 3, WAND, 24)
    # die Maus
    mx = 53
    schreck = QUAK1 <= f < QUAK1 + 14 or QUAK2 <= f < QUAK2 + 12 or WEIT + 10 <= f < WEIT + 22
    maus(bild, mx, 12 - (1 if schreck and (f // 3) % 2 else 0), f, links=True)
    if schreck:
        ausruf(bild, 45, 3)
    if FLIEGE - 4 <= f < SPRINGT:                       # die Angelrute
        bild.linie(mx - 2, 9, 48, 4, (255, 210, 120))
    elif f < FLIEGE - 4 and not schreck or f >= SINGT:  # der Taktstock
        h = (f // 9) % 2 if f >= SINGT else 0
        bild.linie(mx - 3, 10, mx - 6, 8 - 2 * h, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
