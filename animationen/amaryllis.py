"""Die Maus sitzt auf der dicken Amarylliszwiebel im Blumentopf und schläft ein, da taucht am Fensterbrett der Kater auf und holt mit der Pfote aus. Im selben Augenblick schießt unter ihr der grüne Stängel in die Höhe und trägt sie am verschneiten Fenster hinauf, und ganz oben geht die riesige rote Blüte auf, in der die Maus aufwacht und vor Freude hüpft."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _gestalten import huepft
from _kramkiste import schlafz5
from _krimskrams import wegpunkt
from _neubau import DUNKEL, WEISS
from _schatulle import sparblende
from _schwenk import Blick
from _setzkasten import herzchen, tanne
from _stell import zu
from _wunderbeutel import katerkopf

NAME = "amaryllis"
TITEL = "Die Amaryllis schießt hoch"
MODELL = "Opus 5.6"

HIMMEL, RAHMEN, BRETT = (70, 124, 214), (150, 116, 226), (236, 226, 240)
TOPF, TOPF_H = (120, 70, 210), (160, 110, 240)
GRUEN, GRUEN_H = (40, 170, 70), (120, 226, 90)
ROT, ROT_D, STREIF = (240, 24, 50), (206, 14, 48), (255, 190, 196)
FELL = (255, 146, 50)
MX, KX = 29, 51
SCHLAEFT, TAUCHT, DA, HOLT, SCHIESST, STAUNT, WEITER, OBEN, KNOSPE, BLUEHT, OFFEN, WACH, WINKT, ENDE = 14, 26, 42, 54, 60, 67, 84, 122, 128, 136, 152, 162, 174, 224
HOCH = 31
MAUS = ["..bbb......", ".baaab.bb..", ".baaabbbb..", "..bbbbbkbb.", "...bbbbbbba", "..bbbbbbb..", "a.bbbbbb...", "aaabbbaab.."]
MF = {"a": (255, 130, 170), "b": (210, 214, 236), "k": DUNKEL, "d": (90, 80, 130)}
ZWIEBEL = ["...ooo...", ".oodoodo.", "ooodoodoo", "ooodoodoo"]
ZF = {"o": (236, 160, 90), "d": (180, 100, 60)}
FF = {"R": ROT, "D": (170, 8, 40), "g": GRUEN, "h": GRUEN_H}
KNOSPE1 = ["..RRR..", ".RRRRR.", ".gRRRg.", ".ggRgg.", "..ggg..", "..ggg.."]
KNOSPE2 = ["..RRRRR..", "RRRRDRRRR", "RRRRDRRRR", "RRRRDRRRR", ".gRRRRRg.", "..ggggg.."]
# Blütenblätter: Spitze zu (quer, hoch) und Spitze offen, halbe Breite, hinten?
BLAETTER = (((-2, -7), (-12, -8), 3.0, True), ((2, -7), (12, -8), 3.0, True), ((-4, -6), (-17, -3), 2.8, False), ((4, -6), (17, -3), 2.8, False), ((-3, -4), (-10, 3), 2.7, False), ((3, -4), (10, 3), 2.7, False))


def fenster(b):
    """Hohes Fenster mit Sprossen; die Bühne reicht von Zeile -HOCH bis 15."""
    b.rechteck(0, -HOCH - 1, 64, HOCH + 16, HIMMEL)
    for x in (3, 59):
        b.rechteck(x, -HOCH - 1, 2, HOCH + 16, RAHMEN)
    for y in (-5, -14, -23):
        b.rechteck(0, y, 64, 1, RAHMEN)
    b.rechteck(0, 15, 64, 1, BRETT)
    tanne(b, 14, 14, (52, 98, 184), False)              # draußen eine ferne Tanne, hoch oben der Mond
    mal(b, 11, -25, [".yyy", "yyy.", "yy..", "yy..", "yyy.", ".yyy"], {"y": (255, 236, 150)})


def blatt(b, s, lang):
    """Langes, gebogenes Blatt neben der Zwiebel."""
    for k in range(round(lang)):
        x = MX + s * (4 + round(4 * math.sin(min(1.5, k * 0.14))) + (k > 10))
        b.rechteck(x - (s < 0), 10 - k, 2, 1, GRUEN if k % 9 else GRUEN_H)


def blumenblatt(b, x, y, dx, dy, breit, farbe):
    """Spitzes Blütenblatt von (x, y) bis zur Spitze (x + dx, y + dy) mit hellem Streifen."""
    lang = math.hypot(dx, dy)
    for py in range(-12, 7):
        for px in range(-19, 20):
            t = (px * dx + py * dy) / lang ** 2
            d = abs(px * dy - py * dx) / lang
            if 0 <= t <= 1.02 and d <= breit * math.sin(math.pi * min(1, max(0, t)) ** 0.7) + 0.35:
                b.setze(x + px, y + py, STREIF if d < 0.5 and 0.3 < t < 0.75 else farbe)


def bluete(b, x, y, p, vorn):
    """Die Blüte geht auf (p von 0 bis 1); vorn = die beiden Blätter vor der Maus, sonst die vier dahinter."""
    for k, ((ax, ay), (ox, oy), breit, dunkel) in enumerate(BLAETTER):
        if (k > 3) == vorn:
            blumenblatt(b, x, y, ax + (ox - ax) * p, ay + (oy - ay) * p, breit, ROT_D if dunkel else ROT)
    if vorn:
        b.rechteck(x - 1, y, 3, 2, ROT)
        if p > 0.9:                                     # Staubgefäße
            for d in (-4, -2, 0, 2, 4):
                b.setze(x + d, y + (0 if abs(d) == 4 else 1), (255, 226, 60))


def maus(b, x, y, f, schlaeft=False, froh=False):
    """Sitzende Maus, 11 breit und 8 hoch, schaut nach rechts."""
    z = list(MAUS)
    if schlaeft:
        z[3] = "..bbbbddbb."
    elif zu(f, 40, 6) or froh and (f // 9) % 2:
        z[3] = "..bbbbbdbb."
    mal(b, x + 0.5, y, z, MF)


def kater(b, f):
    """Der Kater taucht hinter dem Fensterbrett auf, schlägt zu und reckt dann staunend den Hals."""
    if f < TAUCHT:
        return
    y = round(wegpunkt(f, ((TAUCHT, 27), (DA, 13), (SCHIESST + 3, 13), (STAUNT, 9))))
    b.rechteck(KX - 4, y, 9, max(0, 15 - y), FELL)
    katerkopf(b, KX, y, f, augen="weit" if f >= SCHIESST + 2 else "auf", blick=-1)
    if DA <= f < HOLT and (f // 5) % 2:                 # er leckt sich das Maul
        b.rechteck(KX - 1, y, 3, 1, (255, 100, 140))
    if f >= DA:
        b.rechteck(KX + 4, 13, 4, 2, FELL)              # die Pfoten auf dem Brett
        b.rechteck(KX + 4, 14, 4, 1, WEISS)
    if HOLT <= f < SCHIESST + 5:                        # patsch, ins Leere
        p = wegpunkt(f, ((HOLT, 0), (SCHIESST, 1)))
        px, py = wegpunkt(f, ((HOLT, KX - 11), (HOLT + 4, KX - 11), (SCHIESST + 1, KX - 14))), 11 - 7 * min(1, p * 1.5)
        strich(b, [(KX - 9, 13), (px + 1, py + 3)], FELL, 3)
        b.rechteck(round(px), round(py), 4, 4, WEISS)   # runde Tatze mit rosa Ballen
        for q, r in ((0, 0), (3, 0)):
            b.setze(round(px) + q, round(py) + r, HIMMEL)
        b.rechteck(round(px) + 1, round(py) + 2, 2, 1, (255, 150, 180))
    elif f >= DA:
        b.rechteck(KX - 8, 13, 4, 2, FELL)
        b.rechteck(KX - 8, 14, 4, 1, WEISS)


def extra(bild, f, leer):
    m = round(wegpunkt(f, ((SCHIESST, 0), (STAUNT, 6), (WEITER, 6), (OBEN, HOCH))))
    b, l = Blick(bild, 0, -m), Blick(leer, 0, -m if f < ENDE - 10 else 0)   # die Kamera steigt mit; am Ende blendet das Fensterbrett wieder ein
    fenster(b)
    fenster(l)
    for k in range(12):                                 # draußen fallen dicke Flocken
        x = (11 + k * 23) % 64
        y = (k * 11 + f * 0.4) % (HOCH + 16) - HOCH
        if x not in (3, 4, 59, 60) and y < 14 and not (6 < x < 16 and y < -20) and not abs(x - MX - 4) < 16 and not (f >= WACH - 4 and x > 44):
            b.setze(x, y, WEISS)
    kater(b, f)
    lang = min(15, 3 + m)
    blatt(b, -1, lang)
    blatt(b, 1, lang * 0.85)
    oben = 13 - m                                       # unterste Zeile der Knospe
    if m > 5:
        b.rechteck(MX - 1, oben, 3, 9 - oben, GRUEN)
        b.rechteck(MX - 1, oben, 1, 9 - oben, GRUEN_H)
    if m and f < BLUEHT:
        mal(b, MX + 0.5, oben, KNOSPE1 if f < KNOSPE else KNOSPE2, FF)
    dx = (0, 1, 0, -1)[(f // 2) % 4] if HOLT <= f < SCHIESST else 0
    mal(b, MX + 0.5 + dx, 11, ZWIEBEL, ZF)
    b.rechteck(MX - 6, 12, 13, 1, TOPF_H)
    b.rechteck(MX - 5, 13, 11, 2, TOPF)
    # die Maus schläft, wird hinaufgetragen und wacht in der Blüte auf
    y = 7 - m
    if f < BLUEHT:
        maus(b, MX + dx, y, f, schlaeft=f >= SCHLAEFT)
    else:
        p = wegpunkt(f, ((BLUEHT, 0), (OFFEN, 1)))
        froh = f >= WINKT
        bluete(b, MX, oben - 2, p, False)
        maus(b, MX, y + round(3 * p) - (huepft(f, 1, 7) if froh else 0), f, schlaeft=f < WACH, froh=froh)
        bluete(b, MX, oben - 2, p, True)
    if SCHLAEFT + 4 <= f < TAUCHT + 10 or WEITER + 6 < f < KNOSPE:
        schlafz5(bild, f, MX + 9, 3, WEISS)
    zeichen(bild, f, "ausruf", WACH, 12, 47, 0, (255, 236, 90))
    if f >= WINKT:
        herzchen(bild, 51, 0 + (f // 10) % 2, (255, 120, 170))


bilder = sparblende(szene("kammer", [], [], ende=ENDE, extra=extra))
