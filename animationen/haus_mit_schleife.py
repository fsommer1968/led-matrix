"""Die kleine Maus hat kein Zuhause und sitzt zitternd im Schnee, und daneben steht ein dunkles, leeres Häuschen. Da kommt der Bär gelaufen und wickelt ein breites rotes Band um das ganze Haus, und oben auf das Dach kommt eine riesige Schleife. Sie zieht daran, das Band fällt ab, die Fenster gehen an, und das Geschenk ist ihr neues Haus."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus, wurf
from _krabbelkiste import ROT, dach, hauswand
from _krimskrams import puffchen, wegpunkt
from _kramkiste import winternacht
from _naehkaestchen import minimaus
from _raffen import gerafft
from _setzkasten import herzchen
from _wunderkammer import schaubaer
from _zauberkiste import bausch

NAME = "haus_mit_schleife"
TITEL = "Ein ganzes Haus als Geschenk"
MODELL = "Opus 5.6"

HX, L, R = 36, 25, 47                                   # Mitte und Rand des Hauses
KOMMT, VORN, HINTEN, HOCH, SCHLEIFE, ZEIGT, ZIEHT, AB, AN, REIN, DRIN, ENDE = 16, 34, 58, 84, 100, 112, 136, 146, 164, 172, 198, 256
DUNKELROT, SCHLAUFE = (170, 16, 50), (255, 110, 126)


def hinten(bild, f, leer):
    winternacht(bild, leer, ((6, 3), (17, 1), (60, 2)))


def extra(bild, f, leer):
    offen = f >= AN
    # der Bär läuft hinter dem Haus zurück
    froh = f >= AN
    if HINTEN <= f < HOCH:
        bx = wegpunkt(f, ((HINTEN, 19), (HOCH, 56)))
        schaubaer(bild, bx, 13 - (f // 3) % 2, f, blick=1)
    dach(bild, HX, 6, 25, 5)
    hauswand(bild, HX, 13, 23, 7, an=f >= AN, offen=offen)
    if f >= DRIN:
        minimaus(bild, 29, 11, f)
        bild.rechteck(28, 11, 3, 1, (90, 200, 100))
    # das Band: quer um das Haus, dann von unten hoch über das Dach
    if VORN <= f < AB:
        x0 = max(L, round(wegpunkt(f, ((VORN, 54), (HINTEN, 19))))) if f < HINTEN else L
        if x0 <= R:
            bild.rechteck(x0, 10, R - x0 + 1, 2, ROT)
        if f >= HOCH:
            oben = round(13 - 11 * min(1, (f - HOCH) / 12))
            bild.rechteck(HX - 1, oben, 3, 14 - oben, ROT)
            bild.rechteck(HX - 1, 10, 3, 2, DUNKELROT)
    if f >= SCHLEIFE:
        if f < AB:
            bausch(bild, HX, 3 - (2 if f < SCHLEIFE + 3 else 0) + (1 if ZIEHT <= f and (f // 2) % 2 else 0), ROT, SCHLAUFE)
            puffchen(bild, HX, 2, f - SCHLEIFE, (255, 150, 165), 8)
        else:                                           # alles fällt herunter
            p = min(1, (f - AB) / 14)
            sx, sy = wurf(p, HX, 3, 7, 13, 1.5)
            if p < 1:
                bild.rechteck(HX - 1, round(3 + 10 * p), 3, round(11 - 10 * p), ROT)
                bild.rechteck(L, round(10 + 3 * p), round(23 * (1 - p)), 2, ROT)
            bausch(bild, sx, sy, ROT, SCHLAUFE)
    # der Bär vorn
    if f < HINTEN:
        if f >= KOMMT:
            bx = wegpunkt(f, ((KOMMT, 70), (VORN, 54), (HINTEN, 19)))
            schaubaer(bild, bx, 13 - (f // 3) % 2, f, blick=-1)
            if f >= VORN - 6:
                bild.rechteck(round(bx) + 3, 10, 3, 2, ROT)
    elif f >= HOCH:
        schaubaer(bild, 56, 13 - (huepft(f, 1, 9) if froh else huepft(f, 2, 9) if f < SCHLEIFE + 8 else 0), f, blick=0 if froh else -1, froh=froh)
    # die Maus
    if f < DRIN:
        zittert = (f // 2) % 2 if f < SCHLEIFE else 0
        mx = wegpunkt(f, ((ZEIGT + 8, 7), (ZIEHT - 6, 20), (ZIEHT + 4, 20), (AB, 17), (REIN, 17), (DRIN - 8, HX)))
        hop = huepft(f, 2, 8) if ZEIGT <= f < ZIEHT - 6 or AN <= f < REIN else (f // 3) % 2 if f >= REIN else 0
        if f < DRIN:
            maus(bild, mx + zittert, 13 - hop, f, schal=(120, 230, 120), links=ZIEHT <= f < AB)
        if ZIEHT - 4 <= f < AB:                         # sie zieht am Ende des Bandes
            bild.rechteck(round(mx) + 2, 11, L - round(mx) - 1, 1, ROT)
    if ZEIGT <= f < ZIEHT - 8:
        ausruf(bild, 9, 1)
    if f >= DRIN + 8:
        herzchen(bild, 56, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
