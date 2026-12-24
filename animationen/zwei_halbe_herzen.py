"""Links vom Christbaum steht die Maus mit einem halben Herzen und rechts der kleine Bär mit einem halben. Jeder setzt seines allein oben auf die Spitze, doch es kippt gleich wieder herunter. Da halten sie beide zugleich darüber, und klick, passen sie genau zusammen, und alle Lichter am Baum gehen an."""
from szene import szene
from _beiwerk import ausruf
from _form import tannenbaum
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import herzteil, lampen
from _setzkasten import herzchen
from _wunderkammer import schaubaer

NAME = "zwei_halbe_herzen"
TITEL = "Zwei Hälften, die zusammengehören"
MODELL = "Opus 5.6"

DA, M1, M2, B1, B2, SEHEN, HOCH, KLICK, ENDE = 34, 44, 76, 84, 116, 124, 140, 158, 240
LAMPEN = ((31, 8), (34, 9), (29, 10), (33, 11), (36, 11), (27, 12), (31, 12), (35, 12))


def hinten(bild, f, leer):
    winternacht(bild, leer, ((22, 10), (42, 10)))


def sprung(p, x0, y0, x1, y1, hoch):
    return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - 4 * hoch * p * (1 - p)


def haelfte(f, t0, t1, x0, y0, seite):
    """Ort der Hälfte: hinauf auf die Spitze, kurz wackeln, zur Seite kippen und wieder auf den Kopf ihres Trägers."""
    if f < t0 or f >= t1:
        return x0, y0
    u = (f - t0) / (t1 - t0)
    if u < 0.35:
        return sprung(u / 0.35, x0, y0, 28, 0, 0.5)
    if u < 0.6:
        return 28 + seite * (0 if u < 0.42 else 1 if u < 0.52 else 2), 0 + (u > 0.55)
    return sprung((u - 0.6) / 0.4, 28 + seite * 2, 1, x0, y0, 0.4)


def extra(bild, f, leer):
    fertig = f >= KLICK
    mx, bx = wegpunkt(f, ((0, -8), (DA, 10))), wegpunkt(f, ((0, 72), (DA, 54)))
    geht = f < DA and (f // 4) % 2
    hop = lambda v: huepft(f + v, 2, 9) if fertig else 0
    tannenbaum(bild, 32, 5, 12)
    lampen(bild, LAMPEN, f, fertig)
    # die Hälften
    if fertig:
        u = f - KLICK
        herzteil(bild, 28, 0, farbe=(255, 255, 255) if u < 3 else (255, 60, 90) if (f // 10) % 3 else (255, 110, 130))
        if u < 14:                                      # es blitzt ringsum
            for dx, dy in ((-7, 3), (7, 3), (-6, 0), (6, 0), (-6, 6), (6, 6)):
                bild.setze(32 + dx + (dx > 0) * (u // 5) - (dx < 0) * (u // 5), dy, (255, 236, 140))
    else:
        lx, ly = haelfte(f, M1, M2, mx - 2, 1 - geht, -1)
        rx, ry = haelfte(f, B1, B2, bx - 6, -0 - geht, 1)
        if f >= HOCH:
            p = min(1, (f - HOCH) / (KLICK - HOCH - 3))
            lx, ly = sprung(p, mx - 2, 1, 28, 0, 0.2)
            rx, ry = sprung(p, bx - 6, 0, 28, 0, 0.2)
            if p < 1:
                lx, rx = min(lx, 27), max(rx, 29)
        herzteil(bild, lx, ly, "links")
        herzteil(bild, rx, ry, "rechts")
    maus(bild, mx, 13 - geht - hop(0), f, schal=(90, 210, 255))
    schaubaer(bild, bx, 13 - geht - hop(5), f, blick=-1, froh=fertig)
    if SEHEN <= f < HOCH:                               # da fällt es beiden zugleich ein
        ausruf(bild, 16, 6)
        ausruf(bild, 48, 6)
    if fertig and f > KLICK + 18:
        herzchen(bild, 19, 1 + (f // 10) % 2)
        herzchen(bild, 45, 1 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
