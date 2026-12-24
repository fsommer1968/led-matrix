"""Zwei Uhren mit Gesicht stehen nebeneinander, die rote ist schon bei der Zwölf, sie klingelt und jubelt ganz allein. Die blaue schaut verdutzt, bei ihr fehlt noch ein Stück. Da dreht die rote verlegen ihren Zeiger zurück und wartet, und dann rücken beide zusammen auf die Zwölf, und nun knallt es wirklich."""
import math

from szene import szene
from _beiwerk import frage, tropfen
from _buehne import scheibe
from _figurinen import zittern
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import feuerblume, herzchen, nacht
from _stell import zu

NAME = "zwei_uhren"
TITEL = "Eine Uhr ist zu früh dran"
MODELL = "Opus 5.6"

ROT, BLAU, BLATT, DUNKEL = (240, 50, 70), (70, 130, 255), (250, 248, 238), (24, 18, 60)
STERNE = ((2, 3), (32, 1), (61, 4))
XR, XB = 17, 46
FRUEH, STILL, SCHAUT, DREHT, WARTET, TICK, FROH, ENDE = 30, 76, 82, 112, 134, 142, 190, 258


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def uhr(b, x, y, f, farbe, zeiger, augen="auf", blick=0, mund="", dx=0, versatz=0):
    """Wecker mit Gesicht um (x, y), 13 breit und 14 hoch; zeiger = Grad des großen Zeigers (0 = zwölf)."""
    x, y = round(x) + dx, round(y)
    for s in (-1, 1):                                   # zwei Glocken und zwei Füße
        b.rechteck(x + 4 * s - 1, y - 7, 3, 2, (255, 206, 80))
        b.rechteck(x + 4 * s, y + 6, 1, 1, (255, 206, 80))
    scheibe(b, x, y, 6.3, farbe)
    scheibe(b, x, y, 5.0, BLATT)
    b.rechteck(x, y - 5, 1, 1, (255, 170, 40))          # hier ist die Zwölf
    w = math.radians(zeiger)                            # der Zeiger geht von der Mitte aus
    ton = (230, 40, 60) if farbe == BLAU else (50, 90, 230)
    for k in range(9):                                  # zwei Zeilen dick, damit man ihn gut sieht
        q = 4 * k / 8
        b.rechteck(round(x + q * math.sin(w)), round(y - 1.2 - q * math.cos(w)), 1, 2, ton)
    if zeiger > -1:                                     # genau zwölf: der Strich leuchtet auf
        b.rechteck(x - 1, y - 5, 3, 1, (255, 170, 40))
        b.rechteck(x, y - 4, 1, 4, ton)
    if augen == "zu" or augen == "auf" and zu(f, 50, 12 + versatz):
        for s in (-1, 1):
            b.rechteck(x + 3 * s - (s > 0), y + 1, 2, 1, DUNKEL)
    else:
        for s in (-1, 1):
            b.rechteck(x + 3 * s + blick, y, 1, 2, DUNKEL)
    if mund == "froh":
        b.setze(x - 2, y + 3, DUNKEL)
        b.setze(x + 2, y + 3, DUNKEL)
        b.rechteck(x - 1, y + 4, 3, 1, DUNKEL)
    elif mund == "o":
        b.rechteck(x - 1, y + 3, 3, 2, DUNKEL)
    else:
        b.rechteck(x - 1, y + 3, 3, 1, DUNKEL)
    if mund == "verlegen":
        for s in (-1, 1):
            b.setze(x + 4 * s, y + 2, (255, 120, 140))
            b.setze(x + 3 * s, y + 2, (255, 150, 160))


def klingelt(b, f, x, y):
    """Kurze Bögen neben den Glocken."""
    if (f // 3) % 2:
        for s in (-1, 1):
            for dx, dy in ((7, -7), (8, -6), (8, -5)):
                b.setze(x + s * dx, y + dy, (255, 240, 150))


def extra(bild, f, leer):
    frueh = FRUEH <= f < STILL
    froh = f >= FROH
    takt = (f - TICK) // 14                             # die letzten drei Schritte, beide zugleich
    tick = -60 + 20 * min(3, max(0, takt + 1))
    rot = wegpunkt(f, ((10, -40), (FRUEH - 2, 0), (DREHT, 0), (WARTET, -60))) if f < TICK else tick
    blau = -60 if f < TICK else tick
    for t, x, y, c in ((FROH, 32, 5, (255, 90, 110)), (FROH + 10, 4, 5, (120, 240, 130)), (FROH + 16, 60, 5, (255, 200, 70)), (FROH + 34, 32, 5, (90, 210, 255))):
        feuerblume(bild, f - t, x, y, c, 5 if x == 32 else 3, 28)
    if frueh:                                           # sie feiert ganz allein
        for k in range(5):
            u = (f - FRUEH + 6 * k) % 26
            bild.setze(XR - 12 + 6 * k, 1 + u // 2, ((255, 90, 110), (255, 220, 70), (110, 220, 130), (100, 190, 255), (255, 140, 220))[k])
    uhr(bild, XR, 7, f, ROT, rot, augen="zu" if (frueh or froh) and (f // 8) % 2 else "auf", blick=1 if STILL <= f < WARTET else 0,
        mund="froh" if frueh or froh else "verlegen" if SCHAUT + 14 <= f < TICK else "", dx=zittern(f) if frueh or froh else 0)
    uhr(bild, XB, 7, f, BLAU, blau, augen="zu" if froh and (f // 8) % 2 else "auf", blick=-1 if FRUEH + 6 <= f < WARTET else 0,
        mund="froh" if froh or WARTET <= f < TICK else "o" if FRUEH + 6 <= f < STILL + 10 else "", dx=zittern(f + 2) if froh else 0, versatz=20)
    if frueh or froh:
        klingelt(bild, f, XR, 7)
    if froh:
        klingelt(bild, f + 3, XB, 7)
    if FRUEH + 12 <= f < STILL + 8:
        frage(bild, 32, 5)
    if SCHAUT + 14 <= f < WARTET:                       # wie peinlich
        tropfen(bild, f, 9, 3, weit=-1)
    if WARTET - 2 <= f < TICK + 2:
        herzchen(bild, 32, 6)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
