"""Die Lichter am Christbaum flackern und gehen aus, die Maus folgt dem langen Kabel aus dem Haus hinaus durch den Schnee, und ganz am Ende sitzt der Hase müde auf einem Fahrrad. Sie bringt ihm eine Möhre, da tritt er in die Pedale, und der Baum leuchtet heller als je zuvor."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz, tropfen
from _buehne import huepft, weich
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _zutaten import lichterbaum

NAME = "kabelende"
TITEL = "Woher der Strom kommt"
MODELL = "Opus 5.6"

WAND, HOLZ, HOLZ_D = (92, 40, 74), (150, 84, 40), (96, 50, 26)
NACHT, SCHNEE, SCHATTEN = (14, 22, 84), (225, 232, 250), (120, 136, 192)
KABEL, STROM = (30, 190, 170), (255, 240, 110)
BAUM, MAUER, RAD = 40, 62, 168                          # Orte auf der langen Bühne
HASE = [".w.w...", ".p.p...", ".wwww..", ".wwkw..", ".wwwp..", ".wwwwww"]
SCHLAPP = [".......", "..wwww.", ".wwwkww", "ppwwwp.", ".wwww..", ".wwwww."]
HF = {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 15, 40)}
FLACKERT, AUS, LOS, DA, MOEHRE, GIBT, TRITT, ZURUECK, HELL, ENDE = 14, 34, 44, 104, 118, 138, 154, 170, 194, 254


def blick_x(f):
    return 12 + 126 * (weich(f, LOS + 4, DA) - weich(f, ZURUECK, HELL))


def buehne(b, f, an, hell):
    b.rechteck(0, 0, MAUER, 14, WAND)
    b.rechteck(MAUER, 0, 160, 14, NACHT)
    b.rechteck(MAUER + 3, 14, 160, 1, SCHNEE)
    b.rechteck(MAUER + 3, 15, 160, 1, SCHATTEN)
    b.rechteck(0, 14, MAUER + 3, 1, HOLZ)
    b.rechteck(0, 15, MAUER + 3, 1, HOLZ_D)
    b.rechteck(MAUER, 0, 3, 14, (190, 96, 70))
    b.rechteck(MAUER, 9, 3, 5, NACHT)                   # ein Loch für Kabel und Maus
    lichterbaum(b, BAUM, 2, 12, f, an=an, hell=hell)


def hinten(bild, f, leer):
    an = f < AUS and not (FLACKERT <= f and (f // 3) % 2) or f >= HELL - 4
    buehne(Blick(leer, 12), 0, False, False)
    b = Blick(bild, blick_x(f))
    buehne(b, f, an, f >= HELL - 4)
    for x, hoch in ((92, 8), (122, 6)):                 # zwei verschneite Tannen am Weg
        for k in range(hoch):
            b.rechteck(x - k // 2 - 1, 13 - hoch + k, 2 * (k // 2) + 3, 1, (240, 246, 255) if k < 2 else (0, 120, 80))
    # das Kabel mit ein paar Schlingen, darauf läuft am Ende der Strom
    for x in range(BAUM + 2, RAD - 8):
        y = 13 - (1 if x > MAUER + 4 and (x // 7) % 3 == 1 else 0)
        c = KABEL
        if f >= TRITT + 6 and (x + 2 * f) % 12 < 4:
            c = STROM
        b.setze(x, y, c)
    fahrrad(b, f)
    # die Maus
    links = False
    if f < LOS:
        mx, y = 56, 13
        links = True
        if AUS <= f < LOS - 2:
            frage(b, 55, 2)
    elif f < DA:
        mx, y = 56 + 96 * weich(f, LOS, DA), 13 - (f // 3) % 2
    elif f < MOEHRE + 14:                               # sie zieht die Möhre aus dem Schnee
        mx, y = 152 - 4 * weich(f, DA + 6, MOEHRE), 13
        links = f >= DA + 6
    elif f < GIBT:
        mx, y = 148 + 7 * weich(f, MOEHRE + 14, GIBT - 4), 13
    elif f < ZURUECK:
        mx, y = 155, 13 - (huepft(f, 2, 8) if f >= TRITT else 0)
    elif f < HELL:
        mx, y = 155 - 99 * weich(f, ZURUECK - 2, HELL - 2), 13 - (f // 3) % 2
        links = True
    else:
        mx, y = 56, 13 - huepft(f, 2, 9)
        links = True
    maus(b, mx, y, f, links=links, schal=(255, 210, 70), zu_=f >= HELL + 10 and (f // 9) % 2 == 1)
    if DA - 4 <= f < DA + 8:
        ausruf(b, 153, 4)
    # die Möhre
    if f < MOEHRE:
        b.rechteck(143, 12, 3, 1, (60, 200, 80))
        b.setze(144, 13, (255, 130, 30))
    elif f < GIBT:
        x = 144 + (mx - 148) + (5 if f >= MOEHRE + 14 else 0)
        moehre(b, x, 9 if f >= MOEHRE + 4 else 11)
    elif f < TRITT - 2:
        moehre(b, RAD - 4, 5)
    if f >= HELL + 4:
        herz(b, 57, 1 + (f // 10) % 2)
        for x, y in ((30, 4), (49, 5), (28, 10)):
            glanz(b, f, x, y)


def moehre(b, x, y):
    x = round(x)
    b.rechteck(x, y, 4, 2, (255, 130, 30))
    b.setze(x + 3, y + 1, (255, 160, 70))
    b.rechteck(x - 1, y - 1, 1, 2, (60, 200, 80))


def fahrrad(b, f):
    """Aufgebocktes Fahrrad, vorn der Kasten mit dem Kabel; darauf der Hase."""
    tritt = f >= TRITT
    a = f * 0.5 if tritt else 0.6
    stahl, reifen = (240, 60, 80), (150, 165, 225)
    for cx in (RAD - 1, RAD + 10):                      # zwei Räder mit Speichen
        for k in range(24):
            w = k * math.pi / 12
            b.setze(cx + 3 * math.cos(w), 10 + 3 * math.sin(w), reifen)
        for s in (-1, 1):
            b.setze(cx + 1.6 * s * math.cos(a), 10 + 1.6 * s * math.sin(a), STROM if tritt else (90, 100, 160))
        b.setze(cx, 10, (235, 240, 255))
    for x0, y0, x1, y1 in ((RAD - 1, 10, RAD + 1, 6), (RAD + 1, 7, RAD + 5, 10), (RAD + 5, 10, RAD + 7, 6), (RAD + 1, 7, RAD + 7, 7), (RAD + 5, 10, RAD + 10, 10)):
        b.linie(x0, y0, x1, y1, stahl)
    b.rechteck(RAD - 1, 5, 2, 1, (235, 240, 255))       # Lenker
    b.rechteck(RAD + 6, 6, 4, 1, (120, 90, 200))        # Sattel
    b.rechteck(RAD - 8, 11, 4, 3, (60, 90, 220) if not tritt or (f // 3) % 2 else (120, 160, 255))
    b.rechteck(RAD - 7, 12, 1, 1, STROM if tritt else (20, 30, 90))
    muede = f < GIBT
    z = list(SCHLAPP if muede else HASE)
    keucht = muede and (f // 10) % 2
    y = 5 + (1 if keucht else 0)
    mal(b, RAD + 6.5, y, z, HF, links=True)
    if tritt and (f // 7) % 2:
        b.setze(RAD + 6, y - 2, HF["w"])
    px, py = RAD + 5 + 1.5 * math.cos(a), 11 + 1.5 * math.sin(a)
    b.linie(RAD + 6, 6, round(px), round(py), HF["w"])  # das Bein tritt
    b.rechteck(round(px) - 1, round(py), 2, 1, (255, 150, 180))
    if muede and f > LOS:
        tropfen(b, f, RAD + 1, 2, weit=-1)
    if tritt:
        for k in range(2):
            u = (f * 2 + 7 * k) % 14
            b.setze(RAD + 14 + u // 2, 3 + 3 * k, (150, 170, 240))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 226)
