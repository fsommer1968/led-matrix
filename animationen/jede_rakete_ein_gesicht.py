"""Hinter dem Hügel steigt eine Rakete auf, und hoch oben am Himmel platzt sie zu einem Bärenkopf aus lauter Lichtern, und der Bär hüpft. Die nächste wird ein Mausekopf mit runden Ohren, und die Maus hüpft. Zuletzt schaut das winzige Küken hinauf, und seine wird das allergrößte Gesicht am ganzen Himmel."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe
from _form import oval
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import aufstieg
from _wunderkammer import schaubaer
from _zauberkiste import KOEPFE
from _fundgrube import kueken

NAME = "jede_rakete_ein_gesicht"
TITEL = "Für jeden ein Feuerwerk"
MODELL = "Opus 5.6"

FX = 45
R1, R2, R3, STEIGT, ENDE = 18, 76, 134, 14, 246
DAUER = 42


def hinten(bild, f, leer):
    winternacht(bild, leer, ())
    for b in (bild, leer):
        oval(b, FX, 15, 17, 3, (34, 48, 130))
        b.rechteck(0, 14, 64, 1, (238, 242, 255))
        b.rechteck(0, 15, 64, 1, (150, 168, 226))


def lichterkopf(b, art, u, dauer, farben):
    """Kopf aus Lichtern: er wächst aus einem Punkt, funkelt und zerfällt in fallende Funken."""
    z = KOEPFE[art]
    hoch, breit = len(z), max(map(len, z))
    p = min(1, (u + 2) / 8)
    for dy, r in enumerate(z):
        for dx, c in enumerate(r):
            if c == "." or c == "k":
                continue
            ex, ey = dx - (breit - 1) / 2, dy - (hoch - 1) / 2
            x, y = FX + ex * p, 6 + ey * p
            zufall = (dx * 7 + dy * 13) % 11
            if u > dauer - 14:                          # zuletzt fallen die Lichter einzeln herunter
                v = u - dauer + 14 - zufall * 0.7
                if v > 0:
                    if v > 6 or zufall % 3:
                        continue
                    y += v * 0.7
            farbe = farben.get(c, farben["b"])
            if u < 5 or (u // 4 + dx * 5 + dy * 3) % 37 == 0:
                farbe = (255, 255, 240)
            b.setze(x, y, farbe)
    if u < dauer - 14 and p == 1 and art == "maus":
        b.setze(FX, 9, (255, 90, 130))
    if u < dauer - 14 and p == 1 and art == "baer":
        b.rechteck(FX - 1, 8, 3, 1, (60, 24, 40))
        b.setze(FX, 9, (60, 24, 40))


def riesenkueken(b, u, f):
    """Das größte Gesicht: ein runder gelber Kükenkopf, ringsum Strahlen bis an den Rand."""
    r = min(5.6, 1 + u * 0.7)
    for k in range(12):
        w = k * math.pi / 6 + 0.26
        for q in (r + 2, r + 4, r + 6):
            if (int(q) + f // 4) % 3 and 6.5 + q * math.sin(w) < 13:
                b.setze(FX + 1.25 * q * math.cos(w), 6.5 + q * math.sin(w), (255, 170, 50) if k % 2 else (255, 110, 170))
    scheibe(b, FX, 7, r, (255, 255, 220) if u < 4 else (255, 226, 70))
    if r > 5:
        for s in (-1, 1):                               # kleine Flügel und ein Schopf
            b.rechteck(FX + 7 * s - (s < 0), 7, 2, 3, (255, 190, 40))
        b.rechteck(FX - 1, 0, 1, 2, (255, 226, 70))
        b.rechteck(FX + 1, 0, 1, 2, (255, 226, 70))
        zu_ = (f // 10) % 3 == 1
        for s in (-1, 1):
            if zu_:
                b.rechteck(FX + 3 * s - 1, 5, 3, 1, (60, 30, 40))
            else:
                b.rechteck(FX + 3 * s - (s < 0), 4, 2, 3, (60, 30, 40))
                b.setze(FX + 3 * s - (s < 0), 4, (255, 255, 255))
        b.rechteck(FX - 1, 7, 3, 1, (255, 130, 40))
        b.rechteck(FX - 1, 8, 3, 1, (220, 90, 30))


def extra(bild, f, leer):
    for t in (R1, R2, R3):
        aufstieg(bild, f - t, FX, 6, y0=12, steigt=STEIGT)
    u = f - R1 - STEIGT
    if 0 <= u < DAUER:
        lichterkopf(bild, "baer", u, DAUER, {"b": (226, 124, 46), "o": (255, 214, 140)})
    u = f - R2 - STEIGT
    if 0 <= u < DAUER:
        lichterkopf(bild, "maus", u, DAUER, {"b": (190, 210, 255), "a": (255, 110, 170)})
    u = f - R3 - STEIGT
    if u >= 0:
        riesenkueken(bild, u, f)
    alle = f >= R3 + STEIGT + 30
    b1 = R1 + STEIGT <= f < R1 + STEIGT + 34
    b2 = R2 + STEIGT <= f < R2 + STEIGT + 34
    b3 = f >= R3 + STEIGT
    schaubaer(bild, 5, 13 - (huepft(f, 3, 8) if b1 or alle else 0), f, blick=1, froh=b1 or alle)
    maus(bild, 14, 13 - (huepft(f, 3, 8) if b2 or alle else 0), f, schal=(90, 210, 255))
    kueken(bild, 22, 13 - (huepft(f, 3, 8) if b3 else 0), f)
    if b3 and f < R3 + STEIGT + 26:
        ausruf(bild, 22, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
