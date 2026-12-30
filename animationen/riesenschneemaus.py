"""Der Kater jagt die Maus, und sie versteckt sich hinter dem Schneehaufen. Kaum ist er weg, rollt sie zwei Kugeln heran, und aus dem Haufen wird eine riesige weiße Maus mit rosa Ohren, die nickt dem Kater zu, da läuft er davon und bringt ihr zur Versöhnung einen Käse, und oben zwischen den Ohren sitzt die kleine Maus und lacht."""
from szene import szene
from _buehne import scheibe
from _form import mal
from _gesellen import kater
from _krimskrams import puffchen, wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, WEISS, schneewurf
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "riesenschneemaus"
TITEL = "Die riesige Schneemaus"
MODELL = "Opus 5.6"

HIMMEL = (26, 74, 168)
ROSA, ROSA_D = (255, 120, 170), (240, 60, 120)
HAUFEN = (7, 9, 10, 11, 11, 12, 12, 12)                  # halbe Breite je Zeile, von Zeile 6 an
CX = 45                                                  # Mitte des Haufens
OHREN = ((CX - 10, 5), (CX + 10, 5))
MAUS = ["...aa......", "..aaaa.b...", "..aaaabbb..", "...aabbkbb.", "...bbbbbbba", "..bbbbbbb..", "a.bbbbbb...", "a.bbbbbb...", ".aabb.bb..."]
MF = {"a": ROSA, "b": (164, 168, 208), "k": DUNKEL, "d": (90, 84, 140), "m": (150, 20, 70), "n": ROSA_D}
LACHT_MAUS = [".aa...aa.", "aaabbbaaa", "aabbbbbaa", ".bkbbbkb.", ".bbbnbbb.", "..bmmmb.."]
KAESE = ["......yyy", "...yyyyyy", "yyyyyyyyy", "yyhyyyyhy", "yyyyhyyyy", "yhyyyyyyy"]
WEG, STUTZT, GEHT, FORT = 26, 30, 54, 72                 # die Maus ist versteckt, der Kater stutzt und trottet davon
ROLL1, AUF1, SITZT1 = 86, 104, 114                       # erste Kugel rollt, fliegt hinauf, sitzt als Ohr
ROLL2, AUF2, SITZT2 = 122, 137, 149
DAHINTER, GESICHT, FERTIG = 156, 160, 180
KOMMT, SIEHT, NICKT, FLIEHT, WEG2 = 180, 200, 204, 222, 236
BRINGT, DA, SCHAUT, LACHT, ENDE = 244, 266, 278, 286, 326


def maus(b, x, y, f, links=False, geht=False, schiebt=False, froh=False, duckt=0):
    """Kleine graue Maus von der Seite, 11 breit und 9 hoch; schiebt = beide Pfoten nach vorn, duckt = so viele Zeilen fehlen oben."""
    z = list(MAUS)
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[3] = "...aabbdbb."
    if geht and (f // 3) % 2:
        z[8] = ".aa.bbb...."
    mal(b, x + 0.5, y, z[duckt:], MF, links)
    if schiebt:
        x, y, s = round(x), round(y), -1 if links else 1
        b.rechteck(min(x + 3 * s, x + 5 * s), y - 3, 3, 1, MF["b"])
        b.setze(x + 5 * s, y - 3, ROSA)


def kugel(b, x, y, r):
    """Schneekugel mit Mitte (x, y)."""
    scheibe(b, x, y, r, SCHNEE)


def riese(b, f, dx, dy, ohren, gesicht, blick=0, froh=False):
    """Der Haufen und was daraus wird; ohren = Anzahl der rosa Ohren, gesicht = 0 bis 4 Teile (Augen, Nase, Schnurrhaare, Mund)."""
    cx = CX + dx
    for k in range(ohren):
        x, y = OHREN[k]
        scheibe(b, x + dx, y + dy, 3.6, SCHNEE)
        scheibe(b, x + dx, y + dy, 1.8, ROSA)
    for k, h in enumerate(HAUFEN):                       # unten steht er fest, nur der Kopf nickt
        d = dy if k < 4 else 0
        b.rechteck(cx - h if k < 4 else CX - h, 6 + k + d, 2 * h + 1, 1, SCHNEE)
    if dy:
        b.rechteck(CX - 11, 10, 23, 1, SCHNEE)
    for s in (-1, 1):                                    # Schatten am Fuß
        b.rechteck(CX + s * 11 - (s < 0), 13, 2, 1, SCHATTEN)
    for k, s in ((0, -1), (1, 1)):
        if gesicht > k:
            ex = cx + s * 4 - (s < 0)
            if froh and (f // 9) % 2 or gesicht > 4 and zu(f, 60, 30):
                b.rechteck(ex, 9 + dy, 2, 1, DUNKEL)
            else:
                b.rechteck(ex + blick, 7 + dy, 2, 3, DUNKEL)
                b.setze(ex + blick + (blick >= 0), 7 + dy, (150, 176, 255))
    if gesicht > 2:
        b.rechteck(cx - 1, 10 + dy, 3, 1, ROSA_D)
        b.setze(cx, 11 + dy, ROSA_D)
    if gesicht > 3:
        for s in (-1, 1):
            b.rechteck(min(cx + s * 6, cx + s * 9), 10 + dy, 4, 1, (110, 130, 200))
            b.rechteck(min(cx + s * 6, cx + s * 9), 12 + dy, 4, 1, (110, 130, 200))
    if gesicht > 4:                                      # freundlicher Mund mit zwei großen Nagezähnen
        b.rechteck(cx - 2, 12 + dy, 5, 2 - dy, (170, 70, 130))
        if not dy:
            b.setze(cx - 1, 13, WEISS)
            b.setze(cx + 1, 13, WEISS)


def versteckt(x):
    """Hinter dem Haufen zieht sie den Kopf ein."""
    return 0 if x < CX - 12 else 1 if x < CX - 9 else 2


def rollt(b, f, t0, t1, t2, k):
    """Die Maus rollt eine Kugel nach rechts, die wird dicker, hüpft auf den Haufen und ist ein Ohr."""
    zx, zy = OHREN[k]
    if f < t1:
        p = (f - t0) / (t1 - t0)
        r = 1 + 2.4 * p
        x = 14 + 11 * p
        kugel(b, x, 13.4 - r, r)
        maus(b, x - r - 6, 13, f, geht=True, schiebt=True)
    else:
        p = min(1, (f - t1) / (t2 - t1))
        if p < 1:
            kugel(b, 25 + (zx - 25) * p, 10 + (zy - 10) * p - 14 * p * (1 - p), 3.4)
        maus(b, 15.6, 13 - (2 if p < 0.4 else 0), f, froh=True)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    ohren = (f >= SITZT1) + (f >= SITZT2)
    gesicht = 0 if f < GESICHT else min(5, 1 + (f - GESICHT) // 4)
    # die kleine Maus, solange sie hinter dem Haufen verschwindet oder hervorkommt, liegt sie hinter ihm
    if f < WEG:
        x = 12 + (CX - 12) * f / WEG
        maus(b, x, 13, f, geht=True, duckt=versteckt(x))
    elif FORT <= f < ROLL1:
        x = CX - (CX - 8) * (f - FORT) / (ROLL1 - FORT)
        maus(b, x, 13, f, links=True, geht=True, duckt=versteckt(x))
    elif SITZT2 <= f < DAHINTER + 4:
        x = 15.6 + (CX - 15.6) * (f - SITZT2) / (DAHINTER + 4 - SITZT2)
        maus(b, x, 13, f, geht=True, duckt=versteckt(x))
    dx = dy = 0
    if DAHINTER + 4 <= f < FERTIG:
        dx = (f // 2) % 2
    if NICKT <= f < FLIEHT:
        dy = (0, 1, 1, 0)[(f - NICKT) // 3 % 4]
    froh = f >= LACHT
    if f >= SCHAUT:                                      # die kleine Maus taucht zwischen den Ohren auf
        hoch = min(6, 1 + (f - SCHAUT) // 2)
        z = list(LACHT_MAUS)
        if froh and (f // 8) % 2:
            z[3] = ".bdbbbdb."
        if not froh:
            z[5] = "..bbbbb.."
        b.figur(CX - 4, 6 - hoch, z[:hoch], MF)
    riese(b, f, dx, dy, ohren, gesicht, blick=-1 if f >= SIEHT - 6 else 0)
    for t in (SITZT1, SITZT2):
        puffchen(b, OHREN[t == SITZT2][0], 3, f - t, weit=6)
    schneewurf(b, f - WEG + 4, 36, 12, 7, 5, 7, SCHNEE, 14)
    if ROLL1 <= f < ROLL2:
        rollt(b, f, ROLL1, AUF1, SITZT1, 0)
    elif ROLL2 <= f < SITZT2:
        rollt(b, f, ROLL2, AUF2, SITZT2, 1)
    # der Kater
    if f < STUTZT:
        kater(b, -14 + 32 * f / STUTZT, 13, f, geht=True, schnell=True)
    elif f < GEHT:
        kater(b, 18, 13, f)
        if f >= STUTZT + 4:
            b.figur(27, 1, ["yyy", "..y", ".yy", "...", ".y."], {"y": (255, 220, 70)})
    elif f < FORT:
        kater(b, 18 - 30 * (f - GEHT) / (FORT - GEHT), 13, f, links=True, geht=True, augen="zu", tief=1)
    elif KOMMT <= f < SIEHT:
        kater(b, -10 + 26 * (f - KOMMT) / (SIEHT - KOMMT), 13, f, geht=True, tief=2)
    elif SIEHT <= f < FLIEHT:
        u = f - SIEHT
        kater(b, 16 - (u > 4) * 2 + ((f // 2) % 2 if u > 6 else 0), 13 - (2 if 2 <= u < 6 else 0), f, augen="weit")
        if u >= 3:
            b.rechteck(27, 1, 2, 3, (255, 70, 60))
            b.rechteck(27, 5, 2, 1, (255, 70, 60))
    elif FLIEHT <= f < WEG2:
        kater(b, 14 - 28 * (f - FLIEHT) / (WEG2 - FLIEHT), 13, f, links=True, geht=True, schnell=True, augen="weit")
        puffchen(b, 19, 13, f - FLIEHT, weit=5)
    elif f >= BRINGT:
        x = wegpunkt(f, ((BRINGT, -22), (DA, 9)))
        mal(b, x + 14.5, 13, KAESE, {"y": (255, 206, 40), "h": (214, 130, 10)}, True)
        zittert = (f // 2) % 2 if DA <= f < SCHAUT else 0
        lacht = f >= LACHT + 14                          # erst staunt er, dann muss er selbst lachen
        kater(b, x + zittert, 13 - ((f // 5) % 2 if lacht else 0), f, geht=f < DA, augen="zu" if DA <= f < SCHAUT + 2 else "weit" if SCHAUT + 2 <= f and not lacht else "auf", tief=2 if DA <= f < SCHAUT + 2 else 0)
        if lacht:                                        # offenes Maul und rote Backen
            hop = (f // 5) % 2
            b.rechteck(round(x) + 5, 9 - hop, 2, 1, (170, 20, 60))
            b.setze(round(x) + 4, 8 - hop, (255, 110, 120))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 250)
