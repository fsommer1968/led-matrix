"""Auf dem Dorfplatz steht nur eine leere Stange, und die Kinder schauen ratlos. Da spannt der Wichtel drei grüne Regenschirme auf und steckt sie übereinander, unten den größten und oben den kleinsten, und an jeder Schirmspitze leuchtet ein Licht."""
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, kind, wichtel
from _form import bunt, glanz

NAME = "schirmbaum"
TITEL = "Der Schirmbaum"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 96)
HELL, DUNKEL, STOCK = (60, 205, 100), (0, 125, 60), (230, 195, 145)
BX, WX = 32, 52
# (oberste Zeile am Baum, halbe Breite) von unten nach oben
SCHIRME = ((10, 12), (6, 8), (2, 5))
KOMMT, AUF, STERN, ENDE = 8, (30, 62, 94), 126, 196


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((8, 2), (18, 1), (60, 2)):
            b.setze(x, y, (180, 190, 235))


def schirm(bild, x, y, halb, auf=1, lichter=0, f=0, griff=False):
    """Schirm von der Seite mit hellen und dunklen Bahnen; y = oberste Zeile, darunter drei Zeilen und der Saum."""
    x, y = round(x), round(y)
    if griff:                                           # Stock mit gebogenem Griff
        bild.rechteck(x, y + 3, 1, 4, STOCK)
        bild.setze(x - 1, y + 7, STOCK)
    if auf < 0.3:
        bild.rechteck(x - 1, y, 3, 4, DUNKEL)
        bild.rechteck(x, y, 1, 4, HELL)
        return
    for k, anteil in enumerate((0.45, 0.82, 1)):
        h = max(1, round(halb * auf * anteil))
        for dx in range(-h, h + 1):
            bahn = int((dx / (h + 0.01) + 1) * 2.5)     # fünf Bahnen
            bild.setze(x + dx, y + k, HELL if bahn % 2 == 0 else DUNKEL)
    h = round(halb * auf)
    for k in range(6):                                  # die sechs Spitzen am Saum
        q = round(-h + 2 * h * k / 5)
        c = HELL if k in (0, 5) else DUNKEL
        if lichter:
            c = bunt(2 * k + lichter) if (f // 24 + k + lichter) % 5 else (255, 255, 255)
        bild.setze(x + q, y + 3, c)


def extra(bild, f, leer):
    bild.rechteck(BX, 1, 1, 13, STOCK)
    fertig = f >= STERN
    # der Wichtel: spannt auf, wirft, spannt den nächsten auf
    x, y = WX, 13
    if f < AUF[0] - 6:
        x = 74 - 22 * weich(f, KOMMT, AUF[0] - 8)
    for n, (oben, halb) in enumerate(SCHIRME):
        t = AUF[n]
        if f >= t + 28:
            schirm(bild, BX, oben, halb, 1, n + 1 if fertig else 0, f)
        elif f >= t + 14:                               # segelt im Bogen auf die Stange
            p = (f - t - 14) / 14
            sx, sy = bogen(p, WX - 2, 1, BX, oben, 2)
            schirm(bild, sx, max(-1, sy), halb)
    for t in AUF:
        if t + 12 <= f < t + 18:
            y -= 1
    if fertig:
        y -= huepft(f, 2)
    wichtel(bild, x, y, f, True, geht=KOMMT < f < AUF[0] - 8, froh=fertig)
    for n, (oben, halb) in enumerate(SCHIRME):
        t = AUF[n]
        if (KOMMT if n == 0 else t - 10) <= f < t + 14:
            sx = (x if n == 0 else WX) - 4
            if f < t:                                   # noch zugeklappt in der Hand
                schirm(bild, sx, 5, halb, 0, griff=True)
            else:
                schirm(bild, sx, 1 + 3 * (1 - weich(f, t, t + 5)), halb, 0.3 + 0.7 * weich(f, t, t + 7), griff=True)
    if fertig:                                          # der Stern obenauf
        for dx, dy in ((0, 0), (-1, 1), (0, 1), (1, 1)):
            bild.setze(BX + dx, dy, (255, 235, 110))
        for gx, gy in ((BX - 7, 10), (BX + 5, 7), (BX - 3, 3)):
            glanz(bild, f, gx, gy)
    for k, (kx, farben) in enumerate(((13, None), (5, {"r": (255, 200, 50), "b": (225, 80, 160)}))):
        hy = 13 - (huepft(f + 5 * k, 2) if fertig or any(t + 24 <= f < t + 38 for t in AUF) else 0)
        kind(bild, kx, hy, f, froh=fertig, versatz=18 * k, farben=farben)


bilder = szene("kammer", [], [eff("frage", 8, 22, 21, 3), eff("herz", STERN + 12, 26, 13, 4), eff("herz", STERN + 44, 26, 48, 3)], ende=ENDE, hinten=hinten, extra=extra)
