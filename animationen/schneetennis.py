"""Zwei Pinguine spielen Tennis mit einem kleinen Schneeball, bei jedem Schlag bleibt Schnee daran hängen und er wird dicker, sie müssen immer weiter ausholen. Der letzte ist riesig und begräbt den einen Pinguin unter sich, und da schaut er oben heraus wie ein Schneemann."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _figurinen import PINGU, PINGUF
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "schneetennis"
TITEL = "Tennis mit dem Schneeball"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (66, 132, 222), (240, 246, 255), (170, 192, 240)
BALL, BALL_D = (255, 255, 255), (190, 206, 246)
LX, RX, NETZ = 11, 52, 32
MUETZE = ((240, 50, 80), (255, 205, 50))                # links rot, rechts gelb
# (Bild des Schlags, wer schlägt, Halbmesser des Balls danach, Flughöhe)
SCHLAEGE = ((26, 0, 1, 5), (46, 1, 1.6, 5), (68, 0, 2.2, 6), (92, 1, 3, 6), (120, 0, 4.2, 5))
PLUMPS, SCHAUT, NASE, ENDE = 152, 172, 196, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        b.rechteck(NETZ - 2, 8, 4, 1, (255, 255, 255))  # das Netz
        for y in range(9, 14):
            b.rechteck(NETZ - 1 + y % 2 - 0, y, 1, 1, (255, 255, 255))
            b.rechteck(NETZ - y % 2, y, 1, 1, (150, 90, 60))


def ball(b, x, y, r):
    if r <= 1:
        b.rechteck(round(x) - 1, round(y) - 1, 3, 3, BALL)
        b.setze(x + 1, y + 1, BALL_D)
    else:
        scheibe(b, x, y, r, BALL_D)
        scheibe(b, x - 0.5, y - 0.5, r - 0.6, BALL)


def spieler(b, n, x, y, f, schlag, muehe=0):
    """n = 0 links, 1 rechts; schlag = Bilder seit (oder bis zu) dem Schlag, None = wartet."""
    z = list(PINGU)
    if zu(f, 46, 10 + 14 * n) or schlag not in (None, "ohne") and -3 <= schlag < 5 and muehe > 1:
        z[2] = ".kwwwoo"
    mal(b, x, y, z, PINGUF, links=n == 1)
    s = 1 if n == 0 else -1
    c = MUETZE[n]
    b.rechteck(round(x) - 2 + (0 if n else -1) + (1 if n == 0 else 0), y - 7, 5, 1, c)
    b.rechteck(round(x) - 1 + (0 if n else -1) + (1 if n == 0 else 0), y - 8, 3, 1, c)
    b.setze(round(x) - (0 if n else 0), y - 9, (255, 255, 255))
    # der Schläger: hinten ausgeholt, dann nach vorn
    x = round(x)
    if schlag == "ohne":
        return
    if schlag is not None and schlag < 0:
        hx, hy, bx, by = -4, -4, -7, -8
    elif schlag is not None:
        hx, hy, bx, by = 4, -4, 8, -5
    else:
        hx, hy, bx, by = 4, -4, 7, -8
    b.linie(x + s * hx, y + hy, x + s * (bx - (1 if bx > 0 else -1)), y + by + 1, (255, 190, 90))
    for dy, z in enumerate((".ppp.", "pw.wp", "p.w.p", "pw.wp", ".ppp.")):
        for dx, c in enumerate(z):
            if c != ".":
                b.setze(x + s * bx + dx - 2, y + by - 4 + dy, {"p": (225, 40, 130), "w": (255, 250, 230)}[c])


def extra(bild, f, leer):
    nr = sum(f >= t for t, _w, _r, _h in SCHLAEGE)
    # Spieler
    for n, x0 in ((0, LX), (1, RX)):
        eigene = [t for t, w, _r, _h in SCHLAEGE if w == n]
        nah = next((f - t for t in eigene if -12 <= f - t < 10), None)
        i = next((k for k, (t, w, _r, _h) in enumerate(SCHLAEGE) if w == n and -12 <= f - t < 10), 0)
        x = x0
        if nah is not None and nah < 0 and i >= 2:      # weiter ausholen: ein Schritt zurück, zittern
            x += (-2 if n == 0 else 2) + (f // 2) % 2 * (1 if i >= 3 else 0)
        y = 13 - (huepft(f, 1, 7) if nah is None and f < SCHLAEGE[4][0] and f > 10 and nr % 2 == n else 0)
        if n == 1 and f >= PLUMPS - 2:
            continue
        if n == 1 and f >= SCHLAEGE[4][0] + 12:         # er staunt nach oben
            y, nah = 13, None
        if n == 0 and f >= PLUMPS + 6:
            lauf = weich(f, SCHAUT, NASE - 6)
            x = LX + 28 * lauf
            nah = "ohne" if f >= SCHAUT else None
            y = 13 - (huepft(f, 3, 9) if SCHAUT <= f < NASE - 6 or f >= NASE + 12 else 0)
        spieler(bild, n, x, y, f, nah, i)
    # der Ball
    if f < SCHLAEGE[0][0]:
        y = 7 - round(4 * abs(math.sin(max(0, f - 6) * math.pi / 20)))
        ball(bild, LX + 9, y + 1, 1)
    elif f < PLUMPS:
        k = nr - 1
        t, wer, r, hoch = SCHLAEGE[k]
        t1 = SCHLAEGE[k + 1][0] if k < 4 else PLUMPS
        r0 = SCHLAEGE[k - 1][2] if k else 1
        p = (f - t) / (t1 - t)
        a, b = (LX + 9, RX - 9) if wer == 0 else (RX - 9, LX + 9)
        if k == 4:
            b = RX
        rr = r0 + (r - r0) * min(1, p * 1.6)
        y = 8 + (13 - r - 8 if k == 4 else 0) * p - hoch * 4 * p * (1 - p) * 0.75
        ball(bild, a + (b - a) * p, max(rr - 0.5, y), rr)
        if (f // 2) % 2 and p < 0.9:                    # Flocken bleiben hängen
            bild.setze(a + (b - a) * p - (3 + rr) * (1 if wer == 0 else -1), y + 1, BALL)
        if k == 4 and p > 0.3:
            ausruf(bild, 61, 1)
    else:                                               # plumps – eine Kugel mit Pinguin darin
        u = f - PLUMPS
        x = RX
        scheibe(bild, x, 9.4, 4.8, BALL_D)
        scheibe(bild, x - 0.6, 9, 4.2, BALL)
        bild.rechteck(x - 6, 13, 13, 2, BALL)
        if u < 12:
            for s in (-1, 1):
                for k in (1, 2, 3):
                    bild.setze(x + s * (4 + k + u * 0.4), 12 - k * u * 0.4 + u * u * 0.06, BALL)
        if f >= SCHAUT - 8:                             # oben schaut er heraus
            hoch = round(4 * (1 - weich(f, SCHAUT - 8, SCHAUT)))
            z = [PINGU[0], PINGU[1], PINGU[2] if not zu(f, 34, 8) else ".kwwwoo"]
            if hoch < 3:
                mal(bild, x, 4 + hoch, z, PINGUF, links=True)
            if hoch == 0:
                c = MUETZE[1]
                bild.rechteck(x - 2, 1, 5, 1, c)
                bild.rechteck(x - 1, 0, 3, 1, c)
            scheibe(bild, x - 0.6, 9, 4.2, BALL)
            for dy in (0, 3):                           # Knöpfe
                bild.rechteck(x - 2, 8 + dy, 1, 1, (60, 60, 110))
        if f >= NASE:                                   # und Zweigarme bekommt er auch noch
            for s in (-1, 1):
                w = 1 if f > NASE + 12 and (f // 7) % 2 else 0
                bild.linie(x + s * 5, 8, x + s * 8, 6 - w, (120, 70, 40))
    if f >= NASE + 14:
        herz(bild, 24, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
