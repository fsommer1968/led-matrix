"""Die Maus sitzt auf ihrem Schlitten, doch die Wiese ist ganz flach, und er rührt sich nicht vom Fleck. Da wackelt der Boden, und unter ihr wächst ein Hügel in die Höhe, höher und höher, und sie saust jubelnd hinunter. Oben schaut der Maulwurf heraus, denn er hat ihr den Berg gemacht."""
import math

from szene import szene
from _beiwerk import frage
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import lampenmaulwurf
from _rumpelkammer import wintertag
from _setzkasten import herzchen

NAME = "berg_fuer_die_maus"
TITEL = "Ein Berg für die Maus"
MODELL = "Opus 5.6"

SCHNEE = (240, 244, 255)
ROT, KUFE = (236, 50, 70), (150, 84, 60)
SPUR = (196, 210, 248)
M = 26                                                  # hier wächst der Berg
RUCKT, WACKELT, WAECHST, HOCH, SAUST, UNTEN, SCHAUT, ENDE = 26, 66, 78, 132, 146, 176, 190, 268
WEIT = 19


def hoehe(x, gross):
    """So viele Zeilen liegt der Schnee in Spalte x über der flachen Wiese."""
    d = abs(x - M) / WEIT
    return 0 if d >= 1 else gross * (0.5 + 0.5 * math.cos(math.pi * d))


def schlitten(b, x, y, steil, f, froh, hop=0, links=False):
    """Schlitten mit der Maus darauf; steil = um so viele Zeilen liegt er vorn tiefer."""
    x, y = round(x), round(y)
    for k in range(-5, 6):
        t = round(steil * k / 5)
        b.setze(x + k, y - 2 + t, ROT)
        if k in (-3, 3):
            b.setze(x + k, y - 1 + t, KUFE)
        b.setze(x + k, y + t, KUFE)
    b.setze(x + 6, y - 1 + round(steil), KUFE)
    maus(b, x - 1, y - 3 - hop, f, schal=(255, 214, 60), links=links)


def extra(bild, f, leer):
    wintertag(bild, leer, tannen=(4,))
    gross = 6 * wegpunkt(f, ((WAECHST, 0), (HOCH, 1)))
    if WAECHST <= f < HOCH:                             # er wächst in kleinen Rucken
        gross = max(0, gross - (0.5 if (f // 4) % 2 else 0))
    for x in range(64):
        h = round(hoehe(x, gross))
        if h:
            bild.rechteck(x, 14 - h, 1, h, SCHNEE)
            if x > M + 3:
                bild.setze(x, 14 - h, SPUR if f >= SAUST and x < wegpunkt(f, ((SAUST, M), (UNTEN, 55))) else SCHNEE)
    # der Schlitten
    froh = f >= SAUST
    if f < SAUST:
        ruckt = RUCKT <= f < WACKELT - 14
        x = M + (1 if ruckt and (f // 3) % 2 else 0)
        zittert = WACKELT <= f < WAECHST + 8 and (f // 2) % 2
        steil = 0
        y = 13 - round(hoehe(M, gross)) - (1 if zittert else 0)
        hop = huepft(f - RUCKT, 2, 7) if ruckt else 0
        schlitten(bild, x, y, steil, f, False, hop, links=HOCH - 10 <= f < HOCH + 2)
    else:
        p = (f - SAUST) / (UNTEN - SAUST)
        x = M + (54 - M) * min(1, p) ** 1.5
        y = 13 - hoehe(x, gross)
        steil = min(1.6, max(0, hoehe(x - 4, gross) - hoehe(x + 4, gross)) / 2)
        schlitten(bild, x, y, steil, f, True, huepft(f, 2, 9) if f >= UNTEN + 6 else 0)
        if p < 1:                                       # Fahrtwind
            for k in range(3):
                bild.rechteck(round(x) - 11 - (f + 3 * k) % 4, round(y) - 9 + 2 * k, 4, 1, (236, 244, 255))
    if WACKELT - 14 <= f < WACKELT:
        frage(bild, 34, 3)
    if WACKELT <= f < HOCH:                             # Schneebröckchen kullern
        for k in range(4):
            u = (f + 5 * k) % 16
            s = -1 if k % 2 else 1
            px = M + s * (7 + u * 0.8)
            bild.setze(px, 12 - hoehe(px, gross) - (2 if u < 5 else 0), (255, 255, 255))
    # oben schaut der Maulwurf heraus
    if f >= SCHAUT:
        n = min(7, (f - SCHAUT) // 2)
        oben = 14 - round(gross) - n
        for b, z in ((bild, None),):
            zeilen = [list(r) for r in b.px]
            lampenmaulwurf(b, M, oben + 6, f)
            for y in range(14 - round(gross), 16):      # was noch im Berg steckt, sieht man nicht
                b.px[y] = zeilen[y]
        for s in (-1, 1):                               # ein kleiner Kragen aus Schnee
            bild.setze(M + s * 4, 14 - round(gross) - 1, SCHNEE)
    if f >= SCHAUT + 26:
        herzchen(bild, 39, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
