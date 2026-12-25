"""Am Himmel geht ein Feuerwerk auf, das aussieht wie eine riesige Möhre, und der Hase hüpft vor Freude. Das nächste ist ein dicker Fisch, und der Kater leckt sich das Maul. Für die Maus kommt nur ein winziger gelber Funke, und sie lässt den Kopf hängen, da wächst er und wächst und wird ein Käse über den ganzen Himmel."""
import math

from szene import szene
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _raffen import gerafft
from _schatulle import minikater
from _setzkasten import herzchen
from _spielkiste import haeschen
from _stell import mischen

NAME = "feuerwerk_zum_anbeissen"
TITEL = "Ein Feuerwerk zum Anbeißen"
MODELL = "Opus 5.6"

HIMMEL = (22, 32, 104)
MOEHRE, FISCH, FUNKE, TRAURIG, WAECHST, SATT, ENDE = 18, 92, 158, 172, 200, 230, 288
MX, MY = 47, 6                                          # Mitte vom großen Himmelsbild


def ist_moehre(x, y):
    if x > 7:                                           # Grün rechts
        return "g" if abs(y) in (0, 2, 4)[: (3 if x < 13 else 2)] and x < 14 or 7 < x < 10 and abs(y) < 3 else None
    h = 4 - max(0, (4 - x)) * 0.24
    return "o" if x > -15 and abs(y) <= h else None


def ist_fisch(x, y):
    if -9 <= x <= 7 and (x + 1) ** 2 / 72 + y * y / 26 <= 1:
        if x in (-6, -5) and y in (-2, -1):
            return "k"
        return "y" if y > 2 else "b"
    if 7 < x <= 13 and abs(y) <= (x - 6) * 0.8:
        return "b"
    return None


def ist_kaese(x, y):
    if not (-13 <= x <= 16 and y <= 5):
        return None
    if y < -5 + (15 - x) * 0.24:                        # schräge Oberkante
        return None
    for lx, ly, r in ((-8, 3, 1.4), (1, 1, 2.2), (9, -1, 1.4), (9, 4, 2.2), (-3, 5, 1.4)):
        if math.hypot(x - lx, y - ly) <= r + 0.2:
            return "l"
    return "h" if y < -4 + (15 - x) * 0.24 else "c"


FARBEN = {"o": (255, 140, 40), "g": (90, 230, 110), "b": (90, 200, 255), "y": (200, 244, 255), "k": (16, 18, 60),
          "c": (255, 214, 60), "h": (255, 246, 170), "l": (214, 150, 30)}


def himmelsbild(b, f, was, u, dauer, bleibt=False):
    """Aus einem Funken wächst das Bild auf, glitzert und verglüht Punkt für Punkt."""
    if u < 0 or u >= dauer:
        return
    r = u * 1.5
    weg = 0 if bleibt else max(0, (u - dauer + 18) / 18)
    for y in range(-7, 8):
        for x in range(-17, 18):
            art = was(x, y)
            d = math.hypot(x, y * 1.4)
            if not art or d > r or not 0 <= MY + y < 13:
                continue
            if weg > ((x * 7 + y * 13) % 11) / 11:
                continue
            c = FARBEN[art]
            if d > r - 2.5 or art != "k" and (x * 5 + y * 3 + (f // 7) * 7) % 23 == 0:
                c = (255, 255, 235)
            b.setze(MX + x, MY + y, mischen(HIMMEL, c, 0.7) if weg > 0.5 else c)
    if u < 12:                                          # Funken fliegen voraus
        for k in range(8):
            w = k * math.pi / 4 + 0.2
            b.setze(MX + (r + 2) * math.cos(w), MY + (r + 2) * 0.5 * math.sin(w), (255, 246, 190))


def extra(bild, f, leer):
    winternacht(bild, leer, ((11, 5), (24, 5), (31, 1)), HIMMEL)
    himmelsbild(bild, f, ist_moehre, f - MOEHRE, 66)
    himmelsbild(bild, f, ist_fisch, f - FISCH, 66)
    if FUNKE <= f < WAECHST:                            # nur ein winziger Funke
        hell = (f // 5) % 2
        bild.setze(MX, MY, (255, 246, 170))
        if hell:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(MX + dx, MY + dy, (255, 206, 60))
    himmelsbild(bild, f, ist_kaese, (f - WAECHST) * 0.6 if f >= WAECHST else -1, 999, True)
    hase_froh, kater_froh, satt = MOEHRE + 14 <= f < MOEHRE + 62, FISCH + 14 <= f < FISCH + 62, f >= SATT
    haeschen(bild, 5, 13 - (huepft(f, 1, 7) if hase_froh else huepft(f, 1, 9) if satt else 0), f, froh=hase_froh or satt)
    minikater(bild, 15, 13 - (huepft(f, 2, 9) if kater_froh else huepft(f + 4, 1, 9) if satt else 0), f)
    if kater_froh and (f // 6) % 2:                     # er leckt sich das Maul
        bild.rechteck(19, 13 - huepft(f, 2, 9) - 1, 2, 1, (255, 90, 130))
    traurig = TRAURIG <= f < WAECHST + 12
    maus(bild, 27, 13 - (huepft(f, 2, 11) if satt else 0), f, links=traurig, schal=(255, 90, 160), zu_=traurig)
    if hase_froh:
        herzchen(bild, 5, 0)
    if kater_froh:
        herzchen(bild, 17, 0)
    if satt:
        herzchen(bild, 26, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
