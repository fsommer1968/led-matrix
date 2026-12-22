"""Der Weihnachtsmann will mit seinem Sack die Rolltreppe hinauf, doch sie fährt nach unten, er rennt und rennt und kommt nicht von der Stelle. Da drückt die Maus auf den roten Knopf, die Treppe fährt auf einmal hinauf, und er saust in hohem Bogen oben hinaus, dass die Päckchen regnen."""
import math

from szene import szene
from _beiwerk import herz, tropfen
from _buehne import huepft, weich
from _figurinen import paket
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "rolltreppe"
TITEL = "Die falsche Rolltreppe"
MODELL = "Opus 5.6"

WAND, STUFE, STUFE_H, UNTERBAU = (52, 36, 104), (150, 164, 206), (226, 234, 255), (92, 100, 158)
MINI = ["...rrw", "..rrr.", ".wwww.", ".hkhk.", ".wwww.", "rrwwrr", "hryyrh", ".rrrr.", ".k..k."]
MF = {"r": (230, 35, 50), "w": (255, 255, 255), "h": (245, 200, 165), "k": (30, 20, 46), "y": (255, 205, 50)}
PAKETE = ((34, 4, 4, (90, 170, 255), (255, 240, 170)), (41, 6, 5, (110, 220, 120), (255, 80, 100)), (48, 5, 4, (255, 200, 60), (230, 40, 70)), (27, 5, 4, (255, 120, 200), (255, 255, 255)))
KX = 55                                                 # Kasten mit dem Knopf
RENNT, MUEDE, KOMMT, DRUECKT, RAUS, REGEN, SITZT, ENDE = 22, 92, 84, 118, 146, 150, 186, 254


def hoehe(x):
    """Zeile der Trittfläche unter der Spalte x (Steigung 1:2)."""
    return 14 - max(0, (x - 9)) / 2


def lauf(f):
    """Um so viele Spalten sind die Stufen weitergewandert (nach oben positiv)."""
    return -0.7 * min(f, DRUECKT) + 1.6 * max(0, min(f, SITZT) - DRUECKT)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(196, 120, 66), dunkel=(116, 62, 40))
    treppe(bild, lauf(f))
    treppe(leer, 0)
    for b in (bild, leer):
        b.rechteck(KX - 3, 9, 7, 5, (190, 200, 236))    # Kasten mit dem Knopf


def treppe(b, s):
    for x in range(8, 40):
        stufe = 4 * math.floor((x - s) / 4) + s         # hier beginnt die Stufe, auf der x liegt
        y = round(hoehe(max(9, stufe + 2)))
        if y < 14:
            b.rechteck(x, max(0, y), 1, 14 - max(0, y), UNTERBAU)
            b.setze(x, y, STUFE_H)
            b.setze(x, y + 1, STUFE)


def tritt(x, s):
    """Füße auf der Stufe unter der Spalte x."""
    return round(hoehe(max(9, 4 * math.floor((x - s) / 4) + s + 2))) - 1


def extra(bild, f, leer):
    # der Weihnachtsmann mit dem Sack
    z = list(MINI)
    rennt = RENNT <= f < DRUECKT
    if zu(f, 50, 12) or MUEDE <= f < DRUECKT and (f // 7) % 2:
        z[3] = ".hhhh."
    dreh = False
    if f < RENNT:
        x, y = -6 + 23 * f / RENNT, 13
        y = min(13, tritt(x, lauf(f)))
    elif f < DRUECKT + 3:                               # rennt und bleibt doch an derselben Stelle
        x = 17 + 1.2 * math.sin((f - RENNT) * 0.16) - 4 * weich(f, MUEDE, DRUECKT)
        y = tritt(x, lauf(f))
    elif f < RAUS:
        p = (f - DRUECKT - 3) / (RAUS - DRUECKT - 3)
        x = 13 + 32 * p ** 1.5
        y = tritt(x, lauf(f))
        z[5] = "hrwwrh"
        z[6] = "rryyrr"
    elif f < SITZT:                                     # hoch oben hinaus und rechts wieder herunter
        p = (f - RAUS) / (SITZT - RAUS)
        x, y = 45 - 1 * p, -8 + 16 * max(0, (p - 0.55) / 0.45) ** 1.4 if p > 0.55 else -8
        dreh = (f // 4) % 2
    else:
        x, y = 44.5, 8 - huepft(f, 1, 8)
    geht = (f // 2) % 2 if rennt else (f // 4) % 2 if f < RENNT else 0
    if geht:
        z[-1] = "..kk.."
    if f >= SITZT:                                      # sitzt oben auf dem Paketberg und lacht
        z = z[:7] + ["krrrrk"]
        z[3] = ".hhhh." if (f // 8) % 2 else z[3]
        z[5], z[6] = "hrwwrh", "rryyrr"
    if f < RAUS:                                        # der Sack auf dem Rücken
        sx, sy = round(x) - 6, round(y) - 6
        bild.rechteck(sx, sy, 4, 5, (206, 134, 70))
        bild.rechteck(sx + 1, sy - 1, 2, 1, (255, 215, 80))
    mal(bild, x, round(y), z[::-1] if dreh else z, MF)
    if rennt and f > RENNT + 14:
        tropfen(bild, f, round(x) - 4, round(y) - 8, weit=-1)
        tropfen(bild, f + 4, round(x) + 3, round(y) - 9)
    # die Päckchen regnen herunter
    for n, (px, b, h, c, band) in enumerate(PAKETE):
        t = REGEN + 6 * n
        if f >= t:
            u = min(1, (f - t) / 12)
            paket(bild, px, 13 - 16 * (1 - u), b, h, c, band)
    # die Maus drückt auf den Knopf
    if f >= KOMMT:
        mx = 72 - 11 * weich(f, KOMMT, KOMMT + 18)
        my = 13 - ((f // 4) % 2 if f < KOMMT + 18 else 0)
        if KOMMT + 18 <= f < DRUECKT:                   # springt auf den Kasten
            p = (f - KOMMT - 18) / (DRUECKT - KOMMT - 18)
            mx, my = 61 - 6 * p, 13 - 6 * p - 3 * math.sin(math.pi * p)
        elif f >= DRUECKT:
            mx, my = 55, 7 + (1 if f < DRUECKT + 8 else 0) - (huepft(f, 2, 8) if f > SITZT else 0)
        maus(bild, mx, max(4, round(my)), f, links=True, zu_=f > SITZT and (f // 8) % 2 == 1)
    an = f >= DRUECKT
    bild.rechteck(KX - 1, 8 + an, 3, 1, (255, 60, 70) if not an else (120, 255, 130))
    # Pfeil auf dem Kasten: erst hinunter, dann hinauf
    for k, b in enumerate((1, 3) if an else (3, 1)):
        bild.rechteck(KX - b // 2, 11 + k, b, 1, (30, 160, 70) if an else (220, 40, 60))
    if f > SITZT + 10:
        herz(bild, 50, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
