"""Die Maus zieht den Schlitten, auf dem der dicke Elefant sitzt, doch er rührt sich nicht vom Fleck. Da stößt sich der Elefant hinter ihrem Rücken heimlich mit dem Rüssel ab, und sie zieht ihn mühelos durch den Schnee, der Hase staunt, die Maus zeigt stolz ihre Muskeln, und der Elefant zwinkert."""
from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import draussen, weich
from _figurinen import hase
from _flohmarkt import strecke, tanne
from _form import mal
from _fundus import elefant, faden
from _gestalten import maus
from _raffen import gerafft
from _truhe import MVF

NAME = "starke_maus"
TITEL = "Die stärkste Maus der Welt"
MODELL = "Opus 5.6"

HIMMEL = (22, 44, 116)
EX, MX, HX = 22, 46, 59                                 # Elefant, Maus, Hase
MUEDE, DREHT, STOESST, HALT, STOLZ, ENDE = 56, 74, 84, 196, 206, 254
TAKT = 28
STARK = (["...aa...aa...", "...aabbbaa...", "bb..bkbkb..bb", "bb..bbabb..bb", "bbbbbbbbbbbbb", "....bbbbb....", "....bbbbb....", "....bb.bb...."],
         ["...aa...aa...", "bb.aabbbaa.bb", "bb..bkbkb..bb", "bb..bbabb..bb", ".bbbbbbbbbbb.", "....bbbbb....", "....bbbbb....", "....bb.bb...."])


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def fahrt(f):
    """Gefahrene Spalten: mit jedem Stoß geht es ein Stück voran, zum Schluss läuft der Schlitten aus."""
    s = 0.0
    for k in range(4):
        s += 17 * weich(f, STOESST + 4 + k * TAKT, STOESST + 4 + (k + 1) * TAKT + 2)
    return s


ZIEL = fahrt(ENDE)


def extra(bild, f, leer):
    s = fahrt(f)
    faehrt = STOESST + 4 <= f < HALT
    strecke(bild, s, [(ort, lambda b, x: tanne(b, x, 13, (34, 78, 130), (40, 60, 120))) for ort in (6, 37, 70, 97)])
    for k in range(7):                                  # Spuren im Schnee zeigen die Fahrt
        bild.rechteck(round((k * 11 - s) % 77) - 6, 15, 4, 1, (170, 186, 230))
    # der Schlitten
    bild.rechteck(10, 11, 24, 1, (240, 60, 76))
    for x in (14, 28):
        bild.rechteck(x, 12, 1, 1, (255, 210, 90))
    bild.rechteck(9, 13, 25, 1, (255, 210, 90))
    bild.setze(34, 12, (255, 210, 90))
    bild.setze(35, 11, (255, 210, 90))
    # die Maus zieht
    zieht = f < MUEDE or STOESST <= f < HALT
    stolz = f >= STOLZ
    if stolz:
        auf = (f // 9) % 2                              # sie lässt die Muskeln spielen
        mal(bild, MX + 0.5, 13, STARK[auf], {**MVF, "b": (196, 200, 226)})
        for v in (-1, 1):
            if auf:
                bild.rechteck(MX + 6 * v - (v < 0), 3, 2, 1, (255, 226, 90))
        for x, y in ((36, 11), (37, 12), (37, 13)):     # das Seil liegt im Schnee
            bild.setze(x, y, (255, 236, 190))
    else:
        ruck = 1 if f < MUEDE and (f // 3) % 3 == 0 else 0
        geht = zieht and (f // 3) % 2
        mx = MX + (ruck if f < MUEDE else 0)
        # das Seil: straff, wenn sie zieht
        if zieht:
            faden(bild, 36, 11, mx - 3, 11, (255, 236, 190))
        else:
            for x, y in ((36, 11), (37, 12), (38, 13), (39, 13), (40, 13), (41, 12), (42, 11)):
                bild.setze(x, y, (255, 236, 190))
        maus(bild, mx, 13 - geht, f, zu_=f < MUEDE and (f // 9) % 3 == 1 or MUEDE + 4 <= f < DREHT + 4)
        if 14 < f < DREHT + 6:
            tropfen(bild, f, mx + 1, 7)
    # der Elefant: erst schaut er ihr zu, dann dreht er sich um und stößt sich ab
    links = DREHT <= f < HALT - 4
    if not links:
        ruessel = [(0, 0), (0, 2), (0, 4)]
        zwinkert = f >= STOLZ and (f // 14) % 3 == 1
        elefant(bild, EX, 10, f, ruessel, zu_=zwinkert)
    else:
        u = (f - STOESST) / TAKT
        if u < 0 or u >= 4:
            ruessel = [(0, 0), (1, 2), (1, 5)]
        else:
            v = u % 1
            if v < 0.3:                                 # vorn aufsetzen
                q = v / 0.3
                ruessel = [(0, 0), (2, 2), (1 + 2 * q, 5 + 3 * q)]
            elif v < 0.7:                               # abstoßen
                q = (v - 0.3) / 0.4
                ruessel = [(0, 0), (2 + 3 * q, 3), (3 + 7 * q, 8)]
            else:                                       # zurückholen
                q = (v - 0.7) / 0.3
                ruessel = [(0, 0), (5 - 3 * q, 3 - q), (10 - 9 * q, 8 - 3 * q)]
        elefant(bild, EX, 10, f, ruessel, links=True)
    # der Hase staunt
    hx = 66 + (ZIEL - s) if s > 0 else 200
    hx = min(hx, 200)
    if hx < 72:
        hase(bild, hx - 7, 13, f, links=True, versatz=20)
        if HALT <= f < STOLZ + 30:
            ausruf(bild, HX, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
