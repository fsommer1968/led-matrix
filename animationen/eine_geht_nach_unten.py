"""Drei Raketen stehen in einer Reihe im Schnee, und Bär und Maus warten gespannt. Die erste saust hinauf und platzt, und die zweite auch. Die dritte wackelt und geht nach unten statt nach oben, bis sie im Schnee verschwunden ist, da kommt der Hase heraus und knabbert vergnügt daran, denn sie war eine Möhre."""
from szene import szene
from _beiwerk import ausruf, frage
from _form import mal
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, feuerblume, herzchen
from _spielkiste import haeschen
from _wunderkammer import schaubaer

NAME = "eine_geht_nach_unten"
TITEL = "Die Rakete, die nach unten flog"
MODELL = "Opus 5.6"

START1, START2, WACKELT, SINKT, WEG, HASE, KNABBERT, ENDE = 34, 66, 100, 124, 146, 160, 178, 256
RX = (36, 46, 56)
RAKETE = ["..r..", ".rrr.", ".www.", ".ccc.", ".ccc.", ".www.", ".ccc.", "c.s.c"]
MOEHRE = ["..o..", "..o..", ".ooo.", ".odo.", ".ooo.", "ooood", "odooo", ".ggg."]
MF = {"o": (255, 130, 24), "d": (206, 84, 10), "g": (80, 220, 90)}


def hinten(bild, f, leer):
    winternacht(bild, leer, ((21, 3), (30, 1), (48, 2), (60, 5)))


def rakete(b, x, y, farbe):
    mal(b, x + 0.5, y, RAKETE, {"r": (255, 70, 80), "w": (255, 255, 255), "c": farbe, "s": (255, 206, 90)})


def moehrennase(b, x, y, rest):
    """Der Hase knabbert von der Spitze her: sie zeigt nach rechts zu ihm, das Grün nach links, und sie wird immer kürzer."""
    lang = round(8 * rest)
    for k in range(lang):
        h = 1 if rest > 0.7 and k < 3 else 3
        b.rechteck(x - k, y - h // 2, 1, h, MF["o"])
    if lang > 3:
        b.setze(x - lang + 2, y - 1, MF["d"])
        b.setze(x - lang + 3, y + 1, MF["d"])
    for dx, dy in ((0, 0), (1, 0), (1, -1), (1, 1), (2, -2), (2, 1)):  # das Kraut
        b.setze(x - lang - dx, y + dy, MF["g"])
    b.rechteck(x - 1, y + 1, 2, 1, (225, 228, 250))     # seine Pfote hält sie


def extra(bild, f, leer):
    # zwei Raketen fliegen hinauf und platzen
    for k, (t, farbe, b1, b2) in enumerate(((START1, (90, 170, 255), (255, 90, 150), (110, 220, 255)), (START2, (190, 110, 255), (255, 214, 60), (130, 235, 130)))):
        x = RX[k]
        if f < t + 11:
            u = max(0, f - t)
            y = 13 - 0.055 * u * u
            zittert = (f // 2) % 2 if t - 10 <= f < t else 0
            if y > -1:
                rakete(bild, x + zittert, y, farbe)
                if u and y < 13:                        # der Feuerstrahl
                    bild.rechteck(x, round(y) + 1, 1, 2, (255, 170, 40))
        feuerblume(bild, f - t - 11, x, 5, b1, 5, 32)
        feuerblume(bild, f - t - 21, x - 9, 4, b2, 3, 22)
    # die dritte: wackelt, dann geht sie nach unten
    if f < WEG:
        tiefer = round(9 * wegpunkt(f, ((SINKT, 0), (SINKT + 6, 0.25), (SINKT + 10, 0.25), (WEG, 1))))
        z = (f // 2) % 2 if WACKELT <= f < WACKELT + 8 or WACKELT + 14 <= f < SINKT + 4 else 0
        mal(bild, RX[2] + 0.5 + z, 13 + tiefer, MOEHRE, MF)
    # der Hase kommt aus dem Schnee
    if f >= HASE:
        q = wegpunkt(f, ((HASE, 9), (HASE + 6, 5), (HASE + 10, 5), (KNABBERT - 4, 0)))
        hx = 56
        haeschen(bild, hx, 13 + round(q) - (huepft(f, 1, 7) if f > KNABBERT + 8 else 0), f, froh=f > KNABBERT and (f // 18) % 2)
        if f >= KNABBERT - 6:
            hoch = min(1, (f - KNABBERT + 6) / 6)
            rest = max(0.4, 1 - max(0, f - KNABBERT - 6) / 80)
            moehrennase(bild, 52, round(12 - hoch), rest)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    if WEG - 8 <= f:                                    # hier war sie: ein kleines Loch im Schnee
        bild.rechteck(RX[2] - 2, 14, 5, 1, (120, 136, 200)) if f < HASE + 20 else None
    # Bär und Maus schauen von weit links zu
    jubelt = START1 + 14 <= f < START1 + 32 or START2 + 14 <= f < START2 + 32 or f > KNABBERT + 10
    schaubaer(bild, 5, 13 - (huepft(f, 2, 9) if jubelt else 0), f, blick=1, froh=jubelt and (f // 20) % 2)
    maus(bild, 13, 13 - (huepft(f + 5, 2, 9) if jubelt else 0), f, schal=(90, 210, 255))
    if SINKT + 4 <= f < HASE:
        frage(bild, 4, 0)
        frage(bild, 12, 2)
    if KNABBERT - 14 <= f < KNABBERT:
        ausruf(bild, 13, 2)
    if f > KNABBERT + 12:
        herzchen(bild, 29, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
