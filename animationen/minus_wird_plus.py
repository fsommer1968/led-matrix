"""Maus plus Bär ist gleich ein großes Herz, so steht es im Schnee. Da stibitzt der Spatz den aufrechten Strich und fliegt damit fort, und aus dem Plus ist ein Minus geworden, das Herz bricht entzwei, und der Bär geht traurig davon. Die Maus stellt eine Möhre auf das Minus, da ist es wieder ein Plus, und der Bär kommt zurückgelaufen."""
from szene import szene
from _form import mal
from _gestalten import huepft
from _krabbelkiste import lider
from _krimskrams import puffchen, wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import herzteil
from _stell import platzer
from _stoeberkiste import mausgross
from _wunderkammer import SPF, schaubaer

NAME = "minus_wird_plus"
TITEL = "Maus plus Bär"
MODELL = "Opus 5.6"

GELB = (255, 214, 60)
MX, PX, BX, GX, HX = 7, 19, 32, 43, 55                  # Maus, Plus, Bär, Gleich, Herz
SPATZ, SITZT, HEBT, FORT, BRICHT, GEHT, RAUS, HOLT, STELLT, PLUS, ZURUECK, DA, FROH, ENDE = 18, 40, 54, 92, 80, 100, 130, 124, 154, 164, 170, 194, 200, 256
MOEHRE = ["g.g", "ggg", "ooo", "ooo", "ooo", "ooo", "ooo", ".o.", ".o."]
MOF = {"g": (90, 220, 90), "o": (255, 130, 30)}


def hinten(bild, f, leer):
    winternacht(bild, leer, ((3, 2), (61, 1)))


def meise(b, x, y, f, fliegt=False):
    """Kleiner blauer Vogel von der Seite, 5 breit und 5 hoch."""
    z = [".bbb..", ".bkbo.", ".bbww.", "tbbww.", "t.bb.."]
    if fliegt:
        z[2], z[3] = ("bbbww.", "bbbww.") if (f // 2) % 2 else (".tttw.", "tbbww.")
    mal(b, x, y, z, {**SPF, "b": (90, 170, 255), "t": (50, 110, 220), "w": (236, 244, 255)})


def extra(bild, f, leer):
    froh = f < SPATZ - 2 or f >= FROH
    # das Herz: ganz, zerbrochen oder wieder ganz
    if f < BRICHT or f >= PLUS + 6:
        herzteil(bild, HX - 4, 6 - (1 if froh and (f // 9) % 2 else 0), "ganz")
    else:
        u = f - BRICHT
        grau = ((140, 110, 160), (180, 160, 200)) if u > 6 else ((255, 60, 90), (255, 200, 210))
        weit = min(2, u // 3)
        fall = min(1, max(0, u - 8) // 4)
        herzteil(bild, HX - 4 - weit, 6 + fall, "links", *grau)
        herzteil(bild, HX - 4 + weit, 6 + fall, "rechts", *grau)
    puffchen(bild, HX, 7, f - PLUS - 6, (255, 170, 190), 9)
    # Gleichheitszeichen und Rechenzeichen
    bild.rechteck(GX - 2, 7, 5, 2, GELB)
    bild.rechteck(GX - 2, 11, 5, 2, GELB)
    bild.rechteck(PX - 4, 8, 9, 3, GELB)
    if f < HEBT:
        bild.rechteck(PX - 1, 5, 3, 9, GELB)
    # der Spatz setzt sich oben darauf und fliegt mit dem Strich davon
    if SPATZ <= f < SITZT:
        u = (f - SPATZ) / (SITZT - SPATZ)
        meise(bild, -6 + (PX + 6) * u, 4, f, fliegt=True)
    elif SITZT <= f < HEBT:
        meise(bild, PX, 4, f)
    elif HEBT <= f < FORT:
        u = (f - HEBT) / (FORT - HEBT)
        sx = PX + 54 * max(0, u - 0.18) ** 1.4
        if u < 0.12:
            bild.rechteck(PX - 1, 5, 3, 9, GELB)
        else:                                           # er trägt ihn quer in den Krallen
            bild.rechteck(round(sx) - 4, 5, 9, 2, GELB)
        meise(bild, sx, 4, f, fliegt=True)
    # die Möhre ist der neue Strich
    if f >= STELLT:
        u = min(1, (f - STELLT) / (PLUS - STELLT))
        mal(bild, 14 + (PX - 14) * u + 0.5, round(10 + 3 * u - 8 * u * (1 - u)), MOEHRE, MOF)
        platzer(bild, f, PLUS, PX, 9, (255, 255, 200), 8, 10)
    # die Maus
    mx = wegpunkt(f, ((HOLT - 8, MX), (HOLT, -7), (HOLT + 8, -7), (STELLT - 6, MX)))
    traurig = BRICHT + 14 <= f < HOLT
    laeuft = HOLT - 8 <= f < STELLT - 6
    hop = huepft(f, 2, 9) if froh else (f // 3) % 2 if laeuft else 0
    mausgross(bild, mx, 13 - hop, f, mund="froh" if froh or f >= PLUS else "o" if HEBT + 4 <= f < BRICHT + 14 else "zu", zu_=traurig)
    if traurig:
        lider(bild, mx, 13 - hop)
    if HOLT + 8 <= f < STELLT:                          # sie trägt die Möhre herbei
        mal(bild, mx + 7.5, 10 - hop, MOEHRE, MOF)
    # der Bär
    bx = wegpunkt(f, ((GEHT, BX), (RAUS, 72), (ZURUECK, 72), (DA, BX)))
    laeuft = GEHT < f < RAUS or ZURUECK < f < DA
    if bx < 70:
        schaubaer(bild, bx, 13 - (huepft(f + 4, 2, 9) if froh else (f // 3) % 2 if laeuft else 0), f, blick=0 if f < SPATZ or froh else -1, froh=froh, staunt=HEBT + 4 <= f < BRICHT + 12, zu_=BRICHT + 12 <= f < RAUS)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
