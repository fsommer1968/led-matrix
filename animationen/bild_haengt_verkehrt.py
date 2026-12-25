"""An der Wand hängt ein großes rundes Bild, darauf ist ein kahler Mann mit dickem Bart, der ganz grimmig schaut, und die Maus fürchtet sich vor ihm. Da kommt der Bär und dreht das Bild einmal um. Nun ist der Bart ein dicker Haarschopf und die Falten auf der Stirn sind ein lachender Mund, denn das Bild hing die ganze Zeit falsch herum."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _gestalten import huepft, maus
from _knopfdose import sitzbaer
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _rappelkiste import stube

NAME = "bild_haengt_verkehrt"
TITEL = "Das Bild hängt falsch herum"
MODELL = "Opus 5.6"

WAND = (52, 84, 150)
#        rundes Bild, 14 breit und 14 hoch; auf den Kopf gestellt ist es ein anderes Gesicht
BILD = ["....GGGGGG....", "..GGssssssGG..", ".GsssrrrrsssG.", ".GsrrssssrrsG.", "GsccssssssccsG", "GssscsssscsssG", "GsskksnnskkssG",
        "GsskksnnskkssG", "GbsssssssssabG", "GbbbbmmmmbbbbG", ".GbbmbbbbmbbG.", ".GbbbbbbbbbbG.", "..GGbbbbbbGG..", "....GGGGGG...."]
FARBEN = {"G": (255, 200, 60), "s": (250, 206, 170), "a": (250, 206, 170), "r": (226, 150, 120), "c": (120, 54, 24),
          "k": (30, 18, 50), "n": (240, 140, 120), "b": (150, 72, 30), "m": (90, 16, 40)}
FROH = {**FARBEN, "r": (226, 40, 70), "c": (255, 160, 150), "m": (255, 90, 130)}
BX, BY = 31.5, 6.5
KOMMT, SIEHT, ANGST, BAER, DA, DREHT, FERTIG, FROH_AB, ENDE = 6, 44, 52, 92, 126, 146, 190, 200, 280


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    for b in (bild, leer):                              # Tannengirlande mit Kugeln oben an der Wand
        for x in (*range(0, 24), *range(39, 64)):
            b.setze(x, 0, (0, 150, 80))
            if x % 6 in (2, 3, 4):
                b.setze(x, 1, (0, 110, 64))
            if x % 6 == 3:
                b.setze(x, 1, ((255, 60, 80), (255, 214, 60))[x // 6 % 2])
    p = 0 if f < DREHT else 1 if f >= FERTIG else (1 - math.cos(math.pi * (f - DREHT) / (FERTIG - DREHT))) / 2
    if p in (0, 1):                                     # ganz gerade: ohne Rundungsfehler
        z = BILD if p == 0 else [r[::-1] for r in reversed(BILD)]
        bild.figur(25, 0, z, FARBEN if p == 0 else FROH)
    else:
        farben = FARBEN if p < 0.5 else FROH
        for r, zeile in enumerate(BILD):                # innen Haut, darauf das gedrehte Gesicht, ringsum der ruhige Rahmen
            for c, q in enumerate(zeile):
                if q != ".":
                    bild.setze(25 + c, r, farben["s"])
        dreh(bild, BX, BY, [r.replace("k", "s").replace("G", ".") for r in BILD], farben, math.pi * p)
        for s in (-1, 1):                               # die Augen bleiben beim Drehen quadratisch
            x, y = BX + 3 * s * math.cos(math.pi * p), BY + 3 * s * math.sin(math.pi * p)
            bild.rechteck(round(x - 0.5), round(y - 0.5), 2, 2, farben["k"])
        for r, zeile in enumerate(BILD):
            for c, q in enumerate(zeile):
                if q == "G":
                    bild.setze(25 + c, r, farben["G"])
    froh = f >= FROH_AB
    # die Maus
    x = wegpunkt(f, ((KOMMT, -4), (SIEHT, 17), (ANGST, 17), (ANGST + 10, 8)))
    zittert = ANGST + 10 <= f < DREHT and (f // 2) % 2
    hop = huepft(f, 2, 11) if froh else 2 if ANGST <= f < ANGST + 6 else (f // 3) % 2 if f < SIEHT else 0
    maus(bild, x + (1 if zittert else 0), 13 - hop, f, schal=(255, 80, 120))
    if SIEHT <= f < ANGST + 26:
        ausruf(bild, 19 if f < ANGST + 4 else 9, 3)
    # der Bär kommt und dreht
    if f >= BAER:
        x = wegpunkt(f, ((BAER, 70), (DA, 46)))
        geht = f < DA
        dreht = DREHT - 6 <= f < FERTIG
        sitzbaer(bild, x, 13 - (huepft(f + 4, 2, 11) if froh else (f // 3) % 2 if geht else 0), f, blick=-1, augen="froh" if froh else "auf", mund="froh" if froh else "zu")
        if dreht:                                       # die Tatze am goldenen Rahmen
            ty = round(8 - 5 * math.sin(math.pi * p))
            bild.rechteck(39, ty, 3, 2, (190, 114, 54))
            bild.rechteck(41, ty + 1, 2, max(1, 8 - ty), (190, 114, 54))
    if froh and f < ENDE - 10:
        herz(bild, 18, 3 + (f // 10) % 2, (255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
