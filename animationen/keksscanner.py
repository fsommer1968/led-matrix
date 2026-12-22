"""Die Pakete fahren auf dem Band hinter dem Leuchtschirm vorbei, und man sieht, was darin steckt, ein Ball, ein Teddy, doch die Keksdose ist ganz leer, der Hund schnuppert. Da läuft der Wichtel selbst hinter dem Schirm vorbei, und sein Bauch ist voller Kekse, und er wird knallrot."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _form import mal, oval
from _raffen import gerafft
from _stell import zu
from _truhe import Ausschnitt, hund

NAME = "keksscanner"
TITEL = "Der durchleuchtete Wichtel"
MODELL = "Opus 5.6"

WAND, BODEN = (52, 40, 112), (30, 24, 66)
S0, S1, MITTE = 15, 32, 24                              # der Leuchtschirm von – bis
GLAS, LINIE, HELL = (4, 34, 44), (60, 235, 210), (190, 255, 240)
KEKS = (255, 190, 90)
WICHTEL = ["....r...", "...rr...", "..rrrr..", ".wwwwww.", ".hhkhkh.", ".hhhhhh.", "..wwww..", ".gwwwwg.", "gggggggg", "hgggpggh", ".gggggg.", ".dd..dd."]
WF = {"r": (240, 50, 66), "h": (245, 200, 165), "k": (20, 14, 40), "w": (255, 255, 255), "g": (60, 200, 100), "p": (255, 210, 70), "d": (190, 110, 60)}
# Halt je Paket: (Bild, Ort des ersten Pakets)
FAHRT = ((0, -8), (26, 24), (42, 24), (62, 52), (78, 52), (98, 80), (116, 80), (130, 98))
SCHNUPPERT, WLOS, WDRIN, AUS, GIBT, FROH, ENDE = 136, 158, 180, 204, 218, 232, 254


def lauf(f):
    for (t0, a), (t1, b) in zip(FAHRT, FAHRT[1:]):
        if f < t1:
            return a + (b - a) * (f - t0) / (t1 - t0)
    return FAHRT[-1][1]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, WAND)
        b.rechteck(0, 12, 64, 2, (120, 130, 170))
        b.rechteck(0, 14, 64, 2, BODEN)
        b.rechteck(S0, 0, S1 - S0 + 1, 12, GLAS)
        for x in (S0 - 1, S1 + 1):
            b.rechteck(x, 0, 1, 12, (230, 236, 255))
    s = round(lauf(f))
    for x in range(0, 72, 9):                           # das Band läuft mit
        bild.rechteck((x + s) % 72 - 4, 12, 2, 2, (70, 78, 120))


def wx(f):
    """Ort des Wichtels auf dem Band."""
    return -7 + (MITTE + 7) * weich(f, WLOS, WDRIN)


def paket(b, x, n, roentgen):
    """Ball, Teddy, Keksdose: als Paket oder als Durchleuchtung."""
    x = round(x)
    if n < 2:
        c, d = (((240, 60, 80), (255, 220, 80)), ((70, 140, 255), (255, 255, 255)))[n]
        if not roentgen:
            b.rechteck(x - 5, 3, 11, 9, c)
            b.rechteck(x - 1, 3, 2, 9, d)
            b.rechteck(x - 3, 1, 2, 2, d)
            b.rechteck(x + 1, 1, 2, 2, d)
            return
        b.rechteck(x - 5, 3, 11, 9, LINIE)
        b.rechteck(x - 4, 4, 9, 7, GLAS)
        if n == 0:
            oval(b, x, 7.5, 2.6, 2.6, (255, 110, 120))
            b.rechteck(x - 3, 7, 7, 1, HELL)
        else:
            mal(b, x + 0.5, 10, ["t...t", "ttttt", "tktkt", ".ttt.", "ttttt", ".ttt."], {"t": (255, 190, 120), "k": GLAS})
    else:
        if not roentgen:
            b.rechteck(x - 5, 5, 11, 7, (240, 110, 180))
            b.rechteck(x - 5, 4, 11, 2, (255, 225, 240))
            b.rechteck(x - 1, 7, 3, 3, KEKS)
            b.setze(x, 8, (120, 60, 50))
            return
        b.rechteck(x - 5, 4, 11, 8, LINIE)
        b.rechteck(x - 4, 6, 9, 5, GLAS)
        b.setze(x - 2, 10, KEKS)
        b.setze(x + 2, 10, KEKS)


def wichtel(b, x, f, roentgen, rot):
    z = list(WICHTEL)
    if zu(f, 40, 6) or rot and (f // 8) % 3 == 0:
        z[4] = ".hhhhhh."
    if WLOS <= f < WDRIN - 2 and (f // 4) % 2:
        z[-1] = "..dddd.."
    if not roentgen:
        mal(b, x, 11, z, {**WF, **({"h": (255, 116, 96)} if rot else {})})
        return
    dunkel = {c: (24, 118, 118) for c in WF} | {"k": HELL}
    mal(b, x, 11, z, dunkel)
    x = round(x)
    b.rechteck(x - 5, 6, 9, 5, dunkel["g"])             # der Bauch ist kugelrund
    b.rechteck(x - 4, 11, 7, 1, dunkel["g"])
    for dx, dy in ((-4, 6), (0, 6), (-4, 9), (0, 9)):   # und voller Kekse
        b.rechteck(x + dx, dy, 3, 3, KEKS)
        b.setze(x + dx + 1, dy + 1, (130, 66, 50))
        for ex, ey in ((0, 0), (2, 0), (0, 2), (2, 2)):
            b.setze(x + dx + ex, dy + ey, (206, 130, 60))


def extra(bild, f, leer):
    glas = Ausschnitt(bild, S0, 0, S1, 11)
    s = lauf(f)
    dinge = [(s - 28 * n, n) for n in range(3)]
    for x, n in dinge:
        if -7 < x < 70:
            paket(bild, x, n, False)
    w, an = f >= WLOS, f < AUS
    if w:
        wichtel(bild, wx(f), f, False, not an)
    if an:                                              # hinter dem Schirm leuchtet das Innere
        glas.rechteck(S0, 0, S1 - S0 + 1, 12, GLAS)
        for x, n in dinge:
            paket(glas, x, n, True)
        if w:
            wichtel(glas, wx(f), f, True, False)
        glas.rechteck(S0, round((f * 0.5) % 12), S1 - S0 + 1, 1, (16, 84, 92))
    # der Rahmen meldet grün oder rot
    for n in range(4):
        t0 = (28, 64, 100, WDRIN)[n]
        if t0 <= f < t0 + (14 if n < 3 else AUS - WDRIN) and (n < 3 or (f // 4) % 2):
            for x in (S0 - 1, S1 + 1):
                bild.rechteck(x, 0, 1, 12, (80, 255, 110) if n < 2 else (255, 50, 60))
    # der Hund findet die leere Dose
    if f >= SCHNUPPERT - 14:
        hx = 72 - 15 * weich(f, SCHNUPPERT - 14, SCHNUPPERT)
        froh = f >= FROH
        hund(bild, hx, 11 - (huepft(f, 1, 8) if froh else 0), f, links=True, geht=f < SCHNUPPERT, froh=froh, schnuppert=SCHNUPPERT <= f < WLOS)
        if SCHNUPPERT + 4 <= f < WLOS + 2:
            frage(bild, 47, 0)
        if WDRIN <= f < AUS + 6:
            ausruf(bild, 48, 0)
    if f >= GIBT:                                       # ein Keks zur Versöhnung
        p = weich(f, GIBT, FROH)
        if p < 1:
            kx, ky = 30 + 20 * p, 6 - 5 * 4 * p * (1 - p) * 0.8
            bild.rechteck(round(kx), round(ky), 3, 3, KEKS)
            bild.setze(round(kx) + 1, round(ky) + 1, (120, 60, 50))
    if f >= FROH + 2:
        herz(bild, 43, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
