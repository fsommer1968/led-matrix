"""Auf dem Blech liegen vier frische Zimtschnecken, und die Maus will gerade zugreifen. Da streckt eine nach der anderen zwei Fühler aus und kriecht davon, und auf der letzten reitet die Maus mit."""
from szene import eff, szene
from _buehne import huepft, weich
from _gestalten import maus
from _stell import zimmer

NAME = "zimtschnecken"
TITEL = "Die Zimtschnecken"
MODELL = "Opus 5.6"

WAND = (30, 40, 110)
TEIG, ZIMT, GUSS, FUSS = (244, 186, 104), (150, 74, 30), (255, 250, 240), (255, 214, 150)
ROLLE = ["..tttt..", ".tzzzzt.", "tztttttt", "tztzzzzt", "tztzttzt", "tztttzzt", ".tzzzztt", "..tttt.."]
SX = (15, 26, 37, 48)                                   # Plätze auf dem Blech
WACHT = (92, 78, 64, 50)                                # die rechte zuerst
SPRINGT, ENDE = 104, 246


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):                              # das Blech
        b.rechteck(8, 13, 48, 1, (170, 180, 205))
        b.setze(7, 12, (170, 180, 205))
        b.setze(56, 12, (170, 180, 205))


def ort(n, f):
    """x der n-ten Schnecke und wie weit sie schon wach ist."""
    t = WACHT[n]
    wach = weich(f, t, t + 10)
    u = max(0, f - t - 12)
    return SX[n] + 0.40 * u, wach


def schnecke(bild, f, n):
    x, wach = ort(n, f)
    zuckt = 1 if 0 <= f - WACHT[n] + 8 < 8 and (f // 2) % 2 else 0
    xr = round(x) + zuckt
    unten = 12 if xr < 53 else min(13, 12 + (xr - 52))
    hebt = 1 if wach > 0.5 else 0
    yy = unten - 7 - hebt
    kriecht = f > WACHT[n] + 12
    if wach > 0:                                        # Fuß, Kopf und Fühler
        lang = round(5 * wach)
        bild.rechteck(xr - 4, unten, 8 + lang, 1, FUSS)
        if kriecht and (f // 5) % 2:
            bild.setze(xr - 5, unten, FUSS)
        if lang > 2:
            kx = xr + 1 + lang
            bild.rechteck(kx, unten - 3, 3, 4, FUSS)
            bild.setze(kx + 2, unten - 2, (40, 20, 40))
            wank = (f // 8 + n) % 2
            for s in (0, 2):
                bild.setze(kx + s, unten - 4, FUSS)
                bild.setze(kx + s + (wank if s else -wank), unten - 5, (255, 90, 110))
    for r, z in enumerate(ROLLE):
        for c, q in enumerate(z):
            if q != ".":
                bild.setze(xr - 4 + c, yy + r, TEIG if q == "t" else ZIMT)
    for c in (2, 3, 5):                                 # Zuckerguss
        bild.setze(xr - 4 + c, yy, GUSS)
    bild.setze(xr - 3, yy + 1, GUSS)
    if kriecht:                                         # Zuckerspur
        for k in range(3):
            q = xr - 7 - 4 * k
            if q > 8 and (f // 6 + k) % 3:
                bild.setze(q, 13 if q > 55 else 12, GUSS)
    return xr, yy


def extra(bild, f, leer):
    lage = [schnecke(bild, f, n) for n in (3, 2, 1, 0)]
    xr, yy = lage[-1]
    x, y, links = 4, 13, False
    if f < 16:
        x = -4 + 8 * weich(f, 0, 14)
        y -= (f // 3) % 2 if f < 14 else 0
    elif 20 <= f < 40:                                  # schnuppert begeistert
        y -= huepft(f, 2, 7)
    elif 42 <= f < 50:
        x = 4 + 2 * weich(f, 42, 48)
    elif 50 <= f < 60:
        x = 6 - 2 * weich(f, 50, 53)
        y -= huepft(f, 2, 5)
    if f >= SPRINGT:
        p = min(1, (f - SPRINGT) / 12)
        x = 4 + (xr - 0.5 - 4) * p
        y = 13 + (yy - 1 - 13) * p - 14 * p * (1 - p)
        if p == 1 and f > SPRINGT + 30 and (f // 20) % 2:
            y -= huepft(f, 1, 5)
    maus(bild, x, max(4, y), f, links)


bilder = szene("kammer", [], [eff("herz", 20, 20, 5, 6), eff("ausruf", 51, 14, 5, 2), eff("note", 140, 18, 14, 6), eff("note", 176, 18, 24, 6), eff("note", 208, 18, 34, 6)], ende=ENDE, hinten=hinten, extra=extra)
