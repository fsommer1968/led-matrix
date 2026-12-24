"""Von dem Türchen kippt die große 7 herunter, und auf einmal ist sie eine Rutsche mit einer Leiter. Die Mäuse klettern hinauf und sausen hinunter, eine nach der anderen, da will der kleine Bär auch. Unter ihm klappt die 7 zusammen, und als sie wieder auf dem Türchen steht, ist sie eine 1."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import zittern
from _form import strich
from _fundstuecke import drehpunkt
from _gestalten import huepft, maus
from _krimskrams import baersitzt, schneestaub, wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import SCHATTEN, SCHNEE, nacht, tuerchen

NAME = "siebenrutsche"
TITEL = "Rutschpartie auf der Sieben"
MODELL = "Opus 5.6"

GELB = (255, 214, 60)
STERNE = ((27, 2), (38, 1), (50, 4), (60, 1))
G = math.radians
LAUF, STIEL = 7, 11                                   # Länge des Balkens und des schrägen Strichs
KIPPT, STEHT = 22, 44
M1, M2, BAER, KRACH, HEIM, OBEN, ENDE = 48, 92, 136, 176, 210, 234, 270
RX, RY = 28, 8                                          # hier ist oben an der Rutsche die Ecke


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def sieben(b, cx, cy, wb, ws, lb=LAUF, farbe=GELB, stiel=STIEL):
    """Ecke bei (cx, cy); wb und ws sind die Winkel von Balken und Strich in Grad."""
    bx, by = drehpunkt(cx, cy, lb, G(wb))
    sx, sy = drehpunkt(cx, cy, stiel, G(ws))
    strich(b, [(bx, by), (cx, cy)], farbe, 2)
    strich(b, [(cx, cy), (sx, sy)], farbe, 2)


def rutscht(p):
    """Ort der Füße auf der Rutsche, p = 0 (oben) bis 1 (unten)."""
    return RX + 1.5 + 11 * p, RY - 1 + 5 * p


def rutscher(b, f, t, farbe, ziel, versatz):
    """Eine Maus kommt hinter dem Türchen hervor, klettert hinauf, rutscht und bleibt rechts stehen."""
    u = f - t
    if u < 0:
        return
    if u < 12:
        maus(b, -3 + 27 * u / 12, 13, f, schal=farbe, versatz=versatz)
    elif u < 24:
        maus(b, 24, 13 - 6 * (u - 12) / 12, f, schal=farbe, versatz=versatz)
    elif u < 30:
        maus(b, 24 + 5.5 * (u - 24) / 6, 7, f, schal=farbe, versatz=versatz)
    elif u < 42:
        x, y = rutscht(((u - 30) / 12) ** 1.4)
        maus(b, x, y, f, schal=farbe, versatz=versatz)
    else:
        x = 40.5 + (ziel - 40.5) * weich(u, 42, 54)
        froh = u < 80 or f >= OBEN + 8
        maus(b, x, 13 - (huepft(f, 2, 9, versatz) if froh and u > 54 else 0), f, links=u > 56, schal=farbe, versatz=versatz)


def extra(bild, f, leer):
    u = f - BAER
    tuerchen(bild, 1, 20)
    # die Sieben: am Türchen, im Fallen, als Rutsche, zusammengeklappt, wieder am Türchen
    if f < KIPPT:
        sieben(bild, 14, 2, 180, 116)
    elif f < STEHT:
        p = (f - KIPPT) / (STEHT - KIPPT)
        q = p * p
        w = -90 * min(1, p * 1.15)
        sieben(bild, 14 + (RX - 14) * p, 2 + (RY - 2) * q, 180 + w, 116 + w)
    elif f < KRACH:
        z = zittern(f) if u >= 30 else 0
        sieben(bild, RX + z, RY, 90, 28)
    elif f < HEIM - 14:                                     # der Balken klappt um, alles liegt flach da
        p = min(1, (f - KRACH) / 6)
        sieben(bild, RX, RY + 5 * p, 90 - 125 * p, 28 * (1 - p), LAUF - 2.5 * p)
    elif f < HEIM + 8:                                  # sie richtet sich auf: jetzt ist sie eine Eins
        p = weich(f, HEIM - 14, HEIM - 2)
        sieben(bild, RX - 1 * p, 13 - 10 * p, -35 + 170 * p, 90 * p, LAUF - 2.5, stiel=STIEL - 1 + p)
    else:                                               # und hüpft zurück auf das Türchen
        p = weich(f, HEIM + 8, OBEN)
        sieben(bild, RX - 1 + (12 - RX) * p, 3 - round(2 * math.sin(math.pi * p)) - (p >= 1), 135, 90, LAUF - 2.5)
    bild.rechteck(0, 14, 64, 1, SCHNEE)                 # was unten übersteht, steckt im Schnee
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    if f >= KRACH:
        schneestaub(bild, 34, 13, f - KRACH, 9, dauer=12)
    # alle kommen von links am Türchen vorbei zur Leiter
    rutscher(bild, f, M1, (90, 200, 255), 59, 0)
    rutscher(bild, f, M2, (255, 90, 170), 51, 5)
    if 0 <= u < 12:
        baerchen(bild, -4 + 27 * u / 12, 13, f, geht=True)
    elif 12 <= u < 24:
        baerchen(bild, 23, 13 - 6 * (u - 12) / 12, f)
    elif 24 <= u < 30:
        baerchen(bild, 23 + 7 * (u - 24) / 6, 7, f)
    elif 30 <= u < KRACH - BAER:
        baerchen(bild, 30 + zittern(f), 7, f, staunt=True)
    elif f >= KRACH:
        x = wegpunkt(f, ((KRACH, 33), (KRACH + 6, 35), (HEIM - 24, 35), (HEIM - 14, 42)))
        if f < KRACH + 6:
            baerchen(bild, x, 7 + 6 * (f - KRACH) / 6, f, staunt=True)
        elif f < HEIM - 24:                             # er sitzt verdutzt auf der platten Sieben
            baersitzt(bild, x, 12, f)
        else:
            baerchen(bild, x, 13, f, staunt=f < OBEN + 6 and f >= OBEN - 6, froh=f >= OBEN + 6)
    if 0 <= f - OBEN < 14:
        ausruf(bild, 42, 1)
    schneestaub(bild, 34, 13, f - STEHT, 8, dauer=10)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
