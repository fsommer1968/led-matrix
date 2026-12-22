"""Der Fuchs jagt den Hasen bis vor eine hohe Schneewand, schnell malt der Hase mit dem Pinsel eine Tür darauf, öffnet sie und schlüpft hinein. Der Fuchs rennt hinterher und stößt sich die Nase, denn für ihn ist sie nur gemalt, und oben malt sich der Hase noch ein Fenster auf und winkt."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import platzer, stell

NAME = "gemalte_tuer"
TITEL = "Die gemalte Tür"
MODELL = "Opus 5.6"

HIMMEL = (30, 66, 160)
WAND, WAND_H, RAND = (214, 226, 250), (255, 255, 255), (150, 172, 222)
TUER, TUER_D, KNAUF, INNEN = (230, 50, 60), (130, 15, 45), (255, 220, 70), (34, 20, 60)
WX = 38                                                 # hier beginnt die Schneewand
TX, TB = 43, 8                                          # Tür: linke Kante, Breite
OBEN = 5
RENNT, MALT, GEMALT, OFFEN, HINEIN, ZU, FUCHS, BUMS, FENSTER, SCHAUT, ENDE = 2, 28, 66, 72, 80, 94, 92, 118, 146, 164, 236
HASE = ["..b.b.", "..b.b.", "..bbb.", "..bcbb", "..bbb.", ".bbbb.", ".bbb..", "bbbb..", "bbbbb."]
HC = {"b": (250, 250, 255), "c": (15, 15, 30)}


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        b.rechteck(WX + 1, 1, 63 - WX, 13, WAND)
        b.rechteck(WX + 2, 0, 62 - WX, 1, WAND_H)
        b.rechteck(WX, 2, 1, 12, RAND)


def tuer(bild, f):
    if f < MALT:
        return
    p = weich(f, MALT, GEMALT)
    hoch = 14 - OBEN
    offen = weich(f, OFFEN, OFFEN + 6) * (1 - weich(f, ZU, ZU + 6))
    if p < 1:                                           # Strich für Strich, erst der Rahmen, dann Farbe
        n = round(p * 2 * hoch)
        for k in range(min(n, hoch)):
            bild.setze(TX, 13 - k, TUER_D)
        if n > hoch // 2:
            bild.rechteck(TX, OBEN, min(TB, 2 * (n - hoch // 2)), 1, TUER_D)
        if n > hoch:
            for k in range(n - hoch):
                bild.rechteck(TX + 1, OBEN + 1 + k, TB - 2, 1, TUER)
                bild.setze(TX + TB - 1, OBEN + k, TUER_D)
        return
    bild.rechteck(TX, OBEN, TB, hoch, TUER_D)
    if offen > 0:
        bild.rechteck(TX + 1, OBEN + 1, TB - 2, hoch - 1, INNEN)
        breit = max(1, round((TB - 2) * (1 - offen)))
        bild.rechteck(TX + TB - 1 - breit, OBEN + 1, breit, hoch - 1, TUER)
    else:
        bild.rechteck(TX + 1, OBEN + 1, TB - 2, hoch - 1, TUER)
        bild.setze(TX + 2, 10, KNAUF)


def hase(bild, f):
    if f < HINEIN + 10:
        if f < MALT - 4:
            x = -8 + 45 * (f - RENNT) / (MALT - 4 - RENNT) if f >= RENNT else -9
            stell(bild, "hase", x, 13 - round(2 * abs(math.sin(f * 0.5))), "satz" if (f // 4) % 2 else "geht", f // 4)
            return
        x = 37
        if f >= HINEIN:                                 # hinein mit ihm
            x = 37 + 10 * weich(f, HINEIN, HINEIN + 8)
        mal(bild, x, 13, HASE, HC)
        if MALT <= f < GEMALT:                          # der Pinsel tanzt auf und ab
            y = 8 + round(3 * math.sin(f * 0.45))
            bild.rechteck(x + 3, y, 3, 1, (240, 180, 90))
            bild.rechteck(x + 6, y - 1, 1, 3, TUER)
        return
    if f < FENSTER:
        return
    # oben entsteht ein Fenster, und er schaut heraus
    p = weich(f, FENSTER, FENSTER + 14)
    fx, fy = 54, 2
    n = round(9 * p)
    bild.rechteck(fx, fy, n, 1, TUER_D)
    if p > 0.5:
        bild.rechteck(fx, fy, 9, 8, TUER_D)
        bild.rechteck(fx + 1, fy + 1, 7, 6, INNEN if f >= SCHAUT - 4 else (255, 225, 110))
    if f >= SCHAUT:
        hoch = 5 - round(5 * weich(f, SCHAUT, SCHAUT + 8))
        for dy, r in enumerate(HASE[:6]):
            if fy + 1 + dy + hoch < fy + 7:
                bild.figur(fx + 1, fy + 1 + dy + hoch, [r], HC, spiegeln=True)
        if hoch == 0:                                   # er winkt mit dem Pinsel
            w = (f // 6) % 2
            bild.rechteck(fx - 1, fy + 3 - w, 2, 1, (240, 180, 90))
            bild.rechteck(fx - 2, fy + 2 - w, 1, 3, TUER)


def fuchs(bild, f):
    if f < FUCHS:
        return
    if f < BUMS:                                        # er kommt angerannt
        p = (f - FUCHS) / (BUMS - FUCHS)
        stell(bild, "fuchs", -10 + 46 * p, 13 - (f // 3) % 2, "geht", f // 3)
        return
    if f < BUMS + 10:                                   # bums, er prallt zurück
        p = (f - BUMS) / 10
        stell(bild, "fuchs", 36 - 14 * p, 13 - round(12 * p * (1 - p)), "steht")
        return
    stell(bild, "fuchs", 22, 13, "traurig" if f < SCHAUT + 10 else "sitzt")
    if f < SCHAUT:                                      # Sterne kreisen um den Kopf
        for k in range(3):
            w = f * 0.25 + k * 2.09
            bild.rechteck(round(25 + 5 * math.cos(w)), round(5 + 1.5 * math.sin(w)), 1 + (k == 0), 1, (255, 225, 80))


def extra(bild, f, leer):
    tuer(bild, f)
    hase(bild, f)
    fuchs(bild, f)
    platzer(bild, f, BUMS, 41, 9, (255, 210, 60), 6, 10)


bilder = szene("kammer", [], [eff("ausruf", MALT - 4, 10, 36, 0), eff("frage", BUMS + 22, 18, 33, 3), eff("ausruf", SCHAUT + 10, 14, 27, 0)], ende=ENDE, hinten=hinten, extra=extra)
