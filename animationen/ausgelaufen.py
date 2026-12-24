"""Auf dem dunklen Blatt sind ein Stern, eine Tanne und eine Kugel nur mit weißen Strichen gezeichnet, und wo die Maus hüpft, laufen sie voll Farbe, gelb und grün. Doch die Kugel hat unten ein Loch, das Blau läuft heraus und steigt der Maus bis zum Hals. Da macht sie den Strich zu, das Blau läuft ab, und die Kugel wird voll und rund."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schmuckkasten import fuenfstern
from _schwenk import flaeche
from _setzkasten import herzchen
from basis import Bild

NAME = "ausgelaufen"
TITEL = "Die Kugel hat ein Loch"
MODELL = "Opus 5.6"

BLATT, STRICH = (26, 32, 96), (240, 244, 255)
GELB, GRUEN, BLAU = (255, 210, 50), (20, 170, 80), (40, 160, 255)
S1, S2, S3, LOCH, HOCH, ZU, LEER, VOLL, ENDE = 24, 62, 100, 112, 158, 172, 196, 214, 254
KX, KY, KR = 52, 6, 4.3


def _flaeche(punkte):
    from _spielkiste import vieleck
    b = Bild((0, 0, 0))
    vieleck(b, punkte, (1, 1, 1))
    return {(x, y) for y in range(16) for x in range(64) if b.px[y][x] != (0, 0, 0)}


def _rand(m):
    return {(x, y) for x, y in m if any((x + a, y + c) not in m for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)))}


STERN = _flaeche(fuenfstern(11, 5.4, 6.4))
TANNE = {(31 + d, y) for y, h in enumerate((0, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6)) for d in range(-h, h + 1)}
KUGEL = {(x, y) for y in range(-2, 14) for x in range(40, 64) if math.hypot(x - KX, y - KY) <= KR + 0.2}
FORMEN = tuple((m, _rand(m)) for m in (STERN, TANNE, KUGEL))


def hinten(bild, f, leer):
    flaeche(leer, BLATT)
    flaeche(bild, BLATT)


def form(b, n, farbe, voll):
    """Umriss Nummer n, bis zum Anteil voll von unten her gefüllt."""
    m, rand = FORMEN[n]
    oben, unten = min(y for _, y in m), max(y for _, y in m)
    grenze = unten + 1 - voll * (unten - oben + 1)
    for x, y in m:
        if (x, y) in rand:
            b.setze(x, y, STRICH)
        elif y >= grenze:
            b.setze(x, y, farbe)


def extra(bild, f, leer):
    bild.rechteck(KX - 1, 0, 3, 1, STRICH)              # der Aufhänger der Kugel
    bild.rechteck(KX - 1, 1, 3, 1, (255, 200, 90))
    form(bild, 0, GELB, weich(f, S1, S1 + 22))
    form(bild, 1, GRUEN, weich(f, S2, S2 + 22))
    v = 0.45 * weich(f, S3, S3 + 14) + 0.55 * weich(f, ZU + 6, VOLL)
    form(bild, 2, BLAU, v)
    if f < ZU:                                          # das Loch im Umriss
        bild.rechteck(KX - 1, 10, 3, 1, BLAU if f >= LOCH else BLATT)
    # wie hoch steht das Blau auf dem Blatt?
    stand = 16 - 2.4 * weich(f, LOCH + 4, HOCH) + 2.4 * weich(f, ZU + 4, LEER)
    oben = round(stand)
    if LOCH <= f < ZU:                                  # es läuft heraus
        tief = min(oben, 11 + (f - LOCH))
        bild.rechteck(KX - 1, 10, 3, max(0, tief - 10), BLAU)
        bild.setze(KX - 1 + (f // 3) % 3, 11, (170, 225, 255))
    if oben < 16:
        for x in range(64):
            y = oben + (1 if math.sin((x + f * 0.8) * 0.5) > 0.4 and oben < 15 else 0)
            bild.rechteck(x, y, 1, 16 - y, BLAU)
    # die Maus
    x = wegpunkt(f, ((4, 1), (S1 - 6, 11), (S1 + 22, 11), (S2 - 6, 31), (S2 + 22, 31), (S3 - 6, 52), (LOCH, 52), (LOCH + 10, 42), (HOCH - 8, 42), (HOCH + 4, 52)))
    y = 15
    for t in (S1, S2, S3):
        if t - 6 <= f < t + 4:
            y = 15 - round(2 * math.sin(math.pi * (f - t + 6) / 10))
    schwimmt = LOCH + 22 <= f < ZU
    if schwimmt and x < 51:
        y -= (f // 8) % 2
    if f >= VOLL + 4:
        y = 15 - huepft(f, 1, 9)
    maus(bild, x, y, f, schal=(90, 200, 255), zu_=f >= VOLL + 4 and (f // 9) % 2 == 0)
    if schwimmt or oben < 15 and f >= ZU:               # bis zum Hals steht ihr das Blau
        for px in range(round(x) - 4, round(x) + 5):
            yy = max(14, oben + 1)
            bild.rechteck(px, yy, 1, 16 - yy, BLAU)
    if LOCH + 8 <= f < LOCH + 26:
        ausruf(bild, 42, 4)
    for t, sx in ((S1, 11), (S2, 31), (S3, 52)):        # wo sie anstößt, blitzt es kurz
        if t <= f < t + 6:
            for s in (-1, 1):
                bild.setze(sx + s * (4 + (f - t) // 2), 11, (255, 255, 255))
                bild.setze(sx + s * (5 + (f - t) // 2), 12, (255, 255, 255))
    if ZU <= f < ZU + 8:                                # der neue Strich blitzt auf
        bild.rechteck(KX - 2, 10, 5, 1, (255, 255, 255))
    if f >= VOLL + 4:
        bild.rechteck(KX - 2, 4, 1, 2, (200, 235, 255))
        herzchen(bild, 42, 5 + (f // 10) % 2, (255, 120, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
