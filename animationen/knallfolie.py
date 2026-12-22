"""Die Maus hat keine Raketen, aber eine lange Bahn Luftpolsterfolie, sie hüpft von Blase zu Blase, und bei jedem Plopp platzt über ihr ein kleines buntes Feuerwerk. Da kommt der Elefant und will auch einmal, stolpert und plumpst mitten auf die Folie, und alle übrigen Blasen knallen auf einmal."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _tiere import ELEFANT, ELEFANTF

NAME = "knallfolie"
TITEL = "Feuerwerk aus Luftpolsterfolie"
MODELL = "Opus 5.6"

NACHT = (20, 22, 84)
FOLIE, BLASE, BLASE_H, PLATT = (90, 120, 190), (150, 205, 250), (240, 250, 255), (70, 90, 150)
BUNT = ((255, 80, 110), (255, 205, 60), (110, 180, 255), (120, 235, 140), (225, 120, 255), (255, 140, 60))
BLASEN = [2 + 5 * k for k in range(9)]                  # linke Spalte jeder Blase
START, TAKT, ZAHL = 14, 20, 4                           # die Maus hüpft auf die ersten vier
KOMMT, WINKT, STOLPERT, PLUMPS, STAUNT, ENDE = 104, 118, 140, 154, 190, 252


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for k in range(ZAHL):
        t = START + TAKT * (k + 1)
        strahlen(bild, f, t, BLASEN[k] + 9, 4, ((255, 250, 210), BUNT[k]), 3, NACHT, 18)
    for n in range(7):                                  # der große Knall auf der ganzen Breite
        for runde in range(3):
            t = PLUMPS + 2 + 3 * ((n * 3) % 7) + 30 * runde
            if runde == 0 or (n + runde) % 2:
                strahlen(bild, f, t, 5 + 9 * n, (3, 5, 4)[n % 3], ((255, 250, 210), BUNT[(n + runde) % 6]), 4 if runde else 5, NACHT, 26)


def extra(bild, f, leer):
    # die Folie mit ihren Blasen
    bild.rechteck(1, 13, 46, 1, FOLIE)
    for k, x in enumerate(BLASEN):
        geplatzt = f >= START + TAKT * (k + 1) if k < ZAHL else f >= PLUMPS + abs(k - 6)
        if geplatzt:
            bild.rechteck(x, 13, 4, 1, PLATT)
        else:                                           # eine runde Luftblase mit Glanz
            bild.rechteck(x, 12, 4, 2, BLASE)
            bild.rechteck(x + 1, 11, 2, 1, BLASE)
            bild.setze(x + 1, 12, BLASE_H)
    # die Maus hüpft von Blase zu Blase
    if f < START:
        x, y = -6 + 5 * weich(f, 0, START), 13
        x = max(-6, x)
    elif f < START + TAKT * ZAHL:
        k = (f - START) // TAKT
        p = ((f - START) % TAKT) / TAKT
        von = BLASEN[k - 1] + 2 if k else -1
        ziel = BLASEN[k] + 2
        x, y = von + (ziel - von) * p, 12 - 20 * p * (1 - p) + (1 if k == 0 and p < 0.2 else 0)
    else:
        x, y = BLASEN[ZAHL - 1] + 2, 12
        x -= 6 * weich(f, KOMMT + 6, WINKT)
        if WINKT <= f < PLUMPS:
            y -= huepft(f, 2, 7)
    if f >= PLUMPS:                                     # der Plumps wirft sie hoch
        u = f - PLUMPS
        y = 12 - (round(5 * math.sin(u / 16 * math.pi)) if u < 16 else huepft(f, 2, 9) if f > STAUNT else 0)
    maus(bild, x + 0.5, round(y), f, links=False, schal=(255, 90, 90), zu_=f > STAUNT and (f // 9) % 2 == 1)
    # der Elefant
    if f >= KOMMT:
        z = list(ELEFANT)
        ex, ey = 78 - 23 * weich(f, KOMMT, STOLPERT), 13
        froh = f > STAUNT
        if f < STOLPERT and (f // 5) % 2:
            z[-2], z[-1] = "...bbb..bbb..bb.", "...ddd..ddd....."
        if zu(f, 44, 12) or froh and (f // 9) % 2:
            z[3] = z[3].replace("k", "b")
        if STOLPERT <= f < PLUMPS:                      # er rutscht aus und fliegt hoch
            p = (f - STOLPERT) / (PLUMPS - STOLPERT)
            ex = 55 - 19 * p
            ey = 13 - round(3 * math.sin(p * math.pi))
        elif f >= PLUMPS:                               # und sitzt auf dem Po
            ex = 36
            z = z[:9] + ["bbbbbbbbbbb..bb.", "dddddd.ddd......"]
            if froh:
                z[4], z[5], z[6] = "bbbbbeeeeebbbbbb", "b.bbbeeeeebbbzbb", "b.bbbbeeebbbzzbb"
            ey = 13 - (1 if f < PLUMPS + 4 else 0) - (huepft(f, 1, 9) if froh else 0)
        mal(bild, ex, ey, z, ELEFANTF, links=True)
    if WINKT <= f < PLUMPS:
        ausruf(bild, 5, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)
