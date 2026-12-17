"""Zwei Rentiere vertreiben sich das Warten vor dem Schlitten mit Bockspringen und hüpfen abwechselnd übereinander hinweg. Als der Weihnachtsmann ruft, drehen sie sich mitten im Sprung um, landen mit dem letzten Satz genau an ihren Plätzen vor dem Schlitten, und schon geht die Fahrt los."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "rentier_bocksprung"
TITEL = "Bockspringen"
MODELL = "Opus 5.5"

STEHT = gestalt("rentier")[0]
BOCK = ["e.........a.", "ebbbbbbbbaa.", ".bbbbbbbbbcd", ".b.b..b.bbb.", ".b.b..b.b..."]
FLUG = ["......a.a.a", ".......aaa.", ".......bbb.", ".......bcbd", "e......bb..", "ebbbbbbff..", ".bbbbbbbg..",
        ".bb....bb.."]
BASIS = dict(gestalt("rentier")[1])
ROT = dict(BASIS)
BLAU = dict(BASIS, f=(0, 150, 255))
ZUEGEL = (255, 190, 0)
P1, P2, MITTE, RECHTS = 16, 28, 40, 52              # linke Kanten: Plätze vor dem Schlitten und Spielplätze
RUF, ZURUECK, ANGESPANNT, ABFLUG = 96, 104, 176, 198
# Sprünge: (Start, Springer, von, nach, Bock-Kante, Bock schaut links?, Wende in der Luft?)
SPRUENGE = [(22, "a", P1, MITTE, P2, False, False), (52, "b", P2, RECHTS, MITTE, False, False),
            (112, "b", RECHTS, P2, MITTE, True, True), (142, "a", MITTE, P1, P2, False, True)]
DAUER = 14


def lage(f, wer):
    """(linke Kante, Fußzeile, Haltung, schaut links?) eines Rentiers im Bild f."""
    x, links = (P1, False) if wer == "a" else (P2, False)
    haltung, fuss = "steht", 13
    for t, springer, von, nach, bock, bock_links, wende in SPRUENGE:
        if f < t - 6:
            break
        if springer == wer:
            if f < t:
                continue
            if f < t + DAUER:
                p = (f - t) / DAUER
                x = von + (nach - von) * p
                fuss = 13 - min(5.0, 9 * math.sin(math.pi * p))
                links = nach < von
                if wende and p >= 0.5:
                    links = not links
                return round(x), round(fuss), "flug", links
            x, links = nach, (nach < von) != wende
        else:
            if f < t + DAUER + 4:
                return bock, 13, "bock", bock_links
    if wer == "b" and ZURUECK <= f < SPRUENGE[2][0]:
        links = True
    if wer == "a" and ZURUECK <= f < SPRUENGE[3][0]:
        links = True
    return x, fuss, haltung, links


def team(bild, f, dx, dy):
    """Schlitten mit Weihnachtsmann, angespannte Rentiere und Zügel, um (dx, dy) verschoben."""
    bild.figur(1 + dx, 4 + dy, *gestalt("weihnachtsschlitten"))
    bild.linie(13 + dx, 9 + dy, P2 + 8 + dx, 9 + dy, ZUEGEL)
    for x, farben in ((P1, ROT), (P2, BLAU)):
        bild.figur(x + dx, 4 + dy, FLUG if dy else STEHT, farben)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    if f >= ANGESPANNT:
        u = max(0, f - ABFLUG)
        team(bild, f, round(u * u / 10), -round(u * 0.2))
        if u:
            for k in range(1, 4):                       # Funkenspur hinter dem Schlitten
                if (f + k) % 3:
                    bild.setze(round(u * u / 10) - 2 * k + 1, 12 - round(u * 0.2) + k, (255, 220, 120))
        return
    bild.figur(1, 4, *gestalt("weihnachtsschlitten"))
    if RUF <= f < RUF + 14:                             # Rufen: Schallbögen vor dem Mund
        for k in range(3):
            if (f - RUF) // 2 >= k:
                bild.linie(10 + 2 * k, 6 - k, 10 + 2 * k, 8 + k, (255, 230, 120))
                bild.setze(9 + 2 * k, 5 - k, (255, 230, 120))
                bild.setze(9 + 2 * k, 9 + k, (255, 230, 120))
    stuecke = []
    for wer, farben in (("a", ROT), ("b", BLAU)):
        x, fuss, haltung, links = lage(f, wer)
        zeilen = {"steht": STEHT, "bock": BOCK, "flug": FLUG}[haltung]
        stuecke.append((haltung == "flug", x, fuss - len(zeilen) + 1, zeilen, farben, links))
    for _flug, x, y, zeilen, farben, links in sorted(stuecke, key=lambda s: s[0]):
        bild.figur(x, y, zeilen, farben, spiegeln=links)


bilder = szene("kammer", [],
    [eff("ausruf", RUF, 14, 2, 0), eff("ausruf", RUF + 4, 10, 46, 0), eff("herz", ANGESPANNT + 4, 22, 28, 3)],
    ende=240, extra=extra, hinten=hinten)
