"""Die eine Maus winkt den Bären auf ihren roten Stuhl, die andere auf ihren blauen, er schaut hin und her und kann sich nicht entscheiden, da setzt er sich mitten dazwischen, und rums, sitzt er auf dem Boden. Die Mäuse schieben die beiden Stühle zusammen, und nun sitzen sie alle drei darauf und schauen ins Feuerwerk."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _kramladen import benommen
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import bluete

NAME = "zwei_stuehle"
TITEL = "Zwischen zwei Stühlen"
MODELL = "Opus 5.6"

HIMMEL = (24, 28, 98)
ROT, ROT_D, BLAU, BLAU_D = (250, 60, 70), (170, 34, 60), (70, 160, 255), (40, 100, 200)
RUECKT, SITZT, RUTSCHT, PLUMPS, SCHIEBT, ZUSAMMEN, HOCH, FERTIG, ENDE = 70, 92, 104, 112, 138, 160, 166, 184, 254
CX = 32


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for t, x, y, c in ((188, 9, 5, (255, 90, 100)), (196, 55, 5, (100, 220, 255)), (212, 8, 6, (255, 220, 70)), (220, 56, 5, (255, 120, 220))):
        bluete(bild, f, t, x, y, c, HIMMEL, 5)


def stuhl(b, x, farbe, dunkel, lehne):
    """Stuhl mit 11 Spalten Sitz ab Spalte x; lehne = -1 links, 1 rechts."""
    x = round(x)
    b.rechteck(x, 10, 11, 1, farbe)
    b.rechteck(x, 11, 1, 3, dunkel)
    b.rechteck(x + 10, 11, 1, 3, dunkel)
    lx = x if lehne < 0 else x + 9
    b.rechteck(lx, 4, 2, 6, farbe)
    b.rechteck(lx, 4, 2, 1, dunkel)


def baer(b, x, y, f, blick=0, art="ruhig", geht=False):
    z = list(BAERCHEN)
    if blick:
        z[2] = "bbkbbbk" if blick > 0 else "kbbbkbb"
        z[3] = "bbbbnkn" if blick > 0 else "nknbbbb"
    if art == "froh" and (f // 10) % 2 or f % 50 < 3:
        z[2] = "bobbbob"
    if art == "staunt":
        z[3], z[4] = "bbnnnbb", ".bkkkb."
    if geht and (f // 4) % 2:
        z[-1] = "..bbb.."
    mal(b, x + 0.5, y, z, BCF)


def winkt(b, x, y, f, links):
    s = 1 if links else -1                              # der äußere Arm, weg vom Stuhl
    a = x + (2 if links else -3)
    b.setze(a, y - 2, (185, 188, 210))
    if (f // 5) % 2:
        b.setze(a + s, y - 3, (185, 188, 210))
        b.setze(a + s, y - 4, (185, 188, 210))
    else:
        b.setze(a + s, y - 2, (185, 188, 210))
        b.setze(a + 2 * s, y - 3, (185, 188, 210))


def extra(bild, f, leer):
    # die Stühle: erst weit weg, dann dicht heran, rutschen fort, zuletzt zusammen
    r = 10 + 8 * weich(f, RUECKT, RUECKT + 14) - 7 * weich(f, RUTSCHT, PLUMPS) + 10 * weich(f, SCHIEBT, ZUSAMMEN)
    bl = 43 - 8 * weich(f, RUECKT, RUECKT + 14) + 7 * weich(f, RUTSCHT, PLUMPS) - 10 * weich(f, SCHIEBT, ZUSAMMEN)
    stuhl(bild, r, ROT, ROT_D, -1)
    stuhl(bild, bl, BLAU, BLAU_D, 1)
    # der Bär
    if f < SITZT:
        blick = (-1 if (f // 16) % 2 else 1) if 14 < f < RUECKT + 14 else 0
        baer(bild, CX, 13, f, blick)
        if 38 <= f < RUECKT:
            frage(bild, 31, 0, (255, 235, 110))
    elif f < RUTSCHT:
        q = weich(f, SITZT, SITZT + 6)
        baer(bild, CX, 13 - 4 * q, f)
    elif f < HOCH:
        q = weich(f, RUTSCHT + 2, PLUMPS)
        baer(bild, CX, 9 + 4 * q ** 2, f, art="staunt" if f < PLUMPS + 12 else "ruhig")
        if PLUMPS <= f < PLUMPS + 6:                    # rums
            for k in range(3):
                for s in (-1, 1):
                    bild.setze(CX + s * (6 + 2 * k + f - PLUMPS), 13 - k, (220, 230, 255))
        if PLUMPS + 4 <= f < SCHIEBT + 4:
            benommen(bild, f, CX, 3, 3, 5)
    else:
        x, y = bogen((f - HOCH) / 10, CX, 13, CX, 9, 1)
        baer(bild, CX, y, f, art="froh")
    # die Mäuse winken, schieben und setzen sich dazu
    for s, stuhl_x in ((-1, r), (1, bl)):
        aussen = stuhl_x - 4 if s < 0 else stuhl_x + 14
        if f < HOCH + 6:
            x, y = aussen, 13
            if RUECKT <= f < RUECKT + 14 or SCHIEBT <= f < ZUSAMMEN:
                y -= (f // 3) % 2
        else:
            x, y = bogen((f - HOCH - 6) / 12, aussen, 13, CX + s * 7.5, 9, 3)
        froh = f > FERTIG
        maus(bild, x, y, f, links=s > 0 and f < FERTIG, versatz=5 * (s + 1), zu_=froh and (f // 11 + s) % 3 == 0)
        if 12 < f < RUECKT:
            winkt(bild, round(x), 13, f + 3 * s, s > 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
