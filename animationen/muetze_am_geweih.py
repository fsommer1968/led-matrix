"""Der Weihnachtsmann sucht seine Mütze. Er schaut links, er schaut rechts und er schaut unter das Paket, doch sie hängt die ganze Zeit hinter ihm am Geweih vom Rentier, und das schaut ganz unschuldig. Als er sich traurig hinsetzt, senkt es den Kopf, und die Mütze rutscht ihm genau auf die Glatze."""
from szene import szene
from _beiwerk import frage
from _form import mal, strich
from _gestalten import huepft
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu
from _zettelkasten import paeckchen, tropfen_rollt

NAME = "muetze_am_geweih"
TITEL = "Wo ist meine Mütze?"
MODELL = "Opus 5.6"

#        kahler Weihnachtsmann, 8 breit und 10 hoch, schaut nach rechts
KAHL = ["..hhhh..", ".hhhhhh.", ".whkhkh.", ".whhhnn.", ".wwwwww.", "rrwwwwr.", "rrrwwrrh", "rryyyrr.", ".rrrrrr.", ".ss..ss."]
SITZT = ["..hhhh..", ".hhhhhh.", ".whkhkh.", ".whhhnn.", ".wwwwww.", "rrwwwwrr", "rrrwwrrh", "ryyyrrss"]
SF = {"w": (255, 255, 255), "r": (236, 38, 56), "h": (250, 208, 176), "k": (40, 28, 56), "l": (176, 112, 96), "n": (255, 140, 124), "y": (255, 205, 50), "s": (176, 112, 92)}
MUETZE = ["..rrr...", ".rrrrr..", "rrrrrrww", "wwwwww.."]
#        Kopf vom Rentier, schaut nach links; der Hals setzt rechts unten an
KOPF = ["...bbbb.", "..bkbbbe", ".bbbbbb.", "nmmbbbb.", ".mmbbb.."]
GEWEIH = ["g..g..g..g", "gg.g..g.gg", ".gggggggg."]
RF = {"b": (206, 132, 68), "k": (30, 16, 34), "e": (240, 190, 140), "m": (246, 208, 160), "n": (226, 60, 70), "g": (250, 226, 170), "d": (150, 92, 60)}
RX = 50                                                 # Mitte vom Leib
SUCHT, PAKET, HEBT, SENKT, ZURUECK, SITZ, NEIGT, RUTSCHT, SASS, ENDE = 10, 52, 74, 100, 108, 134, 156, 178, 190, 268


def rentier(b, f, hx, hy, zu_=False, muetze=False, pfeift=False):
    """Rentier nach links; (hx, hy) = so weit ist der Kopf nach links und unten gerückt."""
    x = RX
    b.rechteck(x - 5, 6, 12, 4, RF["b"])
    b.rechteck(x - 4, 9, 10, 2, RF["b"])
    b.rechteck(x + 7, 6, 1, 2, (255, 250, 240))
    for bx in (-4, -1, 3, 6):
        b.rechteck(x + bx, 11, 1, 2, RF["b"])
        b.setze(x + bx, 13, RF["d"])
    kx, ky = x - 9 - hx, 8 + hy                         # Mitte und unterste Zeile vom Kopf
    strich(b, [(x - 5, 7), (kx + 1, ky - 2)], RF["b"], 3)
    mal(b, kx, ky, KOPF, RF)
    if zu_ or zu(f, 52, 20):
        b.setze(round(kx) - 1, round(ky) - 3, RF["b"])
        b.rechteck(round(kx) - 2, round(ky) - 3, 2, 1, (120, 66, 40))
    mal(b, kx + 1, ky - 5, GEWEIH, RF)
    if muetze:                                          # sie hängt an der vorderen Stange
        mal(b, kx - 3, ky - 5, MUETZE, SF)


def weihnachtsmann(b, x, y, f, links=False, geht=False, sitzt=False, froh=False, traurig=False):
    z = list(SITZT if sitzt else KAHL)
    if zu(f, 50, 24) or froh and (f // 9) % 2 or traurig:
        z[2] = z[2].replace("k", "l")
    if geht and (f // 4) % 2:
        z[-1] = "..ssss.."
    mal(b, x, y, z, SF, links)
    b.setze(round(x) - (0 if links else 1), round(y) - len(z) + 1, (255, 255, 255))   # die Glatze glänzt


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (13, 4), (61, 2)))
    n = wegpunkt(f, ((NEIGT, 0), (RUTSCHT - 4, 1), (SASS + 8, 1), (SASS + 24, 0)))
    rentier(bild, f, round(2 * n), round(3 * n), muetze=f < RUTSCHT)
    # das Päckchen, unter das er schaut
    hoch = round(wegpunkt(f, ((HEBT - 4, 0), (HEBT + 6, 5), (SENKT - 6, 5), (SENKT, 0))))
    paeckchen(bild, 3, 13 - hoch, 7, 5, (90, 180, 255), (255, 230, 110))
    # er sucht
    sitzt = SITZ <= f < SASS + 10
    froh = f >= SASS
    if f < PAKET - 8:
        x, links = 29, (f - SUCHT) // 9 % 2 == 1 if f > SUCHT else False
    elif f < ZURUECK:
        x, links = wegpunkt(f, ((PAKET - 8, 29), (HEBT - 6, 15))), True
    else:
        x, links = wegpunkt(f, ((ZURUECK, 15), (SITZ - 4, 32))), False
    geht = PAKET - 8 <= f < HEBT - 6 or ZURUECK <= f < SITZ - 4
    hop = huepft(f, 2, 9) if f >= SASS + 10 else 0
    kopf = 13 - (7 if sitzt else 9) - hop               # Zeile vom Scheitel
    weihnachtsmann(bild, x, 13 - hop, f, links, geht, sitzt, froh, traurig=SITZ + 6 <= f < RUTSCHT)
    if SITZ + 8 <= f < RUTSCHT:
        tropfen_rollt(bild, x + 3, kopf + 4, f)
    if RUTSCHT <= f:                                    # die Mütze rutscht ihm auf den Kopf
        p = min(1, (f - RUTSCHT) / 8)
        mal(bild, x + 4 * (1 - p), kopf + 1 - round(3 * (1 - p)), MUETZE, SF)
    if SUCHT + 4 <= f < PAKET - 8 or HEBT + 8 <= f < SENKT:
        frage(bild, 20 if f < PAKET else 24, 1)
    if f >= SASS + 24:
        herzchen(bild, 20, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
