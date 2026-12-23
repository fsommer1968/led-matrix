"""Ein Stern ist vom Himmel gefallen, da leuchtet der kleine Bär mit der großen Lampe hinauf, und die Maus trägt den Stern auf dem Lichtstrahl wie auf einer Rampe wieder nach oben. Kaum hängt er, geht die Lampe aus, und sie zappelt in der Luft, da schickt der Stern ihr einen goldenen Strahl, auf dem rutscht sie zurück."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import NACHT, draussen, weich
from _figurinen import stern
from _gestalten import huepft, maus
from _manege import funkeln
from _raffen import gerafft
from _sammelsurium import baerchen
from _stell import mischen

NAME = "himmelsleiter"
TITEL = "Auf dem Lichtstrahl zum Himmel"
MODELL = "Opus 5.6"

BX, PLATZ, UNTEN = 6, (59, 3), (31, 11)                 # Bär, Platz des Sterns am Himmel, wo er landet
FAELLT, LIEGT, NIMMT, AN, STEIGT, OBEN, HAENGT = 14, 34, 46, 60, 70, 122, 130
FLACKERT, AUS, GOLD, RUTSCHT, ZURUECK, ENDE = 140, 150, 172, 180, 214, 254
STRAHL, STRAHL_D = (246, 246, 210), (126, 132, 150)
WARM, WARM_D = (255, 226, 110), (214, 140, 40)


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((12, 2), (27, 4), (41, 1)):
            b.setze(x, y, (150, 160, 210))


def mitte(x):
    """Mitte des Lichtstrahls in Spalte x."""
    return 10 - 3.4 * (x - 16) / 42


def band(b, x0, x1, hell, rand):
    """Lichtstrahl von Spalte x0 bis x1, nach oben hin breiter."""
    for x in range(x0, x1 + 1):
        hw = 0.6 + 0.9 * (x - 16) / 42
        o, u = round(mitte(x) - hw), round(mitte(x) + hw)
        b.rechteck(x, o, 1, u - o + 1, hell)
        if u - o > 1:
            b.setze(x, u, rand)


def oben(x):
    """Zeile, auf der die Füße stehen, wenn man in Spalte x auf dem Strahl geht."""
    return round(mitte(x) - 0.6 - 0.9 * (x - 16) / 42) - 1


def extra(bild, f, leer):
    # der Platz am Himmel ist leer
    if LIEGT - 6 <= f < HAENGT:
        for dx, dy in ((0, -2), (-2, -1), (2, -1), (-2, 2), (2, 2)):
            bild.setze(PLATZ[0] + dx, PLATZ[1] + dy, (70, 78, 130))
    # der Strahl der Taschenlampe
    flackert = FLACKERT <= f < AUS
    if AN <= f < FLACKERT or flackert and (f // 2) % 2 == 0:
        weit = 57 if f > AN + 10 else 16 + round(41 * weich(f, AN, AN + 10))
        c = STRAHL if not flackert else mischen(NACHT, STRAHL, 0.6)
        band(bild, 16, weit, c, STRAHL_D)
    if f >= GOLD:                                       # der Stern leuchtet zurück
        von = 57 - round(42 * weich(f, GOLD, RUTSCHT))
        if f < ZURUECK:
            band(bild, max(16, von), 57, WARM, WARM_D)
    # der kleine Bär mit der Lampe
    froh = f >= ZURUECK
    ruettelt = (f // 2) % 2 if AUS <= f < GOLD - 6 else 0
    by = 13 - (huepft(f, 2, 9) if froh else 0)
    baerchen(bild, BX, by, f, froh=froh, staunt=LIEGT - 4 <= f < AN - 12 or AUS <= f < GOLD + 6)
    # der Scheinwerfer steht auf seinem Fuß im Schnee
    x = 10 + ruettelt
    leuchtet = AN <= f < FLACKERT or flackert and (f // 2) % 2 == 0
    for dx, a, e in ((0, 9, 10), (1, 8, 11), (2, 8, 11), (3, 7, 12)):
        bild.rechteck(x + dx, a, 1, e - a + 1, (70, 130, 250))
    bild.rechteck(x + 4, 7, 2, 6, (255, 255, 220) if leuchtet else (150, 176, 226))
    bild.setze(x + 2, 12, (190, 200, 230))
    bild.rechteck(x + 1, 13, 3, 1, (190, 200, 230))
    # die Maus
    geht = False
    links = False
    if f < LIEGT + 4:
        mx, my, links = 22, 13, False
    elif f < NIMMT:
        mx, my = 22, 13 - huepft(f, 1, 8)
    elif f < AN - 3:                                    # sie holt den Stern
        mx, my, geht = 22 + 4 * weich(f, NIMMT, NIMMT + 8), 13, f < NIMMT + 8
    elif f < STEIGT:                                    # und springt hoch, bevor der Strahl unter ihr ankommt
        p = min(1, (f - AN + 3) / 11)
        mx, my = 26, 13 + (oben(26) - 13) * min(1, 1.6 * p) - 2.5 * math.sin(math.pi * p)
    elif f < OBEN:
        mx = 26 + 26 * (f - STEIGT) / (OBEN - STEIGT)
        my, geht = oben(mx), True
    elif f < AUS:
        mx, my = 52, oben(52)
    elif f < RUTSCHT:                                   # sie zappelt am Stern
        mx, my = 53 + ((f // 3) % 2 if f < GOLD else 0), oben(52) + (1 if (f // 3) % 2 and f < GOLD else 0)
    elif f < ZURUECK:
        p = weich(f, RUTSCHT, ZURUECK)
        mx = 53 - 33 * p
        my = oben(mx) if mx > 24 else oben(24) + (13 - oben(24)) * (24 - mx) / 4
        links = True
    else:
        mx, my, links = 20, 13 - huepft(f, 2, 8), f < ZURUECK + 12
    maus(bild, mx, my - (1 if geht and (f // 4) % 2 else 0), f, links=links, zu_=froh and (f // 8) % 2)
    if AUS <= f < GOLD:                                 # Pfoten am Stern, Beine in der Luft
        bild.setze(56, 3, (196, 200, 226))
        bild.setze(57, 3, (196, 200, 226))
    if RUTSCHT + 4 <= f < ZURUECK - 4:
        for k in range(3):
            bild.setze(round(mx) + 5 + 2 * k, my - 1 - (f + k) % 3, (255, 236, 170))
    # der Stern: fällt, wird getragen, hängt wieder
    if f < FAELLT:
        sx, sy = PLATZ
    elif f < LIEGT:
        p = ((f - FAELLT) / (LIEGT - FAELLT)) ** 1.4
        sx, sy = PLATZ[0] + (UNTEN[0] - PLATZ[0]) * p, PLATZ[1] + (UNTEN[1] - PLATZ[1]) * p
        for k in (1, 2, 3):                             # Schweif
            bild.setze(round(sx) + 3 + 2 * k, round(sy) - 1 - round(0.7 * k), (255, 236 - 40 * k, 150 - 30 * k))
    elif f < NIMMT:
        sx, sy = UNTEN
    elif f < OBEN:
        q = weich(f, NIMMT + 6, AN - 3)
        tx, ty = mx + 5, my - 3
        sx, sy = UNTEN[0] + (tx - UNTEN[0]) * q, UNTEN[1] + (ty - UNTEN[1]) * q
    elif f < HAENGT:
        q = weich(f, OBEN, HAENGT)
        sx, sy = mx + 5 + (PLATZ[0] - mx - 5) * q, my - 3 + (PLATZ[1] - my + 3) * q
    else:
        sx, sy = PLATZ
    matt = LIEGT <= f < HAENGT
    stern(bild, sx, sy, farbe=(214, 166, 70) if matt and f < NIMMT else (255, 220, 70))
    if LIEGT + 2 <= f < NIMMT:
        ausruf(bild, 22, 2)
    if AUS + 3 <= f < GOLD - 4:
        frage(bild, BX - 1, 0)
    if HAENGT <= f < FLACKERT:
        funkeln(bild, f, *PLATZ, weit=4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
