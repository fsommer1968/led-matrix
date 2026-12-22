"""Zwei Pinguine sitzen vor einem Fenster im Eis wie vor dem Fernseher, erst schwimmt ein kleiner Fisch vorbei, dann ein Krake und dann ein riesiger Wal. Da wechselt der Blick auf die andere Seite, dort sitzen die Fische mit einer Tüte Popcorn und schauen begeistert den Pinguinen zu."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen, pinguin
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _requisiten import rahmen
from _truhe import Ausschnitt

NAME = "eisfernsehen"
TITEL = "Wer schaut hier wem zu?"
MODELL = "Opus 5.6"

EIS, EIS_H, EIS_D, SCHNEE = (150, 200, 246), (226, 242, 255), (96, 150, 224), (240, 246, 255)
MEER, MEER_D, SAND, SAND_D = (16, 62, 170), (10, 40, 124), (226, 180, 120), (170, 120, 90)
FX, FY, FB, FH = 27, 1, 34, 12                          # das Fenster von der Eisseite aus
WECHSEL, DRUEBEN, ENDE = 134, 142, 254
FISCH = ["..ooo..o", ".owkoooo", "oooooooo", "..ooo..o"]
KRAKE = ["..ppppp..", ".ppppppp.", ".pwkpwkp.", ".ppppppp.", "..ppppp..", ".p.p.p.p.", "p..p.p..p"]
WAL = ["......bbbbbbbbbbbb........", "...bbbbbbbbbbbbbbbbb....bb", "..bbbbbbbbbbbbbbbbbbb..bb.", ".bbwkbbbbbbbbbbbbbbbbbbbb.", ".bbbbbbbbbbbbbbbbbbbbbbb..", ".wwwwwwwwwwwbbbbbbbbbb....", "..wwwwwwwwwwwwbbbbbb......", "....wwwwwwwwwwwwb........."]
F = {"o": (255, 140, 40), "p": (255, 100, 170), "w": (255, 255, 255), "k": (20, 16, 40), "b": (90, 140, 240), "y": (255, 220, 70), "g": (110, 230, 140)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, EIS)
        for x, y, w in ((3, 2, 7), (13, 5, 6), (1, 8, 4), (18, 1, 5)):
            b.rechteck(x, y, w, 1, EIS_H)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, EIS_D)


def meer(b, x, y, w, h):
    b.rechteck(x, y, w, h, MEER)
    b.rechteck(x, y + h - 2, w, 2, MEER_D)


def eisseite(bild, f):
    rahmen(bild, FX - 1, FY - 1, FB + 2, FH + 2, EIS_D)
    meer(bild, FX, FY, FB, FH)
    a = Ausschnitt(bild, FX, FY, FX + FB - 1, FY + FH - 1)
    if 10 <= f < 52:                                    # erstes Programm: ein kleiner Fisch
        x = FX + FB + 5 - (FB + 10) * (f - 10) / 42
        mal(a, x, 8 + math.sin(f * 0.25), FISCH, F)
        for k in range(2):
            a.setze(x - 6 - 2 * k, 5 - k * 2 - (f // 6) % 2, (170, 220, 255))
    elif 52 <= f < 92:                                  # zweites Programm: ein Krake
        u = f - 52
        x = FX + 17 + 9 * math.sin(u * 0.08)
        y = 15 - 7 * weich(f, 52, 62) + 8 * weich(f, 82, 92)
        z = list(KRAKE)
        if (f // 5) % 2:
            z[5], z[6] = "..p.p.p..", ".p..p..p."
        mal(a, x, y + 2, z, F)
    elif f >= 92:                                       # drittes Programm: der riesige Wal
        x = FX + FB + 14 - (FB + 26) * (f - 92) / 42
        mal(a, x, 10 + math.sin(f * 0.15), WAL, F)
    for k, x in enumerate((6, 16)):
        staunt = f >= 96
        pinguin(bild, x, 13 - (huepft(f + 5 * k, 2, 7) if staunt else 0), f, versatz=9 * k)
        if staunt and f < 116:
            ausruf(bild, x - 1 + 1, 0, (230, 40, 90))


def popcorn(b, x, y, f):
    b.rechteck(x, y - 3, 5, 4, (255, 255, 255))
    for k in (0, 2, 4):
        b.rechteck(x + k, y - 3, 1, 4, (235, 45, 60))
    for dx, dy in ((0, -4), (2, -5), (3, -4), (1, -4), (4, -4)):
        b.setze(x + dx, y + dy, (255, 240, 170))


def meerseite(bild, f):
    """Von drüben: das Fenster ist links, die Fische sitzen rechts im Dunkeln davor."""
    bild.rechteck(0, 0, 64, 14, MEER)
    bild.rechteck(0, 14, 64, 1, SAND)
    bild.rechteck(0, 15, 64, 1, SAND_D)
    rahmen(bild, 1, 0, 28, 14, (190, 226, 255))
    bild.rechteck(2, 1, 26, 12, EIS)
    bild.rechteck(2, 11, 26, 2, SCHNEE)
    bild.rechteck(5, 3, 6, 1, EIS_H)
    bild.rechteck(19, 2, 7, 1, EIS_H)
    a = Ausschnitt(bild, 2, 1, 27, 12)
    for k, x in enumerate((9, 20)):                     # die Pinguine tanzen, ohne es zu ahnen
        s = round(math.sin(f * 0.2 + 3 * k))
        pinguin(a, x + s, 12 - huepft(f + 6 * k, 2, 8), f, links=(f // 16 + k) % 2 == 1, versatz=9 * k)
    lacht = f > DRUEBEN + 50
    # Fisch, Krake und noch ein Fisch schauen nach links
    s = [(f // 8 + k) % 2 for k in range(3)]
    z = list(FISCH)
    if (f // 9) % 2 and lacht:
        z[1] = ".owooooo"
    mal(bild, 39, 12 - s[0], z, F)
    zk = list(KRAKE)
    zk[2] = ".pkwpkwp."
    if lacht and (f // 9) % 2:
        zk[2] = ".ppppppp."
        zk[3] = ".ppkkkpp."
    mal(bild, 49.5, 13, zk, F)
    mal(bild, 59, 12 - s[2], [r.replace("o", "y") for r in FISCH], F)
    popcorn(bild, 42, 13, f)
    for k in range(2):                                  # ein Popcorn fliegt ins Maul
        u = (f + 14 * k) % 28
        if u < 12:
            x, y = bogen(u / 12, 44, 8, 48 if k else 36, 10, 3)
            bild.setze(x, y, (255, 250, 200))
    for k in range(3):                                  # Blasen steigen auf
        u = (f + 17 * k) % 50
        bild.setze(35 + 11 * k, 9 - u // 5, (140, 200, 255)) if u < 45 else None
    if lacht:
        herzen(bild, f, DRUEBEN + 50, ((54, 4), (32, 4)))


def extra(bild, f, leer):
    if f < WECHSEL:
        eisseite(bild, f)
    else:
        meerseite(bild, f)
        if f < DRUEBEN:                                 # weich hinüberblenden
            p = (f - WECHSEL + 1) / (DRUEBEN - WECHSEL + 1)
            weiss = (240, 248, 255)
            bild.px = [[mischen(weiss, c, p) for c in z] for z in bild.px]


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
