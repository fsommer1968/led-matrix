"""Der Fuchs läuft in Schlangenlinien durch den Schnee und bemerkt seine lange Pfotenspur, also fegt er sie mit dem buschigen Schwanz sauber weg und versteckt sich zufrieden hinter dem Schneehügel. Doch gefegt hat er dabei einen blanken blauen Weg, und dem läuft der Hund einfach Kurve für Kurve nach, bis er ihn findet."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import FUCHSF, WEISS, fuchs, hund
from _setzkasten import herzchen
from _stell import zu

NAME = "schwanzbesen"
TITEL = "Spuren verwischen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D, SPUR, BLANK, BLANK_H = (92, 164, 240), (240, 244, 255), (212, 224, 252), (110, 130, 190), (176, 214, 252), (130, 176, 236)
KOMMT, MERKT, ZURUECK, FEGT, WEG, HUND, FINDET, FROH, ENDE = 6, 46, 58, 72, 118, 128, 178, 188, 226
HX = 54


def kurve(x):
    """Zeile der Pfoten auf dem Schlangenweg."""
    return 13 + 1.7 * math.sin(x * 0.21)


def boden(b):
    b.rechteck(0, 0, 64, 6, HIMMEL)
    b.rechteck(0, 6, 64, 10, SCHNEE)
    b.rechteck(0, 6, 64, 1, WEISS)
    for x, y in ((6, 8), (22, 9), (38, 8), (14, 15), (30, 11)):
        b.rechteck(x, y, 4, 1, SCHNEE_D)


def huegel(b):
    for r in range(10):
        h = round(10 * math.sqrt(1 - ((9 - r) / 10) ** 2))
        b.rechteck(HX - h, 5 + r, 2 * h + 1, 1, WEISS)
        b.rechteck(HX + h - 2, 5 + r, 3, 1, (176, 196, 244))
    b.rechteck(HX - 9, 15, 20, 1, (176, 196, 244))


def extra(bild, f, leer):
    boden(bild)
    boden(leer)
    huegel(leer)
    # wo er gelaufen ist, sieht man Pfoten; wo er gefegt hat, ist es blank
    hin = wegpunkt(f, ((KOMMT, -8), (MERKT, 36)))
    if f < ZURUECK:
        fx = hin
    else:
        fx = wegpunkt(f, ((ZURUECK, 36), (FEGT, 4), (FEGT + 2, 4), (WEG - 12, 40), (WEG, 58)))
    spur_bis = min(38, hin + 2) if f < FEGT else 38
    blank_bis = -1 if f < FEGT else min(46, fx - 7)
    for x in range(0, 47):
        y = kurve(x)
        if x <= blank_bis or f >= WEG - 6 and x < 47:
            bild.rechteck(x, round(y) - 1, 1, 3, BLANK)
            if x % 8 in (2, 3, 4):
                bild.setze(x, round(y) + (0 if x % 16 < 8 else 1), BLANK_H)
        elif x <= spur_bis and x % 4 == 0:
            bild.rechteck(x, round(y) + (0 if x % 8 else 1), 2, 1, SPUR)
    # der Hund folgt genau den Kurven
    if f >= HUND:
        x = wegpunkt(f, ((HUND, -10), (FINDET, 32)))
        laeuft = f < FINDET
        hop = huepft(f, 2, 8) if f >= FROH else 0
        if laeuft:
            y = round(kurve(x + 4)) + 1
            hund(bild, x, y, f, laeuft=True)
            if (f // 5) % 2:                            # schnüffel, schnüffel
                for k in range(2):
                    bild.setze(round(x) + 9 + k, y - 5 + 2 * k, (90, 110, 170))
        else:
            hund(bild, 32, 14 - hop, f, zunge=True, froh=f >= FROH)
    # der Fuchs
    if f < ZURUECK:
        geht = KOMMT <= f < MERKT
        fuchs(bild, fx, round(kurve(fx)) + 1 if geht else 14, f, geht=geht, links=MERKT + 4 <= f)
        zeichen(bild, f, "ausruf", MERKT + 4, 14, 23, 0, (240, 50, 80))
    elif f < FEGT:
        fuchs(bild, fx, round(kurve(fx)) + 1, f, geht=True, links=True)
    elif f < WEG:                                       # der Schwanz fegt hin und her, der Schnee stiebt
        fuchs(bild, fx, round(kurve(min(46, fx))) + 1, f, geht=True, schwanz=(f // 3) % 2)
        if fx < 46:
            for k in range(6):
                u = (f + 2 * k) % 10
                bild.rechteck(round(fx) - 8 - u, 13 - (u * (10 - u)) // 5 + k % 2, 2, 2, WEISS if k % 2 else SPUR)
    huegel(bild)
    if f >= WEG:                                        # nur die Ohren und dann das Gesicht schauen heraus
        auf = 0 if f < FINDET else min(5, (f - FINDET) // 2)
        hop = huepft(f, 1, 8) if f >= FROH else 0
        kopf = ["f.......f", "ff.....ff", "fffffffff", "ffkfffkff" if not (zu(f, 50, 10) or f >= FROH and (f // 9) % 2) else "ffdfffdff", "wwffkffww", ".wwwwwww."]
        n = min(6, (2 if (f // 8) % 5 or auf else 1) + auf)
        for r in range(min(n, 6)):
            for q, c in enumerate(kopf[r]):
                if c != ".":
                    bild.setze(HX - 4 + q, 6 - n + r - hop, FUCHSF[c])
    zeichen(bild, f, "ausruf", FINDET, 12, 42, 0, (240, 50, 80))
    if f >= FROH + 4:
        herzchen(bild, 43, 0 + (f // 10) % 2)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
