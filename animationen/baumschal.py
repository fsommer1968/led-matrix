"""Die kleine Tanne zittert vor Kälte, da läuft das Kind mit einem langen roten Schal immer wieder um sie herum, bis sie von oben bis unten eingewickelt ist. Nun sieht sie aus wie ein geschmückter Christbaum und winkt zum Dank mit den Zweigen."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, weich

NAME = "baumschal"
TITEL = "Der Baumschal"
MODELL = "Opus 5.6"

HIMMEL = (10, 26, 84)
TANNE, TANNE_H, STAMM, SCHNEE = (0, 130, 55), (0, 175, 80), (150, 84, 30), (240, 245, 255)
SCHAL, SCHAL_H, AUGE, WEISS, WANGE = (235, 20, 45), (255, 190, 60), (10, 10, 20), (255, 255, 255), (255, 120, 120)
KIND = {"geht": [gestalt("kind_gelb", "geht", k)[0] for k in range(2)], "jubelt": [gestalt("kind_gelb", h)[0] for h in ("jubelt", "steht")]}
STEHT, KF = gestalt("kind_gelb", "steht")
TX = 34                                                 # Mitte der Tanne
HALB = (0, 1, 2, 3, 3, 4, 5, 5, 6, 7, 8)                # halbe Breite je Zeile, Zeile 1 bis 11
WINDUNG = (2, 8, 10)                                    # in diesen Zeilen liegt der Schal
KOMMT, LAEUFT, RUNDE, VORN, FERTIG, WARM, DANKT, ENDE = 22, 56, 34, 18, 142, 152, 172, 240
FLOCKEN = ((3, 0.16), (12, 0.2), (21, 0.17), (47, 0.19), (56, 0.16), (62, 0.21))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for k, (x, v) in enumerate(FLOCKEN):
            b.setze(x + round(math.sin(f * 0.1 + k)), (f * v + k * 4.7) % 14, SCHNEE)


def tanne(bild, f):
    zittert = (f // 2) % 2 if f < WARM and (f % 40 < 26 or f < LAEUFT) else 0
    wiegt = math.sin((f - DANKT) * 0.24) if f >= DANKT else 0
    x0 = TX + zittert
    bild.rechteck(x0 - 1, 12, 3, 2, STAMM)
    for k, h in enumerate(HALB):
        y = 1 + k
        x = x0 + round(wiegt * 1.6 * (10 - k) / 10)
        bild.rechteck(x - h, y, 2 * h + 1, 1, TANNE)
        bild.setze(x - h, y, TANNE_H)
        if k in (4, 7, 10):                             # die Zweigspitzen; zum Dank winken sie
            hoch = round(1.5 * abs(math.sin((f - DANKT) * 0.24 + k))) if f >= DANKT else 0
            for s in (-1, 1):
                bild.setze(x + s * (h + 1), y - hoch, TANNE if s > 0 else TANNE_H)
    return x0, wiegt


def band(bild, x, y, h, bis):
    """Eine Windung quer über die Tanne, links eine Zeile höher als rechts, so weit das Kind schon gelaufen ist."""
    for a in range(x - h, min(x + h, bis) + 1):
        bild.rechteck(a, y + (a > x), 1, 2, SCHAL)
        if (a - x) % 6 == 3:
            bild.setze(a, y + (a > x), SCHAL_H)


def schal(bild, f, x0, wiegt):
    for n, y in enumerate(WINDUNG):
        t = LAEUFT + n * RUNDE
        if f < t:
            break
        h = HALB[min(10, y)] + 1
        x = x0 + round(wiegt * 1.6 * (11 - y) / 10)
        vorn = f < t + VORN
        bis = round(kind(f)[0]) + 2 if vorn else 99
        band(bild, x, y, h, bis)
        if vorn and bis > x - h:                        # das lose Ende bis zur Hand
            a = min(x + h, bis)
            bild.linie(a, y + 1, bis, 10, SCHAL)
            bild.linie(a, y + 2, bis, 11, SCHAL)
    if f >= FERTIG:                                     # das Ende mit Fransen hängt herunter
        bild.rechteck(x0 + 6, 12, 2, 2, SCHAL)
        bild.rechteck(x0 + 6, 13, 2, 1, SCHAL_H)


def gesicht(bild, f, x0, wiegt):
    x = x0 + round(wiegt * 0.8)
    if f >= WARM:                                       # wohlig warm
        for ax in (x - 2, x + 1):
            bild.rechteck(ax, 5, 2, 1, AUGE)
        bild.rechteck(x - 1, 7, 3, 1, AUGE)
        bild.setze(x - 2, 6, WANGE)
        bild.setze(x + 2, 6, WANGE)
    else:
        for ax in (x - 2, x + 1):
            bild.rechteck(ax, 5, 2, 2, WEISS)
            bild.setze(ax + (0 if f < LAEUFT else 1), 6, AUGE)
    if f >= DANKT:                                      # wie ein richtiger Christbaum
        x = x0 + round(wiegt * 1.6)
        bild.rechteck(x - 1, 1, 3, 1, SCHAL_H)
        bild.rechteck(x, 0, 1, 3, SCHAL_H)


def kind(f):
    """Ort des Kindes: vorn läuft es nach rechts, hinter der Tanne zurück: x, vorn?, links?, läuft?"""
    if f < LAEUFT:
        return -8 + 28 * weich(f, KOMMT, LAEUFT - 6), True, False, KOMMT <= f < LAEUFT - 8
    if f < FERTIG:
        u = (f - LAEUFT) % RUNDE
        if u < VORN:
            return 20 + 26 * u / VORN, True, False, True
        return 46 - 26 * (u - VORN) / (RUNDE - VORN), False, True, True
    return 46 + 3 * weich(f, FERTIG, FERTIG + 8), True, True, False


def kind_zeichnen(bild, f):
    x, _, links, laeuft = kind(f)
    jubelt = f >= DANKT
    z = KIND["jubelt"][(f // 5) % 2] if jubelt else KIND["geht"][(f // 3) % 2] if laeuft else STEHT
    y = 13 - (round(2 * abs(math.sin((f - DANKT) * 0.26))) if jubelt else 0)
    bild.figur(round(x), y - len(z) + 1, z, KF, spiegeln=links)
    if f < LAEUFT:                                      # den Schal trägt es zusammengerollt herbei
        bild.rechteck(round(x) + 5, 9, 3, 3, SCHAL)
        bild.setze(round(x) + 6, 10, SCHAL_H)


def extra(bild, f, leer):
    vorn = kind(f)[1]
    if not vorn:
        kind_zeichnen(bild, f)
    x0, wiegt = tanne(bild, f)
    schal(bild, f, x0, wiegt)
    gesicht(bild, f, x0, wiegt)
    if vorn:
        kind_zeichnen(bild, f)


bilder = szene("kammer", [], [eff("herz", WARM + 4, 24, 20, 3)], ende=ENDE, hinten=hinten, extra=extra)
