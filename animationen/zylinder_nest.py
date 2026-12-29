"""Ein kleiner Vogel trägt Halm um Halm unter den Zylinder des Schneemanns, und der wundert sich, warum sein Hut wackelt und piepst. Als das Kind vorbeikommt und winkt, lüftet er zum Gruß den Hut, und auf seinem Kopf sitzt ein Nest mit drei hungrigen Küken, da deckt er sie ganz behutsam wieder zu."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _krimskrams import himmelsfarbe, wegpunkt
from _neubau import DUNKEL, HAUT, TAG, WEISS, kind, tag
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "zylinder_nest"
TITEL = "Das Nest unter dem Zylinder"
MODELL = "Opus 5.6"

HUT, HUT_H, BAND = (52, 34, 96), (96, 72, 160), (230, 40, 66)
MOEHRE, MUND, SCHAL, SCHAL_D, ZWEIG = (255, 120, 20), (110, 30, 70), (40, 180, 90), (24, 130, 70), (120, 64, 44)
STROH, STROH_D, ZWEIGE = (255, 206, 80), (206, 130, 40), (150, 80, 44)
REIN1, DRIN1, RAUS1, WEG1, REIN2, DRIN2, RAUS2, WEG2, NACHTS, WACKELT, KIND, WINKT, LUEFTET, OFFEN, KOMMT, LANDET, FROH, DECKT, ZU, ENDE = 6, 32, 38, 54, 56, 80, 86, 100, 102, 128, 144, 160, 172, 186, 200, 218, 220, 236, 250, 272
X = 26                                                   # Mitte des Schneemanns
VOGEL = ["...bbb..", "..bbkbo.", ".bbbrrr.", "bbbbrrr.", "b.bwww..", "...l.l.."]
VF = {"b": (30, 84, 214), "k": DUNKEL, "o": (255, 140, 20), "r": (255, 90, 50), "w": WEISS, "l": (90, 50, 60)}


def vogel(b, x, y, f, links=False, fliegt=False, halm=False):
    """Kleiner blauer Vogel mit rotem Bauch, 8 breit und 6 hoch, schaut nach rechts; halm = Stroh im Schnabel."""
    z = list(VOGEL)
    if fliegt:
        z[5] = "........"
        if (f // 3) % 2:
            z[0], z[1], z[2] = "bb.bbb..", "bbbbkbo.", ".bbbbrr."
        else:
            z[3], z[4], z[5] = "bbbbbrr.", "bbbbww..", ".bb....."
    mal(b, x, y, z, VF, links)
    if halm:                                             # ein krummer Halm quer im Schnabel
        s = -1 if links else 1
        x0 = round(x) + (3 if s > 0 else -4)
        b.rechteck(x0, round(y) - 5, 1, 4, STROH)
        for q in (-7, -6, -1, 0):
            b.setze(x0 + s, round(y) + q, STROH)


def kopf(b, f, blick, augen, laechelt):
    """Großer Schneemannkopf mit Schal, 13 breit, Zeilen 7 bis 13."""
    for k, h in enumerate((4, 6, 6, 6, 6, 6, 5)):
        b.rechteck(X - h, 7 + k, 2 * h + 1, 1, WEISS)
        b.setze(X - h, 7 + k, (190, 206, 250))
        b.setze(X + h, 7 + k, (190, 206, 250))
    for z, h in ((12, 8), (13, 10), (14, 11), (15, 11)):  # Schultern
        for s in (-1, 1):
            b.rechteck(X + 7 if s > 0 else X - h, z, h - 6, 1, WEISS)
            b.setze(X + s * h, z, (190, 206, 250))
    b.rechteck(X - 6, 14, 13, 2, WEISS)
    b.rechteck(X - 6, 13, 13, 2, SCHAL)
    b.rechteck(X - 6, 14, 13, 1, SCHAL_D)
    b.rechteck(X + 3, 15, 3, 1, SCHAL)
    dx, dy = blick
    for s in (-4, 4):
        if augen == "zu" or zu(f, 52, 14) or augen == "froh" and (f // 9) % 2:
            b.rechteck(X + s - (s > 0), 10, 2, 1, (110, 120, 170))
        else:
            b.rechteck(X + s - (s > 0) + dx, 9 + dy, 2, 2, DUNKEL)
    b.rechteck(X - 1, 10, 3, 1, MOEHRE)
    b.rechteck(X - 1, 11, 2, 1, MOEHRE)
    if laechelt:
        b.setze(X - 3, 11, MUND)
        b.rechteck(X - 2, 12, 5, 1, MUND)
        b.setze(X + 3, 11, MUND)
    else:
        b.rechteck(X - 1, 12, 3, 1, MUND)


def zylinder(b, x, y):
    """Zylinder, Krempe 13 breit auf Zeile y, darüber 4 Zeilen."""
    x, y = round(x), round(y)
    b.rechteck(x - 4, y - 4, 9, 4, HUT)
    b.rechteck(x - 3, y - 4, 1, 3, HUT_H)
    b.rechteck(x - 4, y - 1, 9, 1, BAND)
    b.rechteck(x - 6, y, 13, 1, HUT)


KUEKEN_ZU, KUEKEN_AUF = ["yyy", "kyk", "yoy", "yyy"], ["yyy", "kyk", "oro", "yoy"]


def nest(b, f):
    """Nest auf dem Kopf mit drei Küken, die abwechselnd den Schnabel aufreißen."""
    for k, x in enumerate((X - 4, X, X + 4)):
        auf = ((f + 5 * k) // 6) % 2
        z = KUEKEN_AUF if auf else KUEKEN_ZU
        b.figur(x - 1, 2 - auf, z, {"y": (255, 226, 50), "k": DUNKEL, "o": (255, 130, 20), "r": (200, 20, 50)})
    for x in range(X - 6, X + 7):                        # aus Zweigen und Halmen geflochten
        b.setze(x, 5, (ZWEIGE, STROH_D, STROH)[x % 3])
        if abs(x - X) < 6:
            b.setze(x, 6, (STROH_D, ZWEIGE, ZWEIGE)[x % 3])
    for x, y in ((X - 7, 4), (X - 8, 6), (X - 7, 6), (X + 7, 4), (X + 8, 3), (X + 7, 6)):
        b.setze(x, y, STROH_D)


def extra(bild, f, leer):
    tag(bild, leer)
    b = bild
    if NACHTS <= f < WACKELT:                            # eine Nacht vergeht
        b.rechteck(0, 0, 64, 14, himmelsfarbe((TAG, (18, 22, 80)), min(1, (f - NACHTS) / 6, (WACKELT - f) / 6)))
        if NACHTS + 6 <= f < WACKELT - 5:
            b.kreis(52, 5, 3, (255, 240, 170))
            for x, y in ((7, 3), (13, 8), (42, 9)):
                b.setze(x, y, WEISS)
    gelueftet = LUEFTET <= f < ZU
    # der Vogel: zweimal mit einem Halm unter den Hut, am Ende sitzt er stolz auf der Schulter
    vx = vy = None
    links = fliegt = drin = False
    for rein, da, raus, weg in ((REIN1, DRIN1, RAUS1, WEG1), (REIN2, DRIN2, RAUS2, WEG2)):
        if rein <= f < da:
            vx, vy = wegpunkt(f, ((rein, -6), (da - 12, X - 12), (da, X - 1))), wegpunkt(f, ((rein, 6), (da - 12, 7), (da - 6, 8), (da, 8)))
            fliegt, drin = True, vx > X - 10
        elif raus <= f < weg:
            vx, vy, links, fliegt = wegpunkt(f, ((raus, X - 1), (weg, -8))), wegpunkt(f, ((raus, 8), (raus + 7, 8), (weg, 5))), True, True
            drin = vx > X - 10
    halm = REIN1 <= f < DRIN1 or REIN2 <= f < DRIN2
    if f >= KOMMT:
        vx, vy, links, fliegt = wegpunkt(f, ((KOMMT, X + 17), (LANDET, X + 14))), wegpunkt(f, ((KOMMT, -1), (LANDET, 13))), True, f < LANDET
    if drin and vx < X - 5:                              # im Spalt zwischen Kopf und Krempe schlüpft er durch
        vogel(b, vx, vy, f, links, True, halm)
    # wohin der Schneemann schaut
    if vx is not None and f < KOMMT:
        blick = (0, -1) if drin else (-1, 0)
    elif DRIN1 <= f < RAUS1 or DRIN2 <= f < KIND:
        blick = (0, -1)
    elif KIND <= f < LUEFTET:
        blick = (1, 0)
    elif gelueftet:
        blick = (0, -1) if f >= OFFEN + 6 else (1, 0)
    else:
        blick = (0, 0)
    kopf(b, f, blick, "zu" if NACHTS + 5 <= f < WACKELT - 3 else "froh" if f >= ZU + 4 else "auf", f >= KIND or f < REIN1)
    # Hut: hebt sich, wenn der Vogel hineinschlüpft, wackelt, wird gelüftet
    hx, hy = X, 6
    for da, raus in ((DRIN1, RAUS1), (DRIN2, RAUS2)):
        if da - 11 <= f < da - 4 or raus + 3 <= f < raus + 8:
            hy = 4
    if WACKELT <= f < KIND:
        hx += (0, 1, 0, -1)[(f // 3) % 4]
    if gelueftet:
        nest(b, f)
        hx = wegpunkt(f, ((LUEFTET, X), (OFFEN, X - 17), (DECKT, X - 17), (ZU, X)))
        hy = wegpunkt(f, ((LUEFTET, 6), (LUEFTET + 5, 4), (OFFEN, 7), (DECKT, 7), (ZU - 5, 4), (ZU, 6)))
    zylinder(b, hx, hy)
    if vx is not None and not drin:
        vogel(b, vx, vy, f, links, fliegt, halm)
    halme = 0 if f < DRIN1 else 1 if f < DRIN2 else 2
    if halme and not gelueftet:                          # Stroh schaut kreuz und quer unter der Krempe hervor
        for dx, dy, farbe in ((-7, -1, STROH), (-8, -2, STROH), (-7, 0, STROH_D), (-8, 1, STROH), (7, 0, STROH), (8, 0, STROH_D), (9, -1, STROH), (7, 1, STROH_D))[:4 * halme]:
            b.setze(hx + dx, hy + dy, farbe)
    # der Zweigarm hält den Hut
    if gelueftet:
        px = round(hx) - 2
        strich(b, [(X - 9, 12), (px, round(hy) + 2)], ZWEIG)
        b.rechteck(px - 1, round(hy) + 1, 3, 2, SCHAL)
    # der Hut piepst
    if WACKELT <= f < KIND + 4:
        for k in range(2):
            u = (f - WACKELT + 9 * k) % 18
            x, y = X + (10 if k else -11), 6 - u // 5
            b.figur(x - 1, y - 4, [".nn", ".n.", ".n.", "nn.", "nn."], {"n": (255, 236, 90)})
    # das Kind winkt zum Gruß, dann staunt es
    if f >= KIND:
        mx = round(wegpunkt(f, ((KIND, 72), (WINKT, 54))))
        hops = round(2 * abs(math.sin((f - OFFEN) * math.pi / 10))) if OFFEN <= f < OFFEN + 20 else 0
        kind(b, mx, 13 - hops, f, True, f < WINKT, froh=f >= FROH, mund="o" if OFFEN <= f < FROH else "lacht", farben={"m": (255, 206, 50), "s": (236, 40, 66), "j": (150, 70, 220), "p": (60, 70, 160)})
        if WINKT - 6 <= f < OFFEN:                       # die Hand geht hin und her
            hx2 = mx - 7 + (0, 1, 2, 1)[(f // 3) % 4]
            strich(b, [(mx - 5, 9), (mx - 7, 8), (hx2 - 1, 5)], (150, 70, 220), 2)
            b.rechteck(hx2 - 1, 3, 2, 2, HAUT)
        elif OFFEN <= f:
            for s in (-1, 1):
                strich(b, [(mx + 4 * s, 9 - hops), (mx + 6 * s, 7 - hops)], (150, 70, 220))
                strich(b, [(mx + 4 * s, 10 - hops), (mx + 6 * s, 8 - hops)], (150, 70, 220))
                b.rechteck(mx + 7 * s, 6 - hops, 1, 2, HAUT)
    zeichen(b, f, "ausruf", OFFEN, 14, 44, 0, BAND)
    if f >= FROH:
        herzchen(b, 45, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 204)
