"""Hase und Kater schieben ihre großen Christbäume heim, und der Bär kommt zu spät, für ihn ist nur noch ein winziges Bäumchen übrig, da denkt er an den großen Baum und lässt den Kopf hängen. Doch für die kleine Maus ist es ein riesiger Baum, sie tanzt vor Freude um ihn herum und hängt eine Kugel daran, und nun strahlt auch der Bär."""
import math

from szene import szene
from _form import mal
from _gesellen import KATERF, baer, kater
from _krimskrams import wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "nur_ein_zweig"
TITEL = "Nur noch ein Bäumchen"
MODELL = "Opus 5.6"

HIMMEL = (40, 92, 176)
GRUEN, HELL = (16, 128, 66), (70, 196, 110)
HASE = ["....w.w...", "....p.p...", "....p.p...", "...wwwww..", "...wwkwww.", "...wwwwwp.", "..wwwwww..", ".wwwwwwwww", ".wwwwww...", "wwwwwww...", ".www.www.."]
HF = {"w": (250, 250, 255), "p": (255, 140, 176), "k": DUNKEL}
BAUM = ["......g......", ".....ggg.....", ".....ggg.....", "....ggggg....", "..hhggggghh..", "....ggggg....", "...ggggggg...", "..ggggggggg..", ".hhggggggghh.", "...ggggggg...", "..ggggggggg..", ".ggggggggggg.", "hhggggggggghh", ".....sss....."]
ZWEIG = ["...g...", "...g...", "..ggg..", ".hgggh.", "...g...", "..ggg..", ".ggggg.", "hh.s.hh", "...s..."]
GF = {"g": GRUEN, "h": HELL, "s": (150, 90, 50)}
ZF = {"g": (30, 170, 84), "h": (90, 220, 130), "s": (180, 104, 60)}
MAUS = ["....bb....", "...baabb..", "t..baabkb.", "t...bbbbbn", ".tbbbbbb..", "...b..b..."]
MF = {"a": (255, 130, 170), "b": (206, 210, 236), "k": DUNKEL, "n": (255, 80, 130), "t": (255, 130, 170), "d": (110, 100, 150)}
KUGEL = [".yy.", ".rr.", "rwrr", "rrrr", ".rr."]
KF = {"y": (255, 214, 60), "r": (240, 40, 60), "w": (255, 214, 214)}
ZX, BX = 36, 18                                          # Zweig und Bär
SCHIEBT, FORT, KOMMT, SUCHT, SIEHT, TRAUER = 14, 50, 46, 66, 86, 96
MAUS_K, STAUNT, TANZT, HOLT, BRINGT, HAENGT, FROH, ENDE = 116, 134, 148, 184, 198, 214, 224, 262


WUNSCH = ["....wwww....", "..wwwyywww..", ".wwwwggwwww.", "wwwwggggwwww", "wwwgggrggwww", "wwwwggggwwww", "wwwggggggwww", "wwgbggggggww", "wwwggggggwww", "wgggrgggyggw", ".wwwwsswwww.", "...wwwwww..."]


def gedanke(b):
    """Denkblase: So einen großen, bunten Baum hätte er gern gehabt."""
    b.figur(0, 0, WUNSCH, {"w": (244, 246, 255), "g": GRUEN, "y": (255, 190, 0), "s": (150, 90, 50), "r": (240, 40, 60), "b": (90, 180, 255)})


def maus(b, x, y, f, links=False, geht=False, froh=False):
    """Winzige Maus, mit dem Schwanz 10 breit und 6 hoch."""
    z = list(MAUS)
    if zu(f, 46, 12) or froh and (f // 8) % 2:
        z[2] = "t..baabdb."
    if geht and (f // 2) % 2:
        z[5] = "....bb...."
    mal(b, x + (1 if links else -1), y, z, MF, links)


def zweig(b, f, kugel, biegt=0):
    """Der dürre kleine Zweig steckt im Schnee, 7 breit und 9 hoch; die Kugel hängt rechts und zieht ihn zur Seite."""
    for r, z in enumerate(ZWEIG):
        b.figur(ZX - 3 + (biegt if r < 3 else 0), 5 + r, [z], ZF)
    if kugel:
        b.figur(ZX + 1, 7, KUGEL, KF)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    # die Maus hinter dem Zweig
    mx, my, ml, vorn, tanzt = None, 13, True, True, False
    if MAUS_K <= f < STAUNT:
        mx = wegpunkt(f, ((MAUS_K, 69), (STAUNT, 46)))
    elif STAUNT <= f < TANZT:
        mx = 46
        my = 13 - (0, 1, 2, 2, 1, 0)[(f - STAUNT) % 7 if (f - STAUNT) % 7 < 6 else 5]
    elif TANZT <= f < HOLT:                              # zweimal um den Baum herum, vorn vorbei und hinten zurück
        w = (f - TANZT) / (HOLT - TANZT) * 4 * math.pi
        mx = ZX + 0.5 + 7 * math.cos(w)
        my = 13 - (0, 1, 2, 1)[f % 4]
        vorn, ml, tanzt = math.sin(w) >= 0, math.sin(w) >= 0, True
    elif HOLT <= f < BRINGT:
        mx, ml = wegpunkt(f, ((HOLT, 46), (BRINGT - 2, 72))), False
    elif f >= BRINGT:
        mx = wegpunkt(f, ((BRINGT, 72), (HAENGT - 4, 46)))
        if HAENGT - 4 <= f < HAENGT + 4:
            my = 13 - (1, 2, 3, 3, 3, 2, 1, 0)[f - HAENGT + 4]
        elif f >= FROH:
            my = 13 - (0, 1, 2, 1)[(f // 2) % 4]
    geht = MAUS_K <= f < STAUNT or TANZT <= f < HAENGT - 4
    if mx is not None and not vorn:
        maus(b, mx, my, f, ml, geht, tanzt)
    biegt = (1, 1, 1, 0, 1, 0)[min(5, (f - HAENGT) // 2)] if f >= HAENGT else 0
    zweig(b, f, f >= HAENGT, biegt)
    if mx is not None and vorn:
        maus(b, mx, my, f, ml, geht, tanzt or f >= FROH)
        if BRINGT <= f < HAENGT:                         # sie trägt die Kugel hoch über dem Kopf
            b.figur(round(mx) - 2, round(my) - 10, KUGEL, KF)
    if STAUNT <= f < TANZT - 2:
        b.rechteck(44, 0, 2, 3, (255, 220, 60))
        b.rechteck(44, 4, 2, 1, (255, 220, 60))
    if TANZT <= f < HOLT:
        herzchen(b, mx, 0)
    # Hase und Kater ziehen mit ihren großen Bäumen davon
    if f < FORT:
        u = max(0, f - SCHIEBT)
        d = 30 * u / (FORT - SCHIEBT)
        geht = f >= SCHIEBT
        hop = (f // 4) % 2 if not geht else 0
        b.figur(round(2 - d), 0, BAUM, GF)
        z = list(HASE)
        if geht and (f // 3) % 2:
            z[-1] = "..wwwww..."
        mal(b, 20 - d, 13 - hop, z, HF, True)
        b.figur(round(52 + d * 1.2), 0, BAUM, GF)
        kater(b, 45 + d * 1.2, 13, f, geht=geht, steil=True)
        b.rechteck(round(45 + d * 1.2) + 4, 10, 5, 1, KATERF["o"])      # die Pfote am Stamm
    # der Bär kommt zu spät
    if f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, -8), (SUCHT, BX)))
        geht = f < SUCHT
        blick = 1 if f < SUCHT + 8 else -1 if f < SUCHT + 15 else 1
        tief = TRAUER <= f < STAUNT + 8
        froh = f >= FROH
        y = 13 - ((f // 5) % 2 * 2 if froh else 0)
        baer(b, x, y, f, blick, "froh" if froh else "auf", lacht=froh or f >= HAENGT, geht=geht, hoch=froh and (f // 5) % 2, tief=tief)
        if TRAUER <= f < MAUS_K + 6:
            gedanke(b)
        if SUCHT <= f < SIEHT:
            b.figur(25, 1, ["yyy", "..y", ".yy", "...", ".y."], {"y": (255, 220, 60)})
        if TRAUER + 4 <= f < STAUNT + 4:                 # eine Träne kullert
            b.rechteck(round(x) + 3, 8 + (f // 3) % 3, 1, 2, (150, 220, 255))
    if f >= FROH:                                        # der Zweig glitzert, und die beiden freuen sich
        for k, (x, y) in enumerate(((30, 3), (41, 5), (36, 2), (30, 8))):
            if (f // 5 + k) % 3 == 0:
                for q, r in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    b.setze(x + q, y + r, (255, 236, 130))
        herzchen(b, 46, (f // 9) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 230)
