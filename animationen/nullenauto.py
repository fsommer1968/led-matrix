"""Um Mitternacht springt die große Leuchtuhr auf lauter Nullen. Da hüpfen sie herunter und rollen davon, doch die Maus pfeift sie zurück, legt ein Brett darauf, setzt sich oben hin, und mit vier Nullen als Rädern saust sie ins neue Jahr."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _manege import note
from _raffen import gerafft
from _schelme import fahrtwind
from _strahlen import strahlen

NAME = "nullenauto"
TITEL = "Vier Nullen auf Rädern"
MODELL = "Opus 5.6"

NACHT, KASTEN, KASTEN_D = (16, 24, 92), (60, 50, 120), (34, 26, 78)
FARBEN = ((255, 90, 110), (255, 214, 60), (90, 220, 255), (140, 240, 120))
ZIFFER = {"0": [".yyy.", "yy.yy", "y...y", "y...y", "y...y", "yy.yy", ".yyy."], "2": ["yyyy.", "...yy", "....y", ".yyy.", "y....", "yy...", "yyyyy"],
          "3": ["yyyy.", "...yy", "....y", ".yyy.", "....y", "...yy", "yyyy."], "5": ["yyyyy", "y....", "yyyy.", "...yy", "....y", "...yy", "yyyy."],
          "9": [".yyy.", "yy.yy", "y...y", ".yyyy", "....y", "...yy", ".yyy."]}
PLATZ = (14, 21, 31, 38)                                # linke Spalten der vier Ziffern
NULL, HOPP, FAENGT, BRETT, SITZT, SAUST, ENDE = 34, 58, 104, 138, 152, 172, 254
WAGEN = (18, 25, 32, 39)                                # hier stehen sie als Räder


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def nullrad(b, x, y, w, c):
    """Rollende Null, 6 breit und 6 hoch, unterste Zeile y; ein heller Fleck läuft mit herum."""
    x, y = round(x), round(y)
    mal(b, x, y, [".cccc.", "cc..cc", "c....c", "c....c", "cc..cc", ".cccc."], {"c": c})
    px, py = x - 0.5 + 2.5 * math.cos(w), y - 2.5 + 2.5 * math.sin(w)
    b.setze(px, py, (255, 255, 255))
    b.setze(x - 0.5 - 2.5 * math.cos(w), y - 2.5 - 2.5 * math.sin(w), (255, 255, 255))


def extra(bild, f, leer):
    # die Leuchtuhr auf zwei Beinen
    weg = 0 if f < SAUST else 1.7 * (f - SAUST) * min(1, (f - SAUST) / 30 + 0.2)
    ux = -round(weg)
    bild.rechteck(ux + 11, 0, 36, 10, KASTEN)
    bild.rechteck(ux + 12, 1, 34, 8, KASTEN_D)
    for x in (13, 43):
        bild.rechteck(ux + x, 10, 2, 4, KASTEN)
    if (f // 6) % 2 or f >= HOPP:
        for y in (3, 6):
            bild.setze(ux + 28, y, (255, 240, 180))
    if f < HOPP + 26:
        text = "2359" if f < NULL else "0000"
        for n, (x, z) in enumerate(zip(PLATZ, text)):
            t = HOPP + 8 * (3 - n)
            if f < t:
                c = FARBEN[n] if f >= NULL else (255, 120, 60)
                blink = NULL <= f < NULL + 14 and (f // 3) % 2
                mal(bild, x + 2.5, 8, ZIFFER[z], {"y": (255, 255, 255) if blink else c})
    # die Nullen hüpfen herunter, rollen nach rechts davon und werden zurückgeholt
    for n in range(4):
        t = HOPP + 8 * (3 - n)                          # die rechte zuerst, dann haben alle Platz
        if f < t:
            continue
        if f < t + 12:
            x, y = bogen((f - t) / 12, PLATZ[n] + 3, 8, PLATZ[n] + 7, 13, 0.6)
            w = 0
        elif f < FAENGT:
            x = PLATZ[n] + 7 + (WAGEN[n] + 14 + n - PLATZ[n] - 7) * weich(f, t + 12, FAENGT)
            y, w = 13, x / 2.6
        elif f < SAUST:
            x = WAGEN[n] + (14 + n) * (1 - weich(f, FAENGT + 10, BRETT - 4))
            y, w = 13, x / 2.6
        else:
            x, y = WAGEN[n] + 8 * weich(f, SAUST, SAUST + 20), 13
            w = (x + weg) / 2.6
        nullrad(bild, x, y, w, FARBEN[n])
    vor = 8 * weich(f, SAUST, SAUST + 20)
    if f >= BRETT:                                      # das Brett fällt darauf
        p = min(1, (f - BRETT) / 8)
        bild.rechteck(round(14 + vor), round(-2 + 9 * p * p), 30, 1, (255, 170, 90))
    # die Maus
    if f < HOPP:
        maus(bild, 5, 13, f)
        if NULL <= f < NULL + 18:
            ausruf(bild, 6, 3)
    elif f < FAENGT:
        maus(bild, 5, 13 - (huepft(f, 1, 6) if f > HOPP + 14 else 0), f)
    elif f < SITZT:                                     # sie pfeift, und alle vier kommen zurück
        maus(bild, 5, 13 - (huepft(f, 1, 9) if f >= BRETT else 0), f, zu_=FAENGT <= f < FAENGT + 16)
        for k in range(2):
            u = f - FAENGT - 14 * k
            if 0 <= u < 13:
                note(bild, 9 + u // 3, 6 - u // 5, (255, 236, 120))
    elif f < SITZT + 14:
        x, y = bogen((f - SITZT) / 14, 5, 13, 24, 6, 1)
        maus(bild, x, max(4, y), f)
    else:
        maus(bild, 24 + vor, 6, f, zu_=f > SAUST and (f // 12) % 4 == 0)
    if f >= SAUST + 6:
        fahrtwind(bild, f, 18, 5, zeilen=3, weit=12)
        for n, (dt, x, y) in enumerate(((22, 52, 4), (40, 9, 4), (54, 57, 5))):
            strahlen(bild, f, SAUST + dt, x, y, ((255, 250, 210), FARBEN[n]), r=4, grund=NACHT, dauer=30)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
