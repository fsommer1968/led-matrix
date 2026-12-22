"""Im Silvesterzirkus soll der große Löwe durch den Reifen springen, doch er schüttelt nur den Kopf, die Maus macht es ihm vor. Da nimmt er Anlauf, springt und bleibt mit dem dicken Bauch darin stecken, verdutzt schaut er an sich hinunter, dann dreht er sich auf den Zehenspitzen und tanzt Ballett."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import LOEWE, LOEWEF, note
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _werkbank import gedreht

NAME = "loewentutu"
TITEL = "Der Löwe und der viel zu enge Reifen"
MODELL = "Opus 5.6"

ZELT, ROT, HELL, SAND, SAND_D = (44, 30, 112), (240, 70, 90), (255, 240, 220), (240, 190, 110), (180, 120, 80)
REIFEN, REIFEN_H = (255, 110, 190), (255, 200, 230)
RX, LX = 36, 11                                         # Reifen und Löwe
KOPFSCHUETTELN, VOR, DRUEBEN, ANLAUF, SPRUNG, STECKT, SCHAUT, TANZ, ENDE = 18, 58, 76, 96, 114, 128, 140, 166, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, ZELT)
        for k in range(4):
            b.rechteck(16 * k, 0, 8, 1, ROT)
            b.rechteck(16 * k + 8, 0, 8, 1, HELL)
        b.rechteck(0, 14, 64, 1, SAND)
        b.rechteck(0, 15, 64, 1, SAND_D)
    for n in range(7):
        strahlen(bild, f, TANZ + 10 * n, (8, 54, 17, 47, 6, 57, 14)[n], (6, 6, 5, 8, 8, 5, 7)[n],
                 ((255, 250, 210), ((255, 215, 70), (110, 200, 255), (130, 240, 140), (255, 120, 170))[n % 4]), 4, ZELT, 28)


SEITE = ["..mmmm.", ".mhhhff", "mhhhfff", "mhhhfkf", "mhhhffn", "mhhhfww", ".mhhfw.", "..mmm..", "..fff..", ".fffff.", ".fffff.", "..ww..."]


def reifen(b, teil):
    """Der Reifen von der Seite: hinten (teil 0) und vorn (teil 1) um den, der hindurchspringt."""
    for y in range(3, 12):
        w = 2.4 * math.sqrt(max(0, 1 - ((y - 7) / 4.6) ** 2))
        if teil == 0:
            b.setze(RX - round(w) + 1 if w > 1 else RX, y, REIFEN)
        else:
            b.setze(RX + round(w), y, REIFEN_H)
    if teil == 0:
        b.rechteck(RX, 2, 2, 1, REIFEN)
        b.rechteck(RX, 12, 1, 2, (200, 206, 240))
        b.rechteck(RX - 2, 13, 5, 1, (200, 206, 240))


def loewe(b, x, y, f, blick=0, zu_=False, tutu=0, froh=False, schmal=0, hinten_=False):
    """Der große Löwe von vorn; blick verschiebt das Gesicht; tutu = der Reifen um den Bauch."""
    z = list(LOEWE)
    if zu_ or zu(f, 50, 14) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "f")
    if froh:
        z[5] = "mhfwrrrwfhm"
    if blick:
        z[3] = "mhkffkfffhm" if blick < 0 else "mhfffkffkhm"
        z[4] = "mhfwnwfffhm" if blick < 0 else "mhfffwnwfhm"
        z[5] = "mhwwwwwffhm" if blick < 0 else "mhffwwwwwhm"
    if hinten_:
        z[2:7] = ["mmhhhhhhhmm", "mhhhmmmhhhm", "mhhmhhhmhhm", "mhhhmmmhhhm", ".mmhhhhhmm."]
    if schmal:                                          # von der Seite, mitten in der Drehung
        z = list(SEITE)
    x, y = round(x), round(y)
    if tutu and (f // 5) % 2:
        z[-1] = "...ww.ww..." if not schmal else ".ww.ww."
    mal(b, x + 0.5, y, z, LOEWEF, links=schmal < 0)
    if tutu:                                            # oben hell, unten dunkler, mit Zacken
        halb = 9 if not schmal else 7
        b.rechteck(x - halb + 1, y - 4, 2 * halb - 1, 1, REIFEN_H)
        b.rechteck(x - halb, y - 3, 2 * halb + 1, 1, REIFEN)
        for k in range(-halb, halb + 1, 3):
            b.setze(x + k, y - 2, REIFEN)


def extra(bild, f, leer):
    if f < STECKT:
        reifen(bild, 0)
    # der Löwe
    if f < SPRUNG:
        x = LX
        blick = 0
        nein = KOPFSCHUETTELN <= f < VOR - 4
        if nein:
            blick = -1 if (f // 7) % 2 else 1
        if ANLAUF <= f:
            x = LX - 3 * weich(f, ANLAUF, ANLAUF + 8) + 3 * weich(f, ANLAUF + 8, SPRUNG)
        loewe(bild, x, 13 - (1 if ANLAUF <= f and (f // 3) % 2 else 0), f, blick)
        if nein and f < VOR - 10:
            for s in (-1, 1):
                bild.setze(LX + s * 8, 3 + (f // 4) % 3, (255, 240, 170))
    elif f < STECKT:
        p = (f - SPRUNG) / (STECKT - SPRUNG)
        x, y = bogen(p, LX, 13, RX, 13, 2)
        loewe(bild, x, max(12, y), f)
    else:
        froh = f > TANZ + 8
        u = f - TANZ
        x = RX - 4 * weich(f, STECKT, SCHAUT)
        if u < 0:
            schaut = SCHAUT <= f < TANZ - 8
            loewe(bild, x, 13, f, tutu=1, zu_=schaut and (f // 6) % 2)
            if SCHAUT - 6 <= f < TANZ - 6:
                frage(bild, 20, 1)
        else:
            x += 7 * math.sin(u * 0.055)
            ph = (u // 5) % 8                           # er dreht sich im Kreis
            dreht = u % 60 < 40
            h = huepft(u, 1, 8)
            loewe(bild, x, 13 - h, f, blick=0 if not dreht else (0, 1, 0, 0, 0, 0, -1, 0)[ph], tutu=1, froh=froh and (not dreht or ph in (0, 7)),
                  schmal=(0, 0, 1, 0, 0, -1, 0, 0)[ph] if dreht else 0, hinten_=dreht and ph in (3, 4))
    if STECKT <= f < STECKT + 12:                       # plopp
        for s in (-1, 1):
            ausruf(bild, RX - 2 + 13 * s, 2)
    # die Maus
    if f < VOR:
        maus(bild, 27 if f < VOR - 8 else 27, 13 - (huepft(f, 1, 6) if f < 40 else 0), f, links=f < VOR - 8)
        if 8 < f < VOR - 10:                            # sie zeigt auf den Reifen
            bild.rechteck(30, 10 - (f // 8) % 2, 2, 1, (185, 188, 210))
    elif f < DRUEBEN:
        p = (f - VOR) / (DRUEBEN - VOR)
        x, y = bogen(p, 27, 13, 46, 13, 5)
        gedreht(bild, x, y - 2, [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "abbb.."], {"a": (255, 120, 160), "b": (185, 188, 210), "k": (10, 10, 20)}, 0)
    else:
        froh = f > TANZ
        maus(bild, 57 if f > STECKT + 12 else 52 + 5 * weich(f, STECKT, STECKT + 12) if f > STECKT else 46 + 6 * weich(f, DRUEBEN, DRUEBEN + 10), 13 - (huepft(f, 2, 7) if froh or f < DRUEBEN + 16 else 0), f, links=True)
    if f < STECKT:
        reifen(bild, 1)
    if f > TANZ:
        for k in range(2):
            u = (f + 18 * k) % 36
            if u < 28:
                note(bild, 12 if k == 0 else 50, 4 - u // 9, (255, 235, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
