"""Die Wintersonne steigt über den Berg, sieht oben einen Schlitten stehen, setzt sich darauf und saust jubelnd an allen Tannen vorbei den Hang hinunter, und hinter ihr wird der Himmel erst golden und dann rot. Unten im Tal geht sie gähnend unter, es ist Nacht, da schwebt die Mondsichel vom Himmel herab, setzt sich auf den leeren Schlitten und rodelt weiter."""
import math

from basis import mischen
from szene import szene
from _form import anteil
from _krimskrams import himmelsfarbe, wegpunkt
from _neubau import DUNKEL, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "sonne_rodelt_ins_tal"
TITEL = "Die Sonne rodelt ins Tal"
MODELL = "Opus 5.6"

NACHT, NACHTSCHNEE = (14, 24, 92), (150, 172, 236)
HIMMEL = ((92, 164, 240), (92, 164, 240), (170, 160, 232), (250, 172, 110), (250, 134, 50), (232, 84, 70), (196, 44, 90), (120, 40, 124))
FRUEH = (NACHT, (110, 80, 170), (240, 150, 150), (92, 164, 240))
SONNE, RAND, STRAHL, BACKE, MUND = (255, 226, 50), (255, 184, 30), (255, 246, 150), (255, 150, 70), (200, 36, 60)
MOND, MOND_D = (255, 246, 196), (232, 206, 130)
SITZ, BRETT, KUFE = (50, 224, 196), (16, 140, 150), (136, 66, 56)
TANNE = (0, 124, 88)
STERNE = ((7, 3), (16, 1), (35, 1), (58, 3))
KANTE, FUSS, TIEFE = 54, 212, 44                        # hier beginnt der Hang, hier ist das Tal, so tief liegt es
START, ZIEL = 41, 238                                   # hier steht der Schlitten oben, hier bleibt er unten stehen
AUF, SIEHT, HUEPFT, SITZT, LOS, UNTEN = 8, 40, 62, 78, 88, 206
GAEHNT, STEIGT_AB, WEG, MOND_DA, SCHAUT, SCHWEBT, LANDET, FAEHRT, ENDE = 212, 228, 254, 258, 272, 280, 296, 312, 366
TANNEN = (62, 88, 114, 141, 169, 194, 324)


def hang(x):
    """Zeile der Schneekante in der Welt."""
    p = min(1, max(0, (x - KANTE) / (FUSS - KANTE)))
    q = max(0, x - ZIEL - 18)                            # hinter dem Tal geht es noch einmal bergab
    return 13 + TIEFE * (p - 0.075 * math.sin(2 * math.pi * p)) + (0.012 * q * q if q < 12 else 1.728 + 0.288 * (q - 12))


def fahrt(f):
    """Ort des Schlittens in der Welt: ein kleiner Ruck, dann immer schneller, unten läuft er aus."""
    if f >= FAEHRT:                                      # nun rodelt der Mond weiter
        u = f - FAEHRT
        return ZIEL + 0.03 * u * u
    p = anteil(f, LOS, UNTEN)
    s = p * p * (1.55 - 0.55 * p) if p < 0.7 else None
    if s is None:
        s0, v0 = 0.49 * (1.55 - 0.385), 2 * 0.7 * 1.55 - 3 * 0.49 * 0.55
        q = (p - 0.7) / 0.3
        s = s0 + v0 * 0.3 * q + (1 - s0 - v0 * 0.3) * q * q
    return START + (ZIEL - START) * s


def tanne(b, x, y, schnee, himmel):
    """Kleine Tanne in der Ferne, 7 breit und 9 hoch, Stamm auf Zeile y; der Dunst färbt sie halb wie den Himmel."""
    x, y = round(x), round(y)
    for k, h in enumerate((0, 1, 2, 1, 2, 3, 2, 3)):
        b.rechteck(x - h, y - 8 + k, 2 * h + 1, 1, mischen(schnee, himmel, 0.4) if k in (0, 2, 5) else mischen(TANNE, himmel, 0.4))
    b.setze(x, y, mischen((110, 64, 50), himmel, 0.4))


def schlitten(b, x, cx, cy):
    """Türkiser Schlitten auf braunen Kufen, 15 breit, liegt auf dem Hang auf; vorn sind die Kufen hochgebogen."""
    h, v = hang(x - 5), hang(x + 5)

    def zeile(q):
        return round((h + v) / 2 + (v - h) * q / 10 - cy - 1)
    px = round(x - cx)
    for q in range(-7, 7):
        y = zeile(q)
        b.setze(px + q, y, KUFE)
        if q < 6:
            b.setze(px + q, y - 1, BRETT)
            b.setze(px + q, y - 2, SITZ)
    y = zeile(7)
    b.rechteck(px + 7, y - 3, 1, 3, KUFE)
    b.setze(px + 6, y - 4, KUFE)
    b.setze(px + 6, y - 1, KUFE)


def sonne(b, x, y, f, augen="auf", mund="froh", blick=0, unten=16, sitzt=False):
    """Runde Sonne mit Gesicht, 9 breit und 9 hoch, Mitte (x, y); unten = ab dieser Zeile ist sie hinter dem Schnee verschwunden."""
    x, y = round(x), round(y)
    t = [[None] * 64 for _ in range(16)]

    class Blatt:
        def setze(self, u, v, c):
            u, v = round(u), round(v)
            if 0 <= u < 64 and 0 <= v < min(16, unten):
                t[v][u] = c

        def rechteck(self, u, v, w, h, c):
            for a in range(w):
                for d in range(h):
                    self.setze(u + a, v + d, c)
    s = Blatt()
    w = (f // 6) % 2
    for k, (dx, dy) in enumerate(((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))):
        for q in range(0 if sitzt and dy > 0 else 2 if k % 2 == w else 1):
            e = 4 + q if dx and dy else 6 + q
            s.setze(x + dx * e, y + dy * e, STRAHL)
    for k, h in enumerate((2, 3, 4, 4, 4, 4, 4, 3, 2)):
        s.rechteck(x - h, y - 4 + k, 2 * h + 1, 1, SONNE)
    s.rechteck(x - 2, y + 4, 5, 1, RAND)
    s.setze(x - 3, y + 3, RAND)
    s.setze(x + 3, y + 3, RAND)
    for e in (-2, 2):
        if augen == "zu" or augen == "auf" and zu(f, 58, 30):
            s.rechteck(x + e - (e < 0), y - 1, 2, 1, DUNKEL)
        else:
            s.rechteck(x + e + blick, y - 2, 1, 2, DUNKEL)
    if mund != "gaehnt":
        s.setze(x - 4, y + 1, BACKE)
        s.setze(x + 4, y + 1, BACKE)
    if mund == "froh":
        s.rechteck(x - 1, y + 2, 3, 1, MUND)
        s.setze(x - 2, y + 1, MUND)
        s.setze(x + 2, y + 1, MUND)
    elif mund == "o":
        s.rechteck(x, y + 1, 2, 2, MUND)
    elif mund == "jubelt":
        s.rechteck(x - 2, y + 1, 5, 1, MUND)
        s.rechteck(x - 1, y + 2, 3, 1, MUND)
    elif mund == "gaehnt":
        s.rechteck(x - 1, y + 1, 3, 3, (110, 20, 50))
        s.rechteck(x - 1, y + 3, 3, 1, (255, 120, 130))
    for v in range(16):
        for u in range(64):
            if t[v][u]:
                b.setze(u, v, t[v][u])


SICHEL = ["....mmm.", "..mmmm..", ".mmmm...", "dmmkm...", "dmmkm...", "dmmmmm..", "dmmmm...", ".dmmrr..", "..dmmmmm", "...ddmm."]


def mond(b, x, y, f, froh=False, links=False):
    """Schmale Mondsichel mit Gesicht im Profil, 8 breit und 10 hoch, schaut nach rechts, Mitte x, unterste Zeile y; links = nach links."""
    z = list(SICHEL)
    if zu(f, 50, 20) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "m")
    if froh:                                             # er lacht mit offenem Mund
        z[6], z[7] = "dmmmrr..", ".dmrrr.."
    b.figur(round(x) - 4, round(y) - 9, z, {"m": MOND, "d": MOND_D, "k": DUNKEL, "r": (214, 90, 90)}, spiegeln=links)


def stiebt(b, x, cx, cy, f):
    for k in range(5):
        u = (f * 2 + k * 3) % 11
        b.setze(x - cx - 8 - u, hang(x - 8 - u) - cy - 1 - (k * 2 + f // 2) % 4, WEISS)


def landet(b, x, u):
    """Links und rechts vom Schlitten stäubt ein wenig Schnee auf; u = Bilder seit dem Aufsitzen."""
    if 0 <= u < 12:
        for s in (-1, 1):
            for k in range(2):
                b.setze(x + s * (9 + (k + 1) * u * 0.3), 12 - k * u * 0.25, WEISS)
                b.setze(x + s * (8 + (k + 1) * u * 0.3), 12, WEISS)


def extra(bild, f, leer):
    x = fahrt(f)
    p = anteil(f, LOS, UNTEN)
    # Farbe des Himmels: Morgen, Tag, golden, rot, Nacht
    if f < SIEHT:
        c = himmelsfarbe(FRUEH, anteil(f, AUF, SIEHT - 6))
        hell = anteil(f, AUF, SIEHT - 6)
    elif f < STEIGT_AB:
        c = himmelsfarbe(HIMMEL[:-1], p)
        hell = 1
    else:
        c = himmelsfarbe((HIMMEL[-2], HIMMEL[-1], NACHT), anteil(f, STEIGT_AB, WEG))
        hell = 1 - anteil(f, STEIGT_AB, WEG)
    schnee = himmelsfarbe((NACHTSCHNEE, (240, 244, 255)), hell)
    if LOS < f:
        schnee = himmelsfarbe(((240, 244, 255), (240, 244, 255), (255, 226, 200), (250, 200, 196)), p) if f < STEIGT_AB else himmelsfarbe(((250, 200, 196), (190, 170, 226), NACHTSCHNEE), 1 - hell)
    tief = tuple(round(v * 0.82) for v in schnee)
    leer.rechteck(0, 0, 64, 16, NACHT)
    leer.rechteck(0, 13, 64, 3, NACHTSCHNEE)
    b = bild
    b.rechteck(0, 0, 64, 16, c)
    # die Kamera fährt mit
    q = anteil(f, LOS, LOS + 34)
    q = q * q * (3 - 2 * q)
    cx = round((x - 24) * q)
    cy = round((hang(x) - 13) * q)
    dunkel = f < AUF + 14 or f >= WEG - 10
    if dunkel:
        for k, (sx, sy) in enumerate(STERNE):
            if (f + 11 * k) % 46 > 5:
                b.setze(sx, sy, (214, 222, 255))
    # auf- und untergehen: die Sonne steckt hinter dem Schnee
    if f < SITZT:
        sx = wegpunkt(f, ((HUEPFT, 17), (SITZT, START)))
        sy = wegpunkt(f, ((AUF, 21), (SIEHT, 6)))
        if HUEPFT <= f:
            u = (f - HUEPFT) / (SITZT - HUEPFT)
            sy = 6 - 2 * u * (1 - u)
        schaut = SIEHT + 4 <= f
        sonne(b, sx, sy, f, "auf", "o" if SIEHT + 4 <= f < SIEHT + 16 else "froh", 1 if schaut else 0)
    if STEIGT_AB <= f < WEG - 5:
        u = anteil(f, STEIGT_AB, STEIGT_AB + 12)
        sonne(b, 24 + 17 * u, 6 - 3 * u * (1 - u) + 16 * anteil(f, STEIGT_AB + 10, WEG), f, "zu" if f > STEIGT_AB + 12 else "auf", "froh")
    for tx in TANNEN:
        if -6 < tx - cx < 70:
            tanne(b, tx - cx, hang(tx) - cy - 1, schnee, c)
    for px in range(64):
        y = round(hang(px + cx)) - cy
        if y < 16:
            b.rechteck(px, max(0, y), 1, 16 - max(0, y), schnee)
            b.setze(px, 15, tief if y < 15 else None)
    # der Schlitten und wer darauf sitzt
    schlitten(b, x, cx, cy)
    oben = hang(x) - cy - 3
    if SITZT <= f < STEIGT_AB:
        faehrt = LOS + 2 <= f < UNTEN - 6
        ruettelt = (f // 3) % 2 if faehrt else 0
        sonne(b, x - cx, min(6, oben - 4) - ruettelt, f, "zu" if GAEHNT <= f else "auf",
              "jubelt" if faehrt else "gaehnt" if GAEHNT <= f < STEIGT_AB - 4 else "froh", sitzt=True)
    if LOS + 6 < f < UNTEN - 4:                          # Schnee stiebt hinter den Kufen auf
        stiebt(b, x, cx, cy, f)
    landet(b, x - cx, f - SITZT)
    # der Mond
    if f >= MOND_DA:
        mx = wegpunkt(f, ((SCHWEBT, 46), (LANDET, 24)))
        my = wegpunkt(f, ((MOND_DA, -1), (SCHAUT, 9), (SCHWEBT, 9), (LANDET, 10)))
        if f >= LANDET + 5:
            my -= (f // (5 if f < FAEHRT else 3)) % 2
        mond(b, mx + (x - cx - 24), my, f, f >= LANDET + 4, f < LANDET + 6)
        if f > FAEHRT + 12:
            stiebt(b, x, cx, cy, f)
        landet(b, 24, f - LANDET)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 250)
