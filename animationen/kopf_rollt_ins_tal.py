"""Eine Schneeflocke kitzelt den Schneemann auf dem Berg an der Nase, er niest und niest noch einmal so gewaltig, dass ihm der Kopf herunterpurzelt und den ganzen Hang hinunterrollt, dicker und dicker. Unten im Tal ist er riesengroß und lacht, da rutscht der kleine Bauch mit dem Hut hinterher, der Kopf hopst auf ihn drauf, und nun hat der Schneemann einen Riesenkopf."""
import math

from szene import szene
from _form import anteil, oval
from _krimskrams import puffchen
from _neubau import DUNKEL, SCHATTEN, SCHNEE, TAG, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "kopf_rollt_ins_tal"
TITEL = "Der Kopf rollt ins Tal"
MODELL = "Opus 5.6"

MOEHRE, MOEHRE_D = (255, 130, 20), (226, 84, 10)
AST = (120, 66, 60)
HUT, BAND, SCHAL, MUND = (74, 40, 150), (255, 206, 50), (0, 160, 110), (190, 30, 60)
ZWEIG, KINN = (184, 208, 250), (206, 216, 246)       # Schnee auf den Tannen, Schatten am Kinn
HANG, HANG_D = (206, 220, 255), (150, 172, 236)
KANTE, TIEFE, FUSS = 52, 36, 196                         # hier beginnt der Hang, so tief geht es hinunter, hier ist er zu Ende
SM = 15                                                  # hier steht der Schneemann
LANDET1, HA1, TSCHI1, LANDET2, HA2, TSCHI2, PURZELT = 24, 34, 50, 80, 88, 110, 118
BODEN, ROLLT, UNTEN = 128, 132, 202                      # der Kopf liegt im Schnee, rollt, ist im Tal
STAUNT, RUTSCHT, DA, WIRFT, SPRINGT, LANDET, FAELLT, SITZT, ENDE = 208, 226, 248, 254, 262, 278, 284, 293, 326
ZIEL = 232                                               # hier bleibt er im Tal liegen
KX, BX = 44, 23                                          # und zwar in dieser Spalte, der Bauch in jener
TANNEN = (47, 78, 97, 118, 146, 168)


def hang(x):
    """Zeile der Schneekante in der Welt."""
    p = min(1, max(0, (x - KANTE) / (FUSS - KANTE)))
    return 14 + TIEFE * (p - 0.06 * math.sin(2 * math.pi * p))


def tanne(b, x, y, neigt=0, schnee=True):
    """Kleine Tanne, 7 breit und 9 hoch, Stamm auf Zeile y; neigt = so viele Spalten biegt sich die Spitze nach rechts."""
    x, y = round(x), round(y)
    for k, h in enumerate((0, 1, 2, 1, 2, 3, 2, 3)):
        dx = round(neigt * (7 - k) / 7)
        b.rechteck(x - h + dx, y - 8 + k, 2 * h + 1, 1, (0, 130, 90))
        if schnee and k in (0, 2, 5):
            b.rechteck(x - h + dx, y - 8 + k, 2 * h + 1 - (k > 0), 1, ZWEIG)
    b.setze(x, y, (110, 64, 50))


def hut(b, x, y, gross=False):
    """Lila Zylinder mit goldenem Band, 9 breit und 3 hoch, die Krempe liegt auf Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 3, 5, 3, HUT)
    b.rechteck(x - 2, y - 1, 5, 1, BAND)
    b.rechteck(x - 4, y, 9, 1, HUT)


def bauch(b, x, y, arme=0):
    """Der Bauch mit Schal, Knöpfen und Ästen als Armen, 11 breit und 7 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    for k, h in enumerate((3, 4, 5, 5, 5, 5, 4)):
        b.rechteck(x - h, y - 6 + k, 2 * h + 1, 1, WEISS)
    b.rechteck(x - 4, y, 9, 1, SCHATTEN)
    for k, s in ((0, -1), (1, 1)):
        for q in range(3):
            b.setze(x + s * (6 + q), y - 3 - (q if arme else -(q > 1)), AST)
    b.rechteck(x - 3, y - 6, 7, 1, SCHAL)
    b.rechteck(x + 2, y - 5, 2, 2, SCHAL)
    b.setze(x - 1, y - 4, DUNKEL)
    b.setze(x - 1, y - 2, DUNKEL)


def kopf(b, x, y, augen="auf", mund="froh", wackel=0, backen=False):
    """Kopf des Schneemanns, 9 breit und 7 hoch, schaut nach rechts, Mitte (x, y); augen: auf, zu, nase; mund: froh, ha, haa, tschi."""
    x, y = round(x), round(y)
    for k, h in enumerate((3, 4, 4, 4, 4, 4, 3)):
        b.rechteck(x - h, y - 3 + k, 2 * h + 1, 1, WEISS)
    b.rechteck(x - 3, y + 3, 7, 1, KINN)
    if augen == "zu":
        b.rechteck(x - 2, y - 1, 2, 1, DUNKEL)
        b.rechteck(x + 2, y - 1, 2, 1, DUNKEL)
    else:
        d = augen == "nase"
        b.rechteck(x - 1 + d, y - 2, 1, 2, DUNKEL)
        b.rechteck(x + 2 + d, y - 2, 1, 2, DUNKEL)
    b.rechteck(x + 2, y, 3, 1, MOEHRE_D)                 # die Möhre ragt weit nach vorn
    b.rechteck(x + 4, y + wackel, 4, 1, MOEHRE)
    if backen:
        b.setze(x - 2, y + 1, (255, 150, 170))
    if mund == "froh":
        b.rechteck(x, y + 2, 3, 1, MUND)
        b.setze(x + 3, y + 1, MUND)
    elif mund == "ha":
        b.rechteck(x + 1, y + 1, 2, 2, MUND)
    elif mund == "haa":
        b.rechteck(x, y + 1, 4, 3, MUND)
    elif mund == "tschi":
        b.rechteck(x + 2, y + 1, 3, 2, MUND)


def rollkopf(b, x, y, r, w, breiter=0.0):
    """Der rollende Kopf mit Halbmesser r, um den Winkel w gedreht; Augen, Möhre und Mund drehen sich mit; breiter = so viele Spalten sackt er zur Seite auseinander."""
    y, r0 = y + 0.5 * breiter, r - 0.2 * breiter
    oval(b, x, y, r + breiter, r0, WEISS)
    w = round(w / (math.pi / 4)) * math.pi / 4           # Achteldrehungen, so bleiben Möhre und Mund gerade Striche
    for k in range(-3, 4):                               # Schatten unten links bleibt, wo er ist
        a = math.radians(110 + 12 * k)
        b.setze(x + (r + breiter) * math.cos(a), y + r0 * math.sin(a), KINN)

    def ort(u, v):
        return x + r * (u * math.cos(w) - v * math.sin(w)), y + r * (u * math.sin(w) + v * math.cos(w))
    g = 1 if r < 4.6 else 2
    for u in (-0.3, 0.42):
        px, py = ort(u, -0.38)
        b.rechteck(round(px - (g - 1) / 2), round(py - (g - 1) / 2), g, g, DUNKEL)
    n = round(r * 1.2)
    for q in range(n + 1):
        px, py = ort(0.2 + 1.15 * q / n, 0.06)
        if py > y + r * 0.8:                                # was unter ihm im Schnee steckt, sieht man nicht
            break
        b.rechteck(round(px), round(py), 1, g if q < n * 0.6 else 1, MOEHRE)
    for k in range(9 if r > 4.4 else 0):                 # am kleinen Kopf wäre der Mund nur ein Krümel
        px, py = ort(-0.24 + 0.1 * k, 0.6 - 0.011 * (k - 4) ** 2)
        b.setze(px, py, MUND)


def riesenkopf(b, x, y, f, blick=1, froh=False, staunt=False, hut_auf=False):
    """Der riesige Kopf, 15 breit und 11 hoch, unterste Zeile y; die Möhre ragt nach rechts hinaus; hut_auf = die oberste Zeile steckt im Hut."""
    x, y = round(x), round(y)
    for k, h in enumerate((4, 6, 7, 7, 7, 7, 7, 7, 7, 6, 4)):
        if k or not hut_auf:
            b.rechteck(x - h, y - 10 + k, 2 * h + 1, 1, WEISS)
    b.rechteck(x - 4, y, 9, 1, KINN)
    b.rechteck(x - 6, y - 1, 2, 1, KINN)
    for ex in (x - 4, x + 2):
        if froh and (f // 9) % 2 or zu(f, 54, 20):
            b.rechteck(ex - 1, y - 6, 4, 1, DUNKEL)
        else:
            b.rechteck(ex, y - 8 + hut_auf, 2, 3 - hut_auf, DUNKEL)
            b.setze(ex + (blick > 0), y - 8 + hut_auf, (170, 190, 255))
    b.rechteck(x + 1, y - 5, 9, 1, MOEHRE)
    b.rechteck(x + 1, y - 4, 5, 1, MOEHRE_D)
    if staunt:
        b.rechteck(x - 2, y - 3, 3, 2, MUND)
    else:
        b.setze(x - 5, y - 3, MUND)
        b.setze(x + 4, y - 3, MUND)
        b.rechteck(x - 4, y - 2, 8, 1, MUND)
        if froh:
            b.rechteck(x - 3, y - 1, 6, 1, MUND)
            b.rechteck(x - 2, y - 1, 4, 1, (255, 120, 130))


def platter_bauch(b, x, winkt):
    """So sieht der Bauch aus, wenn der Riesenkopf auf ihm sitzt: breit und flach, die Arme schauen seitlich heraus."""
    b.rechteck(x - 6, 13, 13, 1, WEISS)
    b.rechteck(x - 7, 14, 15, 1, WEISS)
    b.rechteck(x - 6, 15, 13, 1, SCHATTEN)
    b.setze(x - 1, 14, DUNKEL)
    b.rechteck(x - 5, 12, 11, 1, SCHAL)
    b.rechteck(x + 3, 13, 2, 2, SCHAL)
    for s, hoch in ((-1, winkt), (1, not winkt)):
        for q in range(4):
            b.setze(x + s * (7 + q), 13 - (q if hoch else q // 2), AST)


def flocke(b, x, y):
    """Die dicke Flocke, die ihn kitzelt."""
    x, y = round(x), round(y)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + dy, WEISS)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        b.setze(x + dx, y + dy, (186, 216, 255))


def niesen(b, x, y, u, weit, dauer):
    """Dicke Tropfen und Flocken schießen als Kegel aus dem Mund nach rechts und fliegen auseinander."""
    if not 0 <= u < dauer:
        return
    if u < dauer * 0.3:                                  # der Stoß selbst, gleich vor dem Mund
        for q in range(1, 5):
            h = round(q * 0.35)
            b.rechteck(round(x + q), y - h, 1, 2 * h + 1, WEISS if q % 3 else (190, 224, 255))
    for k in range(round(weit * 0.8)):
        t = u - (k * 3) % 7 * dauer / 28
        if t < 0 or u < 2:
            continue
        p = t / (dauer * 0.78)
        if p > 1:
            continue
        a = ((k * 11) % 17 / 16 - 0.55) * 0.62
        q = 3 + weit * (0.55 + 0.45 * ((k * 5) % 9) / 8) * (1 - (1 - p) ** 2)
        g = 2 if p < 0.62 else 1
        b.rechteck(round(x + q), round(y + q * a + 2 * p * p), g, g, WEISS if k % 3 else (190, 224, 255))


def kopfbahn(f):
    """Mitte des Kopfes in der Welt, Halbmesser und Drehung, ab dem großen Nieser."""
    if f < BODEN:                                        # er purzelt nach vorn herunter
        p = (f - PURZELT) / (BODEN - PURZELT)
        return SM + 2 + 12 * p, 6 + 4.6 * p * p - 5 * p * (1 - p), 3.6, 1.2 * p
    if f < ROLLT:
        p = (f - BODEN) / (ROLLT - BODEN)
        return SM + 14 + 3 * p, 10.4, 3.6, 1.2 + 0.8 * p
    p = min(1, (f - ROLLT) / (UNTEN - ROLLT))
    s = 0.35 * p + 0.65 * p * p if p < 0.6 else 0
    if p >= 0.6:                                         # unten rollt er langsam aus
        s0, v0 = 0.35 * 0.6 + 0.65 * 0.36, 0.35 + 1.3 * 0.6
        q = (p - 0.6) / 0.4
        s = s0 + v0 * 0.4 * q + (1 - s0 - v0 * 0.4) * q * q
    x = SM + 17 + (ZIEL - SM - 17) * s
    r = 3.6 + 2 * min(1, s * 1.15)
    return x, hang(x) - r - 0.2, r, 2.0 + (6 * math.pi - 2.0) * s


def kamera(f):
    """Linke obere Ecke des Bildes in der Welt."""
    if f < BODEN:
        return 0, 0
    x, y, r, _ = kopfbahn(f)
    p = min(1, (f - BODEN) / 26)
    p = p * p * (3 - 2 * p)
    e = anteil(f, UNTEN - 30, UNTEN)
    sx = 25 + (KX - 25) * e * e * (3 - 2 * e)
    ziel_y = hang(x) - 13.4
    return (x - sx) * p, max(0, ziel_y - 0.6 * e) * p


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, TAG)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    cx, cy = kamera(min(f, UNTEN))
    cx, cy = round(cx), round(cy)
    # Berg
    for x in range(64):
        y = round(hang(x + cx)) - cy
        b.rechteck(x, 0, 1, max(0, min(16, y)), TAG)
        if y < 16:
            b.rechteck(x, max(0, y), 1, 16 - max(0, y), HANG)
            b.setze(x, y, SCHNEE)
        b.setze(x, 15, HANG_D if y < 15 else None)
    wind = 0
    for t, w, d in ((TSCHI1, 1, 16), (TSCHI2, 3, 22)):
        if t + 3 <= f < t + d + 6:
            wind = w + (f // 2) % 2
    for k, tx in enumerate(TANNEN):
        if -6 < tx - cx < 70:
            tanne(b, tx - cx, hang(tx) - cy, wind if k == 0 else 0, not (k == 0 and f >= TSCHI1 + 6 and f < BODEN + 40))
    # der Schneemann oben
    if f < BODEN + 40:
        ab = f >= PURZELT                             # nun hat er keinen Kopf mehr
        bauch(b, SM - cx, 15 - cy, arme=TSCHI1 <= f < TSCHI1 + 14 or f >= TSCHI2)
        if not ab:
            kx, ky, augen, mund, wackel, backen = SM, 6, "auf", "froh", 0, False
            for t0, t1, t2, gross in ((LANDET1, HA1, TSCHI1, 0), (LANDET2, HA2, TSCHI2, 1)):
                if t0 - 12 <= f < t0:
                    augen = "nase"
                elif t0 <= f < t1:                       # es kitzelt
                    augen, wackel = "nase", (0, -1, 0, 1)[(f // 2) % 4]
                elif t1 <= f < t2:                       # ha … haa … er holt Luft
                    p = (f - t1) / (t2 - t1)
                    augen, mund = "zu", "ha" if p < 0.4 else "haa"
                    kx, ky = SM - round((1.6 + gross) * p) + (1 if gross and 0.4 < p < 0.5 else 0), 6
                elif t2 <= f < t2 + 12:                  # tschi
                    augen, mund, kx, ky, backen = "zu", "tschi", SM + 2, 7 if f < t2 + 8 else 6, True
            if TSCHI1 + 12 <= f < LANDET2 - 12:
                mund, backen = "froh", True
            kopf(b, kx - cx, ky - cy, augen, mund, wackel, backen)
            b.rechteck(SM - 3 - cx, 9 - cy, 7, 1, SCHAL)  # der Schal liegt vor dem Kinn
            huf = 0
            if TSCHI1 <= f < TSCHI1 + 9:                 # der Hut hüpft hoch und fällt wieder herunter
                huf = (0, 1, 1, 1, 0, 0, 1, 1, 0)[f - TSCHI1]
            hut(b, kx - cx, ky - 3 - cy - huf)
        else:                                            # der Hut fällt auf den Bauch
            u = f - PURZELT
            hut(b, SM - cx, min(9, 3 + 0.12 * u * u) - cy)
    # die Flocke, die kitzelt
    for t0, t1, t2 in ((LANDET1, HA1, TSCHI1), (LANDET2, HA2, TSCHI2)):
        if t2 <= f < t2 + 10:                            # sie wird weggeniest
            flocke(b, SM + 9 + 5 * (f - t2), 5 - 0.4 * (f - t2))
        elif t1 <= f < t2:                               # sie sitzt auf der Nase, wenn er Luft holt
            flocke(b, SM + 8 - round((1.6 + (t0 == LANDET2)) * (f - t1) / (t2 - t1)), 5)
        elif t0 - 20 <= f < t1:
            p = min(1, (f - t0 + 20) / 20)
            x, y = SM + 8 + 10 * (1 - p) + 2 * math.sin(p * 6.3), -2 + 7 * p
            flocke(b, x, y + ((0, -1, 0, 1)[(f // 2) % 4] if f >= t0 else 0))
    niesen(b, SM + 7, 9, f - TSCHI1, 26, 20)
    niesen(b, SM + 7, 9, f - TSCHI2, 46, 28)
    # der Kopf auf Reisen
    if PURZELT <= f < UNTEN:
        x, y, r, w = kopfbahn(f)
        rollkopf(b, x - cx, y - cy, r, w, 1.7 * anteil(f, UNTEN - 16, UNTEN))
        if f > ROLLT + 8:
            for k in range(3):
                b.setze(x - cx - r - 1 - (f + k * 3) % 5, hang(x - r - 2) - cy - 1 - (f * 2 + k) % 3, WEISS)
    elif f >= UNTEN:
        froh = STAUNT <= f < RUTSCHT + 4 or f >= SITZT
        if f < LANDET:                                   # der kleine Bauch rutscht hinterher
            p = min(1, max(0, (f - RUTSCHT) / (DA - RUTSCHT)))
            bx = -14 + (BX + 14) * (1 - (1 - p) ** 2)
            by = round(hang(bx + cx)) - cy
            bauch(b, bx, by + 1, arme=f >= DA)
            if f < WIRFT:
                hut(b, bx, by - 5)
            elif f < SPRINGT + 4:                        # er wirft den Hut hoch in die Luft
                hut(b, BX, 9 - 1.4 * (f - WIRFT + 1))
        else:
            platter_bauch(b, BX, (f // 5) % 2 if f >= SITZT else 0)
        if f < SPRINGT:
            hop = (f // 5) % 2 if STAUNT <= f < RUTSCHT else 0
            riesenkopf(b, KX, 14 - hop, f, -1 if f >= RUTSCHT + 4 else 1, froh, RUTSCHT + 4 <= f < DA)
        elif f < LANDET:                                 # und der Kopf hopst auf ihn drauf
            p = (f - SPRINGT) / (LANDET - SPRINGT)
            riesenkopf(b, KX + (BX - KX) * p, 14 - 2 * p - 9 * p * (1 - p), f, -1, False, False)
        else:
            wackelt = (1, 1, 0, 0, -1, -1, 0, 0)[f - LANDET] if f < LANDET + 8 else 0
            riesenkopf(b, BX + wackelt, 12, f, 1, froh, hut_auf=f >= SITZT)
            b.rechteck(BX - 5, 12, 11, 1, SCHAL)
            for x in (BX - 10, BX + 10):
                puffchen(b, x, 13, f - LANDET, weit=5)
            if f >= FAELLT:                              # da fällt auch der Hut wieder herunter
                p = min(1, (f - FAELLT) / (SITZT - FAELLT))
                hut(b, BX, -4 + 7 * p * p)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 250)
