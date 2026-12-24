"""Unter dem Christbaum steht ein großes rotes Paket, und die Maus zieht vergnügt am Band. Sie zieht und zieht und läuft hin und her, und das ganze Paket wird immer kleiner, denn es ist nur aus Band gewickelt. Zuletzt sitzt mittendrin ein kleiner Hase und reibt sich die Augen, und sie bindet ihm die Schleife um."""
import math

from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import spitzenstern
from _setzkasten import herzchen
from _spielkiste import baeumchen, haeschen
from _stell import zimmer
from _zauberkiste import bausch

NAME = "paket_nur_aus_band"
TITEL = "Das Paket ohne Ende"
MODELL = "Opus 5.6"

HELL, DUNKEL = (246, 44, 70), (166, 16, 54)
PX = 24
WAND = (44, 62, 132)
KOMMT, ZIEHT, WEG, STAUNT, BINDET, FROH, ENDE = 6, 44, 158, 172, 190, 206, 258


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (176, 116, 80), (110, 70, 62))


def extra(bild, f, leer):
    baeumchen(bild, 7, 13, f, licht=True)
    bild.rechteck(5, 2, 5, 2, WAND)                     # ein richtiger Stern statt des Kreuzchens
    bild.rechteck(6, 4, 1, 1, WAND)
    bild.rechteck(8, 4, 1, 1, WAND)
    bild.setze(7, 4, (0, 150, 66))
    spitzenstern(bild, 7, 0)
    # im Paket sitzt der Hase
    frei = f >= WEG
    froh = f >= FROH
    if f >= ZIEHT + 20:
        reibt = WEG - 6 <= f < STAUNT + 6
        haeschen(bild, PX + (((f // 3) % 2) if reibt else 0), 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh)
    # das Paket aus lauter Bandreihen; von oben her wird es weniger
    p = min(1, max(0, (f - ZIEHT - 6) / (WEG - ZIEHT - 6)))
    oben = 5 + 9 * p
    for y in range(5, 14):
        if y >= oben:
            c = HELL if y % 2 else DUNKEL
            bild.rechteck(PX - 7, y, 14, 1, c)
            if y % 2:
                bild.setze(PX - 7, y, (255, 140, 150))
    if f < ZIEHT + 6:
        bausch(bild, PX, 4 + (1 if ZIEHT <= f and (f // 2) % 2 else 0), HELL, DUNKEL)
    elif f < BINDET - 6:                                # die Schleife fliegt voraus und verschwindet im Haufen
        q = min(1, (f - ZIEHT - 6) / 14)
        if p < 0.75:
            bausch(bild, PX + (47 - PX) * q, 4 + 9 * q - 8 * q * (1 - q), HELL, DUNKEL)
    # die Maus läuft mit dem Ende hin und her
    weg_ = ((0, 70), (KOMMT, 66), (ZIEHT - 8, 35), (ZIEHT + 4, 35), (ZIEHT + 24, 56), (ZIEHT + 44, 40), (ZIEHT + 64, 58), (ZIEHT + 84, 42), (WEG - 6, 58), (STAUNT + 4, 58), (BINDET, 36))
    mx = wegpunkt(f, weg_)
    rechts = wegpunkt(f + 1, weg_) > mx + 0.05
    laeuft = abs(wegpunkt(f + 1, weg_) - mx) > 0.2
    # das Band liegt in Wellen auf dem Boden und wächst zu einem Haufen
    if ZIEHT <= f < FROH - 2:
        haufen = p * 5 if f < BINDET - 6 else 5 * max(0, 1 - (f - BINDET + 6) / 10)
        for k in range(round(haufen)):
            y = 13 - k
            for x in range(47 - 8 + k, 47 + 9 - k):
                if (x + k * 2 + (k % 2)) % 4 != 3 or k == 0:
                    bild.setze(x, y, HELL if (k + x // 3) % 2 else DUNKEL)
        if f < WEG:
            y0 = max(4, min(12, round(oben)))
            x0, x1 = PX + 7, round(mx) - 3
            for x in range(x0, max(x0, x1) + 1):
                q = (x - x0) / max(1, x1 - x0)
                bild.setze(x, y0 + (11 - y0) * q + 0.9 * math.sin(x * 0.8 - f * 0.4) * (1 - q), HELL)
    # die Maus vor dem Haufen
    hop = huepft(f, 2, 8) if froh or KOMMT + 30 < f < ZIEHT - 4 and not laeuft else (f // 3) % 2 if laeuft else 0
    maus(bild, mx, 13 - hop, f, links=not rechts and (laeuft or f >= BINDET - 4 or f < ZIEHT) or WEG - 6 <= f < BINDET, schal=(120, 230, 120))
    if frei and f < BINDET - 6:
        ausruf(bild, 57, 2)
    if froh:                                            # die Schleife als Schal um den Hals
        hy = 13 - huepft(f, 2, 9)
        bild.rechteck(PX - 3, hy - 2, 6, 1, HELL)
        bild.rechteck(PX + 2, hy - 1, 2, 2, HELL)
        bild.setze(PX + 3, hy + (0 if hy > 12 else 1), DUNKEL)
        herzchen(bild, 30, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
