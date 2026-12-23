"""Die Maus pfeift, und die kleine weiße Wolke am Himmel bekommt Ohren und einen Schwanz und ist ein Hund. Sie wirft ein Stöckchen, er holt es durch die Luft, und als er sich vor Freude schüttelt, schneit es, und dann rollt er sich auf dem Berg zusammen und schläft als seine weiße Spitze ein."""
import math

from szene import szene
from _beiwerk import herz, note
from _buehne import scheibe, weich
from _figurinen import bogen, zittern
from _form import mal, strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import weg, zu
from _zutaten import zett

NAME = "wolkenhund"
TITEL = "Der Wolkenhund"
MODELL = "Opus 5.6"

HIMMEL = (56, 128, 226)
WEISS, SCHATTEN, OHR, AUGE = (255, 255, 255), (196, 214, 246), (166, 190, 238), (30, 30, 80)
GRUEN, GRUEN_D, SCHNEE, SCHNEE_D = (90, 200, 80), (50, 140, 60), (240, 246, 255), (160, 178, 226)
BERG, GIPFEL = 49, 6                                    # Mitte und oberste Zeile
PFIFF, HUND, WURF, FAENGT, BRINGT, SCHUETTELT, GEHT, OBEN, SCHLAEFT, ENDE = 14, 34, 60, 92, 118, 132, 166, 196, 204, 254
SX = 11                                                 # hier schwebt er vor der Maus


HUND_Z = ["......oo....", ".....owww...", ".....owkww..", ".ww..owwwwn.", ".wwwwwwwww..", ".wwwwwwww...", "..ssssss....", "..ww..ww...."]
LAUF_Z = HUND_Z[:7] + [".ww....ww..."]
ROLLT = [".....wwwwww...", ".oowwwwwwwww..", "wwoowwwwwwwww.", "wkkoowwwwwwwww", "nwwwwwwwwwwsss"]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, GRUEN)
        b.rechteck(0, 15, 64, 1, GRUEN_D)
        for k in range(14 - GIPFEL):                    # der Berg
            h = 5 + round(1.15 * k)
            b.rechteck(BERG - h, GIPFEL + k, 2 * h + 1, 1, (92, 108, 176))
            b.rechteck(BERG - h, GIPFEL + k, 2, 1, (124, 140, 206))
    p = weich(f, SCHUETTELT + 14, GEHT + 14)
    if p > 0:                                           # die Wiese wird weiß
        n = round(64 * p)
        for x in range(64):
            if (x * 37) % 64 < n:
                bild.setze(x, 14, SCHNEE)
                bild.setze(x, 15, SCHNEE_D)


def ort(f):
    """Weg des Wolkenhunds am Himmel."""
    x, laeuft, links = weg(f, ((0, SX), (WURF + 8, SX), (FAENGT, 43), (FAENGT + 4, 43), (BRINGT, SX + 3), (BRINGT + 10, SX + 3), (SCHUETTELT, SX), (GEHT, SX), (OBEN, BERG), (400, BERG)))
    y = 6.6 + 0.4 * math.sin(f / 8) * (f < GEHT)
    if f >= GEHT:
        y = 6.6 - 1.1 * weich(f, OBEN, SCHLAEFT)
    return x, y, laeuft, links


def hund(b, x, y, f, links, laeuft, stock):
    z = list(LAUF_Z if laeuft and (f // 4) % 2 else HUND_Z)
    if zu(f, 50, 20):
        z[2] = z[2].replace("k", "o")
    mal(b, x, y, z, {"w": WEISS, "s": SCHATTEN, "o": OHR, "k": AUGE, "n": AUGE}, links)
    s = -1 if links else 1
    w = (f // 3) % 2
    for dx, dy in ((-6, -5), (-7, -5), (-7, -6), (-8 + w, -7)):    # puscheliger Schwanz
        b.setze(round(x) + s * dx - (1 if links else 0), round(y) + dy, WEISS)
    if stock:
        b.rechteck(round(x) + (3 if s > 0 else -8), round(y) - 3, 6, 1, (170, 96, 50))     # quer im Maul
        b.setze(round(x) + (4 if s > 0 else -5), round(y) - 3, WEISS)


def extra(bild, f, leer):
    x, y, laeuft, links = ort(f)
    # Wolke, Hund oder schlafende Spitze
    if f < HUND:
        q = weich(f, PFIFF + 8, HUND)
        ruck = zittern(f) if f > HUND - 10 else 0
        for dx, dy, r in ((-4, 0, 2.3), (-1, -1, 2.3), (2, -1, 2.3), (5, 0, 2.3), (0, 0, 2.3)):
            scheibe(bild, SX + dx + ruck, 4 + dy, r, WEISS)
        bild.rechteck(SX - 5 + ruck, 6, 12, 1, SCHATTEN)
    elif f < SCHLAEFT:
        ruck = zittern(f) if SCHUETTELT <= f < GEHT - 8 else 0
        stock = FAENGT <= f < BRINGT + 4
        hund(bild, x + ruck, y, f, links, laeuft, stock)
    else:
        z = list(ROLLT)
        if (f // 14) % 2:
            z[0] = "....wwwwwwww.."
        mal(bild, BERG + 0.5, GIPFEL, z, {"w": WEISS, "o": OHR, "k": AUGE, "n": AUGE, "s": SCHATTEN})
        if f >= SCHLAEFT + 8:
            zett(bild, f, BERG + 8, 3, (255, 255, 255))
    # das Stöckchen fliegt
    if WURF <= f < FAENGT:
        p = min(1, (f - WURF) / (FAENGT - WURF - 4))
        sx, sy = bogen(p, 26, 8, 48, 5, 1.6)
        w = f * 0.5
        strich(bild, [(sx - 2 * math.cos(w), sy - 2 * math.sin(w)), (sx + 2 * math.cos(w), sy + 2 * math.sin(w))], (170, 96, 50))
    if BRINGT + 4 <= f < BRINGT + 14:                   # er lässt es fallen
        p = (f - BRINGT - 4) / 10
        bild.rechteck(round(SX - 3 + 5 * p), round(5 + 8 * p * p), 4, 1, (170, 96, 50))
    elif f >= BRINGT + 14:
        bild.rechteck(SX + 2, 13, 4, 1, (170, 96, 50))
    # er schüttelt sich: es schneit
    if SCHUETTELT <= f < GEHT + 26:
        for k in range(22):
            u = f - SCHUETTELT - (k * 1.6)
            if 0 <= u < 24:
                a = 0.35 + (k * 0.618 % 1) * 2.4
                px = SX + (5 + u * 1.1) * math.cos(a) * 1.5
                py = 3 + 0.1 * u + 0.017 * u * u + 2 * math.sin(a)
                if py < 14:
                    bild.setze(px, py, WEISS)
    # die Maus
    wirft = WURF - 4 <= f < WURF + 4
    froh = BRINGT <= f < BRINGT + 16 or SCHUETTELT + 6 <= f < GEHT - 4
    maus(bild, 22, 13 - (huepft(f, 2, 12) if froh else 1 if wirft else 0), f, links=f < WURF - 20 or f >= FAENGT + 14 and f < GEHT + 8)
    if WURF - 14 <= f < WURF:
        bild.rechteck(26, 8 - (f >= WURF - 4), 1, 4, (170, 96, 50))
    if PFIFF - 4 <= f < HUND:
        note(bild, f, 25, 3, (255, 236, 110))
    if f >= SCHLAEFT + 14:
        herz(bild, 22, 4 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
