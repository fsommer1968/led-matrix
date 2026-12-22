"""Der Schneemann jongliert stolz mit drei Schneebällen, immer schneller, da gerät ihm der eigene Kopf dazwischen und fliegt mit im Kreis, dem Kopf wird ganz schwindelig. Und als alles wieder unten ist, sitzt oben ein kleiner Schneeball, und den Kopf hält er verdutzt in der Hand."""
import math

from szene import szene
from _beiwerk import ausruf, frage, note
from _buehne import huepft, scheibe
from _figurinen import hase
from _raffen import gerafft
from _stell import zu

NAME = "kopfjongleur"
TITEL = "Kopf verloren beim Jonglieren"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (44, 96, 190), (236, 243, 255), (168, 188, 238)
WEISS, GRAU, KOHLE, MOEHRE = (255, 255, 255), (196, 210, 246), (24, 20, 56), (255, 140, 30)
X = 36
SCHNELL, KOPF, RUNDEN, FAELLT, UNTEN, LACHT, ENDE = 60, 92, 98, 170, 182, 204, 252


def phase(f):
    """Umläufe der Bälle: erst gemütlich, dann immer schneller."""
    u = f / 44
    if f > SCHNELL:
        u += 0.00022 * (f - SCHNELL) ** 2
    return u


def bahn(p, hoch):
    """Ort im Kreis: von der rechten Hand hoch über den Kopf zur linken, unten vor dem Bauch zurück."""
    p %= 1
    if p < 0.72:
        q = p / 0.72
        return X + 10 - 20 * q, 8 - 4 * hoch * q * (1 - q)
    q = (p - 0.72) / 0.28
    return X - 10 + 20 * q, 8 + 1.5 * math.sin(q * math.pi)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)


def ball(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, WEISS)
    b.setze(x + 1, y + 1, GRAU)


def kopf(b, x, y, f, art="froh"):
    """Kopf mit Möhre: froh, schwindelig oder verdutzt; Mitte bei (x, y)."""
    x, y = round(x), round(y)
    scheibe(b, x, y, 2.4, WEISS)
    b.setze(x + 2, y + 1, GRAU)
    if art == "schwindelig":                            # die Augen kreisen, der Kopf dreht sich
        w = f * 0.6
        for s in (0, math.pi):
            b.setze(x + 1.3 * math.cos(w + s), y - 0.4 + 1.3 * math.sin(w + s), KOHLE)
        b.setze(x + round(2.6 * math.cos(w + 1.6)), y + round(2.6 * math.sin(w + 1.6)), MOEHRE)
        return
    zu_ = zu(f, 40, 8)
    for dx in (-1, 1):
        if not zu_:
            b.rechteck(x + dx, y - 1 - (1 if art == "verdutzt" else 0), 1, 2 if art == "verdutzt" else 1, KOHLE)
    b.rechteck(x, y, 2 if art == "verdutzt" else 1, 1, MOEHRE)
    if art == "verdutzt":
        b.setze(x, y + 2, KOHLE)


def extra(bild, f, leer):
    u = phase(f)
    fliegt = KOPF <= f < UNTEN
    # Rumpf, Schal und Arme
    scheibe(bild, X, 10, 3.8, WEISS)
    bild.rechteck(X - 3, 13, 7, 1, GRAU)
    for y in (9, 11):
        bild.setze(X, y, KOHLE)
    orte = []
    if f < FAELLT:
        dinge = 4 if fliegt else 3
        for k in range(dinge):
            orte.append(bahn(u + k / dinge, 6.6 if not (fliegt and k == 3) else 5.6))
    rechts = 1 if f < FAELLT and (f // 4) % 2 else 0
    bild.linie(X + 3, 9, X + 9, 9 - rechts, (150, 90, 60))
    bild.linie(X - 3, 9, X - 9, 8 + rechts, (150, 90, 60))
    bild.rechteck(X + 9, 8 - rechts, 2, 1, (150, 90, 60))
    bild.rechteck(X - 10, 7 + rechts, 2, 1, (150, 90, 60))
    if f < KOPF:
        kopf(bild, X, 5, f)
        bild.rechteck(X - 2, 7, 5, 1, (240, 40, 70))
        bild.rechteck(X + 2, 8, 1, 2, (240, 40, 70))
    else:
        bild.rechteck(X - 2, 7, 5, 1, (240, 40, 70))
        bild.rechteck(X + 2, 8, 1, 2, (240, 40, 70))
    if f < FAELLT:
        for k, (x, y) in enumerate(orte):
            if fliegt and k == 3:
                if f < RUNDEN:                          # der Kopf hebt ab
                    p = (f - KOPF) / (RUNDEN - KOPF)
                    x, y = X + (x - X) * p, 5 + (y - 5) * p
                kopf(bild, x, max(2.4, y), f, "schwindelig")
            else:
                ball(bild, x, max(1, y))
    else:
        p = min(1, (f - FAELLT) / (UNTEN - FAELLT))
        # ein Ball landet auf dem Hals, der Kopf in der Hand, zwei Bälle fallen in den Schnee
        ball(bild, X + 4 * (1 - p), 5 - 14 * (1 - p) * p if p < 1 else 5)
        kx, ky = X + 13, 5.4
        kopf(bild, kx, ky - 3 * (1 - p), f, "verdutzt" if f < LACHT or (f // 24) % 2 else "froh")
        for s, zx in ((-1, X - 13), (1, X + 20)):
            ball(bild, zx - s * 4 * (1 - p), 12 - 8 * (1 - p))
        bild.linie(X + 3, 9, X + 11, 8, (150, 90, 60))
        bild.rechteck(X + 11, 8, 4, 1, (150, 90, 60))
        bild.linie(X - 3, 9, X - 8, 11, (150, 90, 60))
    # der Hase schaut zu
    froh = f >= LACHT
    hase(bild, 9, 13 - (huepft(f, 2, 7) if froh else huepft(f, 1, 11) if f < KOPF else 0), f, froh=froh)
    if f < KOPF - 6:
        note(bild, f, 17, 2, (255, 230, 110), 22)
    if KOPF + 4 <= f < KOPF + 26:
        ausruf(bild, 16, 2)
    if UNTEN + 4 <= f:
        frage(bild, X + 19, 0) if f < LACHT + 10 else None


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
