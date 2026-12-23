"""Der Wichtel will mit dem Schlauch eine Eisbahn spritzen, doch vorn kommt kein Tropfen heraus, er schüttelt ihn und schaut hinein, und hinter ihm staut sich das Wasser zu einer dicken Beule, denn der Elefant steht auf dem Schlauch. Die Maus zeigt auf den Fuß, der Elefant hebt ihn hoch, und der Wichtel bekommt alles auf einmal ins Gesicht, und dann tanzen sie auf dem Eis."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, scheibe, weich
from _figurinen import wichtel
from _fundus import elefant
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _schelme import WEISS

NAME = "schlauchsteher"
TITEL = "Der Elefant steht auf dem Schlauch"
MODELL = "Opus 5.6"

HIMMEL = (100, 168, 246)
SCHLAUCH, SCHLAUCH_D, WASSER = (255, 200, 40), (214, 140, 20), (90, 200, 255)
AUF, SCHUETTELT, SCHAUT, MAUS, ZEIGT, HEBT, SPRITZT, EIS, TANZ, ENDE = 14, 34, 62, 78, 100, 122, 136, 164, 184, 254
EX, WX = 41, 8                                          # Elefant und Wichtel


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    p = weich(f, EIS, TANZ)
    if p > 0:                                           # aus dem Wasser wird eine Eisbahn
        w = round(64 * p)
        bild.rechteck(0, 14, w, 1, (190, 236, 255))
        bild.rechteck(0, 15, w, 1, (120, 196, 246))
        for x in range(4, w - 3, 13):
            bild.rechteck(x + 3 * ((x // 13) % 2), 14, 3, 1, (255, 255, 255))


def hydrant(b, f):
    b.rechteck(57, 7, 5, 7, (235, 50, 60))
    b.rechteck(58, 6, 3, 1, (235, 50, 60))
    b.rechteck(56, 9, 7, 1, (255, 150, 140))
    b.rechteck(56, 13, 7, 1, (160, 24, 44))
    if f >= AUF:
        b.setze(59, 5, (255, 220, 90))


def extra(bild, f, leer):
    hydrant(bild, f)
    # der Schlauch liegt am Boden
    druck = weich(f, AUF, HEBT) if f < HEBT else 0
    if f < TANZ:
        for x in range(16, 56):
            bild.setze(x, 13, SCHLAUCH if (x // 2) % 2 else SCHLAUCH_D)
        bild.setze(15, 12, SCHLAUCH)
        bild.setze(56, 12, SCHLAUCH)
    if f < HEBT + 4 and druck > 0.05:                   # die Beule wächst
        r = 1 + 3.2 * druck
        scheibe(bild, 53, 13 - r, r, SCHLAUCH)
        scheibe(bild, 53, 13 - r, max(0, r - 1.6), (255, 236, 150))
        if (f // 3) % 2 and druck > 0.6:
            bild.setze(53, round(12 - 2 * r), (255, 255, 255))
    if HEBT <= f < SPRITZT:                             # und saust nach vorn
        x = 53 - 37 * (f - HEBT) / (SPRITZT - HEBT)
        scheibe(bild, x, 11, 2.5, SCHLAUCH)
        scheibe(bild, x, 11, 1, (255, 236, 150))
    # der Elefant
    hoch = HEBT - 6 <= f < SPRITZT + 6
    tanzt = f >= TANZ
    ex = EX + (3 * math.sin((f - TANZ) * 0.11) if tanzt else 0)
    winkt = [(0, 0), (2, 1), (3, -1), (3, -3)] if tanzt or hoch else [(0, 0), (1, 2), (1, 4)]
    elefant(bild, ex, 13, f, winkt, links=True, geht=False, froh=tanzt)
    if hoch:                                            # ein Fuß in der Luft
        bild.rechteck(EX - 3, 12, 6, 2, HIMMEL)
        bild.rechteck(EX - 2, 10, 4, 2, (104, 122, 184))
        for x in range(EX - 3, EX + 3):
            bild.setze(x, 13, SCHLAUCH if (x // 2) % 2 else SCHLAUCH_D)
    # der Wichtel mit dem Schlauchende
    if f < SPRITZT:
        schuettelt = SCHUETTELT <= f < SCHAUT - 6
        s = (f // 2) % 2 if schuettelt else 0
        if f >= SCHAUT:                                 # er schaut hinein
            wichtel(bild, WX, 13, f)
            bild.linie(15, 12, 14, 9, SCHLAUCH)
            bild.rechteck(12, 8, 3, 2, (255, 120, 40))
        else:
            wichtel(bild, WX, 13, f)
            bild.linie(12, 11 - s, 15, 12, SCHLAUCH)
            bild.rechteck(12, 9 - s, 2, 3, (255, 120, 40))
            bild.rechteck(12, 8 - s, 3, 1, (255, 120, 40))
        if SCHUETTELT <= f < SCHAUT:
            frage(bild, 16, 1, (255, 240, 120))
        if SCHAUT + 6 <= f < MAUS + 10:
            frage(bild, 16, 1, (255, 240, 120))
    elif f < TANZ:
        u = f - SPRITZT
        nass = u < 30
        x = WX - 2 * weich(u, 0, 8)
        wichtel(bild, x, 13, f, links=False, froh=not nass)
        if nass:                                        # alles auf einmal ins Gesicht
            bild.rechteck(13, 8, 3, 2, (255, 120, 40))
            bild.linie(15, 12, 15, 10, SCHLAUCH)
            scheibe(bild, x + 1, 8, 2.6, WASSER)
            scheibe(bild, x + 1, 8, 1.2, WEISS)
            bild.rechteck(round(x) + 2, 8, 13 - round(x) - 2, 2, WASSER)
            for k in range(8):
                v = (u + 3 * k) % 12
                w = -2.6 + 0.5 * k
                bild.setze(x + 1 + v * 0.8 * math.cos(w), 7 + v * 0.7 * math.sin(w) + 0.05 * v * v, WASSER if k % 2 else WEISS)
        else:
            bild.rechteck(11, 13, 4, 1, (255, 120, 40))
    else:
        x = WX + 2 + 3 * math.sin((f - TANZ) * 0.16)
        wichtel(bild, x, 13, f, froh=True, links=math.cos((f - TANZ) * 0.16) < 0)
    # die Maus
    if f:
        if f < TANZ:
            beule = 53 - 37 * (f - HEBT) / (SPRITZT - HEBT)
            springt = HEBT <= f < SPRITZT and abs(beule - 25) < 9
            maus(bild, 25, 13 - (5 if springt else (f // 5) % 2 if ZEIGT <= f < HEBT else 0), f, links=f < MAUS)
        else:
            maus(bild, 24 + 2.5 * math.sin((f - TANZ) * 0.2), 13, f, links=math.cos((f - TANZ) * 0.2) < 0)
        if ZEIGT <= f < HEBT:
            ausruf(bild, 25, 1, (255, 90, 90))
    if tanzt:
        herzen(bild, f, TANZ + 6, ((17, 4),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 198)
