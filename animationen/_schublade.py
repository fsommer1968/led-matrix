"""Figuren und Kniffe der einundsiebzigsten Welle in hellen Farben: Christbaum mit Augen in jeder Höhe, Kerze mit Gesicht in jeder Höhe, dicker Bär mit wanderndem Blick, Funkenkranz, der die Mitte frei lässt, Stern für ein winziges Bäumchen, kleine Wolke mit Gesicht und Igel mit vielen Stacheln."""
import math

from _form import mal
from _stell import zu

DUNKEL, WEISS, GOLD = (30, 14, 36), (255, 255, 255), (255, 214, 60)
GRUEN, GRUEN_H, STAMM = (0, 150, 70), (60, 206, 110), (190, 116, 76)
BUNT = ((255, 80, 90), (255, 214, 60), (90, 190, 255), (255, 130, 220), (255, 150, 60))


def baumkind(b, x, y, hoch, f, augen="auf", blick=0, licht=False, versatz=0):
    """Christbaum mit Augen in jeder Höhe von 4 bis 9 Zeilen, Stamm auf Zeile y, augen: auf, zu, froh; liefert die Zeile der Spitze."""
    x, y, hoch = round(x), round(y), round(hoch)
    n = hoch - 1
    halb = {4: (0, 1, 2), 5: (0, 1, 2, 3), 6: (0, 1, 2, 2, 3), 7: (0, 1, 2, 2, 3, 4), 8: (0, 1, 2, 3, 2, 4, 5), 9: (0, 1, 2, 3, 2, 3, 4, 5)}[hoch]
    for k, h in enumerate(halb):
        b.rechteck(x - h, y - n + k, 2 * h + 1, 1, GRUEN)
    b.setze(x - halb[-1], y - 1, GRUEN_H)
    b.setze(x + halb[-1], y - 1, GRUEN_H)
    b.setze(x, y - n, GRUEN_H)
    b.rechteck(x - (hoch > 6), y, 1 + 2 * (hoch > 6), 1, STAMM)
    if licht:
        k = 0
        for r in range(2, n):
            for dx in range(-halb[r] + 1, halb[r], 3):
                if not (abs(dx) <= 2 and n - 4 <= r <= n - 2):
                    b.setze(x + dx, y - n + r, BUNT[k % 5] if (f // 12 + k) % 4 else WEISS)
                k += 1
    ay, ax = y - max(2, hoch // 2), x + blick * (hoch > 6)
    if hoch == 4:                                       # so klein, dass man noch keine Augen sieht
        return y - n
    if augen == "zu" or zu(f, 52, 16 + versatz) or augen == "froh" and (f // 9) % 2:
        for s in (-1, 1):
            b.setze(ax + s, ay, (0, 60, 40))
    else:
        for s in (-1, 1):
            b.setze(ax + s, ay, DUNKEL)
            if hoch > 6:                                # bei kleinen Bäumchen sähe das Weiß aus wie Schnee
                b.setze(ax + s, ay - 1, WEISS)
    return y - n


def stehkerze(b, x, y, hoch, f, farbe, augen="auf", mund="froh", an=False, weit=0, versatz=0):
    """Dicke Kerze mit Gesicht, 7 breit und hoch Zeilen hoch (mindestens 6), Fuß auf y; augen: auf, zu, links, rechts, unten; mund: froh, lacht, traurig, klein; weit = um so viele Spalten lehnt sie sich oben zur Seite."""
    x, y, hoch = round(x), round(y), round(hoch)
    hell = tuple(min(255, v + 60) for v in farbe)

    def s(r):
        return round(weit * (r / max(1, hoch - 1)) ** 1.5)

    for r in range(hoch):
        b.rechteck(x - 3 + s(r), y - r, 7, 1, hell if r == hoch - 1 else farbe)
    o = hoch - 3                                        # Zeile der Augen, von unten gezählt
    if augen == "zu" or augen != "unten" and zu(f, 54, 20 + versatz):
        for d in (-2, 1):
            b.rechteck(x + d + s(o), y - o, 2, 1, DUNKEL)
    else:
        for d in {"links": (-2, 1), "rechts": (-1, 2)}.get(augen, (-2, 2)):
            b.setze(x + d + s(o), y - o, DUNKEL)
            if hoch > 6:                                # bei der kleinen Kerze reichen runde Punkte
                b.setze(x + d + s(o), y - o - 1, DUNKEL)
            elif augen == "unten":                      # traurige Brauen: innen höher als außen
                b.setze(x + d // 2 + s(o), y - o - 1, tuple(v2 * 3 // 5 for v2 in farbe))
    m = o - 2
    if mund == "froh":
        b.setze(x - 2 + s(m + 1), y - m - 0, DUNKEL)
        b.setze(x + 2 + s(m + 1), y - m - 0, DUNKEL)
        b.rechteck(x - 1 + s(m), y - m + 1, 3, 1, DUNKEL)
    elif mund == "lacht":
        b.rechteck(x - 2 + s(m), y - m, 5, 1, DUNKEL)
        b.rechteck(x - 1 + s(m), y - m + 1, 3, 1, (255, 150, 170))
    elif mund == "traurig":
        b.rechteck(x - 1 + s(m), y - m, 3, 1, DUNKEL)
        b.setze(x - 2 + s(m), y - m + 1, DUNKEL)
        b.setze(x + 2 + s(m), y - m + 1, DUNKEL)
    else:
        b.rechteck(x - 1 + s(m), y - m, 2, 1, DUNKEL)
    kx = x + s(hoch - 1)
    if an:
        b.rechteck(kx - 1, y - hoch - 1, 3, 2, (255, 140, 40))
        b.setze(kx, y - hoch, (255, 246, 190))
        b.setze(kx, y - hoch - 1, (255, 226, 90))
        b.setze(kx + (f // 5 + versatz) % 2, y - hoch - 2, (255, 170, 50))
    else:
        b.setze(kx, y - hoch, (170, 150, 180))


DICK = [".bb....bb.", "bbbbbbbbbb", "bbbbbbbbbb", "bbbbnnbbbb", ".bbnkknbb.", ".bbbnnbbb.", "bbbbbbbbbb", "bbboooobbb", "bbboooobbb", ".bboooobb.", ".bbb..bbb."]
DICKF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34), "r": (150, 24, 60)}


def dickbaer(b, x, y, f, blick=0, augen="auf", mund="zu", farben=None):
    """Bär von vorn, 10 breit und 11 hoch, dessen Augen wandern: blick -2 bis 2; augen: auf, zu, froh, weit; mund: zu, froh, o."""
    z = list(DICK)
    if mund == "froh":
        z[5] = ".bbbrrbbb."
    elif mund == "o":
        z[5], z[6] = ".bbbrrbbb.", "bbbbrrbbbb"
    mal(b, x, y, z, {**DICKF, **(farben or {})})
    x0, ay = round(x - 5), round(y) - 8
    zu_ = augen == "zu" or augen == "froh" and (f // 9) % 2 or augen != "weit" and zu(f, 50, 16)
    for k in (2, 7):
        if zu_:
            b.rechteck(x0 + k - (k == 7), ay, 2, 1, (96, 50, 24))
            continue
        if augen == "weit":
            b.rechteck(x0 + k - (k == 7), ay - 1, 2, 2, WEISS)
        b.rechteck(x0 + k + (blick if abs(blick) < 2 else blick // 2), ay, 1, 1, DUNKEL)
        b.setze(x0 + k + (blick if abs(blick) < 2 else blick // 2), ay - 1, DUNKEL)


def funkenkranz(b, u, x, y, farbe=(255, 250, 200), r0=5, r1=9, dauer=12):
    """Acht Funken fliegen von einem Kreis aus nach außen, ohne das Ding in der Mitte zu verdecken; u = Bilder seit dem Anfang."""
    if 0 <= u < dauer:
        r = r0 + (r1 - r0) * u / (dauer - 1)
        for k in range(8):
            if u < dauer * 0.7 or k % 2:
                w = k * math.pi / 4 + 0.3
                b.setze(x + r * math.cos(w), y + r * math.sin(w), farbe)


def kleiner_spitzenstern(b, x, y, farbe=GOLD):
    """Stern für ein winziges Bäumchen, 5 breit und 3 hoch, oberste Zeile y; kein Kreuz."""
    mal(b, x + 0.5, y + 2, ["..s..", "sssss", ".s.s."], {"s": farbe})


def woelkchen(b, x, y, f, augen="auf", mund="froh", blick=0, farbe=(246, 249, 255), schatten=(186, 202, 242), versatz=0):
    """Kleine Wolke mit Gesicht, 13 breit und 7 hoch, unterste Zeile y; augen: auf, zu; mund: froh, o, traurig, ohne."""
    x, y = round(x), round(y)
    for dy, (a, w) in enumerate(((-2, 5), (-4, 8), (-5, 11), (-6, 13), (-6, 13), (-6, 13), (-5, 11))):
        b.rechteck(x + a, y - 6 + dy, w, 1, schatten if dy == 6 else farbe)
    b.setze(x + 3, y - 6, farbe)
    k = (40, 44, 110)
    a = x + blick
    if augen == "zu" or zu(f, 54, 18 + versatz):
        for d in (-3, 2):
            b.rechteck(a + d, y - 3, 2, 1, k)
    else:
        for d in (-3, 3):
            b.rechteck(a + d, y - 4, 1, 2, k)
    if mund == "froh":
        b.rechteck(a - 1, y - 1, 3, 1, (236, 70, 120))
    elif mund == "traurig":
        b.rechteck(a - 1, y - 2, 3, 1, k)
        b.setze(a - 2, y - 1, k)
        b.setze(a + 2, y - 1, k)
    elif mund == "o":
        b.rechteck(a - 1, y - 2, 2, 2, (150, 40, 100))


GROSSIGEL = ["...s.s.s.....", "..sSsSsSs....", ".sSsSsSsff...", "sSsSsSsfffff.", ".sSsSsSffkffn", "sSsSsSsfffff.", ".sSsSsSffff..", "...ff...ff..."]


def grossigel(b, x, y, f, links=False, geht=False, zu_=False):
    """Igel mit vielen deutlichen Stacheln, 13 breit und 8 hoch, schaut nach rechts."""
    z = list(GROSSIGEL)
    if geht and (f // 4) % 2:
        z[-1] = "....ff.ff...."
    haut = (255, 216, 176)
    mal(b, x + 0.5, y, z, {"s": (120, 66, 46), "S": (214, 152, 104), "f": haut, "k": (170, 110, 90) if zu_ or zu(f, 54, 12) else (24, 14, 34), "n": (60, 24, 44)}, links)
