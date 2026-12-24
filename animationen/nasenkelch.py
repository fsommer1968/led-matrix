"""In der dunklen Silvesternacht leuchtet ein großer goldener Kelch, da geht links ein Auge auf und rechts auch eines, und die Dunkelheit daneben sind zwei Gesichter, der Bär und der Kater, die sich anschauen. Sie rücken zusammen, der Kelch wird schmaler und schmaler, und als er weg ist, reiben sie ihre Nasen aneinander, und ein Herz steigt auf."""
from szene import szene
from _buehne import weich
from _form import mal
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schwenk import flaeche
from _stell import mischen

NAME = "nasenkelch"
TITEL = "Ein Kelch oder zwei Gesichter?"
MODELL = "Opus 5.6"

NACHT, GOLD, GOLD_H, GOLD_D = (14, 16, 66), (255, 196, 40), (255, 236, 140), (214, 140, 30)
BAER, KATER, HELL_B, HELL_K = (190, 110, 52), (255, 140, 40), (246, 206, 150), (255, 245, 230)
DUNKEL, WEISS = (30, 14, 36), (255, 255, 255)
C = 31.5                                                # Mitte des Kelchs
# halbe Breite des Kelchs je Zeile, wenn sich die Nasen berühren: zugleich die Profile der beiden Köpfe
HALB = (9, 9, 9, 9, 8, 7, 4, 1, 0, 0, 2, 3, 3, 4, 6, 9)
AUGE1, AUGE2, FARBE, BUNT, RUECKT, NAH, REIBT, ENDE = 34, 48, 78, 104, 120, 164, 176, 250


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)


def kopf(b, s, d, p, f, offen, hoch):
    """Kopf im Profil: s = -1 der Bär links, 1 der Kater rechts; d = Abstand, p = wie bunt er schon ist, hoch = so viele Zeilen gehoben."""
    fell = mischen(NACHT, BAER if s < 0 else KATER, p)
    hell = mischen(NACHT, HELL_B if s < 0 else HELL_K, p)
    def zelle(k, r, farbe):                             # k = Spalten von der Mitte weg
        b.setze(C + s * (k + d + 0.5), r - hoch, farbe)
    if p > 0:
        for r in range(3, 16 + hoch):
            q = min(15, r)
            hinten_ = 27 - (3 if r == 3 else 1 if r == 4 else 0)
            for k in range(HALB[q], hinten_):
                schnauze = 7 <= q <= 12 and k < 9 - (q == 7) - (q == 12)
                zelle(k, r, hell if schnauze else fell)
        if s < 0:                                       # rundes Bärenohr
            for r, (a, e) in enumerate(((19, 24), (18, 25), (18, 25), (19, 24))):
                for k in range(a, e):
                    zelle(k, r, mischen(NACHT, (240, 150, 140), p) if 1 <= r and 20 <= k <= 22 else fell)
        else:                                           # spitzes Katerohr
            for r in range(0, 4):
                for k in range(19 - r // 2, 21 + r):
                    zelle(k, r, fell if r < 2 or k in (19 - r // 2, 20 + r) else mischen(NACHT, (255, 150, 160), p))
            for r, k0 in ((5, 24), (8, 24), (11, 24)):  # Streifen am Hinterkopf
                for k in range(k0 - 3, k0 + 3):
                    zelle(k, r, mischen(NACHT, (206, 92, 24), p))
        nase = mischen(NACHT, DUNKEL if s < 0 else (255, 90, 130), p)
        for r in (7, 8):                                # die Nase ganz vorn
            for k in range(HALB[r], HALB[r] + 2):
                zelle(k, r, nase)
        for k, r in ((4, 11), (5, 11), (6, 11), (7, 10)):   # der Mund
            zelle(k, r, mischen(NACHT, DUNKEL, p))
    if offen == 1:
        for r in range(3, 7):
            for k in range(10, 14):
                zelle(k, r, WEISS)
        for r in (4, 5):
            for k in (11, 12):
                zelle(k, r, DUNKEL)
    elif offen == 2:                                    # zu, glücklich
        for k, r in ((10, 5), (11, 4), (12, 4), (13, 5)):
            zelle(k, r, DUNKEL)
    elif offen == 3:                                    # blinzelt
        for k in (11, 12, 13):
            zelle(k, 5, mischen(NACHT, DUNKEL, p) if p > 0.3 else (150, 150, 190))


def extra(bild, f, leer):
    d = round(wegpunkt(f, ((RUECKT, 3), (RUECKT + 14, 2), (RUECKT + 20, 2), (RUECKT + 32, 1), (RUECKT + 38, 1), (NAH, 0))))
    p = round(weich(f, FARBE, BUNT) * 6) / 6
    weg = round(weich(f, NAH, REIBT) * 5) / 5           # der Rest vom Kelch verglimmt
    reibt = f >= REIBT
    if weg < 1:                                         # der Kelch
        for r in range(16):
            h = HALB[r] + d
            for x in range(64):
                q = (x - C) / max(0.5, h)
                if abs(x - C) < h:
                    c = GOLD_H if -0.6 < q < -0.3 else GOLD_D if q > 0.62 else GOLD
                    if r == 6 and HALB[r]:
                        c = GOLD_D
                    bild.setze(x, r, mischen(c, NACHT, weg))
        if f < AUGE1 + 10 and f % 26 < 5:               # er funkelt
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(25 + dx, 3 + dy, WEISS)
    for s, t in ((-1, AUGE1), (1, AUGE2)):
        if f < t:
            offen = 0
        elif reibt:
            offen = 2
        elif t <= f < t + 3 or t + 14 <= f < t + 18 or f % 60 in (50, 51, 52):
            offen = 3
        else:
            offen = 1
        hoch = (1 if (f // 6) % 2 == (s > 0) else 0) if reibt and f < ENDE - 26 else 0
        kopf(bild, s, d, p, f, offen, hoch)
    if f >= REIBT + 6:                                  # ein großes Herz steigt zwischen den Stirnen auf
        y = round(wegpunkt(f, ((REIBT + 6, 6), (REIBT + 22, 5))))
        z = [".rr.rr.", "rrrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."]
        gross = f >= REIBT + 12
        mal(bild, 32, y + (f // 12) % 2 if gross else y, z if gross else [".r.r.", "rrrrr", ".rrr.", "..r.."], {"r": (255, 50, 100)})


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
