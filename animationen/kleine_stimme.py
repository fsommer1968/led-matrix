"""Auf der Silvesterbühne holt das riesige Nilpferd ganz tief Luft, und heraus kommt nur ein winziges Nötchen. Da stellt sich die kleine Maus daneben und macht den Mund auf, und es kommt eine Note heraus, die größer ist als das Nilpferd, bläst es um, und am Himmel springen alle Raketen auf."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _form import mal
from _gestalten import MF
from _manege import NILF as _NF, NILKOPF, NILLEIB, herzen, note
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _werkbank import gedreht

NAME = "kleine_stimme"
TITEL = "Die gewaltige Stimme der Maus"
MODELL = "Opus 5.6"

NACHT, VORHANG, VORHANG_D, HOLZ, HOLZ_D = (18, 26, 92), (214, 40, 70), (150, 24, 60), (206, 128, 76), (134, 80, 60)
NX, MX = 17, 45
NILF = {**_NF, "w": (255, 255, 255)}
LUFT, TON, PLING, MAUS, HOLT, SINGT, UM, FEST, ENDE = 14, 58, 84, 92, 112, 128, 150, 172, 254
MAUSG = ["..aa....", ".aabb...", "..bbbbb.", "..bbkbba", "..bbbbb.", "..bbbb..", "a.bbbb..", ".abb.bb."]        # etwas größer, schaut nach rechts
MAUL = ["..aa....", ".aabb...", "..bbbbb.", "..bbkbba", "..bbmmm.", "..bbmmm.", "a.bbbb..", ".abb.bb."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        for x in (0, 60):                               # der Vorhang an beiden Seiten
            for k in range(4):
                b.rechteck(x + k, 0, 1, 13, VORHANG if k % 2 else VORHANG_D)
        b.rechteck(0, 13, 64, 1, HOLZ)
        b.rechteck(0, 14, 64, 2, HOLZ_D)
    for n in range(9):
        strahlen(bild, f, UM + 4 + 10 * n, (32, 28, 54, 34, 27, 40, 54, 30, 36)[n], (5, 6, 5, 4, 6, 4, 7, 5, 6)[n],
                 ((255, 250, 210), ((255, 215, 70), (255, 100, 150), (110, 200, 255), (130, 240, 140), (230, 130, 255))[n % 5]), 5, NACHT, 30)


def nilpferd(b, x, y, f, luft=0.0, maul=False, augen="auf", links=False):
    """Von vorn, 11 breit und 11 hoch; mit luft wird der Bauch breiter."""
    kopf = list(NILKOPF)
    if augen == "zu" or augen == "auf" and zu(f, 50, 14):
        kopf[2] = "..hhhhhhh.."
    if augen == "weit":
        kopf[2] = "..hwhhhwh.."
    if maul:
        kopf[4], kopf[5] = ".mmnrrrnmm.", ".mmmrrrmmm."
    breit = round(3 * luft)
    x, y = round(x), round(y)
    mal(b, x + 0.5, y, NILLEIB, NILF)
    for dy in range(1, 5):
        d = breit - (1 if dy in (1, 4) and breit else 0)
        b.rechteck(x - 5 - d, y - dy, 11 + 2 * d, 1, NILF["h"])
        b.rechteck(x - 1 - d, y - dy, 3 + 2 * d, 1, NILF["m"])
    b.rechteck(x - 4, y, 3, 1, NILF["h"])
    b.rechteck(x + 2, y, 3, 1, NILF["h"])
    mal(b, x + 0.5, y - 5, kopf, NILF)


def riesennote(b, x, y, g, farbe):
    """Eine Achtelnote, 4 bis 12 Zeilen hoch."""
    h = round(3 + 7 * g)
    kopf = max(1, round(1 + 3.4 * g))
    dick = max(1, round(2 * g))
    x, y = round(x), round(y)
    b.rechteck(x + kopf, y - h, dick, h, farbe)
    b.rechteck(x + kopf, y - h, dick + kopf, max(1, round(2.4 * g)), farbe)
    b.rechteck(x + kopf + dick + kopf - 1, y - h, max(1, dick - 1), max(1, round(4 * g)), farbe)
    for dy in range(-kopf // 2, kopf // 2 + 1):
        b.rechteck(x - (0 if abs(dy) < kopf / 2 else -1), y + dy, kopf + dick, 1, farbe)


def extra(bild, f, leer):
    # das Nilpferd
    if f < UM:
        luft = weich(f, LUFT, TON - 6) * (1 - weich(f, TON, TON + 6))
        maul = TON <= f < TON + 14
        schreck = SINGT + 8 <= f
        nilpferd(bild, NX, 12, f, luft, maul or schreck, augen="zu" if LUFT + 10 < f < TON + 14 else "weit" if schreck else "auf")
        if LUFT < f < TON - 6:                          # es zieht die Luft ein
            for k in range(3):
                u = (f + 5 * k) % 15
                bild.setze(NX + 16 - u // 2, 7 + (k - 1) * (15 - u) // 5, (190, 214, 255))
        if TON + 2 <= f < PLING + 6:                    # ein winziges Nötchen
            u = f - TON - 2
            if u < 20:
                note(bild, NX + 8 + u // 3, 5 + (u // 4) % 2, (255, 235, 130))
            else:
                note(bild, NX + 15, min(9, 5 + (u - 20) // 2), (170, 150, 110))
    else:                                               # umgeblasen: es liegt auf der Seite und strampelt
        p = weich(f, UM, UM + 10) - weich(f, FEST + 6, FEST + 15)
        steht = f > FEST + 15
        if not steht:
            z = NILKOPF + NILLEIB
            z = z[:2] + ["..hwhhhwh.." if (f // 5) % 2 else z[2]] + z[3:-1] + [".hh.....hh." if (f // 5) % 2 else z[-1]]
            gedreht(bild, NX - 1, 7 - 2 * math.sin(p * math.pi), z, NILF, -math.pi / 2 * p)
        else:                                           # und dann klatscht es begeistert
            nilpferd(bild, NX, 12 - huepft(f, 2, 9), f, 0, True, augen="zu" if (f // 9) % 2 else "auf")
            if (f // 5) % 2:
                bild.setze(NX - 8, 7, (255, 240, 130))
                bild.setze(NX + 8, 7, (255, 240, 130))
    # die Maus
    if f >= MAUS:
        x = 66 - (66 - MX) * weich(f, MAUS, HOLT)
        singt = SINGT <= f < UM + 16
        z = list(MAUL if singt or f > FEST + 14 and (f // 9) % 2 else MAUSG)
        if singt or zu(f, 44, 8):
            z[3] = z[3].replace("k", "b")
        h = (f // 4) % 2 if f < HOLT else 1 if HOLT + 4 < f < SINGT else huepft(f, 2, 8) if f > FEST else 0
        mal(bild, x, 12 - h, z, {**MF, "m": (190, 30, 70)}, links=True)
    # die gewaltige Note
    if SINGT <= f < UM + 26:
        p = weich(f, SINGT, UM)
        x = MX - 7 - 10 * p - 34 * max(0, (f - UM) / 26) ** 1.4
        riesennote(bild, x - 5 * p, 10, 0.12 + 0.88 * p, (255, 215, 50))
        for k in range(4):                              # Schallwellen
            if (f // 2 + k) % 3 == 0:
                bild.setze(MX - 6, 5 + 2 * k, (255, 255, 255))
    if SINGT + 6 <= f < UM:
        ausruf(bild, 7, 0)
    if f > FEST + 16:
        herzen(bild, f, FEST + 16, ((31, 10), (55, 5)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
