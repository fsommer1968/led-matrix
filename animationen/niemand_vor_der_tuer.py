"""Das winzige Küken klopft mit seinem Päckchen beim großen Bären an. Er macht die Tür auf, schaut nach links und nach rechts und sieht niemanden, und beim zweiten Mal wieder. Da stellt das Küken das Päckchen hin, klettert darauf und klopft noch einmal, und nun schauen sie sich genau in die Augen, und er freut sich."""
import math

from szene import szene
from _beiwerk import frage
from _form import mal
from _fundgrube import kueken
from _gestalten import huepft
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _schublade import dickbaer
from _setzkasten import herzchen
from _zettelkasten import paeckchen

NAME = "niemand_vor_der_tuer"
TITEL = "Wer hat da geklopft?"
MODELL = "Opus 5.6"

WAND, WAND_D = (74, 116, 190), (58, 92, 160)
LICHT, HOLZ = (255, 222, 120), (206, 128, 76)
KLOPFT = (42, 112, 218)                                 # dreimal klopft es
AUF, SCHAUT, ZU = 14, 6, 50                             # Bilder nach dem Klopfen
TX, STEHT = 26, 41                                      # Türmitte, Platz des Kükens
RAUF, SIEHT, FROH, ENDE = 190, 238, 252, 296


def hinten(bild, f, leer):
    winternacht(bild, leer, ((56, 2), (61, 6)))
    for b in (bild, leer):
        b.rechteck(8, 0, 43, 14, WAND)
        for k, y in enumerate((3, 7, 11)):              # ein paar Balken an der Hauswand
            b.rechteck(8, y, 43, 1, WAND_D)
        b.rechteck(TX - 8, 1, 16, 13, (236, 206, 150))
        b.rechteck(TX - 7, 2, 14, 12, HOLZ)
        b.rechteck(TX + 4, 8, 2, 2, (255, 214, 60))
        mal(b, TX, 7, [".ggg.", "g...g", "g...g", "g...g", ".rgr."], {"g": (40, 176, 90), "r": (255, 70, 90)})  # Türkranz
        b.rechteck(8, 14, 43, 1, (238, 242, 255))


def extra(bild, f, leer):
    froh = f >= FROH
    runde = 0 if f < KLOPFT[1] - 18 else 1 if f < KLOPFT[2] - 54 else 2
    u = f - KLOPFT[runde]
    offen = AUF <= u < ZU or runde == 2 and u >= AUF
    if offen:
        bild.rechteck(TX - 7, 2, 14, 12, LICHT)
        blick, augen, mund = 0, "auf", "zu"
        if runde < 2:                                   # nach links, nach rechts, über das Küken hinweg
            v = u - AUF - SCHAUT
            blick = 0 if v < 0 else -1 if v < 11 else 1 if v < 23 else 0
        elif f < FROH:
            blick, augen, mund = 1, "weit" if f >= SIEHT else "auf", "o" if f >= SIEHT else "zu"
        else:
            augen, mund = "froh", "froh"
        dickbaer(bild, TX, 13 - (huepft(f, 1, 9) if froh else 0), f, blick=blick, augen=augen, mund=mund)
    # das Küken mit seinem Päckchen
    kommt = f < KLOPFT[0] - 18
    kx = wegpunkt(f, ((4, 70), (KLOPFT[0] - 18, STEHT)))
    px = kx + 6 if f < RAUF - 14 else wegpunkt(f, ((RAUF - 14, STEHT + 6), (RAUF - 2, STEHT)))
    paeckchen(bild, round(px) - 2, 13, 5, 4, (255, 90, 120), (255, 236, 150), schleife=f < RAUF + 5)
    klopft = -16 <= u < 0
    ky, kd = 13, 0
    if f >= RAUF:                                       # es hüpft auf das Päckchen
        p = min(1, (f - RAUF) / 10)
        kx, ky = STEHT + 5 - 5 * p, 13 - 4 * p - 3 * math.sin(math.pi * p)
    elif f >= RAUF - 30:                                # es läuft hinter das Päckchen und schiebt es zur Tür
        kx = wegpunkt(f, ((RAUF - 30, STEHT), (RAUF - 16, STEHT + 11), (RAUF - 14, STEHT + 11), (RAUF - 2, STEHT + 5)))
        kommt = True
    schlag = klopft and (u // 3) % 2                    # es pickt an den Türrahmen
    if schlag:
        kd = -4 if f < RAUF else -3
    if froh:
        ky -= huepft(f + 4, 1, 8)
    kueken(bild, kx + kd, round(ky), f, links=not RAUF - 30 <= f < RAUF - 16, geht=kommt)
    if schlag:                                          # die Tür scheppert
        for dy, w in ((-2, 2), (0, 3), (2, 2)):
            bild.rechteck(TX + 5 - w, (9 if runde == 2 else 11) + dy, w, 1, (255, 250, 200))
    if runde < 2 and AUF + SCHAUT + 24 <= u < ZU + 6:
        frage(bild, TX + 10, 1)
    if f >= FROH + 6:
        herzchen(bild, 48, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 218)
