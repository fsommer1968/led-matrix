"""Der Bär zieht das Rollo hoch, und das Rentier schaut mit platter roter Nase zum Fenster herein, erschrocken zieht er es wieder zu. Vorsichtig zieht er es noch einmal hoch, da ist draußen niemand mehr, nur Schnee, denn das Rentier steht längst hinter ihm in der Stube und hat ein Geschenk mitgebracht."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import weich
from _figurinen import paket
from _form import mal
from _gestalten import huepft
from _kabinett import baerseit
from _raffen import gerafft
from _requisiten import rahmen
from _stell import zimmer
from _tiere import RENTIERF, rentier
from _truhe import Ausschnitt

NAME = "rollo"
TITEL = "Wer war da am Fenster?"
MODELL = "Opus 5.6"

WAND = (58, 46, 112)
FX, FY, FB, FH = 38, 1, 24, 12                          # Fenster mit Rahmen
GESICHT = ["g.g..........g.g", "ggg..........ggg", "..gg.bbbbbb.gg..", "bb.bbbbbbbbbb.bb", ".b.bwwbbbbwwb.b.", "...bwkbbbbkwb...", "...bbbrrrrbbb...", "...bbrWrrrrbb...", "....brrrrrrb....", ".....mrrrrm....."]
GF = {**RENTIERF, "b": (206, 132, 68), "r": (255, 40, 56), "W": (255, 190, 190), "m": (240, 200, 150)}
STOFF, STOFF_D = (255, 196, 80), (232, 150, 50)
BX, ZIEHT = 26, 35                                      # Bär, Schnur
AUF1, ZU1, WEG, AUF2, FRAGT, KOMMT, DA, DREHT, ENDE = 20, 50, 58, 90, 116, 122, 156, 172, 254
NASE = {"n": (255, 50, 66)}


def tief(f):
    """So viele Zeilen hängt das Rollo herunter (10 = zu)."""
    return round(10 - 10 * weich(f, AUF1, AUF1 + 8) + 10 * weich(f, ZU1, ZU1 + 4) - 10 * weich(f, AUF2, AUF2 + 22))


def rollo(b, t):
    for k in range(t):
        b.rechteck(FX + 1, FY + 1 + k, FB - 2, 1, STOFF if (k - t) % 4 else STOFF_D)
    b.rechteck(FX + 1, FY + t, FB - 2, 1, (255, 240, 200))


def fenster(b, t, gesicht=False, f=0):
    rahmen(b, FX, FY, FB, FH, (240, 240, 255), innen=(60, 110, 210))
    b.rechteck(FX + 1, FY + FH - 3, FB - 2, 2, (240, 244, 255))
    a = Ausschnitt(b, FX + 1, FY + 1, FX + FB - 2, FY + FH - 2)
    if gesicht:
        z = list(GESICHT)
        if f % 30 in (12, 13, 14):
            z[4], z[5] = z[4].replace("w", "b"), "...bkkbbbbkkb..."
        mal(a, FX + FB / 2, FY + FH - 2, z, GF)
    rollo(b, t)
    b.rechteck(FX - 1, FY + FH - 1, FB + 2, 1, (255, 255, 255))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    fenster(leer, 10)
    fenster(bild, tief(f), f < WEG, f)


def extra(bild, f, leer):
    froh = f >= DREHT + 10
    links = f >= DREHT
    # die Schnur mit dem Griff
    zieht = AUF1 - 4 <= f < AUF1 + 10 or ZU1 - 2 <= f < ZU1 + 5 or AUF2 - 2 <= f < AUF2 + 24
    zug = (2 if AUF2 <= f else 3) * ((f // 4) % 2) if zieht else 0
    bild.rechteck(ZIEHT, 1, 1, 6 + zug, (220, 224, 250))
    bild.rechteck(ZIEHT - 1, 7 + zug, 3, 2, (255, 90, 110))
    bild.rechteck(ZIEHT, 1, 3, 1, (220, 224, 250))
    # der Bär
    zittert = (f // 2) % 2 if ZU1 + 6 <= f < AUF2 - 12 else 0
    zurueck = 0
    baerseit(bild, BX + zurueck - zittert, 13 - (huepft(f, 1, 9) if froh else 0), f, links=links, froh=froh, zu_=ZU1 + 6 <= f < AUF2 - 12 and (f // 6) % 2)
    if zieht or AUF1 - 4 <= f < DREHT:
        bild.rechteck(BX + 4, 8 + zug - (zug > 0), 4 + (1 if zieht else 0), 2, (214, 138, 70))
    if AUF1 + 8 <= f < ZU1 + 14:
        ausruf(bild, 31, 0)
    if FRAGT <= f < DREHT - 4:
        frage(bild, 31, 0)
    # das Rentier steht längst in der Stube
    if f >= KOMMT:
        rx = -14 + 21 * weich(f, KOMMT, DA)
        geht = f < DA
        rentier(bild, rx, 13, f, links=False, geht=geht, farben=NASE, zu_=froh and (f // 9) % 2)
        if f < DREHT + 16:                              # es trägt das Päckchen im Maul
            paket(bild, rx + 8, 12, 4, 4, (90, 200, 120), (255, 230, 90))
        else:
            paket(bild, rx + 8, 12 + round(weich(f, DREHT + 16, DREHT + 20)), 4, 4, (90, 200, 120), (255, 230, 90))
    if DREHT + 2 <= f < DREHT + 14:
        ausruf(bild, 17, 0)
    if f >= DREHT + 24:
        herz(bild, 17, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
