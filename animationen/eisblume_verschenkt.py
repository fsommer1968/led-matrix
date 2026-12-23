"""Die Maus pflückt am kalten Fenster vorsichtig eine Eisblume und bringt sie dem Bären. Doch in seinen warmen Tatzen schmilzt sie, und es bleibt nur ein Tropfen, und beide schauen traurig. Der Tropfen fällt in den Blumentopf, und da wächst eine große rote Blume heraus."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, herz
from _buehne import weich
from _form import mal
from _gestalten import MAUS, MF, huepft
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "eisblume_verschenkt"
TITEL = "Die geschenkte Eisblume"
MODELL = "Opus 5.6"

WAND = (74, 66, 146)
EIS = ["..w..", "w.w.w", ".wcw.", "wwcww", ".wcw.", "w.w.w", "..w.."]
EF = {"w": (235, 250, 255), "c": (110, 210, 255)}
BX, TOPF = 54, 41
PFLUECKT, GEHT, GIBT, SCHMILZT, TROPFT, WAECHST, GROSS, ENDE = 30, 48, 88, 110, 146, 160, 196, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))
    for b in (bild, leer):
        b.rechteck(1, 0, 19, 12, (255, 226, 180))
        b.rechteck(2, 1, 17, 10, (24, 50, 140))
        b.rechteck(0, 11, 21, 1, (255, 240, 210))


def eisblume(b, x, y, p=1.0):
    """Eisblume um (x, y); p < 1 = sie schmilzt von außen her zusammen."""
    for dy, z in enumerate(EIS):
        for dx, c in enumerate(z):
            if c != "." and math.hypot(dx - 2, dy - 3) <= 3.7 * p:
                b.setze(x - 2 + dx, y - 3 + dy, EF[c])


def baer(b, x, y, f, laune):
    z = list(BAER)
    if laune == "froh":
        z[2] = "bbnbbbbnbb" if (f // 9) % 2 else z[2]
        z[5] = ".bbbkkbbb."
    elif laune == "traurig":
        z[2] = "bbnbbbbnbb"
        z[3] = "bbkbnnbkbb"
    elif zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    mal(b, x, y, z, BAERF)


def blume(b, x, p, f):
    """Große rote Blume aus dem Topf, p = Größe."""
    h = round(6 * p)
    b.rechteck(x, 10 - h, 1, h, (60, 190, 80))
    if p > 0.5:
        b.setze(x - 1, 8, (60, 190, 80))
        b.setze(x + 1, 7, (60, 190, 80))
    if p > 0.75:
        q = 3 if p > 0.95 else 2
        y = 10 - h - 1
        z = [".rr.rr.", "rrrrrrr", "rrryrrr", ".ryyyr.", "rrryrrr", "rrrrrrr", ".rr.rr."] if q == 3 else [".r.r.", "rryrr", ".yyy.", "rryrr", ".r.r."]
        mal(b, x + 0.5, y + q, z, {"r": (255, 50, 80), "y": (255, 220, 80)})


def extra(bild, f, leer):
    # am Fenster wachsen zwei: eine bleibt, die andere wird gepflückt
    eisblume(bild, 5, 6)
    # Blumentopf
    bild.rechteck(TOPF - 3, 10, 7, 1, (255, 170, 90))
    bild.rechteck(TOPF - 2, 11, 5, 3, (240, 120, 70))
    # Wege der Maus und der Blume
    ziel = 33
    mx = 22 - 2 * weich(f, 12, PFLUECKT - 4) + (ziel - 20) * weich(f, GEHT, GIBT - 6)
    links = f < GEHT - 4
    laeuft = GEHT < f < GIBT - 6
    hoch = (f // 3) % 2 if laeuft else huepft(f, 1, 11) if f >= GROSS + 8 else 0
    tatze = (BX - 9, 4)
    if f < PFLUECKT:
        ort, p = (14, 6), 1.0
    elif f < GEHT:
        q = weich(f, PFLUECKT, GEHT - 4)
        ort, p = (14 + (mx - 14) * q, 6 - 1.0 * q), 1.0
    elif f < GIBT:
        ort, p = (mx, 5 - hoch), 1.0
    elif f < SCHMILZT:
        q = weich(f, GIBT, SCHMILZT - 6)
        ort, p = (mx + (tatze[0] - mx) * q, 5 - 1.0 * q), 1.0
    else:
        ort, p = tatze, 1 - 0.85 * weich(f, SCHMILZT, TROPFT - 14)
    if f < TROPFT - 14:
        eisblume(bild, round(ort[0]), round(ort[1]), p)
        if f >= SCHMILZT:                               # es tropft
            for k in range(2):
                u = (f + 8 * k) % 16
                if u < 9:
                    bild.setze(tatze[0] - 4, 8 + u // 5 - k, (130, 210, 255))
    elif f < WAECHST:                                   # ein letzter dicker Tropfen fällt in den Topf
        q = max(0, (f - TROPFT) / (WAECHST - TROPFT))
        x = tatze[0] + (TOPF - tatze[0]) * min(1, q * 1.4)
        y = 6 + 4 * max(0, q * 1.6 - 0.6) ** 2
        bild.rechteck(round(x), round(y) - 1, 1, 1, (170, 230, 255))
        bild.rechteck(round(x) - 1, round(y), 3, 2, (90, 190, 255))
        bild.setze(round(x) - 1, round(y), (235, 250, 255))
    # der Bär hält die Tatzen auf
    laune = "auf"
    if GIBT <= f < SCHMILZT + 8:
        laune = "froh"
    elif SCHMILZT + 14 <= f < WAECHST + 14:
        laune = "traurig"
    elif f >= GROSS:
        laune = "froh"
    baer(bild, BX, 13, f, laune)
    if GIBT - 8 <= f < WAECHST:
        bild.rechteck(BX - 10, 8, 6, 2, BAERF["b"])      # die aufgehaltenen Tatzen auf Brusthöhe
        bild.setze(BX - 11, 7, BAERF["b"])
    # die Maus
    z = list(MAUS)
    traurig = SCHMILZT + 14 <= f < WAECHST + 14
    if zu(f, 44) or traurig or f >= GROSS + 8 and (f // 9) % 2:
        z[2] = z[2].replace("k", "b")
    mal(bild, mx, 13 - hoch, z, MF, links)
    if f >= WAECHST:
        blume(bild, TOPF, weich(f, WAECHST, GROSS), f)
    if f >= GROSS + 10:
        herz(bild, 32, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
