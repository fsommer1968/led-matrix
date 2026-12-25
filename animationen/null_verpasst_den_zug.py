"""Der kleine Zug bringt die Zahlen, auf dem ersten Wagen steht die 3, auf dem zweiten die 2 und auf dem dritten die 1, doch der letzte Wagen ist leer. Die Maus auf der Lok schaut sich ratlos um. Da kommt die Null angerollt, sie hat den Zug verpasst, sie rollt schneller und schneller und hüpft auf ihren Platz, und das Feuerwerk platzt."""
import math

from szene import szene
from _beiwerk import frage
from _brotdose import himmelsfeuer, ziffer
from _form import mal
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft

NAME = "null_verpasst_den_zug"
TITEL = "Der letzte Wagen ist leer"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
#      Lok, 10 breit und 7 hoch, fährt nach links
LOK = [".y...rrrrr", ".y...rLLr.", "yyy..rLLr.", "bbbbbbbbbb", "bbbbbbbbbb", "GbbbbbbbbB", ".ww.ww.ww."]
LF = {"y": (255, 206, 60), "r": (240, 60, 76), "L": (255, 236, 150), "b": (70, 150, 250), "B": (40, 100, 200), "G": (255, 255, 255), "w": (214, 220, 244)}
WAGEN = ((14, "3", (255, 90, 110)), (22, "2", (255, 214, 60)), (30, "1", (110, 220, 255)), (38, "0", (130, 240, 130)))
HOLZ, RAD = (196, 116, 80), (214, 220, 244)
HAELT, RATLOS, ROLLT, SPRINGT, SITZT, ENDE = 52, 66, 98, 150, 164, 262
FEUER = ((168, 55, 5, 5, (255, 90, 120)), (190, 52, 6, 5, (255, 214, 60)), (212, 58, 5, 5, (110, 220, 255)), (232, 53, 5, 5, (255, 130, 220)))


def rollnull(b, x, y, winkel, farbe):
    """Die Null als dickes Oval um (x, y), im Rollen gedreht."""
    k, s = math.cos(winkel), math.sin(winkel)
    for py in range(math.floor(y) - 4, math.ceil(y) + 5):
        for px in range(math.floor(x) - 4, math.ceil(x) + 5):
            u, v = (px - x) * k + (py - y) * s, (py - y) * k - (px - x) * s
            if (u / 2.9) ** 2 + (v / 3.8) ** 2 <= 1 and (u / 1.1) ** 2 + (v / 2.0) ** 2 > 1:
                b.setze(px, py, farbe)


def extra(bild, f, leer):
    winternacht(bild, leer, ((27, 1), (47, 2)), HIMMEL)
    himmelsfeuer(bild, f, FEUER, HIMMEL)
    weg = round(wegpunkt(f, ((4, 66), (HAELT, 0))))
    faehrt = 4 < f < HAELT - 4
    # Schienen im Schnee
    for x in range(0, 64, 4):
        bild.setze(x, 14, (150, 168, 226))
    froh = f >= SITZT
    wippt = huepft(f, 1, 9) if froh else 0
    # die Lok mit der Maus auf dem Dach
    mal(bild, 5 + weg, 13, LOK, LF)
    if faehrt and (f // 3) % 2:
        for x in (1, 4, 7):
            bild.setze(x + weg, 13, HIMMEL)
    schaut = RATLOS - 10 <= f < SITZT
    maus(bild, 7 + weg, 6 - (huepft(f, 1, 8) if froh else 0), f, links=not schaut and not froh, schal=(255, 80, 110))
    for k in range(3 if f < HAELT else 0):              # Dampf aus dem Schlot
        u = (f % 10) / 10 + k
        bild.setze(1 + weg + (round(u) % 2), 5 - round(u * 1.6), (206, 212, 244))
    # die Wagen mit den Zahlen
    for x, z, c in WAGEN:
        bild.rechteck(x + weg - 3, 11, 7, 2, HOLZ)
        bild.rechteck(x + weg - 4, 12, 1, 1, RAD)
        bild.rechteck(x + weg - 2, 13, 2, 1, RAD)
        bild.rechteck(x + weg + 1, 13, 2, 1, RAD)
        if z != "0":
            ziffer(bild, z, x + weg, 10 - wippt, c)
        elif froh:
            ziffer(bild, z, x, 10 - wippt, c)
    x, _, c = WAGEN[3]
    if RATLOS <= f < ROLLT + 30:                        # auf dem leeren Wagen steht nur ein Fragezeichen
        frage(bild, WAGEN[3][0] - 1, 5)
    # die Null rollt heran, eiernd und immer schneller, und hüpft auf ihren Wagen
    if ROLLT <= f < SPRINGT:
        p = (f - ROLLT) / (SPRINGT - ROLLT)
        nx = 70 - 22 * p ** 1.6
        w = -(70 - nx) / 3.1
        y = 10.5 - 0.6 * abs(math.sin(w))
        rollnull(bild, nx, y, w, c)
        if p > 0.4:
            for k in range(3):
                bild.rechteck(round(nx) + 6 + (f + 3 * k) % 4, 8 + 2 * k, 3, 1, (150, 168, 226))
    elif SPRINGT <= f < SITZT:
        p = (f - SPRINGT) / (SITZT - SPRINGT)
        nx = 48 + (x - 48) * p
        rollnull(bild, nx, 10.5 - 3.5 * p - 3.6 * math.sin(math.pi * p), -7.1 - p * (3 * math.pi - 7.1), c)
    schneestaub(bild, x, 12, f - SITZT, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 204)
