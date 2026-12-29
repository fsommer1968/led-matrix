"""Das Eichhörnchen weiß nicht, wohin mit seinen vielen Nüssen, da wirft es dem Schneemann eine nach der anderen in den Mund, und sein Bauch wird dicker und dicker. Der Winter vergeht, die Sonne schmilzt ihn weg, und wo er stand, liegt unter seinem Hut der ganze Berg Nüsse zwischen den ersten Blumen."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _gestalten import wurf
from _krimskrams import himmelsfarbe, wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, TAG, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "nussbauch"
TITEL = "Der Schneemann als Vorratskammer"
MODELL = "Opus 5.6"

NACHT = (26, 40, 116)
WIESE, WIESE_D = (70, 196, 80), (34, 136, 60)
HORN = ["..tt.......", ".tttt..o.o.", ".ttttt.ooo.", ".tttt..okoo", "..ttt..oooo", "...ttooow..", "...toooww..", "....ooow...", "....oo.oo.."]
HF = {"t": (196, 70, 30), "o": (244, 124, 40), "w": (255, 226, 190), "k": DUNKEL, "d": (150, 60, 24)}
NUSS = ["..d..", "ddddd", "nhnnn", "nnnnn", ".nnn."]
NF = {"d": (104, 50, 22), "n": (222, 134, 48), "h": (255, 226, 150)}
HUT = ["..hhhhhhh..", "..rrrrrrr..", "hhhhhhhhhhh"]
SF = {"w": WEISS, "u": (206, 218, 255), "k": DUNKEL, "h": (110, 70, 210), "r": (255, 206, 50), "o": (255, 130, 30), "p": (255, 170, 190), "m": (170, 30, 80), "a": (150, 84, 52)}
STAPEL = [(15, 13), (21, 13), (27, 13), (33, 13), (30, 8), (24, 8), (18, 8)]          # so liegen die Nüsse am Anfang (linke Spalte, unterste Zeile)
BERG = [(37, 13), (43, 13), (49, 13), (55, 13), (46, 8), (52, 8), (40, 8)]           # und so am Ende
SX, HX = 48, 7
FRAGT, IDEE, WIRFT, TAKT, FLUG = 8, 25, 38, 10, 9
SATT, GEHT, NACHTS, TAGT, TAUT, WEGG, KOMMT, DA, NIMMT, ENDE = 111, 120, 130, 147, 154, 204, 204, 218, 218, 250


def hoernchen(b, x, y, f, links=False, laeuft=False, arm="", augen="auf"):
    """Eichhörnchen von der Seite, 11 breit und 9 hoch, schaut nach rechts; arm: '', hoch, vor, kratzt."""
    x, y, s = round(x), round(y), -1 if links else 1
    z = list(HORN)
    if laeuft and (f // 3) % 2:
        z[7], z[8] = "...ooooo...", "...oo...oo."
    if augen == "zu" or augen == "auf" and zu(f, 48, 14) or augen == "froh" and (f // 9) % 2:
        z[3] = z[3].replace("k", "d")
    mal(b, x + 0.5, y, z, HF, links)
    if arm == "hoch":
        strich(b, [(x + 3 * s, y - 3), (x + 5 * s, y - 5), (x + 5 * s, y - 6)], HF["o"])
    elif arm == "vor":
        b.rechteck(min(x + 2 * s, x + 5 * s), y - 3, 4, 1, HF["d"])


def nuss(b, x, y):
    b.figur(round(x), round(y) - 4, NUSS, NF)


def hut(b, x, y):
    b.figur(round(x) - 5, round(y) - 2, HUT, SF)


def bauch(b, x, w, oben):
    """Runder Schneebauch, halbe Breite w, von Zeile oben bis 13."""
    n = 13 - oben
    for y in range(oben, 14):
        k = y - oben
        h = w - (2 if k == 0 else 1 if k == 1 or y == 13 else 0)
        for q in range(-round(h), round(h) + 1):
            b.setze(x + q, y, SF["u"] if y == 13 or q > h - 1.5 else WEISS)


def kopf(b, x, y, f, breit=5, hoch=6, augen="auf", mund="zu", blick=0, nase=True):
    """Runder Schneemannkopf, halbe Breite breit, unterste Zeile y; mund: zu, froh, auf (weit offen), kaut."""
    x, y = round(x), round(y)
    for k in range(hoch):
        h = breit - (1 if k in (0, hoch - 1) else 0)
        b.rechteck(x - h, y - k, 2 * h + 1, 1, WEISS)
    a = min(3, breit - 1)
    ay = y - hoch + 2
    zu_ = augen == "zu" or augen == "auf" and zu(f, 56, 30)
    for s in (-1, 1):
        if zu_:
            b.rechteck(x + s * a - (s > 0), ay + 1, 2, 1, (110, 100, 160))
        else:
            b.rechteck(x + s * a + blick, ay - (augen == "weit"), 1, 2 + (augen == "weit"), DUNKEL)
        if hoch > 4 and mund != "auf":
            b.setze(x + s * (a + 1), ay + 2, SF["p"])
    if nase:
        b.rechteck(x - 1 + blick, ay + 1, 2, 1, SF["o"])
    if mund == "auf":
        b.rechteck(x - 2, y - 2, 5, 3, SF["m"])
        b.rechteck(x - 1, y, 3, 1, (255, 120, 150))
    elif mund == "kaut":
        b.rechteck(x - 1, y - 1, 3, 1, SF["m"])
    elif mund == "froh":
        b.rechteck(x - 1, y - 1, 3, 1, SF["m"])
        b.setze(x - 2, y - 2, SF["m"])
        b.setze(x + 2, y - 2, SF["m"])


def aeste(b, x, w, y, hoch):
    for s in (-1, 1):
        strich(b, [(x + s * w, y), (x + s * (w + 3), y - (3 if hoch else 1))], SF["a"])


def blume(b, x, u, farbe):
    """Eine Blume wächst und geht auf; u = Bilder seit dem Keimen."""
    if u <= 0:
        return
    h = min(4, 1 + u // 3)
    b.rechteck(x, 14 - h, 1, h, (20, 130, 50))
    if u >= 14:
        b.rechteck(x - 1, 9, 3, 1, farbe)
        b.rechteck(x, 8, 1, 3, farbe)
        b.setze(x, 9, (255, 240, 120))
    elif u >= 9:
        b.rechteck(x, 9, 1, 2, farbe)


def sonne(b, x, y, f):
    """Große lachende Sonne mit kurzen Strahlen."""
    x, y = round(x), round(y)
    for k in range(5):
        w = (0, 2, 4, 4, 4)[k]
        b.rechteck(x - w - (k == 1), y - 4 + k, 2 * w + 1 + 2 * (k == 1), 1, (255, 214, 50))
        b.rechteck(x - w - (k == 1), y + 4 - k, 2 * w + 1 + 2 * (k == 1), 1, (255, 214, 50))
    for s in (-1, 1):
        b.rechteck(x + 2 * s, y - 1, 1, 2, (120, 50, 20))
        b.setze(x + 2 * s, y + 2, (230, 80, 40))
    b.rechteck(x - 1, y + 3, 3, 1, (230, 80, 40))
    for k in range(8):
        w = k * math.pi / 4
        r = 6 + (f // 8 + k) % 2
        b.setze(x + r * math.cos(w), y + r * math.sin(w), (255, 170, 30))


def extra(bild, f, leer):
    dunkel = wegpunkt(f, ((NACHTS - 8, 0), (NACHTS, 1), (TAGT, 1), (TAGT + 10, 0)))
    himmel = himmelsfarbe((TAG, NACHT), dunkel)
    p = min(1, max(0, (f - TAUT - 6) / (WEGG - TAUT - 6)))     # so weit ist getaut
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, himmel if e is bild else TAG)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    if p > 0:                                            # die Wiese wächst von beiden Seiten unter dem Schnee hervor
        weit = round(34 * min(1, p * 1.25))
        for x0 in (0, 64 - weit):
            b.rechteck(x0, 14, weit, 1, WIESE)
            b.rechteck(x0, 15, weit, 1, WIESE_D)
    if TAGT <= f:
        sonne(b, 24, wegpunkt(f, ((TAGT, -8), (TAGT + 14, 5), (WEGG - 10, 5), (WEGG + 4, -9))), f)
    geschluckt = sum(f >= WIRFT + TAKT * k + FLUG for k in range(7))
    geworfen = sum(f >= WIRFT + TAKT * k for k in range(7))
    glup = any(0 <= f - (WIRFT + TAKT * k + FLUG) < 3 for k in range(7))
    # der Schneemann, erst dünn, dann immer dicker, dann schmilzt er
    w = 5 + geschluckt * 6 / 7 + (1 if glup else 0)
    if f < TAUT + 6:
        aeste(b, SX, round(w), 10, glup or SATT <= f < GEHT)
        bauch(b, SX, w, 8)
        offen = WIRFT - 4 <= f < WIRFT + 6 * TAKT + FLUG and not glup
        if f < WIRFT - 4:
            au, mu, bl = "auf", "froh", -1
        elif f < SATT:
            au, mu, bl = "zu" if glup else "auf", "auf" if offen else "kaut", 0 if glup else -1
        elif f < NACHTS:
            au, mu, bl = "zu" if f < SATT + 6 else "auf", "froh", -1
        elif f < TAGT + 6:
            au, mu, bl = "zu", "froh", 0
        else:
            au, mu, bl = "weit", "kaut", -1
        kopf(b, SX, 8, f, 5, 6, au, mu, bl)
        for k in range(3):
            b.setze(SX, 10 + k, SF["h"]) if k != 1 else None
        hut(b, SX, 2)
    else:
        for k, (x, y) in enumerate(BERG):                # er wird schmaler und schmaler, und eine Nuss nach der anderen bleibt liegen
            if (y == 13 or p >= 0.86) and not (k == 0 and f >= NIMMT):
                u = min(1, max(0, (f - NIMMT - 2) / 5)) if k == 6 else 0
                nuss(b, x - 3 * u, y + 5 * u)            # nimmt es die unterste weg, rutscht die obere nach
        q = min(1, max(0, (p - 0.55) / 0.3))             # zuletzt wird der Kopf kleiner, und der Hut sinkt
        if p < 0.86:
            w = 11 - 8 * min(1, p / 0.7)
            bauch(b, SX, w, 8 + round(2 * p))
            for k in (0, 2):
                b.setze(SX, 10 + k, SF["h"])
            if p < 0.1:                                 # die Äste sinken herab
                aeste(b, SX, round(w), 11, False)
            kopf(b, SX, 8, f, 5 if q < 0.4 else 4, 6, "zu" if p > 0.3 else "weit" if p < 0.12 else "auf", "froh", 0)
        hut(b, SX + 3 * min(1, max(0, (f - NIMMT - 2) / 5)), min(4, 2 + round(2.6 * q)) if p < 0.86 else 3)
        for k in range(4):                               # es tropft
            u = (f * 0.6 + 4 * k) % 12
            if p < 0.8:
                b.setze(SX + (-11, 11, -7, 8)[k], 3 + u, (60, 150, 255))
    # die Nüsse: auf dem Haufen, im Flug
    for k in range(7):
        t = WIRFT + TAKT * k
        x0, y0 = STAPEL[6 - k]
        if f < t - 6:
            nuss(b, x0, y0)
        elif f < t:                                      # es nimmt die nächste und hält sie hoch
            q = min(1, (f - t + 7) / 3)
            nuss(b, *wurf(q, x0, y0, HX + 5, 6, 0 if k == 0 else 1.5))
        elif f < t + FLUG:
            x, y = wurf((f - t) / FLUG, HX + 5, 6, SX - 4, 9.6, 3.6)
            nuss(b, x, y)
    for k, (x, farbe) in enumerate(((2, (255, 80, 120)), (10, (255, 230, 60)), (62, (255, 100, 220)))):
        blume(b, x, f - (DA - 4 + 4 * k), farbe)
    # das Eichhörnchen
    if f < GEHT:
        wirft = any(-5 <= f - (WIRFT + TAKT * k) < 1 for k in range(7))
        hop = 1 if f >= SATT and (f // 4) % 2 else 0
        if any(0 <= f - (WIRFT + TAKT * k) < 3 for k in range(7)):
            hop = 1                                      # beim Werfen hüpft es ein wenig
        hoernchen(b, HX, 13 - hop, f, arm="hoch" if wirft or f >= SATT else "", augen="froh" if f >= SATT else "auf")
    elif f < GEHT + 14:
        hoernchen(b, HX - 1.4 * (f - GEHT), 13, f, links=True, laeuft=True)
    elif f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, -8), (DA, 26)))
        hop = round(2 * abs(math.sin((f - DA - 4) * math.pi / 9))) if f >= DA + 4 else 0
        hoernchen(b, x, 13 - hop, f, laeuft=f < DA, arm="hoch" if f >= DA + 4 else "", augen="froh" if f >= DA + 4 else "auf")
        if f >= DA + 4:                                  # eine Nuss hält es in den Pfoten hoch
            nuss(b, round(x) + 4, 6 - hop)
        elif f >= NIMMT:
            q = (f - NIMMT) / (DA + 4 - NIMMT)
            nuss(b, 37 + (x + 4 - 37) * q, 13 - 7 * q)
    zeichen(b, f, "frage", FRAGT, 16, 13, 0, (255, 240, 60))
    zeichen(b, f, "ausruf", IDEE, 8, 14, 0, (255, 240, 60))
    if NACHTS <= f < TAGT:                           # es schneit, und er schläft
        for k in range(10):
            u = (f * 0.5 + k * 5.3) % 15
            b.setze((k * 19 + 5) % 64 if (k * 19 + 5) % 64 < 36 else 14 + k, round(u), WEISS)
        b.rechteck(27, 1, 3, 5, (255, 240, 170))
        b.rechteck(26, 2, 5, 3, (255, 240, 170))
    if f >= DA + 6:
        herzchen(b, 13, 1 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 222)
