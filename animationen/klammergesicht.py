"""Im Schnee stehen zwei Punkte, ein Strich und eine Klammer, und als die Maus dagegen drückt, kippt alles um und ist ein trauriges Gesicht. Da nimmt sie die Klammer weg, dreht sie um und schiebt sie wieder hin, und jetzt lacht es und zwinkert ihr zu."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _figurinen import zittern
from _gestalten import huepft, maus
from _krimskrams import dreh, schneestaub, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht

NAME = "klammergesicht"
TITEL = "Die Klammer andersherum"
MODELL = "Opus 5.6"

GELB = {"y": (255, 220, 60), "r": (255, 120, 150)}
STERNE = ((3, 2), (13, 5), (50, 1), (60, 4))
# liegend von links nach rechts: zwei Punkte, Strich, Klammer; 14 breit und 11 hoch
PUNKTE = ["..............", ".yyy..........", ".yyy..........", ".yyy..........", "..............", "..............",
          "..............", ".yyy..........", ".yyy..........", ".yyy..........", ".............."]
STRICH = ["..............", "..............", "..............", "..............", ".....yyy......", ".....yyy......",
          ".....yyy......", "..............", "..............", "..............", ".............."]
KLAMMER = ["............yy", "...........yyy", "..........yyy.", "..........yy..", "..........yy..", "..........yy..",
           "..........yy..", "..........yy..", "..........yyy.", "...........yyy", "............yy"]
BOGEN = ["...yyyyy...", ".yyyyyyyyy.", "yyy.....yyy", "yy.......yy"]   # der traurige Mund für sich allein
GX, GY = 26, 7                                          # Mitte des Gesichts
DRUCK, KIPPT, STEHT, IDEE, NIMMT, DREHT, SCHIEBT, LACHT, ENDE = 30, 42, 60, 88, 104, 124, 146, 160, 250


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def gesicht(b, f, w, dx=0, mund=True):
    """Alle Zeichen um die gemeinsame Mitte gedreht; w = 0 liegend, pi / 2 aufrecht."""
    froh = f >= LACHT
    x, y = GX + 0.5 * (w < 1) + dx, GY - 0.5 * (w >= 1)
    lid = STEHT < f < LACHT and f % 48 in (10, 11, 12)
    dreh(b, x, y, PUNKTE, GELB, w) if not (lid or froh) else None
    if lid:
        for s in (-3, 3):
            b.rechteck(GX + s - 1, 2, 3, 1, GELB["y"])
    if froh:                                            # ein Auge zwinkert, das andere schaut
        b.rechteck(GX - 4, 1, 3, 3, GELB["y"])
        if (f - LACHT) % 34 < 12:
            b.rechteck(GX + 2, 2, 3, 1, GELB["y"])
        else:
            b.rechteck(GX + 2, 1, 3, 3, GELB["y"])
    dreh(b, x, y, STRICH, GELB, w)
    if mund:
        dreh(b, x, y, KLAMMER, GELB, w)


def extra(bild, f, leer):
    kipp = min(1, max(0, (f - KIPPT) / (STEHT - KIPPT)))
    w = math.pi / 2 * kipp * kipp
    gesicht(bild, f, w, zittern(f) if DRUCK + 2 <= f < KIPPT else 0, mund=f < NIMMT)
    schneestaub(bild, GX, 13, f - STEHT, 6)
    # die Klammer wird weggenommen, gedreht und wieder hingeschoben
    if f >= NIMMT:
        x = wegpunkt(f, ((NIMMT, GX), (DREHT - 4, 43), (SCHIEBT - 6, 43), (LACHT, GX)))
        y = wegpunkt(f, ((NIMMT, 11.5), (DREHT - 4, 6.5), (SCHIEBT - 6, 6.5), (SCHIEBT, 11.5)))
        dreh(bild, x, round(y - 0.5) + 0.5, BOGEN, GELB, math.pi * weich(f, DREHT, SCHIEBT - 8))
    # die Maus
    x = wegpunkt(f, ((4, 60), (DRUCK - 4, 39), (DRUCK, 38), (KIPPT, 37), (STEHT, 40), (IDEE + 6, 40), (NIMMT, 36), (DREHT - 4, 43), (SCHIEBT - 6, 43), (LACHT, 36), (LACHT + 14, 42)))
    y = 13
    if f >= LACHT + 16:
        y = 13 - huepft(f, 2, 9)
    maus(bild, x, y, f, links=True, schal=(90, 200, 255), zu_=f > LACHT + 16 and (f // 9) % 2 == 0)
    if STEHT + 6 <= f < IDEE - 4:
        frage(bild, 40, 2)
    if IDEE <= f < NIMMT - 2:
        ausruf(bild, 40, 2)
    if f >= LACHT + 10:
        for s in (-6, 6):                               # rote Backen
            bild.rechteck(GX + s - (s < 0), 6, 2, 2, (255, 110, 130))
        herzchen(bild, 41, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
