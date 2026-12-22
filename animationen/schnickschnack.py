"""Auf dem Teller liegt der letzte Krapfen, Maus und Kater spielen darum Schere, Stein, Papier, zweimal zeigen beide dasselbe, beim dritten Mal gewinnt die Maus. Da taucht der Krake auf und zeigt mit drei Armen alles zugleich, und am Ende wird der Krapfen geteilt."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zimmer, zu
from _strahlen import strahlen
from _truhe import Ausschnitt, katersitzt, mausvorn

NAME = "schnickschnack"
TITEL = "Schere, Stein, Papier"
MODELL = "Opus 5.6"

WAND = (30, 40, 104)
GRAU, FELL, KRAKE = (200, 204, 230), (255, 150, 50), (190, 100, 245)
# große Hände, zur Mitte hin gestreckt
STEIN = [".hhhh.", "hhhhhh", "hdhdhh", "hhhhhh", ".hhhh."]
PAPIER = [".h.h.h.", ".h.h.h.", "hh.h.h.", ".hhhhhh", ".hhhhhh", "..hhhh."]
SCHERE = ["h...h..", ".h..h..", ".h.h...", "..hhhh.", "..hhhhh", "...hhh."]
MX, KX, TELLER = 7, 56, 32
RUNDE1, RUNDE2, RUNDE3, JUBEL, KRAKEN, ZEIGT, TEILT, FEST, ENDE = 14, 50, 86, 112, 126, 144, 178, 196, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):                              # Tischchen mit Teller
        b.rechteck(TELLER - 7, 11, 15, 1, (240, 244, 255))
        b.rechteck(TELLER - 5, 12, 11, 1, (226, 150, 90))
        b.rechteck(TELLER - 1, 13, 3, 1, (166, 96, 60))
    for n, (t, x, y) in enumerate(((FEST, 18, 5), (FEST + 14, 45, 5), (FEST + 30, 18, 5), (FEST + 42, 46, 5))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 120), (110, 230, 140), (110, 180, 255), (255, 200, 60))[n]), 5, WAND, 26)


def krapfen(b, x, y, teil=None):
    """Krapfen mit Zuckerguss, 9 breit; teil = 0 bis 2: nur dieses Drittel."""
    z = ["..zzzzz..", ".zpzzpzz.", "zzzzzzzzz", "bbbbbbbbb", ".bbbbbbb."]
    if teil is not None:
        z = [r[3 * teil:3 * teil + 3] for r in z]
    mal(b, x, y, z, {"z": (255, 130, 190), "p": (255, 255, 255), "b": (236, 160, 80)})


def hand(b, x, y, art, farbe, links):
    z = {"stein": STEIN, "papier": PAPIER, "schere": SCHERE}[art]
    d = tuple(v * 3 // 5 for v in farbe)
    mal(b, x, y, z, {"h": farbe, "d": d}, links)


def runde(bild, f, t, maus, kater, dauer):
    """Dreimal schwingen die Fäuste, dann zeigen beide."""
    u = f - t
    if not 0 <= u < dauer:
        return
    if u < 14:
        y = 7 - round(2 * abs(math.sin(u * math.pi / 5)))
        hand(bild, 20, y, "stein", GRAU, False)
        hand(bild, 44, y, "stein", FELL, True)
    else:
        hand(bild, 20, 7, maus, GRAU, False)
        hand(bild, 44, 7, kater, FELL, True)


def extra(bild, f, leer):
    froh = f >= FEST
    # Maus und Kater
    jubelt = JUBEL <= f < KRAKEN
    staunt = KRAKEN + 6 <= f < TEILT
    mausvorn(bild, MX, 13 - (huepft(f, 3, 7) if jubelt else huepft(f, 2, 8) if froh else 0), f, froh=jubelt or froh, schreck=staunt)
    katersitzt(bild, KX, 13 - (huepft(f + 4, 1, 8) if froh else 0), f, augen="weit" if staunt or JUBEL - 12 <= f < JUBEL else "zu" if jubelt or froh and (f // 9) % 2 else "links",
               maul="zunge" if froh else "zu", nickt=1 if jubelt else 0)
    # drei Runden
    runde(bild, f, RUNDE1, "stein", "stein", 30)
    runde(bild, f, RUNDE2, "papier", "papier", 30)
    runde(bild, f, RUNDE3, "schere", "papier", JUBEL - RUNDE3 + 10)
    # der Krake taucht hinter dem Tisch auf und zeigt alles zugleich
    if f >= KRAKEN:
        tief = round(12 * (1 - weich(f, KRAKEN, KRAKEN + 10)))
        ky = 4 + tief + (1 if froh and (f // 6) % 2 else 0)
        blatt = Ausschnitt(bild, 0, 0, 63, 10)
        for n, (x, art, links) in enumerate(((14, "stein", False), (22, "papier", False), (44, "schere", True))):
            p = weich(f, ZEIGT + 7 * n, ZEIGT + 7 * n + 6) * (1 - weich(f, TEILT - 4, TEILT + 2))
            if p > 0:
                s = -1 if x < TELLER else 1
                hx, hy = TELLER + (x - TELLER) * p, 10 - 4 * p
                strich(blatt, [(TELLER + 3 * s, 9), ((TELLER + hx) / 2, 10), (round(hx), round(hy) + 3)], KRAKE, 2)
                hand(blatt, hx, hy + 1, art, (222, 160, 255), links)
        scheibe(blatt, TELLER, ky, 4.2, KRAKE)
        blatt.rechteck(TELLER - 4, ky, 9, 8, KRAKE)
        blatt.rechteck(TELLER - 2, ky - 4, 3, 1, (222, 160, 255))
        for dx in (-2, 2):
            if zu(f, 40, 30) or froh and (f // 9) % 2:
                blatt.rechteck(TELLER + dx - 1, ky, 3, 1, (70, 24, 100))
            else:
                blatt.rechteck(TELLER + dx - 1, ky - 1, 3, 2, (255, 255, 255))
                blatt.setze(TELLER + dx, ky, (30, 16, 60))
    # der Krapfen steht vor ihm auf dem Teller, bis er in drei Stücke geteilt wird
    if f < TEILT:
        krapfen(bild, TELLER + 0.5, 10)
    else:
        p = weich(f, TEILT, TEILT + 12)
        krapfen(bild, TELLER - 2.5 - 16 * p, 10 + 3 * p, 0)
        krapfen(bild, TELLER + 0.5, 10, 1)
        krapfen(bild, TELLER + 3.5 + 13 * p, 10 + 3 * p, 2)
    if RUNDE3 + 16 <= f < JUBEL:
        ausruf(bild, 12, 1)
    if froh:
        herz(bild, 8, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
