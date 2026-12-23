"""Dem Hirsch auf dem Verkehrsschild ist es zu langweilig, er springt heraus und galoppiert davon, das Schild ist leer, da klettert das Schwein hinein und macht den Sprung nach. Verdutzt schaut das Kind hinauf, und als der Hirsch zurückkommt, ist sein Platz besetzt, da rücken die beiden zusammen."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, weich
from _figurinen import bogen, kind
from _form import mal
from _manege import herzen
from _raffen import gerafft

NAME = "schildhirsch"
TITEL = "Der Hirsch vom Verkehrsschild"
MODELL = "Opus 5.6"

HIMMEL, GELB, GELB_D, PFOSTEN = (46, 92, 196), (255, 214, 50), (230, 150, 30), (170, 180, 206)
# schaut nach links, Sprung und Galopp, 11 breit und 8 hoch
HIRSCH = ["k.k.k......", ".kkk.......", "..kk.......", "kkkk.....k.", "...kkkkkkk.", "...kkkkkkk.", "..kk....kk.", ".k........k"]
LAUF = HIRSCH[:-2] + ["....k..k...", "...k....k.."]
SCHWEIN = [".q..q......", ".qqqqqq..q.", "qqkqqqqqqq.", "sqqqqqqqqqq", "sqqqqqqqqq.", ".qqqqqqqqq.", ".qq....qq..", "q........q."]
SCHWEINL = SCHWEIN[:-2] + ["..qq..qq...", "..q....q..."]
# beide schmal nebeneinander, Nase an Nase
HIRSCH_K = ["...k.k.", "...kkk.", "....k..", "....kkk", "kkkkk..", ".kkkk..", ".k..k..", ".k..k.."]
SCHWEIN_K = ["k...k..", "kkkkk..", "k.kkkkk", "kkkkkkk", ".kkkkkk", ".k...k."]
HELL_ = (222, 146, 84)                                  # das Fell in der Freiheit
SX = 40                                                 # Mitte des Schilds
SPRUNG, UNTEN, FORT, SCHWEIN_, SPRINGT, DRIN, STAUNT, ZURUECK, DAVOR, HINEIN, EINGEZWAENGT, ENDE = 34, 46, 78, 74, 104, 116, 124, 160, 186, 200, 212, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(SX - 1, 11, 2, 3, PFOSTEN)
        b.rechteck(SX - 9, 0, 18, 11, GELB_D)
        b.rechteck(SX - 8, 0, 16, 10, GELB)
        b.setze(SX - 9, 0, HIMMEL)
        b.setze(SX + 8, 0, HIMMEL)
        b.setze(SX - 9, 10, HIMMEL)
        b.setze(SX + 8, 10, HIMMEL)


def hirsch(b, x, y, f, farbe=(30, 20, 50), lauf=False, links=True):
    mal(b, x, y, LAUF if lauf and (f // 4) % 2 else HIRSCH, {"k": farbe}, not links)


def schwein(b, x, y, f, schwarz=False, lauf=False, links=True):
    fb = {"q": (30, 20, 50), "s": (30, 20, 50), "k": GELB} if schwarz else {"q": (255, 150, 190), "s": (255, 90, 140), "k": (24, 14, 40)}
    mal(b, x, y, SCHWEINL if lauf and (f // 4) % 2 else SCHWEIN, fb, not links)


def extra(bild, f, leer):
    # der Hirsch
    if f < SPRUNG:
        gaehnt = 14 <= f < SPRUNG
        hirsch(bild, SX + (1 if gaehnt and (f // 5) % 2 else 0), 8, f)
    elif f < UNTEN:                                     # mit einem Satz heraus
        x, y = bogen((f - SPRUNG) / (UNTEN - SPRUNG), SX, 8, 22, 13, 1)
        hirsch(bild, x, y, f, HELL_ if f > SPRUNG + 5 else (30, 20, 50))
    elif f < FORT:
        x = 22 - 36 * (f - UNTEN) / (FORT - UNTEN)
        hirsch(bild, x, 13 - (f // 4) % 2, f, HELL_, lauf=True)
        for k in range(3):
            bild.setze(x + 8 + 3 * k, 13 - (f + k) % 3, (240, 246, 255))
    # das Schwein
    if SCHWEIN_ <= f < SPRINGT:
        x = 71 - 14 * weich(f, SCHWEIN_, SPRINGT - 8)
        schwein(bild, x, 13, f, lauf=True)
        if f > SPRINGT - 12:
            ausruf(bild, 58, 1)
    elif SPRINGT <= f < DRIN:
        x, y = bogen((f - SPRINGT) / (DRIN - SPRINGT), 57, 13, SX, 8, 3)
        schwein(bild, x, y, f)
    elif f >= DRIN and f < HINEIN:
        schwein(bild, SX, 8, f, schwarz=True)
    # das Kind
    if STAUNT - 14 <= f < STAUNT + 40:
        weg = f - STAUNT - 26
        kx = -5 + 22 * weich(f, STAUNT - 14, STAUNT + 4) if weg < 0 else 17 - 2.2 * weg
        kind(bild, kx, 13, f, links=weg >= 0, geht=f < STAUNT + 4 or weg > 0)
        if STAUNT + 4 <= f < STAUNT + 26:
            frage(bild, 23, 2)
    # der Hirsch kommt zurück
    if ZURUECK <= f < DAVOR:
        x = -10 + 28 * (f - ZURUECK) / (DAVOR - ZURUECK)
        hirsch(bild, x, 13 - (f // 4) % 2, f, HELL_, lauf=True, links=False)
    elif DAVOR <= f < HINEIN:
        hirsch(bild, 18, 13, f, HELL_, links=False)
        ausruf(bild, 27, 1)
    elif HINEIN <= f < EINGEZWAENGT:
        x, y = bogen((f - HINEIN) / (EINGEZWAENGT - HINEIN), 18, 13, SX - 4, 8, 3)
        schwein(bild, SX + 3 * weich(f, HINEIN, EINGEZWAENGT), 8, f, schwarz=True)
        hirsch(bild, x, y, f, HELL_, links=False)
    elif f >= EINGEZWAENGT:                             # Wange an Wange
        w = (f // 9) % 2
        mal(bild, SX - 4, 8 - w, HIRSCH_K, {"k": (30, 20, 50)})
        mal(bild, SX + 4, 7 + w, SCHWEIN_K, {"k": (30, 20, 50)})
        herzen(bild, f, EINGEZWAENGT + 4, ((25, 6), (52, 6)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
