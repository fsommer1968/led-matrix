"""Zwei Mäuse schwingen das lange grüne Seil, und der Hase hüpft und hüpft, da wird das Seil auf einmal ganz schlapp und hat zwei Augen, denn es ist eine Schlange, und ihr ist fürchterlich schwindelig. Zur Entschädigung schwingen sie nun einen langen roten Schal, und die Schlange darf springen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import bogen, hase
from _form import mal
from _gestalten import maus
from _kramladen import benommen
from _manege import herzen
from _raffen import gerafft

NAME = "seilschlange"
TITEL = "Das Springseil"
MODELL = "Opus 5.6"

HIMMEL = (80, 120, 226)
GRUEN, GRUEN_H = (90, 224, 80), (255, 236, 90)
ROT, ROT_H = (250, 50, 70), (255, 255, 255)
SCHLANGE = ["...gggg..", "..ggwkgg.", "..ggggggr", "...gg....", ".gggyggg.", "gyggggygg", ".ggggggg."]
SF = {"g": GRUEN, "y": GRUEN_H, "w": (255, 255, 255), "k": (20, 20, 50), "r": (255, 70, 90)}
A, B = 8, 42                                            # die Hände
SCHLAPP, LIEGT, KRINGELT, SCHAL, ENDE = 90, 104, 158, 172, 254
TAKT = 20


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def seil(b, w, farbe, hell, muster=3):
    """Das geschwungene Seil; w = Winkel: unten bei pi/2 (sin = 1)."""
    s = math.sin(w)
    hoch = 4 * s if s > 0 else 7.5 * s
    alt = None
    for x in range(A, B + 1):
        p = (x - A) / (B - A)
        y = round(9 + hoch * math.sin(math.pi * p) ** 0.8)
        c = hell if (x // muster) % 2 else farbe
        for yy in range(min(y, alt if alt is not None else y), max(y, alt if alt is not None else y) + 1):
            b.setze(x, min(13, yy), c)
        alt = y


def extra(bild, f, leer):
    mitte = (A + B) // 2
    schwingt = f < SCHLAPP or f >= SCHAL
    t0 = 0 if f < SCHLAPP else SCHAL + TAKT / 2         # der Schal beginnt am Boden
    w = -math.pi / 2 + 2 * math.pi * (f - t0) / TAKT
    unten = max(0, math.sin(w))
    vorn = math.cos(w) > 0                              # beim Heruntersausen vor dem Springer
    springt = round(4 * max(0, math.sin(w) - 0.1) ** 0.7) if math.sin(w) > 0.1 else 0
    farben = (GRUEN, GRUEN_H, 3) if f < SCHLAPP else (ROT, ROT_H, 4)
    if schwingt and not vorn:
        seil(bild, w, *farben)
    # der Hase
    if f < LIEGT + 8:
        hase(bild, mitte, 13 - (springt if f < SCHLAPP else round(4 * (1 - min(1, (f - SCHLAPP) / 5)))), f)
    else:
        q = (f - LIEGT - 8) / 20
        hx, hy = bogen(q, mitte, 13, 57, 13, 6)
        hase(bild, hx, hy - (huepft(f, 2, 9) if f > SCHAL + 6 else 0), f, froh=f > SCHAL + 6)
    # die Schlange
    if SCHLAPP <= f < KRINGELT:
        q = weich(f, SCHLAPP, LIEGT)                    # aus dem Bogen fällt das Seil auf den Boden
        kopf = weich(f, LIEGT, LIEGT + 8)
        zieht = weich(f, KRINGELT - 12, KRINGELT)       # zum Schluss ringelt sie sich ein
        links, rechts = round(A + 13 * zieht), round(B - 12 * zieht)
        for x in range(links, rechts):
            p = (x - A) / (B - A)
            hang = 9 + 4 * math.sin(math.pi * p) ** 0.8
            y = hang + (12.9 + 0.6 * math.sin(x * 0.8) * kopf - hang) * q
            for k in range(2 if q > 0.5 else 1):
                bild.setze(x, min(13, round(y) + k), GRUEN_H if (x // 3) % 2 else GRUEN)
        ky = round(9 + 4 * q - 3 * kopf)
        if q < 1:
            bild.rechteck(rechts - 2, min(12, ky), 3, 2, GRUEN)
        else:
            hoch = 2 + round(2 * kopf)
            bild.rechteck(rechts - 4, ky - 2, 5, hoch, GRUEN)
            bild.rechteck(rechts - 4, ky + 2, 2, max(0, 12 - ky), GRUEN)
            if kopf > 0.6:                              # die Augen verdreht
                for x in (rechts - 3, rechts - 1):
                    bild.rechteck(x, ky - 1, 1, 1, (255, 255, 255))
                    bild.setze(x, ky - (f // 4 + x) % 2, (20, 20, 50))
        if LIEGT + 26 < f < KRINGELT - 12:
            benommen(bild, f, B - 2, 2, 3, 5)
    elif f >= KRINGELT:
        z = list(SCHLANGE)
        if f % 40 < 3:
            z[1] = "..gggggg."
        springt2 = springt if f >= SCHAL + TAKT // 2 else 0
        mal(bild, mitte + 0.5, 13 - springt2, z, SF)
    if schwingt and vorn:
        seil(bild, w, *farben)
    # die Mäuse
    schreck = LIEGT <= f < KRINGELT
    a, c = 4, 46
    maus(bild, a - (1 if schreck else 0), 13, f)
    maus(bild, c + (1 if schreck else 0), 13, f, links=True, versatz=9)
    if schwingt:                                        # die Pfoten kreisen mit
        for x in (A - 1, B + 1):
            bild.setze(x, 9 + round(math.sin(w)), (185, 188, 210))
    if LIEGT + 2 <= f < LIEGT + 40:
        ausruf(bild, 5, 2, (255, 235, 120))
    if SCHAL - 12 <= f < SCHAL:                         # der Schal wird ausgerollt
        for x in range(A, A + round((B - A) * weich(f, SCHAL - 12, SCHAL - 2))):
            if not mitte - 5 <= x <= mitte + 4:
                bild.setze(x, 13, ROT_H if (x // 4) % 2 else ROT)
    if f >= SCHAL + 14:
        herzen(bild, f, SCHAL + 14, ((50, 3),), farbe=(255, 120, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
