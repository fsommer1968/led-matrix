"""Kater und Maus spielen drei in einer Reihe, er legt rosa Kringel und sie Kreuze aus Zuckerstangen. Der Kater hat schon zwei Kringel nebeneinander, da holt sich die Maus einen davon, isst ihn einfach auf, legt ihr Kreuz hinein und hat gewonnen."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _raritaeten import katzengesicht
from _stell import zimmer
from _truhe import katersitzt

NAME = "kreuz_und_kringel"
TITEL = "Drei in einer Reihe"
MODELL = "Opus 5.6"

WAND, BRETT, LINIE = (30, 96, 126), (66, 36, 110), (196, 176, 250)
X0, Y0 = 25, 0                                          # linke obere Ecke des Spielbretts, 14×14
KREUZ = ["r..w", ".wr.", ".rw.", "w..r"]
KRINGEL = [".pp.", "p..p", "p..p", ".pp."]
FB = {"r": (255, 50, 70), "w": (255, 255, 255), "p": (255, 130, 200)}
# (Bild, Feld, wer) – das mittlere Feld isst die Maus später leer
ZUEGE = ((14, 4, "o"), (34, 0, "x"), (54, 3, "o"), (74, 8, "x"))
KLAU, ISST, LEGT, GEWONNEN, ENDE = 122, 136, 168, 182, 254


def feld(n):
    return X0 + 2 + 5 * (n % 3), Y0 + 3 + 5 * (n // 3)


def stein(b, x, y, art, gold=False):
    fb = {k: (255, 226, 70) for k in FB} if gold else FB
    mal(b, x, y, KREUZ if art == "x" else KRINGEL, fb)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))
    bild.rechteck(X0 - 1, Y0, 16, 14, BRETT)
    for k in (4, 9):
        bild.rechteck(X0 + k, Y0, 1, 14, LINIE)
        bild.rechteck(X0, Y0 + k, 14, 1, LINIE)


def extra(bild, f, leer):
    gewonnen = f >= GEWONNEN
    for t, n, wer in ZUEGE + ((LEGT, 4, "x"),):
        x, y = feld(n)
        if f < t or n == 4 and wer == "o" and f >= KLAU:
            continue
        p = min(1, (f - t) / 11)
        sx, sy = bogen(p, 17 if wer == "o" else 45, 10, x, y, 1.6)
        stein(bild, sx, max(3, sy), wer, gold=gewonnen and wer == "x" and (f // 6) % 2 == 0)
    # die Maus holt sich den mittleren Kringel und isst ihn auf
    kaut = ISST <= f < LEGT - 6
    if KLAU <= f < LEGT - 6:
        p = min(1, (f - KLAU) / 12)
        x, y = feld(4)
        kx, ky = bogen(p, x, y, 44, 12, 1)
        rest = 4 if f < ISST + 4 else 3 if f < ISST + 11 else 2 if f < ISST + 17 else 0
        for dy, z in enumerate(KRINGEL):
            for dx, c in enumerate(z):
                if c != "." and dx < rest:
                    bild.setze(round(kx) - 2 + dx, round(ky) - 3 + dy, FB["p"])
        if kaut and rest and (f // 4) % 2:
            bild.setze(47, 13, FB["p"])
            bild.setze(43, 13, FB["p"])
    mx = 51 - 7 * weich(f, KLAU - 12, KLAU) * (1 - weich(f, KLAU + 2, ISST - 2))       # sie huscht hin und holt ihn sich
    maus(bild, mx - (kaut and (f // 4) % 2), 13 - (huepft(f, 2, 10) if gewonnen else 0), f, links=True, zu_=kaut and (f // 6) % 2 == 0 or gewonnen and (f // 9) % 2 == 0)
    # der Kater reibt sich schon die Pfoten
    freut = 88 <= f < KLAU
    entsetzt = f >= KLAU + 4
    katersitzt(bild, 12, 13, f, augen="zu" if freut and (f // 9) % 2 else "auf")
    if entsetzt:
        katzengesicht(bild, 12.5, 9, "weit", "auf" if f < 150 or GEWONNEN <= f < GEWONNEN + 34 else "zu")
    if freut:
        s = (f // 4) % 2
        bild.rechteck(10 + s, 11, 2, 1, (255, 245, 230))
        bild.rechteck(12 + s, 12, 2, 1, (255, 245, 230))
    if KLAU + 6 <= f < KLAU + 26:
        ausruf(bild, 19, 1)
    if gewonnen:
        for k in range(5):                              # Konfetti nur über der Maus
            bild.setze(46 + 4 * k, (f // 3 + 5 * k) % 7, ((255, 90, 110), (255, 220, 80), (110, 220, 255))[k % 3])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
