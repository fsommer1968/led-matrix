"""Die Maus spielt mit einer Zuckerstange Golf und schlägt drei bunte Christbaumkugeln ins Loch. Da rumpelt es darin, und heraus wächst ein Bäumchen, an dem alle drei Kugeln hängen, und darunter steht der Maulwurf und strahlt."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, kugel
from _form import glanz, mal, tannenbaum
from _gestalten import maus

NAME = "golfmaus"
TITEL = "Die Golfmaus"
MODELL = "Opus 5.6"

HIMMEL = (18, 30, 104)
LOCH, SCHNEE, SCHATTEN = (30, 24, 60), (225, 232, 250), (120, 136, 192)
KUGELN = ((240, 45, 60), (255, 195, 40), (60, 170, 255))
MAULWURF = [".p...p.", ".m...m.", ".mmmmm.", "mmkmkmm", "mmpppmm", ".mmmmm."]
MF = {"m": (150, 120, 190), "p": (255, 160, 175), "k": (15, 10, 30)}
LX = 47                                                 # Mitte des Lochs
SCHLAG = ((22, 27, 22), (70, 19, 14), (118, 11, 6))     # (Bild, Kugel, Maus): jedes Mal von weiter hinten
RUMPELT, WAECHST, OBEN, ENDE = 180, 192, 214, 252


def boden(b):
    for x, w in ((0, LX - 2), (LX + 3, 64 - LX - 3)):
        b.rechteck(x, 12, w, 1, SCHNEE)
        b.rechteck(x, 13, w, 3, SCHATTEN)
    b.rechteck(LX - 2, 12, 5, 4, LOCH)


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL, boden=12)
    for b in (bild, leer):
        boden(b)
    bild.rechteck(57, 2, 1, 10, (240, 240, 255))        # die Fahne zeigt, wo das Loch ist
    weht = (f // 8) % 2
    for k in range(4):
        bild.rechteck(53 + k, 2 + (weht if k < 2 else 0), 1, 3 if k > 1 else 2, (250, 70, 60))


def mausort(f):
    x = SCHLAG[0][2]
    for (t, _, _), (_, _, zu_) in zip(SCHLAG, SCHLAG[1:]):
        von = x
        p = weich(f, t + 26, t + 36)
        x = von + (zu_ - von) * p
        if p < 1:
            return x, p > 0
    return x, False


def schlaeger(bild, x, y, winkel):
    """Zuckerstange: vom Griff nach unten, winkel 0 = Ruhe, unten der Haken."""
    s, c = math.sin(winkel), math.cos(winkel)
    for k in range(-1, 6):
        bild.setze(x + s * k, y + c * k, (255, 255, 255) if k % 2 else (240, 40, 60))
    for k in (1, 2):
        bild.setze(x + s * 5 + c * k, y + c * 5 - s * k, (240, 40, 60) if k % 2 else (255, 255, 255))


def kugelort(n, f):
    """Wo die n-te Kugel gerade ist – None, wenn sie im Loch liegt."""
    t, x0, _ = SCHLAG[n]
    if f < t:
        return x0, 10
    if n == 0:                                          # rollt schön gerade
        p = min(1, (f - t) / 26)
        if p < 1:
            return x0 + (LX - x0) * (1 - (1 - p) ** 2), 10
        fall = f - t - 26
    elif n == 1:                                        # fliegt im hohen Bogen
        p = (f - t) / 26
        if p < 1:
            return bogen(p, x0, 10, LX, 10, 7)
        fall = f - t - 26
    else:                                               # bleibt genau am Rand liegen …
        p = min(1, (f - t) / 32)
        if f < t + 48:
            return x0 + (43 - x0) * (1 - (1 - p) ** 2), 10
        q = (f - t - 48) / 6                            # … und kippt erst, als die Maus aufstampft
        if q < 1:
            return 43 + 4 * q, 10
        fall = f - t - 54
    return (LX, 10 + fall) if fall < 8 else None


def extra(bild, f, leer):
    x, laeuft = mausort(f)
    if f >= WAECHST:                                    # das Bäumchen schiebt sich aus dem Loch
        oben = round(13 - 13 * weich(f, WAECHST, OBEN))
        mal(bild, LX + 0.5, oben + 12, MAULWURF if f % 40 > 3 else [r.replace("k", "m") for r in MAULWURF], MF)
        tannenbaum(bild, LX, oben, oben + 7)
        for (dx, dy), c in zip(((0, 2), (-4, 5), (3, 5)), KUGELN):
            bild.rechteck(LX + dx, oben + dy, 2, 2, c)
            bild.setze(LX + dx, oben + dy, tuple(min(255, v + 110) for v in c))
        if f > OBEN + 4:
            for dx, dy in ((0, 0), (-3, 3), (3, 3), (0, 6)):
                glanz(bild, f, LX + dx, oben + dy)
        boden_neu(bild)
    if RUMPELT <= f < OBEN:                             # Schnee spritzt
        for k in range(6):
            p = ((f + 5 * k) % 14) / 14
            bx, by = bogen(p, LX + (k - 2.5), 11, LX + (k - 2.5) * 4, 11, 3 + k % 3)
            bild.setze(bx, by, (255, 255, 255))
    for n in range(3):
        o = kugelort(n, f)
        if o:
            if n:                                       # die nächste kullert von links herein
                da = weich(f, SCHLAG[n - 1][0] + 24, SCHLAG[n - 1][0] + 42)
                o = (o[0] - (o[0] + 4) * (1 - da), o[1])
            kugel(bild, *o, KUGELN[n])
    # die Maus holt aus und schlägt
    winkel = 0
    for t, _, _ in SCHLAG:
        if t - 14 <= f < t - 4:
            winkel = -2.1 * weich(f, t - 14, t - 5)
        elif t - 4 <= f < t:
            winkel = -2.1 * (t - f) / 4
        elif t <= f < t + 20:
            winkel = 1.7 * weich(f, t, t + 5) * (1 - weich(f, t + 14, t + 20))
    hoch = (f // 3) % 2 if laeuft else 0
    for n, (t, _, _) in enumerate(SCHLAG):              # jubelt nach jedem Treffer
        if n < 2 and t + 27 <= f < t + 38 and not laeuft:
            hoch = 1
    if 118 + 38 <= f < 118 + 50:                        # stampft auf
        hoch = 2 if (f // 3) % 2 else 0
    if f > OBEN:
        hoch = huepft(f, 2)
    if f >= WAECHST:                                    # sie läuft staunend näher
        x = 6 + 24 * weich(f, WAECHST + 6, OBEN + 6)
    schlaeger(bild, round(x) + 3, 6 - hoch, winkel)
    maus(bild, x, 11 - hoch, f)


def boden_neu(bild):
    for x, w in ((0, LX - 2), (LX + 3, 64 - LX - 3)):
        bild.rechteck(x, 12, w, 1, SCHNEE)
        bild.rechteck(x, 13, w, 3, SCHATTEN)


bilder = szene("kammer", [], [eff("ausruf", RUMPELT, 14, 12, 1), eff("herz", OBEN + 8, 24, 22, 5)], ende=ENDE, hinten=hinten, extra=extra)
