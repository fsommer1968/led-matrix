"""Am Morgen legen drei Pinguine ihre bunten Handtücher auf die Eisscholle, damit die Plätze besetzt sind, und springen ins Wasser. Da kommt das dicke Walross und legt sich quer über alle drei, und als sie wiederkommen, legen sie ihre Handtücher einfach auf seinen Bauch."""

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _raritaeten import WALROSS, liegepinguin
from _spielkiste import kleinpinguin
from _wunderkiste import spritzer
from _zutaten import zett

NAME = "handtuchscholle"
TITEL = "Besetzt!"
MODELL = "Opus 5.6"

HIMMEL, MEER, MEER_D = (250, 160, 120), (20, 96, 190), (14, 66, 150)
EIS, EIS_D = (236, 246, 255), (160, 200, 246)
TUECHER = ((255, 60, 90), (255, 220, 60), (70, 210, 120))
PLATZ = (20, 32, 44)                                    # auf dem Eis
RUECKEN = (26, 36, 46)                                  # auf dem Walross, das Gesicht bleibt frei
LEGT, RUNTER, WALR, LIEGT, HOCH, ENDE = 20, 62, 96, 134, 160, 254
WF = {"d": (190, 120, 104), "k": (24, 14, 34), "w": (255, 222, 196), "t": (255, 255, 246), "f": (150, 86, 84), "n": (120, 50, 70)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 4, MEER)
        b.rechteck(0, 15, 64, 1, MEER_D)
        for q in range(-3, 4):                          # die Sonne geht gerade auf
            h = (0, 2, 3, 3, 3, 2, 0)[q + 3]
            b.rechteck(3 + q, 12 - h, 1, h, (255, 240, 120))
        b.rechteck(11, 11, 43, 2, EIS)
        b.rechteck(13, 13, 39, 1, EIS_D)
        b.rechteck(17, 14, 30, 1, (90, 150, 226))


def tuch(b, x, y, c, rollt=1.0):
    """Handtuch, neun breit, mit weißen Fransen; rollt = wie weit es ausgerollt ist."""
    n = round(9 * rollt)
    b.rechteck(round(x) - 4, round(y), n, 1, c)
    if rollt < 1:
        b.rechteck(round(x) - 4 + n, round(y) - 1, 2, 2, c)
    else:
        b.setze(round(x) - 4, round(y), (255, 255, 255))
        b.setze(round(x) + 4, round(y), (255, 255, 255))


def extra(bild, f, leer):
    for k in range(6):                                  # Glitzern auf dem Wasser
        x = (k * 11 + f // 6) % 64
        if not 11 <= x <= 53:
            bild.rechteck(x, 13 + k % 2, 2, 1, (120, 190, 250))
    # das Walross schiebt sich von rechts auf die Scholle
    wx = 84 - 52 * weich(f, WALR, LIEGT)
    robbt = WALR <= f < LIEGT
    if f >= WALR:
        z = list(WALROSS)
        schlaf = f >= LIEGT + 6
        if schlaf:
            z[1] = z[1].replace("dkd", "fff")
        y = 10 - (1 if robbt and (f // 5) % 2 else 0) + round(5 * (1 - weich(f, WALR, WALR + 18)))
        mal(bild, wx, y, z, WF, links=True)
        if schlaf and f < HOCH + 6:
            zett(bild, f, 6, 2, (120, 70, 150))
    # Handtücher und Pinguine
    for n, (x, c) in enumerate(zip(PLATZ, TUECHER)):
        t = LEGT + 7 * n
        kommt = HOCH + 6 * n
        if t <= f < LIEGT and f < WALR + 60:
            if wx - 18 > x + 4 or f < WALR:             # was unter dem Walross liegt, sieht man nicht mehr
                tuch(bild, x, 10, c, min(1, (f - t) / 9))
        ab = RUNTER + 9 * (2 - n)                       # der rechte zuerst, so kreuzt niemand den anderen
        if f < ab:                                      # sie stehen auf ihrem Tuch
            kleinpinguin(bild, x - 1, 9 if f >= t else 10, f, froh=f >= t + 8, versatz=9 * n)
        elif f < ab + 16:                               # und hüpfen ins Wasser
            hx, hy = bogen((f - ab) / 16, x, 9, (5, 58, 59)[n], 15, 1.6)
            if hy < 13:
                kleinpinguin(bild, hx, hy, f, links=n == 0)
        elif f >= kommt:                                # wieder da: oben auf den Bauch
            q = min(1, (f - kommt) / 20)
            rx = RUECKEN[n]
            hx, hy = bogen(q, 59, 14, rx, 5, 1.0)
            if q >= 1:                                  # ein schmal gelegtes Handtuch und obendrauf der Pinguin
                bild.rechteck(rx - 3, 6, 7, 1, c)
                bild.setze(rx - 3, 6, (255, 255, 255))
                bild.setze(rx + 3, 6, (255, 255, 255))
                if f < kommt + 34:
                    kleinpinguin(bild, rx, 5, f, froh=True, versatz=7 * n)
                else:                                   # und jetzt wird gefaulenzt
                    liegepinguin(bild, rx, 5)
            else:
                if hy < 12:
                    kleinpinguin(bild, hx, max(5, hy), f, links=True)
    for n, x in enumerate((5, 58, 59)):
        spritzer(bild, x, 12, f - RUNTER - 9 * (2 - n) - 13, (232, 246, 255), 5, 1.6)
    if HOCH - 8 <= f < HOCH + 10:
        ausruf(bild, 57, 4, (220, 30, 60))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
