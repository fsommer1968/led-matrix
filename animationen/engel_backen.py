"""Hoch oben auf der Wolke backen zwei Engel mit Kochmützen Plätzchen, der eine rollt den Teig aus, und der andere schüttelt so eifrig den Mehlsack, dass das Mehl über den Rand rieselt. Unten auf der Erde kommt es als Schnee an, das Kind freut sich, und zum Schluss segelt ihm noch ein frisches Sternplätzchen in die Hände."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft
from _krabbelkiste import dach, hauswand
from _krimskrams import wegpunkt
from _neubau import SCHATTEN, SCHNEE, WEISS, kind
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "engel_backen"
TITEL = "Mehl vom Himmel"
MODELL = "Opus 5.6"

HIMMEL = (52, 88, 186)
ENGEL = ["..mmmmm..", "..mmmmm..", "...www...", "..yhhhy..", "..ykhky..", "g.yhhhy.g", "gggpppggg", ".ggpppgg.", "..ppppp..", "..ppppp.."]
EF = {"m": WEISS, "w": (214, 224, 250), "y": (255, 206, 70), "h": (250, 208, 176), "k": (40, 20, 50), "g": (206, 230, 255), "l": (190, 110, 110)}
TEIG, HOLZ, KEKS, SACK, SACK_D = (255, 222, 150), (214, 140, 84), (246, 164, 70), (226, 190, 140), (170, 110, 70)
STICHT, SCHUETTELT, RUNTER, UNTEN, KEKS_, FAENGT, ENDE = 34, 52, 92, 122, 146, 172, 206
TIEF = 20
SX = 45


def engel(b, x, y, f, kleid, versatz, froh=False):
    z = list(ENGEL)
    if zu(f, 50, 12 + versatz) or froh and (f // 9) % 2:
        z[4] = "..ylhly.."
    if (f // 5) % 2:
        z[5], z[7] = "..yhhhy..", "gg.ppp.gg"
    mal(b, x + 0.5, y, z, {**EF, "p": kleid})


STERN = ["...k...", "..kkk..", "kkkkkkk", ".krkgk.", "kkkbkkk", "..kkk..", "...k..."]


def sternkeks(b, x, y):
    """Sternplätzchen mit bunten Streuseln, 7 breit und 7 hoch, unterste Zeile y."""
    mal(b, x + 0.5, y, STERN, {"k": KEKS, "r": (240, 50, 80), "g": (60, 190, 100), "b": (255, 250, 230)})


def sack(b, x, y, gekippt):
    """Mehlsack: stehend mit zugebundenem Zipfel oder waagerecht gekippt, vorn quillt das Mehl heraus."""
    x, y = round(x), round(y)
    if gekippt:
        for r, z in enumerate((".sss...s", "sssss.dw", "ssswssdw", "ssswssdw", "sssss.dw", ".sss...s")):
            for q, c in enumerate(z):
                if c != ".":
                    b.setze(x + q, y + r, {"s": SACK, "d": SACK_D, "w": WEISS}[c])
    else:
        for r, (a, n) in enumerate(((1, 5), (2, 3), (1, 5), (0, 7), (0, 7), (0, 7), (0, 7), (1, 5))):
            b.rechteck(x + a, y + r, n, 1, SACK if r != 1 else SACK_D)
        b.rechteck(x + 2, y + 4, 3, 2, WEISS)


def extra(bild, f, leer):
    c = -round(wegpunkt(f, ((RUNTER, 0), (UNTEN, TIEF))))
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, HIMMEL)
    # oben: die Wolke mit der Backstube
    wolke = leer if f < RUNTER else None
    for e in (bild, wolke):
        if e is None:
            continue
        for x0, n, y in ((1, 8, 11), (46, 6, 11), (0, 54, 12), (0, 54, 13), (3, 14, 14), (20, 13, 14), (36, 15, 14), (5, 9, 15), (39, 9, 15)):
            e.rechteck(x0, y + c, n, 1, (214, 226, 255) if y > 14 else WEISS)
    schuettelt = SCHUETTELT <= f < UNTEN + 40
    ruck = (f // 3) % 2 if schuettelt else 0
    if c > -16:
        engel(bild, 9, 11 + c, f, (255, 130, 180), 0)
        engel(bild, SX - 6, 11 + c - ruck, f, (130, 190, 255), 9)
        bild.rechteck(14, 9 + c, 19, 1, HOLZ)           # der Tisch
        bild.rechteck(15, 10 + c, 2, 2, (170, 100, 66))
        bild.rechteck(30, 10 + c, 2, 2, (170, 100, 66))
        if f < STICHT:                                  # das Nudelholz rollt hin und her
            weit = 5 + min(9, f // 3)
            bild.rechteck(16, 8 + c, weit + 1, 1, TEIG)
            rx = 18 + round((weit - 4) * (0.5 + 0.5 * math.sin(f * 0.35)))
            bild.rechteck(rx - 1, 6 + c, 5, 2, (240, 170, 110))
            bild.setze(rx - 2, 7 + c, (190, 80, 60))
            bild.setze(rx + 4, 7 + c, (190, 80, 60))
            bild.rechteck(13, 7 + c, 2, 1, (250, 208, 176))
        else:                                           # dann liegen Sternplätzchen da
            for k in range(2):
                if f >= STICHT + 8 * k:
                    sternkeks(bild, 19 + 8 * k, 8 + c)
        # der Mehlsack: erst aufrecht, dann über den Rand gekippt
        if f < SCHUETTELT - 6:
            sack(bild, SX - 1, 4 + c, False)
        else:
            sack(bild, SX - 1, 4 + c - ruck, True)
    # Mehl rieselt vom Sack bis zur Erde und wird zu Schnee
    if f >= SCHUETTELT:
        u = f - SCHUETTELT
        for k in range(34):
            alter = u - (k * 1.3) % 44
            if alter < 0:
                continue
            q = alter % 44
            y = 9 + q * 0.62
            if y < 14 and k % 2:                        # am Sack fällt es in dicken Klumpen
                bild.rechteck(SX + 8 + k % 3, round(y + c), 2, 2, WEISS)
            breit = 1 + min(26, max(0, (y - 14)) * 2.4)
            x = SX + 9 + ((k * 17) % 11 - 5) / 5 * breit * (1.0 if (k * 17) % 11 > 5 else 1.7) + (f // 9 + k) % 2
            yy = round(y + c)
            if yy < 14 + TIEF + c and 0 <= x < 64 and not (c < -10 and (abs(x - KX) < 7 and yy > 2)):
                bild.setze(x, yy, WEISS)
    # unten: verschneites Haus und das Kind
    g = TIEF + c
    if g < 16:
        bild.rechteck(0, 14 + g, 64, 1, SCHNEE)
        bild.rechteck(0, 15 + g, 64, 1, SCHATTEN)
        hauswand(bild, 12, 13 + g, 17, 7, an=True)
        dach(bild, 12, 6 + g, 19, 4, schornstein=5)
        froh = f >= UNTEN + 8
        faengt = f >= FAENGT
        kind(bild, KX, 13 + g - (huepft(f, 1, 7) if froh else 0), f, links=True, arme="hoch" if froh else "", froh=froh and not KEKS_ <= f < FAENGT, mund="lacht" if froh else "o")
        if KEKS_ <= f < FAENGT:
            p = (f - KEKS_) / (FAENGT - KEKS_)
            sternkeks(bild, KX - 11 + 3 * math.sin(p * 9), -2 + 10 * p)
        elif faengt:
            sternkeks(bild, KX - 11, 8 - (huepft(f, 1, 7)))
            herzchen(bild, 26, 1 + (f // 10) % 2)
    if f >= UNTEN:
        leer.rechteck(0, 14, 64, 1, SCHNEE)
        leer.rechteck(0, 15, 64, 1, SCHATTEN)


KX = 46
bilder = sparblende(szene("kammer", [], [], ende=ENDE, extra=extra))
