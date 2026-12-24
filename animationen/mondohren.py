"""Zwei runde rosa Feuerwerke platzen links und rechts über dem Mond, und auf einmal hat er Mausohren, und die Maus unten jubelt. Dann sind es zwei spitze orange, und er ist ein Kater, und zuletzt zwei ganz lange, und er ist ein Hase, und zum Schluss bekommt er von jedem etwas, ein Mausohr, ein Hasenohr und Schnurrhaare."""
from szene import szene
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import mond
from _setzkasten import aufstieg, feuerblume, herzchen, nacht
from _spielkiste import haeschen
from _truhe import katersitzt

NAME = "mondohren"
TITEL = "Der Mond hat Ohren"
MODELL = "Opus 5.6"

MX, MY = 32, 9
STERNE = ((3, 2), (13, 1), (21, 4), (44, 6), (62, 3))
MAUS, KATER, HASE, ALLE, ENDE = 26, 82, 138, 196, 254
OHREN = {
    "maus": [".ppp.", "pphpp", "phhhp", "pphpp", ".ppp."],
    "kater": ["o....", "oo...", "ooo..", "ohoo.", "ohhoo", "ooooo"],
    "hase": [".ww.", "wwww", "wppw", "wppw", "wppw", "wppw"],
}
FB = {"p": (255, 110, 170), "h": (255, 200, 220), "o": (255, 150, 50), "w": (250, 250, 255)}
LAGE = {"maus": (5, 6), "kater": (3.5, 6), "hase": (3, 5)}  # Abstand der Ohren von der Mitte, unterste Zeile
DAUER = 42


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def ohren(b, u, art, seiten=(-1, 1)):
    """Zwei Raketen platzen und werden zu Ohren; nach DAUER Bildern rieseln sie weg."""
    dx, unten = LAGE[art]
    z = OHREN[art]
    farbe = {"maus": FB["p"], "kater": FB["o"], "hase": FB["w"]}[art]
    for s in seiten:
        x = MX + s * dx
        aufstieg(b, u + 14, MX + s * 9, 3, farbe=farbe) if u < 0 else None
        if 0 <= u < 8:
            feuerblume(b, u, round(x), 3, farbe, 3, 14)
        if 5 <= u < DAUER + 4:
            for r, zeile in enumerate(z):
                for c, t in enumerate(zeile if s < 0 else zeile[::-1]):
                    if t == ".":
                        continue
                    if u >= DAUER and (r * 5 + c * 3) % 8 < 2 * (u - DAUER):
                        continue
                    px, py = round(x - len(zeile) / 2 + 0.01) + c, unten - len(z) + 1 + r
                    b.setze(px, py, FB[t])


def extra(bild, f, leer):
    art = "maus" if MAUS <= f < MAUS + DAUER else "kater" if KATER <= f < KATER + DAUER else "hase" if HASE <= f < HASE + DAUER else None
    for t, a in ((MAUS, "maus"), (KATER, "kater"), (HASE, "hase")):
        if -14 <= f - t < DAUER + 8:
            ohren(bild, f - t, a)
    if f >= ALLE - 14:                                  # zum Schluss von jedem etwas: ein Mausohr, ein Hasenohr und Schnurrhaare
        ohren(bild, min(20, f - ALLE), "maus", (-1,))
        ohren(bild, min(20, f - ALLE), "hase", (1,))
    mond(bild, MX, MY, 4.3, f, mund="o" if any(t <= f < t + 8 for t in (MAUS, KATER, HASE, ALLE)) else "froh")
    if art and f - {"maus": MAUS, "kater": KATER, "hase": HASE}[art] >= 8:
        nase = {"maus": (255, 110, 160), "kater": (230, 90, 60), "hase": (255, 130, 170)}[art]
        bild.rechteck(MX - 1, MY, 3, 1, nase)           # Nase und Schnurrhaare
        for s in (-1, 1):
            for dy in ((-1, 1) if art != "hase" else ()):
                bild.rechteck(MX + 5 * s - (1 if s < 0 else 0), MY + 1 + dy, 2, 1, (200, 206, 240))
        if art == "hase":                               # zwei Hasenzähne
            bild.rechteck(MX, MY + 3, 2, 1, (255, 255, 255))
    alle = f >= ALLE
    m, k, h = art == "maus" or alle, art == "kater" or alle, art == "hase" or alle
    maus(bild, 7, 13 - (huepft(f, 3, 9) if m else 0), f, zu_=m and (f // 9) % 2 == 0, schal=(255, 225, 90))
    haeschen(bild, 18, 13 - (huepft(f + 4, 3, 9) if h else 0), f, froh=h, versatz=8)
    katersitzt(bild, 52, 13 - (huepft(f, 2, 9) if k else 0), f, augen="zu" if k and (f // 9) % 2 else "auf", maul="zu")
    if m and not alle:
        herzchen(bild, 7, 1 + (f // 10) % 2)
    if k and not alle:
        herzchen(bild, 60, 1 + (f // 10) % 2)
    if h and not alle:
        herzchen(bild, 12, 0 + (f // 10) % 2)
    if f >= ALLE + 8:
        bild.rechteck(MX - 1, MY, 3, 1, (230, 90, 60))
        for s in (-1, 1):
            for dy in (-1, 1):
                bild.rechteck(MX + 5 * s - (1 if s < 0 else 0), MY + 1 + dy, 2, 1, (200, 206, 240))
        herzchen(bild, 12, 1 + (f // 10) % 2)
        herzchen(bild, 60, 1 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
