"""Auf dem Türchen steht eine große 5, und die Maus kann es nicht erwarten. Sie wirft ihr einen Keks in den offenen Bauch und noch einen und noch einen, und der Bauch geht jedes Mal ein Stück weiter zu. Nach dem dritten ist die 5 eine runde satte 6, und da kommt auch schon der Nikolaus."""
from szene import szene
from _figurinen import bogen, zittern
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import tafel
from _setzkasten import herzchen, nacht
from _spielkiste import niko
from _stell import zu

NAME = "fuenf_wird_sechs"
TITEL = "Die Fünf isst drei Kekse"
MODELL = "Opus 5.6"

STERNE = ((7, 2), (49, 2), (61, 6))
FB = {"y": (255, 214, 60), "h": (255, 244, 170), "k": (60, 20, 50)}
FX = 24                                                 # linke Spalte der Ziffer
KEKSE = (34, 74, 114)                                   # dann wirft sie
FLUG, KAUT, SATT, NIKO, DA, ENDE = 16, 14, 146, 160, 196, 268


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def keks(b, x, y):
    """Runder Keks mit Schokoladenstückchen, 4 breit und 4 hoch, Mitte bei (x, y)."""
    b.figur(round(x) - 2, round(y) - 2, [".cc.", "cdcc", "cccd", ".cc."], {"c": (246, 184, 100), "d": (110, 50, 30)})


def ziffer(f):
    """Die 5 mit so vielen vollen Bauchzeilen, wie sie Kekse gegessen hat."""
    n = sum(1 for t in KEKSE if f >= t + FLUG + KAUT)
    kaut = any(t + FLUG <= f < t + FLUG + KAUT for t in KEKSE)
    auge = "k" if not (zu(f, 50, 10) or f > SATT and (f // 12) % 3 == 0) else "y"
    z = [".yyyyyyy.", "yy" + auge + "yy" + auge + "yyy", "yyyyyyyy.", "yy.......", "yyyyyyy..", "yyyyyyyy."]
    for k in range(3):                                  # der offene Bauch: links geht er von unten her zu
        links = "yy" if k >= 3 - n else ".."
        rund = "yyy" if n >= 3 or n == 2 and k > 0 or n == 1 and k == 2 else "yy."
        z.append(links + "...." + rund)
    z += ["yyyyyyyyy" if n >= 2 else "yyyyyyyy.", ".yyyyyyy."]
    if n == 3:
        z[2] = "yyyyyyyy."
        z[5] = "yyyyyyyyy"
    if kaut and (f // 3) % 2:                           # beim Kauen wackelt der Bauch
        z[4], z[9] = "yyyyyyyy.", "yyyyyyyyy"
    return z, n, kaut


def extra(bild, f, leer):
    tafel(bild, 21, 35, 0, 13)
    z, n, kaut = ziffer(f)
    wackelt = zittern(f) if KEKSE[2] + FLUG + KAUT <= f < SATT + 4 else 0
    bild.figur(FX - (0 if not wackelt else 1), 2, z, FB)
    # der Teller mit den Keksen, einer nach dem anderen fliegt in den Bauch
    weg = sum(1 for t in KEKSE if f >= t)
    bild.rechteck(0, 13, 9, 1, (200, 214, 255))
    for k in range(3 - weg):
        keks(bild, (2, 7, 5)[k], (11, 11, 7)[k])
    for t in KEKSE:
        if t <= f < t + FLUG:
            x, y = bogen((f - t) / FLUG, 14, 7, FX + 2, 9, 1.8)
            keks(bild, x, y)
        if t + FLUG <= f < t + FLUG + 12:               # Krümel
            u = f - t - FLUG
            for k, (dx, dy) in enumerate(((-1.0, -0.3), (-0.8, 0.5), (-0.5, 0.9))):
                bild.setze(FX - 2 + dx * u * 0.4, 9 + dy * u * 0.45, (240, 176, 90))
    froh = f >= DA
    wirft = any(t - 4 <= f < t + 4 for t in KEKSE)
    maus(bild, 13, 13 - (2 if wirft else huepft(f, 2, 9) if froh else 0), f, schal=(90, 200, 255))
    # der Nikolaus kommt mit einem vollen Stiefel
    if f >= NIKO:
        x = round(wegpunkt(f, ((NIKO, 72), (DA, 51))))
        geht = f < DA
        niko(bild, x, 13, f, links=True, geht=geht, froh=f >= DA + 8, stab=False)
        for dx, y0, h in ((3, 4, 10), (4, 3, 1), (5, 4, 2), (4, 6, 1)):  # der Bischofsstab in seiner Hand
            bild.rechteck(x + dx, y0, 1, h, (255, 210, 60))
        sx = x - 7                  # der Stiefel steht vor ihm im Schnee
        mal(bild, sx + 0.5, 13 - (1 if geht and (f // 4) % 2 else 0), ["gop..", "www..", "rrr..", "rrr..", "rrrrr", "rrrrr"],
            {"r": (235, 40, 60), "w": (255, 255, 255), "g": (90, 220, 100), "o": (255, 170, 50), "p": (255, 110, 190)})
    if f >= DA + 6:
        herzchen(bild, 14, 1 + (f // 10) % 2)
        herzchen(bild, 41, 1 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
