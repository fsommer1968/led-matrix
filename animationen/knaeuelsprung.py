"""Zwei Huskys schlafen eng aneinandergekuschelt im Schnee, da kommt der kleine Welpe angelaufen und springt mit einem großen Satz mitten hinein. Die beiden fahren erschrocken auseinander, kommen aber gleich zurück und rollen sich wieder zusammen, diesmal mit dem Welpen in der Mitte."""
import math

from szene import P, R, L, eff, fig, gestalt, schnarchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "knaeuelsprung"
TITEL = "Mitten ins Knäuel"
MODELL = "Opus 5.5"

WEISS = (235, 240, 255)
HELL = {"a": (84, 90, 118), "b": (134, 141, 172), "c": WEISS, "d": (0, 200, 255)}
DUNKEL = {"a": (72, 84, 124), "b": (72, 84, 124), "c": WEISS}
LIEGT = [".....a.a", ".....bbb", "cbbbbcac", "bbbbbccc"]          # liegender Husky, Augen zu, Kopf rechts
KLEIN = dict(HELL, b=(175, 182, 212))                # der Welpe ist kleiner und heller
WELPE = [["...a.a", "c..cdc", ".bbbcc", ".c..c."], ["...a.a", "c..cdc", ".bbbcc", "..cc.."]]
WELPE_LIEGT = ["...a.a", "c..cac", "bbbbcc"]
SPRINGT, LANDET, AUSEINANDER, ZURUECK, DA = 72, 84, 100, 124, 150
WELPE_WEG = [(40, -7, 12), (SPRINGT, 12, 12), (LANDET, 29, 8), (LANDET + 6, 29, 12), (DA, 29, 12)]
DUNKEL_WEG = [(LANDET, 21), (AUSEINANDER, 1), (ZURUECK, 1), (DA, 21)]
HELL_WEG = [(LANDET, 36), (AUSEINANDER, 55), (ZURUECK, 55), (DA, 36)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def stehend(bild, f, name, weg, nach_aussen_links):
    """Läuft erst nach außen, schaut dann zurück und läuft wieder zur Mitte."""
    x = round(pfad(f, [(t, x, 0) for t, x in weg])[0])
    laeuft = LANDET <= f < AUSEINANDER or ZURUECK <= f < DA
    links = nach_aussen_links if f < AUSEINANDER + 4 else not nach_aussen_links
    zeilen, farben = gestalt(name, "geht" if laeuft else "steht", (f // 3) % 2 if laeuft else 0)
    bild.figur(x, 13 - len(zeilen), zeilen, farben, spiegeln=links)


def extra(bild, f, leer):
    if f < LANDET:                                      # das Knäuel: hinten der dunkle, vorn der helle Husky
        bild.figur(26, 7, LIEGT, DUNKEL, spiegeln=True)
        bild.figur(30, 9, LIEGT, HELL)
        if f < 70:
            schnarchen(bild, f, 36, 2)
    elif f < DA:
        stehend(bild, f, "husky_dunkel", DUNKEL_WEG, True)
        stehend(bild, f, "husky", HELL_WEG, False)
    else:                                               # wieder zusammengerollt, der Welpe in der Mitte
        bild.figur(21, 9, LIEGT, DUNKEL)
        bild.figur(36, 9, LIEGT, HELL, spiegeln=True)
        bild.figur(29, 10, WELPE_LIEGT, KLEIN)
        if f > DA + 16:
            schnarchen(bild, f, 34, 3)
    if 40 <= f < DA:
        x, y = pfad(f, WELPE_WEG)
        if SPRINGT <= f < LANDET:                       # großer Satz mitten hinein
            y -= 6 * math.sin(math.pi * (f - SPRINGT) / (LANDET - SPRINGT))
        zeilen = WELPE[(f // 3) % 2 if f < SPRINGT else 0]
        bild.figur(round(x), round(y) - len(zeilen) + 1, zeilen, KLEIN)


bilder = szene("kammer", [],
    [eff("ausruf", LANDET, 14, 22, 0), eff("ausruf", LANDET, 14, 41, 0), eff("stern", LANDET, 8, 31, 5),
     eff("stern", LANDET + 4, 8, 36, 3), eff("frage", AUSEINANDER + 2, 22, 32, 0), eff("herz", DA + 30, 40, 31, 2)],
    ende=240, extra=extra, hinten=hinten)
